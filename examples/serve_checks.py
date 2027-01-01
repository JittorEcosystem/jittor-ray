"""Selected Serve deployment checks on a local Ray runtime."""

import runpy
from pathlib import Path


def run(task, src, whisper_model):
    import ray
    import requests
    from ray import serve

    ray.init(
        address="local",
        num_cpus=8,
        num_gpus=int(task == "whisper"),
        include_dashboard=False,
    )
    try:
        serve.start(http_options={"host": "127.0.0.1", "port": 8000})
        if task == "multiplex":
            # The second complete example exercises request ID propagation, without S3.
            code = src.read_text()
            ns = dict(
                serve=serve,
                starlette=__import__("starlette"),
                requests=requests,
                __name__="ray_multi",
            )
            exec(
                compile(
                    code[code.index("from ray.serve.handle import DeploymentHandle") :],
                    str(src),
                    "exec",
                ),
                ns,
            )
            assert ns["resp"].status_code == 200 and ns["resp"].text == "bar"
            return dict(scope="multiplexed ID propagation", model_id="bar")
        if task == "protobuf":
            # Keep the proxy off the shared network. Test the actual deployment over Ray handles.
            from user_defined_protos_pb2 import UserDefinedMessage

            code = src.read_text()
            ns = dict(serve=serve, __name__="ray_grpc")
            exec(
                compile(
                    code[
                        code.index("# __begin_grpc_deployment__") : code.index(
                            "# __end_grpc_deployment__"
                        )
                    ],
                    str(src),
                    "exec",
                ),
                ns,
            )
            h = serve.run(ns["g"])
            req = UserDefinedMessage(name="Ray", origin="local", num=5)
            reply = h.remote(req).result()
            assert reply.num == 10 and reply.greeting == "Hello Ray from local"
            rows = [r.num for r in h.options(stream=True).Streaming.remote(req)]
            assert rows == list(range(10, 20))
            return dict(
                scope="protobuf unary and streaming deployment via Ray handle; no gRPC proxy",
                values=rows,
            )
        ns = runpy.run_path(str(src))
        if task == "redeploy":
            # Exercise redeployment only; this does not prove automatic crash recovery.
            old = serve.run(ns["app"], name="sleep").remote().result()
            serve.delete("sleep")
            new = serve.run(ns["app"], name="sleep").remote().result()
            assert old != new and min(old, new) > 0
            return dict(scope="explicit redeployment only", pids=[old, new])
        if task == "tensorflow":
            serve.run(ns["mnist_model"])
            response = requests.post(
                "http://127.0.0.1:8000/", json={"array": [0.0] * 784}, timeout=60
            )
            response.raise_for_status()
            import numpy as np

            arr = np.asarray(response.json()["prediction"])
            assert arr.shape == (1, 10) and np.isfinite(arr).all()
            return dict(scope="Keras MNIST training, HDF5 reload, HTTP inference")
        if task == "whisper":
            import wave

            with wave.open("sample.wav", "wb") as f:
                f.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                f.writeframes(bytes(32000))
            handle = serve.run(ns["WhisperModel"].bind(model_size=str(whisper_model)))
            out = handle.transcribe.remote(
                Path("sample.wav").resolve().as_uri()
            ).result()
            assert out["duration"] > 0 and "transcript_text" in out
            return dict(scope="CTranslate2 tiny, one second silent audio")
        raise ValueError(task)
    finally:
        serve.shutdown()

"""Local Ray actor examples with explicit data and process boundaries."""

import hashlib
import json
import os
import shlex
import socket
import sys
from pathlib import Path


def port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def local_policy(src):
    import ray

    args = [
        "--enable-new-api-stack",
        "--framework=torch",
        "--num-cpus=8",
        "--num-env-runners=0",
        "--num-learners=0",
        "--num-gpus-per-learner=0",
        "--stop-iters=1",
        "--stop-timesteps=4000",
        "--num-episodes-served=1",
        "--no-render",
        f"--port={port()}",
        "--checkpoint-at-end",
    ]
    deployment = (
        Path(ray.__file__).parent
        / "rllib/examples/ray_serve/classes/cartpole_deployment.py"
    )
    b = deployment.read_bytes()
    assert (
        hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest()
        == "41686306c09577bb1f41f1205e0f96cde6f8100c"
    )
    private = Path.cwd() / "private-serve"
    (private / "classes").mkdir(parents=True)
    (private / "classes/__init__.py").touch()
    (private / "classes" / deployment.name).write_bytes(
        b.replace(b"0.0.0.0", b"127.0.0.1")
    )
    launcher = private / "serve"
    launcher.write_text(
        "#!/bin/bash\nexec "
        + shlex.quote(sys.executable)
        + " -c 'from ray.serve.scripts import cli; cli()' \"$@\"\n"
    )
    launcher.chmod(0o700)
    os.environ["PATH"] = str(private) + ":" + os.environ["PATH"]
    old = Path.cwd()
    try:
        # The upstream CLI changes cwd to __file__'s parent.
        sys.argv = [str(src), *args]
        ns = dict(__name__="__main__", __file__=str(private / src.name))
        exec(compile(src.read_bytes(), str(src), "exec"), ns)
        assert ns["num_episodes"] == 1
    finally:
        os.chdir(old)

    assert not ns["results"].errors
    return {"episodes": ns["num_episodes"]}


def nccl(src):
    import cupy as cp
    import numpy as np

    if cp.cuda.runtime.getDeviceCount() != 4:
        raise ValueError("Expose four GPUs for the two actors")
    code = src.read_text().replace(
        'ray.init(address="auto")',
        'ray.init(address="local",num_cpus=8,num_gpus=4,include_dashboard=False)',
    )
    scope = {"__name__": "__main__", "__file__": str(src)}
    exec(compile(code, str(src), "exec"), scope)
    rows = [cp.asnumpy(x) for x in scope["results"]]
    assert len(rows) == 2
    for row, expected in zip(rows, [0, 2]):
        np.testing.assert_array_equal(row, np.full(4, expected, dtype=np.float32))
    return {"results": [x.tolist() for x in rows]}


def appo(src, backend, device):
    """Wait for each reward write and check a real APPO update, not just sampling."""
    import ray
    from ray.rllib.utils.test_utils import run_rllib_example_script_experiment

    # Use the example's callbacks and connector with a synchronous publication
    # boundary. Different senders can otherwise read before put() has completed.
    code = src.read_text(encoding="utf8").split('if __name__ == "__main__":')[0]
    call = "env_runner._shared_data_actor.put.remote("
    assert code.count(call) == 1
    start = code.index(call)
    end = code.index(")", start) + 1
    code = code[:start] + "ray.get(" + code[start:end] + ")" + code[end:]
    scope = {"__name__": "appo_example", "__file__": str(src)}
    exec(compile(code, str(src), "exec"), scope)
    config = scope["APPOConfig"](
        algo_class=scope["APPOWithSharedDataActor"]
    ).environment("CartPole-v1")
    config.callbacks(
        on_episode_step=scope["on_episode_step"], on_sample_end=scope["on_sample_end"]
    )
    directory = Path.cwd()
    updated = directory / "learner.json"
    failed = directory / "learner.error"
    connector = scope["ManipulatedRewardConnector"]

    class CheckedLearner(config.learner_class):
        def _update(self, *args, **kwargs):
            import torch

            try:
                batches = args[0] if args else kwargs["batch"]
                for batch in batches.values():
                    sizes = {
                        int(batch[key].shape[0])
                        for key in (
                            "rewards",
                            "obs",
                            "actions",
                            "terminateds",
                            "loss_mask",
                        )
                    }
                    assert len(sizes) == 1 and min(sizes) > 0, sizes
                if updated.exists():
                    return super()._update(*args, **kwargs)
                assert hasattr(torch, "_torch_compat_install_context") == (
                    backend == "jittor"
                )
                ids = ray.get_gpu_ids()
                assert len(ids) == int(device == "cuda")
                if backend == "jittor":
                    import jittor

                    before = jittor.core.backend_fallback_count()
                import numpy as np

                params = list(self._params.values())
                assert params and all(p.device.type == device for p in params)
                values = [p.detach().cpu().numpy().copy() for p in params]
                result = super()._update(*args, **kwargs)
                deltas = [
                    np.max(np.abs(p.detach().cpu().numpy() - old))
                    for p, old in zip(params, values)
                ]
                assert np.isfinite(deltas).all()
                if backend == "jittor":
                    assert jittor.core.backend_fallback_count() == before
                if max(deltas) > 0:
                    updated.write_text(
                        json.dumps(
                            dict(delta=float(max(deltas)), device=device, gpu_ids=ids)
                        )
                    )
                return result
            except Exception:
                import traceback

                failed.write_text(traceback.format_exc())
                raise

    config.training(
        learner_connector=lambda obs, act: connector(), learner_class=CheckedLearner
    )
    args = scope["parser"].parse_args(
        [
            "--enable-new-api-stack",
            "--framework=torch",
            "--num-cpus=8",
            "--num-env-runners=2",
            "--num-learners=1",
            "--num-aggregator-actors-per-learner=0",
            f"--num-gpus-per-learner={int(device == 'cuda')}",
            "--stop-iters=60",
        ]
    )

    def stop(trial_id, result):
        return (
            updated.exists()
            or failed.exists()
            or result["training_iteration"] >= args.stop_iters
        )

    results = run_rllib_example_script_experiment(config, args, stop=stop)
    if failed.exists():
        raise RuntimeError(failed.read_text())
    assert not results.errors
    if not updated.is_file():
        raise RuntimeError(f"No APPO parameter update after {args.stop_iters} iterations")
    return json.loads(updated.read_text())


def run(task, src, backend, device):
    if task == "appo":
        return appo(src, backend, device)
    if task == "policy":
        return local_policy(src)
    if task == "nccl":
        return nccl(src)
    raise ValueError(task)

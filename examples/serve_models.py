"""Selected offline L1 configurations. No pretrained-weight or quality assertions."""

import json
import os
import socket
import sys
import threading
from contextlib import contextmanager, nullcontext
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path


def resources(backend, device, root, executable, commit):
    # This closure runs inside the Ray worker, including for Serve requests.
    @contextmanager
    def check(model):
        import ray
        import torch

        shim = hasattr(torch, "_torch_compat_install_context")
        assert shim == (backend == "jittor")
        assert sys.executable == executable and ray.__commit__ == commit
        ids = ray.get_runtime_context().get_accelerator_ids().get("GPU", [])
        assert len(ids) == int(device == "cuda"), ids
        param = next(iter(model.parameters()))
        assert param.device.type == device, param.device
        if shim:
            import jittor as jt

            baseline = int(jt.core.backend_fallback_count())
            scope = jt.runtime.scope(
                use_cuda=int(device == "cuda"), backend_fallback="error"
            )
        else:
            assert str(torch._C.__file__).endswith(".so")
            scope = nullcontext()
        with scope:
            yield
        delta = int(jt.core.backend_fallback_count()) - baseline if shim else None
        assert delta in (None, 0)
        record = dict(
            model=type(model).__name__,
            device=str(param.device),
            gpu_ids=ids,
            backend=backend,
            pid=os.getpid(),
            fallback_delta=delta,
            python=sys.executable,
        )
        with (root / "worker.jsonl").open("a") as f:
            f.write(json.dumps(record) + "\n")

    def tokenizer():
        from tokenizers import Tokenizer, models, pre_tokenizers
        from transformers import PreTrainedTokenizerFast

        words = "[PAD] [EOS] [UNK] Hello the weather is quite fine today ! Tell me a story about dogs . This was masterpiece of books and film".split()
        engine = Tokenizer(
            models.WordLevel(dict(zip(words, range(len(words)))), unk_token="[UNK]")
        )
        engine.pre_tokenizer = pre_tokenizers.Whitespace()
        tok = PreTrainedTokenizerFast(
            tokenizer_object=engine,
            pad_token="[PAD]",
            eos_token="[EOS]",
            unk_token="[UNK]",
            model_max_length=64,
        )
        tok.model_input_names = ["input_ids", "attention_mask"]
        return tok

    def factory(task, **original_options):
        import torch
        from transformers import pipeline

        torch.manual_seed(41)
        extras = {}
        if task == "image-classification":
            from transformers import (
                ViTConfig,
                ViTForImageClassification,
                ViTImageProcessor,
            )

            model = ViTForImageClassification(
                ViTConfig(
                    image_size=32,
                    patch_size=8,
                    hidden_size=32,
                    num_hidden_layers=1,
                    num_attention_heads=2,
                    intermediate_size=64,
                    num_labels=3,
                )
            )
            extras["image_processor"] = ViTImageProcessor(
                size={"height": 32, "width": 32}
            )
        elif task == "sentiment-analysis":
            from transformers import (
                DistilBertConfig,
                DistilBertForSequenceClassification,
            )

            extras["tokenizer"] = tokenizer()
            model = DistilBertForSequenceClassification(
                DistilBertConfig(
                    vocab_size=len(extras["tokenizer"]),
                    dim=32,
                    hidden_dim=64,
                    n_layers=1,
                    n_heads=2,
                )
            )
        else:
            assert task in (
                "translation_en_to_de",
                "translation_en_to_fr",
                "summarization",
            )
            from transformers import T5Config, T5ForConditionalGeneration

            extras["tokenizer"] = tokenizer()
            model = T5ForConditionalGeneration(
                T5Config(
                    vocab_size=len(extras["tokenizer"]),
                    d_model=32,
                    d_kv=16,
                    d_ff=64,
                    num_layers=1,
                    num_heads=2,
                    decoder_start_token_id=0,
                    eos_token_id=1,
                    pad_token_id=0,
                )
            )
            extras.update(min_new_tokens=4, max_new_tokens=8, suppress_tokens=[0, 2])
        impl = pipeline(
            task,
            model=model.eval(),
            framework="pt",
            device=0 if device == "cuda" else -1,
            **extras,
        )

        def invoke(*args, **kwargs):
            with check(impl.model):
                return impl(*args, **kwargs)

        return invoke

    class TinyLM:
        @staticmethod
        def from_pretrained(model_id):
            import torch
            from transformers import GPT2Config, GPT2LMHeadModel

            torch.manual_seed(41)
            lm = (
                GPT2LMHeadModel(
                    GPT2Config(
                        vocab_size=len(tokenizer()),
                        n_embd=32,
                        n_layer=1,
                        n_head=2,
                        n_positions=64,
                        eos_token_id=1,
                        bos_token_id=1,
                        pad_token_id=0,
                    )
                )
                .eval()
                .to(device)
            )

            class Adapter:
                def generate(self, input_ids, streamer, max_length):
                    assert max_length == 10000
                    with check(lm):
                        return lm.generate(
                            input_ids.to(device),
                            streamer=streamer,
                            min_new_tokens=6,
                            max_new_tokens=8,
                            suppress_tokens=[0, 2],
                            do_sample=False,
                        )

            return Adapter()

    class TinyTokenizer:
        @staticmethod
        def from_pretrained(model_id):
            return tokenizer()

    return check, factory, TinyLM, TinyTokenizer


def run_service(task, src, gpu, factory, lm, tok, url):
    import requests
    from ray import serve

    if task == "summarize":
        code = src.read_text()
        ns = {"__name__": "offline_text"}
        begin = code.index("@serve.deployment")
        exec(compile(code[:begin], str(src), "exec"), ns)
        ns["pipeline"] = factory
        exec(
            compile(
                code[begin : code.index("app = Summarizer.bind")], str(src), "exec"
            ),
            ns,
        )
        texts = []
        for language in ("french", "german"):
            tr = ns["Translator"].options(
                ray_actor_options={"num_gpus": gpu / 2},
                user_config={"language": language},
            )
            su = ns["Summarizer"].options(ray_actor_options={"num_gpus": gpu / 2})
            serve.run(su.bind(tr.bind()))
            r = requests.post(
                url + "/",
                json="Tell me a story about dogs. The weather is quite fine today!",
                timeout=120,
            )
            r.raise_for_status()
            assert r.text.strip()
            texts.append(r.text)

        return dict(
            scope="offline tiny T5, summarization and language reconfiguration",
            texts=texts,
        )

    if task == "gradio":
        code = src.read_text()
        sep = code.index("def gradio_summarizer_builder")
        ns = dict(__name__="gradio_offline")
        exec(compile(code[:sep], str(src), "exec"), ns)
        ns["pipeline"] = factory
        exec(compile(code[sep:], str(src), "exec"), ns)
        records = [json.loads(x) for x in Path("worker.jsonl").read_text().splitlines()]
        assert records and ns["response"].json()["data"]
        return dict(scope="Gradio with offline tiny T5", workers=records)

    code = src.read_text(encoding="utf8")
    begin = code.index("@serve.deployment")
    end = code.index(
        {
            "translate": "app = Translator.bind",
            "stream": "# __textbot_bind_start__",
            "sentiment": "entrypoint = APIIngress.bind",
            "vision": "app = ImageClassifier.bind",
        }[task]
    )
    ns = {"__name__": "ray_offline_service"}
    exec(compile(code[:begin], str(src), "exec"), ns)
    ns.update(pipeline=factory, AutoModelForCausalLM=lm, AutoTokenizer=tok)
    exec(compile(code[begin:end], str(src), "exec"), ns)
    deploy = ns[
        {
            "translate": "Translator",
            "stream": "Textbot",
            "sentiment": "DistilBertModel",
            "vision": "ImageClassifier",
        }[task]
    ]
    options = {"ray_actor_options": {"num_gpus": gpu}}
    if task == "sentiment":
        options.update(num_replicas=1, autoscaling_config=None)
    deploy = deploy.options(**options)
    if task == "translate":
        serve.run(deploy.bind(), name="app2", route_prefix="/translate")
        r = requests.post(
            url + "/translate",
            json={"text": "Hello, the weather is quite fine today!"},
            timeout=120,
        )
        r.raise_for_status()
        assert r.text.strip()
        return dict(http=r.status_code, generated=r.text)
    if task == "stream":
        serve.run(deploy.bind("offline-tiny-gpt2"))
        with requests.post(
            url + "/",
            params={"prompt": "Tell me a story about dogs."},
            stream=True,
            timeout=120,
        ) as r:
            r.raise_for_status()
            chunks = list(r.iter_content(chunk_size=None, decode_unicode=True))
            assert len(chunks) >= 2 and "".join(chunks).strip()
            return dict(http=r.status_code, chunks=chunks)
    if task == "sentiment":
        serve.run(ns["APIIngress"].bind(deploy.bind()))
        r = requests.get(
            url + "/classify",
            params={"sentence": "This was a masterpiece."},
            timeout=120,
        )
        r.raise_for_status()
        result = r.json()
        assert len(result) == 1 and result[0]["label"] and 0 <= result[0]["score"] <= 1
        return dict(http=r.status_code, prediction=result)
    from PIL import Image

    buf = BytesIO()
    Image.new("RGB", (32, 32), (43, 78, 159)).save(buf, "PNG")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "image/png")
            self.end_headers()
            self.wfile.write(buf.getvalue())

    serve.run(
        deploy.bind(ns["downloader"].bind()), name="app1", route_prefix="/classify"
    )
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            r = requests.post(
                url + "/classify",
                json={"image_url": f"http://127.0.0.1:{server.server_port}/input.png"},
                timeout=120,
            )
            r.raise_for_status()
            assert r.text.startswith("LABEL_"), r.text
            return dict(http=r.status_code, label=r.text)
        finally:
            server.shutdown()


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def run(task, src, backend, device):
    import ray
    from ray import serve

    gpu = int(device == "cuda")
    root = Path.cwd()
    _, factory, lm, tok = resources(
        backend, device, root, sys.executable, ray.__commit__
    )
    port = 8000 if task == "gradio" else free_port()
    ray.init(address="local", num_cpus=8, num_gpus=gpu, include_dashboard=False)
    try:
        serve.start(http_options={"host": "127.0.0.1", "port": port})
        result = run_service(
            task, src, gpu, factory, lm, tok, f"http://127.0.0.1:{port}"
        )
        records = [
            json.loads(x) for x in (root / "worker.jsonl").read_text().splitlines()
        ]
        assert len(records) >= (4 if task == "summarize" else 1)
        return dict(result, workers=records)
    finally:
        serve.shutdown()

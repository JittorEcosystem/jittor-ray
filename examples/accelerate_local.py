"""Offline dataset and small model for the pinned Accelerate training function."""

import json
from pathlib import Path


def run(src, backend, device):
    import ray
    from ray.train import DataConfig, ScalingConfig
    from ray.train.torch import TorchTrainer

    root = Path.cwd()
    (root / "vocab.txt").write_text(
        "[PAD]\n[UNK]\n[CLS]\n[SEP]\n[MASK]\na\nb\ncat\ndog\n"
    )

    def worker(cfg):
        import hashlib
        import json
        import sys
        from types import SimpleNamespace

        import ray
        import torch
        from sklearn.metrics import accuracy_score, f1_score
        from transformers import (
            BertConfig,
            BertForSequenceClassification,
            BertTokenizerFast,
        )

        assert hasattr(torch, "_torch_compat_install_context") == (backend == "jittor")
        assert ray.train.torch.get_device().type == device
        if backend == "jittor":
            import jittor

            before = int(jittor.core.backend_fallback_count())

        class Metrics:
            def __init__(self):
                self.p, self.y = [], []

            def add_batch(self, predictions, references):
                self.p.extend(predictions.detach().cpu().numpy().tolist())
                self.y.extend(references.detach().cpu().numpy().tolist())

            def compute(self):
                assert len(self.p) == len(self.y) == 4
                return dict(
                    accuracy=accuracy_score(self.y, self.p),
                    f1=f1_score(self.y, self.p, zero_division=0),
                )

        ns = {"__name__": "ray_offline_accelerate"}
        raw = src.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == cfg["digest"]
        exec(compile(raw, str(src), "exec"), ns)
        ns["evaluate"] = SimpleNamespace(load=lambda *a: Metrics())
        ns["AutoTokenizer"] = SimpleNamespace(
            from_pretrained=lambda *a: BertTokenizerFast(
                vocab_file=str(root / "vocab.txt")
            )
        )

        def small(*a, **kw):
            return BertForSequenceClassification(
                BertConfig(
                    vocab_size=9,
                    hidden_size=32,
                    num_hidden_layers=1,
                    num_attention_heads=2,
                    intermediate_size=64,
                    num_labels=2,
                )
            )

        ns["AutoModelForSequenceClassification"] = SimpleNamespace(
            from_pretrained=small
        )
        ns["train_func"](cfg)
        delta = (
            int(jittor.core.backend_fallback_count()) - before
            if backend == "jittor"
            else None
        )
        assert delta in (None, 0)
        (root / "worker.json").write_text(
            json.dumps(
                dict(
                    device=device,
                    backend=backend,
                    fallback_delta=delta,
                    gpu_ids=ray.get_gpu_ids(),
                    python=sys.executable,
                )
            )
        )

    import hashlib

    ray.init(
        address="local",
        num_cpus=6,
        num_gpus=int(device == "cuda"),
        include_dashboard=False,
    )

    def dataset(n):
        return ray.data.from_items(
            [
                dict(
                    sentence1="a cat",
                    sentence2="a cat" if i % 2 else "a dog",
                    label=i % 2,
                )
                for i in range(n)
            ]
        )

    cfg = dict(
        lr=2e-5,
        num_epochs=1,
        seed=42,
        train_batch_size=4,
        eval_batch_size=4,
        train_dataset_size=8,
        digest=hashlib.sha256(src.read_bytes()).hexdigest(),
    )
    trainer = TorchTrainer(
        worker,
        train_loop_config=cfg,
        datasets={"train": dataset(8), "validation": dataset(4)},
        dataset_config=DataConfig(datasets_to_split=["train", "validation"]),
        scaling_config=ScalingConfig(num_workers=1, use_gpu=device == "cuda"),
    )
    result = trainer.fit()
    assert result.error is None and 0 <= result.metrics["accuracy"] <= 1
    with result.checkpoint.as_directory() as d:
        assert (Path(d) / "ckpt_0.bin").stat().st_size > 0
    return dict(
        scope="one worker, tiny BERT, 8 train / 4 eval, local accuracy and F1",
        accuracy=result.metrics["accuracy"],
        worker=json.loads((root / "worker.json").read_text()),
    )

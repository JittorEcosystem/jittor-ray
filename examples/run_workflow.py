"""Run a selected, hash-checked Ray workflow in a fresh process."""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = json.loads((HERE / "workflows.json").read_text(encoding="utf8"))
EXTERNAL = {"tensorflow", "whisper", "nccl"}


def source_path(root, task, device):
    rec = FILES[task]
    if device not in rec["devices"]:
        raise ValueError(f"Unsupported device for {task}: {device}")
    src = root.resolve() / rec["source"]
    if hashlib.sha256(src.read_bytes()).hexdigest() != rec["sha256"]:
        raise ValueError(f"Expected unmodified Ray 2.48 source: {src}")
    if task == "protobuf":
        proto = src.with_name("user_defined_protos_pb2.py")
        if (
            hashlib.sha256(proto.read_bytes()).hexdigest()
            != "d6ac23a39cced4494fdf30d87b3bef82c05737069b3861453058499b4461a8e6"
        ):
            raise ValueError("Unexpected protobuf definitions")
    return src


def run(task, src, backend, device, model):
    if task in {"translate", "stream", "vision", "sentiment", "gradio", "summarize"}:
        from serve_models import run

        return run(task, src, backend, device)
    if task in {"multiplex", "protobuf", "tensorflow", "whisper", "redeploy"}:
        from serve_checks import run

        return run(task, src, model)
    if task == "accelerate":
        from accelerate_local import run

        return run(src, backend, device)
    if task == "lightning":
        from tune_lightning import run

        return run(src, backend)
    from ray_actors import run

    return run(task, src, backend, device)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=sorted(FILES))
    parser.add_argument("--ray-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--backend", choices=("jittor", "torch"), required=True)
    parser.add_argument("--device", choices=("cpu", "cuda"), required=True)
    parser.add_argument("--whisper-model", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Checks require Python without -O")
    if args.task == "whisper" and not (
        args.whisper_model and args.whisper_model.is_dir()
    ):
        parser.error("Provide --whisper-model with the local CTranslate2 directory")
    model = args.whisper_model.resolve() if args.whisper_model else None
    src = source_path(args.ray_root, args.task, args.device)
    out = args.output.resolve()
    if out.is_relative_to(HERE.parent):
        parser.error("Use a new output directory outside the checkout")
    sys.path.insert(0, str(HERE.parent))
    from tools.runtime import verify_sources

    lock = verify_sources()
    paths = [str(HERE)]
    if args.task == "protobuf":
        paths.append(str(src.parent))
        sys.path.insert(0, str(src.parent))
    os.environ["PYTHONPATH"] = os.pathsep.join(
        paths + list(filter(None, [os.getenv("PYTHONPATH")]))
    )
    import ray

    if ray.__commit__ != lock["commit"] or ray.__version__ != lock["version"]:
        raise RuntimeError("Ray wheel differs from upstream/lock.json")
    if args.device == "cpu" and os.environ.get("CUDA_VISIBLE_DEVICES") not in (
        "",
        "-1",
    ):
        parser.error("Hide GPUs explicitly for CPU runs")
    if args.task not in EXTERNAL:
        import torch

        if hasattr(torch, "_torch_compat_install_context") != (
            args.backend == "jittor"
        ):
            raise RuntimeError("Unexpected Torch implementation")
        if torch.cuda.is_available() != (args.device == "cuda"):
            raise RuntimeError("Unexpected accelerator visibility")
    out.mkdir(parents=True)
    os.chdir(out)
    try:
        result = run(args.task, src, args.backend, args.device, model)
    finally:
        if ray.is_initialized():
            ray.shutdown()
    report = dict(
        workflow=args.task,
        environment=args.backend,
        device=args.device,
        external=args.task in EXTERNAL,
        ray=ray.__commit__,
        source=FILES[args.task],
        result=result,
    )
    (out / "report.json").write_text(
        json.dumps(report, allow_nan=False, indent=2) + "\n", encoding="utf8"
    )
    print(f"Completed {args.task} in {args.backend} on {args.device}")


if __name__ == "__main__":
    main()

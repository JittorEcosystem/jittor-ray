#!/usr/bin/env python3
"""Run a tiny forward and backward pass in a worker on a local Ray node."""

import argparse
from contextlib import nullcontext
import json
import os
import socket
import subprocess
import sys

from runtime import external_output, verify_sources


def check_ray_version(ray, version, commit):
    if (ray.__version__, ray.__commit__) != (version, commit):
        raise RuntimeError(
            f"Ray {ray.__version__} ({ray.__commit__}) differs from "
            f"the pinned Ray {version} ({commit})"
        )


def probe_worker(backend, device, expected):
    import ray

    check_ray_version(ray, expected["version"], expected["commit"])
    if sys.executable != expected["python_executable"]:
        raise RuntimeError(f"Unexpected worker Python: {sys.executable}")

    accelerator_ids = ray.get_runtime_context().get_accelerator_ids().get("GPU", [])
    visible = os.environ.get("CUDA_VISIBLE_DEVICES")
    if device == "cuda" and (
        len(accelerator_ids) != 1
        or not visible
        or len(visible.split(",")) != 1
        or visible != str(accelerator_ids[0])
    ):
        raise RuntimeError(
            f"Expected one Ray GPU matching worker visibility, got IDs "
            f"{accelerator_ids} and CUDA_VISIBLE_DEVICES={visible!r}"
        )

    context = nullcontext()
    framework = {}
    if backend == "jittor":
        import jittor

        source = os.environ["JITTOR_SOURCE_ROOT"]
        commit = subprocess.check_output(
            ["git", "-C", source, "rev-parse", "HEAD"], text=True
        ).strip()
        dirty = subprocess.check_output(
            ["git", "-C", source, "status", "--porcelain", "--untracked-files=no"], text=True
        ).strip()
        if commit != expected["core_commit"] or dirty:
            raise RuntimeError("Worker requires the clean pinned Jittor checkout")
        framework = {
            "jittor_file": jittor.__file__,
            "jittor_version": jittor.__version__,
            "core_commit": commit,
        }
        context = jittor.runtime.scope(
            use_cuda=int(device == "cuda"), backend_fallback="error"
        )
        fallback_before = int(jittor.core.backend_fallback_count())

    import torch

    is_shim = hasattr(torch, "_torch_compat_install_context")
    if is_shim != (backend == "jittor"):
        raise RuntimeError(f"Unexpected Torch implementation in worker: {torch.__file__}")
    if not is_shim and not str(torch._C.__file__).endswith((".so", ".pyd", ".dylib")):
        raise RuntimeError("Worker reference requires a native Torch binary")

    with context:
        x = torch.ones(4, device=device, dtype=torch.float32, requires_grad=True)
        loss = (x * x).sum()
        loss.backward()
        tensors = {"input": x, "loss": loss, "gradient": x.grad}
        if any(tensor is None or tensor.device.type != device for tensor in tensors.values()):
            raise RuntimeError(f"Worker tensors must all reside on {device}")
        placement = {name: str(tensor.device) for name, tensor in tensors.items()}
        loss_value = float(loss.item())
        gradient = x.grad.detach().cpu().numpy().tolist()
        if loss_value != 4.0 or gradient != [2.0] * 4:
            raise RuntimeError(f"Unexpected worker result: loss={loss_value}, grad={gradient}")

    fallback_delta = None
    if backend == "jittor":
        fallback_delta = int(jittor.core.backend_fallback_count()) - fallback_before
        if fallback_delta != 0:
            raise RuntimeError(f"Worker observed {fallback_delta} Jittor backend fallbacks")

    return {
        "hostname": socket.gethostname(),
        "pid": os.getpid(),
        "python_executable": sys.executable,
        "ray_version": ray.__version__,
        "ray_commit": ray.__commit__,
        "torch_file": torch.__file__,
        "torch_version": torch.__version__,
        "gpu_ids": accelerator_ids,
        "cuda_visible_devices": visible,
        "tensor_devices": placement,
        "loss": loss_value,
        "gradient": gradient,
        "fallback_delta": fallback_delta,
        **framework,
    }


def worker_environment(backend, device):
    env = {
        "JT_BACKEND": device,
        "JT_USE_CUDA": str(int(device == "cuda")),
        "use_cuda": str(int(device == "cuda")),
    }
    if device == "cpu":
        env["CUDA_VISIBLE_DEVICES"] = ""
    if backend == "jittor":
        env["JITTOR_TORCH_SHIM"] = "1"
    return env


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("jittor", "torch"), required=True)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--timeout", type=int, default=600, help="Worker timeout in seconds")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    visible = os.environ.get("CUDA_VISIBLE_DEVICES")
    if args.device == "cuda" and (visible == "" or ("SLURM_JOB_ID" in os.environ and not visible)):
        parser.error("CUDA requires a visible GPU; request a GPU in the Slurm job")
    out = external_output(args.output)
    lock = verify_sources()

    import ray

    check_ray_version(ray, lock["version"], lock["commit"])
    expected = {
        "version": lock["version"],
        "commit": lock["commit"],
        "core_commit": lock["core_commit"],
        "python_executable": sys.executable,
    }
    gpu_count = int(args.device == "cuda")
    ray.init(address="local", num_cpus=1, num_gpus=gpu_count, include_dashboard=False)
    try:
        probe = ray.remote(
            num_cpus=1,
            num_gpus=gpu_count,
            max_retries=0,
            runtime_env={"env_vars": worker_environment(args.backend, args.device)},
        )(probe_worker)
        worker = ray.get(probe.remote(args.backend, args.device, expected), timeout=args.timeout)
        if worker["pid"] == os.getpid():
            raise RuntimeError("Expected a separate Ray worker process")
        evidence = {
            "kind": "ray-worker-smoke",
            "backend": args.backend,
            "device": args.device,
            "driver_pid": os.getpid(),
            "driver_cuda_visible_devices": visible,
            "worker": worker,
        }
        with out.open("x", encoding="utf-8") as stream:
            json.dump(evidence, stream, indent=2)
            stream.write("\n")
        print(f"Ray worker verified on {worker['hostname']} ({args.device}): {out}")
    finally:
        ray.shutdown()


if __name__ == "__main__":
    main()

"""Exercise the opt-in resolver in a driver and a fresh CPU worker."""

import argparse
import os


def check(backend, enabled):
    import torch
    from ray.rllib.models import utils

    candidate = hasattr(torch, "_torch_compat_install_context")
    assert candidate == (backend == "jittor")
    assert not torch.cuda.is_available()
    original = utils.get_activation_fn
    armed = hasattr(original, "_jittor_ray_original")
    assert armed == (candidate and enabled)
    if armed or not candidate:
        for name, cls in [("relu", "ReLU"), ("elu", "ELU"), ("silu", "SiLU")]:
            layer = original(name, "torch")
            assert layer is getattr(torch.nn, cls)
            output = layer()(torch.tensor([-1.0, 2.0]))
            assert output.device.type == "cpu" and output[1].item() > 0
        assert original("linear", "torch") is None
        assert original(check, "torch") is check
    else:
        from jittor.compat.module_patcher import restore_method
        from jittor_ray.rllib import patch_activations

        handle = patch_activations(utils)
        try:
            assert utils.get_activation_fn("relu", "torch") is torch.nn.ReLU
            assert patch_activations(utils) is False
        finally:
            restored = restore_method(handle)
        assert restored and utils.get_activation_fn is original
    return armed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=["jittor", "torch"], required=True)
    args = parser.parse_args()
    if not __debug__ or os.environ.get("CUDA_VISIBLE_DEVICES") not in ("", "-1"):
        parser.error("Use a CPU process with CUDA_VISIBLE_DEVICES='' and without -O")
    import ray
    import torch  # Activate the configured frontend before importing RLlib.  # noqa: F401

    enabled = os.getenv("JITTOR_RAY_RLLIB_ACTIVATIONS") == "1"
    active = check(args.backend, enabled)
    if enabled:
        ray.init(address="local", num_cpus=3, num_gpus=0, include_dashboard=False)
        try:
            result = ray.get(ray.remote(check).remote(args.backend, enabled))
            assert result == active
        finally:
            ray.shutdown()
    print(f"Verified {args.backend}, RLlib activation adapter active={active}")


if __name__ == "__main__":
    main()

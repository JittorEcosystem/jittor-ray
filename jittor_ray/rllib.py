"""Explicit activation classes for Ray 2.48 Torch model configurations."""

import functools
import hashlib
from pathlib import Path

from collections.abc import Mapping
from dataclasses import fields, is_dataclass


from .versions import verify_ray

_LAYERS = {"relu": "ReLU", "elu": "ELU", "silu": "SiLU"}
_SOURCE = "d2df45763272a9c985eb8185387e8b24698ad1f90771e9bb56d3fc02e4d4efb3"


def torch_model_config(config) -> dict:
    """Copy flat RLlib model settings and disambiguate function/layer names."""
    if isinstance(config, Mapping):
        result = dict(config)
    elif is_dataclass(config) and not isinstance(config, type):
        result = {field.name: getattr(config, field.name) for field in fields(config)}
    else:
        raise TypeError("Expected a model configuration mapping or dataclass instance")
    for field in (
        "fcnet_activation",
        "head_fcnet_activation",
        "conv_activation",
        "hidden_layer_activation",
        "feature_net_activation",
        "inverse_net_activation",
        "forward_net_activation",
    ):
        value = result.get(field)
        if isinstance(value, str) and value in _LAYERS:
            result[field] = _LAYERS[value]
    return result


def _resolver(original, torch):
    @functools.wraps(original)
    def resolve(name=None, framework="tf"):
        # RLlib expects a constructible layer. A lowercase shim alias may
        # resolve to a tensor function before Ray tries its own fallback.
        if framework == "torch" and isinstance(name, str) and name in _LAYERS:
            attr = getattr(torch.nn, name, None)
            if callable(attr) and not isinstance(attr, type):
                return original(_LAYERS[name], framework)
        return original(name, framework)

    resolve._jittor_ray_original = original
    return resolve


def patch_activations(module):
    import ray
    import torch

    if not hasattr(torch, "_torch_compat_install_context"):
        return False
    verify_ray(ray)
    if hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest() != _SOURCE:
        raise RuntimeError("Unexpected Ray RLlib activation resolver source")
    original = module.get_activation_fn
    if hasattr(original, "_jittor_ray_original"):
        return False
    if original.__module__ != module.__name__ or original.__name__ != "get_activation_fn":
        raise RuntimeError("RLlib activation resolver already replaced")
    from jittor.compat.module_patcher import patch_method

    return patch_method(module, "get_activation_fn", _resolver(original, torch), expected=original)


patch_activations._jittor_required_patch = True

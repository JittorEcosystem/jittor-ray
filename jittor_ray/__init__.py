"""Optional integrations for the Jittor Torch frontend. Importing does not load Ray."""

import os

__all__ = ["register"]


def register(register_module_patch):
    if os.environ.get("JITTOR_RAY_RLLIB_ACTIVATIONS") == "1":
        from .rllib import patch_activations

        register_module_patch("ray.rllib.models.utils", patch_activations)

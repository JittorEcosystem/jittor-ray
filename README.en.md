# Ray on Jittor

[中文](README.md)

Ray 2.48.0 integration, official tests and reproducible CPU examples for the Jittor Torch frontend.

The offline example saves and restores a three-step model through Ray Train TorchCheckpoint, comparing gradients and parameters. Official tests cover AIR tensors, DataFrame conversion and checkpoints.

## What is included

- Pinned official source, tests and licenses
- Independent Jittor/PyTorch execution and numerical comparison
- Task-level support and per-device validation records
- Offline training, checkpoint and timing tools

## Get started

1. [Install and run](docs/quickstart.en.md)
2. [Official tutorials](docs/upstream-guide.en.md)
3. [Tests and numerical acceptance](docs/testing.en.md)
4. [Benchmarks](docs/benchmarks.en.md)

[Function and device support](docs/support.en.md) · [Validation records](docs/validation.en.md)

## Versions and ownership

| Component | Version |
|---|---|
| Ray | `2.48.0` / [`03491225d59a`](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd) |
| Jittor / jittor-compat | `2.0.2` / [`0a23c2410cf3`](https://github.com/Jittor/jittor/tree/0a23c2410cf3571e15200466b4caf4019f90d8cf) |
| Native reference | PyTorch `2.11.0+cpu` |
| Python | 3.11 |

This is a testing and integration repository. Public Torch API fixes belong in jittor-compat; computation fixes belong in Jittor. Library-specific runtime patches are added only after a reproducible private-API incompatibility.

[Maintenance](docs/development.en.md) · [Source and license](docs/sources.en.md)

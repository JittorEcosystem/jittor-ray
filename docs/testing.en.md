# Tests and acceptance

[中文](testing.md)

Run the original official tests in each environment:

```bash
python tools/run_upstream_tests.py --backend jittor --output "$STATE/official-jittor.json"
python tools/run_upstream_tests.py --backend torch --output "$STATE/official-torch.json"
```

`--node` selects a locked official node and may be repeated. Default nodes are listed below. Official configuration and conftest files are retained; installed runtime module hashes must match the upstream pin.

- `python/ray/air/tests/test_torch_tensor_utils.py::test_move_tensors_to_device`
- `python/ray/air/tests/test_torch_tensor_utils.py::test_move_invalid_batch_type`
- `python/ray/train/tests/test_torch_checkpoint.py::test_from_state_dict`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_invalid_args`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor_dtype`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor_columns`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input_single_dtype`
- `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input_multi_dtype`
- `python/ray/train/tests/test_torch_utils.py::test_contains_tensor`

Ray wheels omit the official `ray.tests` fixture package; the runner exposes its unchanged snapshot while importing the runtime from the installed wheel.

<a id="acceptance-criteria"></a>

## Acceptance criteria

| Level | Evidence |
|---|---|
| L1 | Selected official API completes; setup/call/teardown all pass. |
| L2 | Independent native reference, identical weights/inputs/dtype/device; outputs, all parameter/input gradients; declared atol/rtol. |
| L3 | Three-step loss, parameter and gradient trajectories; checkpoint restoration where applicable. |
| L4 | Representative sizes, synchronized timing, memory and declared performance targets. |

Select a runnable representative configuration per task, recording model/checkpoint, size, dtype, physical device, tolerances and target level. Other variants remain unverified. CPU, CUDA, ROCm and Ascend are validated separately. Record actual tensor placement and zero fallback for tested nodes and workers.

The local example uses a Linear model, fixed weight 0.25 and bias 0.1, SGD lr=0.05, three steps, batch=4, width=2, float32; atol=1e-6 and rtol=1e-5. Ray Train runs TorchCheckpoint save/restore. All outputs, gradients and updated parameters are materialized and checked on CPU.

Unverified: matching execution evidence is missing. Partially verified: listed configurations have passed. Blocked: a recorded prerequisite or failure remains. Skips and expected failures are recorded separately.

[Current results](validation.en.md)

The nightly CPU workflow reruns the 11 selected official nodes and the three-step numerical example. The default runner selection matches this regression scope.

## Ray worker device check

Use separate Jittor and native PyTorch environments. Run the CUDA checks inside a job with one GPU allocated. Omit `--device` to check CPU placement.

For CUDA, start a fresh job shell with a working CUDA build and keep the scheduler’s GPU assignment. The quickstart exports CPU-only settings that hide GPUs and disable NVCC. Set `JITTOR_SOURCE_ROOT` to the clean pinned checkout in the Jittor environment.

```bash
python tools/run_ray_worker.py --backend jittor --device cuda --output "$STATE/worker-jittor.json"
python tools/run_ray_worker.py --backend torch --device cuda --output "$STATE/worker-torch.json"
```

The script starts a local Ray node and runs a float32 forward and backward pass in a separate worker process. The JSON records the Ray GPU assignment, visible device, interpreter, framework import path, tensor placement, loss and gradient. The Jittor check also requires zero backend fallbacks. This check covers Ray worker placement and basic computation. Official tests, `TorchTrainer` and multi-device communication have separate acceptance criteria.

## RLlib activation resolver

Install the integration package and Ray RLlib 2.48.0. In an isolated Jittor CPU environment, run each check in a fresh process. With the switch off, the check temporarily installs the resolver and restores the original. With the switch on, the driver and a Ray worker check the three layer constructors. In a separate native CPU environment without the shim, repeat the second command with `--backend torch`. The native resolver must remain unchanged.

```bash
CUDA_VISIBLE_DEVICES="" JITTOR_RAY_RLLIB_ACTIVATIONS=0 python tools/check_rllib_activation.py --backend jittor
CUDA_VISIBLE_DEVICES="" JITTOR_RAY_RLLIB_ACTIVATIONS=1 python tools/check_rllib_activation.py --backend jittor
```

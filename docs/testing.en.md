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

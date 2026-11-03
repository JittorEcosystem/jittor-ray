# Validation records

[中文](validation.md) · [English](validation.en.md)

Ordered by recommended implementation priority; complete the tasks above first.

[Support](support.en.md) · [Acceptance criteria](testing.en.md#acceptance-criteria)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | 11 selected official nodes | Partially verified | jittor: 11/11 passed; torch: 11/11 passed | Remaining official tests and distributed workers |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Selected nodes: `python/ray/air/tests/test_torch_tensor_utils.py::test_move_tensors_to_device`, `python/ray/air/tests/test_torch_tensor_utils.py::test_move_invalid_batch_type`, `python/ray/train/tests/test_torch_checkpoint.py::test_from_state_dict`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_invalid_args`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor_dtype`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor_columns`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input_single_dtype`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input_multi_dtype`, `python/ray/train/tests/test_torch_utils.py::test_contains_tensor`

<a id="task-d85f2de844d6"></a>

## Distributed PyTorch training and tuning

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/pytorch)

<a id="task-2f8976cd60c9"></a>

## Batch image prediction and object detection

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/doc/source/data/examples)

<a id="task-1ff62388b30b"></a>

## Model inference serving

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/doc/source/serve/doc_code)

<a id="task-69273b8846f8"></a>

## Hyperparameter search, scheduling and experiment management

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/tune/examples)

<a id="task-2c4b6d14006c"></a>

## Reinforcement-learning training and replay basics

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples)

<a id="task-10842bc87451"></a>

## Policy checkpoint saving, restoration and export

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/checkpoints)

<a id="task-9429675c2dfc"></a>

## Post-training policy inference

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/inference)

<a id="task-c6d779e71237"></a>

## Custom environments and external simulators

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/envs)

<a id="task-ee09650aed62"></a>

## Custom policy networks and module migration

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/rl_modules)

<a id="task-f1651e32f35d"></a>

## Observation preprocessing and policy connectors

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/connectors)

<a id="task-4ff1c40cc0d7"></a>

## Custom and parallel policy evaluation

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/evaluation)

<a id="task-5d51496fd1c1"></a>

## Training metrics collection

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/metrics)

<a id="task-626eb7bffacd"></a>

## Deterministic sampling and training debugging

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/debugging)

<a id="task-98ce73040c1f"></a>

## Reinforcement-learning experiment management and tuning

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/ray_tune)

<a id="task-119542a936e6"></a>

## Distributed training with Accelerate

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/accelerate)

<a id="task-745ebfae204a"></a>

## Distributed training with DeepSpeed

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/deepspeed)

<a id="task-dce18986e2d6"></a>

## Action spaces and custom action distributions

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/actions)

<a id="task-8b2424a6faa4"></a>

## Custom losses and learner optimization

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/learners)

<a id="task-add380003268"></a>

## Custom reinforcement-learning algorithms

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/algorithms)

<a id="task-d13f2fd864e9"></a>

## Multi-agent cooperation and self-play

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/multi_agent)

<a id="task-bf7ee1ce6d7b"></a>

## Offline reinforcement learning and behavior cloning

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/offline_rl)

<a id="task-435f314437a1"></a>

## GPU resource allocation and mixed-precision training

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/gpus)

<a id="task-a6a410ef61ee"></a>

## Environment fault recovery

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/fault_tolerance)

<a id="task-da7ae507dd3b"></a>

## Multi-GPU collective communication

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/util/collective/examples)

<a id="task-25fb327ada9e"></a>

## Population-based tuning for Transformers

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/tune/examples/pbt_transformers)

<a id="task-abee7eb5219c"></a>

## Reinforcement-learning policy serving

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/ray_serve)

<a id="task-041e3f380891"></a>

## Training data prefetch and device-transfer benchmarks

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/pytorch/torch_data_prefetch_benchmark)

<a id="task-0788cd878e68"></a>

## Distributed graph-neural-network training

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/pytorch_geometric)

<a id="task-bdef82324ebf"></a>

## Distributed TensorFlow training and tuning

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/tf)

<a id="task-f2239ed2026d"></a>

## Distributed training with Horovod

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/train/examples/horovod)

<a id="task-445e98d7716a"></a>

## Curiosity-driven exploration and intrinsic rewards

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/curiosity)

<a id="task-af87df8a3b3c"></a>

## Curriculum learning

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/curriculum)

<a id="task-ac7093851605"></a>

## Hierarchical reinforcement learning

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/hierarchical)

<a id="task-0b1cb409cce7"></a>

## Population-based tuning for DCGAN

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/python/ray/tune/examples/pbt_dcgan_mnist)

<a id="task-5d97fad51e89"></a>

## Policy and action modeling with the legacy API

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/_old_api_stack)

<a id="task-983c75510a49"></a>

## Legacy policy connectors and self-play

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

[Official example directory](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd/rllib/examples/_old_api_stack/connectors)

<a id="offline-training"></a>

## Local training comparison

[examples/offline_training.py](../examples/offline_training.py)

| Device | Selected configuration | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | float32, batch=4, width=2, 3 steps | Partially verified | L3; max abs error=0; atol=1e-06, rtol=1e-05 | Distributed execution and other sizes/dtypes |

<a id="execution-results"></a>

## Execution evidence

- jittor CPU: 11/11 official nodes passed; upstream 2.48.0; framework 2.0.2; AMD EPYC 9554 64-Core Processor; SHA256 `1d44f22f18bfdb7acfe8bfef5b7f4294e19cccd29511c3f1b3746ffaa1945fa0`.
- torch CPU: 11/11 official nodes passed; upstream 2.48.0; framework 2.11.0+cpu; AMD EPYC 9554 64-Core Processor; SHA256 `ea518a97e0d12b84b4557a4068e1033c75e269b2615d719abd5ae8a86da89608`.

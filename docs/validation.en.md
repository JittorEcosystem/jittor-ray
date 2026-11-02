# Validation records

[中文](validation.md)

[Support](support.en.md) · [Acceptance criteria](testing.en.md#acceptance-criteria)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | 11 selected official nodes | Partially verified | jittor: 11/11 passed; torch: 11/11 passed | Remaining official tests and distributed workers |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/air/tests/test_torch_tensor_utils.py::test_move_tensors_to_device`, `python/ray/air/tests/test_torch_tensor_utils.py::test_move_invalid_batch_type`, `python/ray/train/tests/test_torch_checkpoint.py::test_from_state_dict`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_invalid_args`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor_dtype`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_single_tensor_columns`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input_single_dtype`, `python/ray/train/tests/test_torch_utils.py::TestConvertPandasToTorch::test_multi_input_multi_dtype`, `python/ray/train/tests/test_torch_utils.py::test_contains_tensor`

<a id="offline-training"></a>

## Training and checkpoint

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | float32, batch=4, width=2, 3 steps | Partially verified | L3; max abs error=0; atol=1e-06, rtol=1e-05 | Distributed execution and other sizes/dtypes |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `examples/offline_training.py`

<a id="task-a3871d384224"></a>

## Data · batch inference object detection

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/data/examples/batch_inference_object_detection.ipynb`

<a id="task-0d10c70967b8"></a>

## Data · huggingface vit batch prediction

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/data/examples/huggingface_vit_batch_prediction.ipynb`

<a id="task-55d1fb731e72"></a>

## Data · pytorch resnet batch prediction

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/data/examples/pytorch_resnet_batch_prediction.ipynb`

<a id="task-5030aa9f4948"></a>

## Serve · aws neuron core inference serve

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/aws_neuron_core_inference_serve.py`

<a id="task-a3b5611b1cf9"></a>

## Serve · aws neuron core inference serve stable diffusion

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/aws_neuron_core_inference_serve_stable_diffusion.py`

<a id="task-ac39e8bff4bc"></a>

## Serve · distilbert

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/distilbert.py`

<a id="task-75850b903351"></a>

## Serve · object detection

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/object_detection.py`

<a id="task-8d77f906c302"></a>

## Serve · resnet50 example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/resnet50_example.py`

<a id="task-8e65b2106d3d"></a>

## Serve · stable diffusion

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/stable_diffusion.py`

<a id="task-0aae0a8d26c0"></a>

## Serve · vllm example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `doc/source/serve/doc_code/vllm_example.py`

<a id="task-119542a936e6"></a>

## Train · accelerate

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/train/examples/accelerate/accelerate_torch_trainer.py`, `python/ray/train/examples/accelerate/accelerate_torch_trainer_no_raydata.py`

<a id="task-745ebfae204a"></a>

## Train · deepspeed

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/train/examples/deepspeed/deepspeed_torch_trainer.py`, `python/ray/train/examples/deepspeed/deepspeed_torch_trainer_no_raydata.py`

<a id="task-f2239ed2026d"></a>

## Train · horovod

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/train/examples/horovod/horovod_example.py`, `python/ray/train/examples/horovod/horovod_pytorch_example.py`, `python/ray/train/examples/horovod/horovod_tune_example.py`

<a id="task-d85f2de844d6"></a>

## Train · pytorch

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/train/examples/pytorch/torch_data_prefetch_benchmark/auto_pipeline_for_host_to_device_data_transfer.py`, `python/ray/train/examples/pytorch/torch_fashion_mnist_example.py`, `python/ray/train/examples/pytorch/torch_linear_example.py`, `python/ray/train/examples/pytorch/torch_quick_start.py`, `python/ray/train/examples/pytorch/torch_regression_example.py`, `python/ray/train/examples/pytorch/tune_cifar_torch_pbt_example.py`, `python/ray/train/examples/pytorch/tune_torch_regression_example.py`

<a id="task-0788cd878e68"></a>

## Train · pytorch geometric

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/train/examples/pytorch_geometric/distributed_sage_example.py`

<a id="task-bdef82324ebf"></a>

## Train · tf

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/train/examples/tf/tensorflow_autoencoder_example.py`, `python/ray/train/examples/tf/tensorflow_mnist_example.py`, `python/ray/train/examples/tf/tensorflow_quick_start.py`, `python/ray/train/examples/tf/tensorflow_regression_example.py`, `python/ray/train/examples/tf/tune_tensorflow_autoencoder_example.py`, `python/ray/train/examples/tf/tune_tensorflow_mnist_example.py`

<a id="task-68f835fbbf8c"></a>

## Tune · async hyperband example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/async_hyperband_example.py`

<a id="task-fe8be1b334f8"></a>

## Tune · ax example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/ax_example.py`

<a id="task-61de8c6bf8f3"></a>

## Tune · bayesopt example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/bayesopt_example.py`

<a id="task-b3d07c6e90ca"></a>

## Tune · bohb example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/bohb_example.py`

<a id="task-620b98f7d8b6"></a>

## Tune · cifar10 pytorch

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/cifar10_pytorch.py`

<a id="task-770d23bbf62a"></a>

## Tune · custom func checkpointing

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/custom_func_checkpointing.py`

<a id="task-68d42eef3c66"></a>

## Tune · hyperband example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/hyperband_example.py`

<a id="task-2bb9658a5140"></a>

## Tune · hyperband function example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/hyperband_function_example.py`

<a id="task-c67061a3b3ad"></a>

## Tune · hyperopt conditional search space example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/hyperopt_conditional_search_space_example.py`

<a id="task-e8121c408fdb"></a>

## Tune · lightgbm example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/lightgbm_example.py`

<a id="task-005c2bebacef"></a>

## Tune · logging example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/logging_example.py`

<a id="task-cce47dc11d39"></a>

## Tune · mlflow example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/mlflow_example.py`

<a id="task-64fe6cac98da"></a>

## Tune · mlflow ptl

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/mlflow_ptl.py`

<a id="task-4698133a8ae1"></a>

## Tune · mnist ptl mini

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/mnist_ptl_mini.py`

<a id="task-469004b6ce41"></a>

## Tune · mnist pytorch

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/mnist_pytorch.py`

<a id="task-2c6dcaf0883a"></a>

## Tune · mnist pytorch trainable

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/mnist_pytorch_trainable.py`

<a id="task-bba53d35b2aa"></a>

## Tune · nevergrad example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/nevergrad_example.py`

<a id="task-ec36b98bacbb"></a>

## Tune · optuna define by run example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/optuna_define_by_run_example.py`

<a id="task-e3f349e2cae5"></a>

## Tune · optuna example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/optuna_example.py`

<a id="task-9afe057503c0"></a>

## Tune · optuna multiobjective example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/optuna_multiobjective_example.py`

<a id="task-ab26a1ec184b"></a>

## Tune · pb2 example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pb2_example.py`

<a id="task-f77f5e3d5013"></a>

## Tune · pb2 ppo example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pb2_ppo_example.py`

<a id="task-535189bd2550"></a>

## Tune · pbt convnet example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_convnet_example.py`

<a id="task-f3cee4863dfa"></a>

## Tune · pbt convnet function example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_convnet_function_example.py`

<a id="task-0b1cb409cce7"></a>

## Tune · pbt dcgan mnist

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_dcgan_mnist/pbt_dcgan_mnist_func.py`, `python/ray/tune/examples/pbt_dcgan_mnist/pbt_dcgan_mnist_trainable.py`

<a id="task-bad21203facf"></a>

## Tune · pbt example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_example.py`

<a id="task-c981a6d7ef93"></a>

## Tune · pbt function

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_function.py`

<a id="task-6ec09a971603"></a>

## Tune · pbt memnn example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_memnn_example.py`

<a id="task-423d4d84a340"></a>

## Tune · pbt ppo example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_ppo_example.py`

<a id="task-25fb327ada9e"></a>

## Tune · pbt transformers

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_transformers/pbt_transformers.py`

<a id="task-76affbe73bab"></a>

## Tune · pbt tune cifar10 with keras

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/pbt_tune_cifar10_with_keras.py`

<a id="task-292f9fe1c030"></a>

## Tune · tf mnist example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/tf_mnist_example.py`

<a id="task-343e135f98c6"></a>

## Tune · tune basic example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/tune_basic_example.py`

<a id="task-f3a43a278ef1"></a>

## Tune · tune mnist keras

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/tune_mnist_keras.py`

<a id="task-3dc908771779"></a>

## Tune · xgboost dynamic resources example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/xgboost_dynamic_resources_example.py`

<a id="task-a5ebf3fd45fe"></a>

## Tune · xgboost example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/tune/examples/xgboost_example.py`

<a id="task-a2ba9dda7cf5"></a>

## Collective · nccl allreduce example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/util/collective/examples/nccl_allreduce_example.py`

<a id="task-f30f3b736014"></a>

## Collective · nccl allreduce example declare collective group

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/util/collective/examples/nccl_allreduce_example_declare_collective_group.py`

<a id="task-2aa43084a887"></a>

## Collective · nccl allreduce multigpu example

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/util/collective/examples/nccl_allreduce_multigpu_example.py`

<a id="task-839c9459b0e3"></a>

## Collective · nccl p2p example multigpu

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `python/ray/util/collective/examples/nccl_p2p_example_multigpu.py`

<a id="task-5d97fad51e89"></a>

## Rllib ·  old api stack

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/_old_api_stack/attention_net_supervised.py`, `rllib/examples/_old_api_stack/connectors/run_connector_policy.py`, `rllib/examples/_old_api_stack/connectors/self_play_with_policy_checkpoint.py`, `rllib/examples/_old_api_stack/parametric_actions_cartpole.py`, `rllib/examples/_old_api_stack/parametric_actions_cartpole_embeddings_learnt_by_model.py`

<a id="task-dce18986e2d6"></a>

## Rllib · actions

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/actions/autoregressive_actions.py`, `rllib/examples/actions/custom_action_distribution.py`, `rllib/examples/actions/nested_action_spaces.py`

<a id="task-add380003268"></a>

## Rllib · algorithms

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/algorithms/appo_custom_algorithm_w_shared_data_actor.py`, `rllib/examples/algorithms/maml_lr_supervised_learning.py`, `rllib/examples/algorithms/vpg_custom_algorithm.py`

<a id="task-6b0347ef3390"></a>

## Rllib · centralized critic

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/centralized_critic.py`

<a id="task-10842bc87451"></a>

## Rllib · checkpoints

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/checkpoints/cartpole_dqn_export.py`, `rllib/examples/checkpoints/change_config_during_training.py`, `rllib/examples/checkpoints/checkpoint_by_custom_criteria.py`, `rllib/examples/checkpoints/continue_training_from_checkpoint.py`, `rllib/examples/checkpoints/onnx_torch_lstm.py`, `rllib/examples/checkpoints/restore_1_of_n_agents_from_checkpoint.py`

<a id="task-f1651e32f35d"></a>

## Rllib · connectors

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/connectors/count_based_curiosity.py`, `rllib/examples/connectors/euclidian_distance_based_curiosity.py`, `rllib/examples/connectors/flatten_observations_dict_space.py`, `rllib/examples/connectors/frame_stacking.py`, `rllib/examples/connectors/mean_std_filtering.py`, `rllib/examples/connectors/multi_agent_observation_preprocessor.py`, `rllib/examples/connectors/prev_actions_prev_rewards.py`, `rllib/examples/connectors/single_agent_observation_preprocessor.py`

<a id="task-445e98d7716a"></a>

## Rllib · curiosity

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/curiosity/count_based_curiosity.py`, `rllib/examples/curiosity/euclidian_distance_based_curiosity.py`, `rllib/examples/curiosity/intrinsic_curiosity_model_based_curiosity.py`

<a id="task-af87df8a3b3c"></a>

## Rllib · curriculum

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/curriculum/curriculum_learning.py`

<a id="task-626eb7bffacd"></a>

## Rllib · debugging

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/debugging/deterministic_sampling_and_training.py`

<a id="task-c6d779e71237"></a>

## Rllib · envs

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/envs/agents_act_in_sequence.py`, `rllib/examples/envs/agents_act_simultaneously.py`, `rllib/examples/envs/async_gym_env_vectorization.py`, `rllib/examples/envs/classes/cartpole_with_protobuf_observation_space.py`, `rllib/examples/envs/classes/multi_agent/bandit_envs_recommender_system.py`, `rllib/examples/envs/custom_env_render_method.py`, `rllib/examples/envs/custom_gym_env.py`, `rllib/examples/envs/env_connecting_to_rllib_w_tcp_client.py`, `rllib/examples/envs/env_rendering_and_recording.py`, `rllib/examples/envs/env_w_protobuf_observations.py`, `rllib/examples/envs/external_envs/cartpole_client.py`, `rllib/examples/envs/external_envs/cartpole_server.py`, `rllib/examples/envs/external_envs/dummy_client_with_two_episodes.py`, `rllib/examples/envs/external_envs/unity3d_client.py`, `rllib/examples/envs/external_envs/unity3d_dummy_client.py`, `rllib/examples/envs/external_envs/unity3d_server.py`, `rllib/examples/envs/unity3d_env_local.py`

<a id="task-4ff1c40cc0d7"></a>

## Rllib · evaluation

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/evaluation/custom_evaluation.py`, `rllib/examples/evaluation/evaluation_parallel_to_training.py`

<a id="task-a6a410ef61ee"></a>

## Rllib · fault tolerance

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/fault_tolerance/crashing_and_stalling_env.py`

<a id="task-435f314437a1"></a>

## Rllib · gpus

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/gpus/float16_training_and_inference.py`, `rllib/examples/gpus/fractional_gpus_per_learner.py`, `rllib/examples/gpus/gpus_on_env_runners.py`, `rllib/examples/gpus/mixed_precision_training_float16_inference.py`

<a id="task-ac7093851605"></a>

## Rllib · hierarchical

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/hierarchical/hierarchical_training.py`

<a id="task-9429675c2dfc"></a>

## Rllib · inference

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/inference/policy_inference_after_training.py`, `rllib/examples/inference/policy_inference_after_training_w_connector.py`, `rllib/examples/inference/policy_inference_after_training_with_attention.py`, `rllib/examples/inference/policy_inference_after_training_with_lstm.py`

<a id="task-8b2424a6faa4"></a>

## Rllib · learners

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/learners/ppo_load_rl_modules.py`, `rllib/examples/learners/ppo_with_custom_loss_fn.py`, `rllib/examples/learners/ppo_with_torch_lr_schedulers.py`, `rllib/examples/learners/separate_vf_lr_and_optimizer.py`

<a id="task-5d51496fd1c1"></a>

## Rllib · metrics

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/metrics/custom_metrics_in_algorithm_training_step.py`, `rllib/examples/metrics/custom_metrics_in_env_runners.py`

<a id="task-d13f2fd864e9"></a>

## Rllib · multi agent

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/multi_agent/custom_heuristic_policy.py`, `rllib/examples/multi_agent/different_spaces_for_agents.py`, `rllib/examples/multi_agent/multi_agent_cartpole.py`, `rllib/examples/multi_agent/multi_agent_pendulum.py`, `rllib/examples/multi_agent/pettingzoo_independent_learning.py`, `rllib/examples/multi_agent/pettingzoo_parameter_sharing.py`, `rllib/examples/multi_agent/rock_paper_scissors_heuristic_vs_learned.py`, `rllib/examples/multi_agent/rock_paper_scissors_learned_vs_learned.py`, `rllib/examples/multi_agent/self_play_league_based_with_open_spiel.py`, `rllib/examples/multi_agent/self_play_with_open_spiel.py`, `rllib/examples/multi_agent/two_step_game_with_grouped_agents.py`

<a id="task-bf7ee1ce6d7b"></a>

## Rllib · offline rl

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/offline_rl/cartpole_recording.py`, `rllib/examples/offline_rl/custom_input_api.py`, `rllib/examples/offline_rl/offline_rl.py`, `rllib/examples/offline_rl/pretrain_bc_single_agent_evaluate_as_multi_agent.py`, `rllib/examples/offline_rl/saving_experiences.py`, `rllib/examples/offline_rl/train_w_bc_finetune_w_ppo.py`

<a id="task-7e5f6c4c936c"></a>

## Rllib · quadx waypoints

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/quadx_waypoints.py`

<a id="task-abee7eb5219c"></a>

## Rllib · ray serve

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/ray_serve/ray_serve_with_rllib.py`

<a id="task-98ce73040c1f"></a>

## Rllib · ray tune

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/ray_tune/custom_experiment.py`, `rllib/examples/ray_tune/custom_logger.py`, `rllib/examples/ray_tune/custom_progress_reporter.py`

<a id="task-3f2db29c1f29"></a>

## Rllib · replay buffer api

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/replay_buffer_api.py`

<a id="task-ee09650aed62"></a>

## Rllib · rl modules

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | — | Unverified | — | Other configurations |
| CUDA | — | Unverified | — | Hardware execution pending |
| ROCm | — | Unverified | — | Hardware execution pending |
| Ascend | — | Unverified | — | Hardware execution pending |

Entry points: `rllib/examples/rl_modules/action_masking_rl_module.py`, `rllib/examples/rl_modules/custom_cnn_rl_module.py`, `rllib/examples/rl_modules/custom_lstm_rl_module.py`, `rllib/examples/rl_modules/migrate_modelv2_to_new_api_stack_by_config.py`, `rllib/examples/rl_modules/migrate_modelv2_to_new_api_stack_by_policy_checkpoint.py`, `rllib/examples/rl_modules/pretraining_single_agent_training_multi_agent.py`

<a id="execution-results"></a>

## Execution evidence

- jittor CPU: 11/11 official nodes passed; upstream 2.48.0; framework 2.0.2; AMD EPYC 9554 64-Core Processor; SHA256 `1d44f22f18bfdb7acfe8bfef5b7f4294e19cccd29511c3f1b3746ffaa1945fa0`.
- torch CPU: 11/11 official nodes passed; upstream 2.48.0; framework 2.11.0+cpu; AMD EPYC 9554 64-Core Processor; SHA256 `ea518a97e0d12b84b4557a4068e1033c75e269b2615d719abd5ae8a86da89608`.

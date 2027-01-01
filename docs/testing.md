# 测试与验收

[English](testing.en.md)

在两个环境中分别执行官方原始测试：

```bash
python tools/run_upstream_tests.py --backend jittor --output "$STATE/official-jittor.json"
python tools/run_upstream_tests.py --backend torch --output "$STATE/official-torch.json"
```

`--node` 可重复指定锁定的官方节点。默认节点如下。运行保留官方配置和 conftest，并校验安装包执行模块与上游提交的哈希。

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

Ray wheel 未分发官方 `ray.tests` fixture 包；运行器加载其原始快照，运行库仍来自安装的 wheel。

<a id="acceptance-criteria"></a>

## 验收标准

| 等级 | 证据 |
|---|---|
| L1 | 选定官方 API 执行完成，setup/call/teardown 全部通过。 |
| L2 | 独立原生参考，相同权重/输入/dtype/device；对比输出、全部参数与输入梯度，预先声明 atol/rtol。 |
| L3 | 三步 loss、参数与梯度轨迹；适用时验证 checkpoint 恢复。 |
| L4 | 代表规模、同步计时、内存及明确性能目标。 |

每项任务选择可运行代表配置，记录模型/checkpoint、规模、dtype、物理设备、容差与目标等级。其他变体保持未验证。CPU、CUDA、ROCm、Ascend 分别验收，记录节点和 worker 的实际张量位置及零 fallback。

本地示例使用 Linear 模型，权重固定 0.25、bias 0.1，SGD lr=0.05，三步训练，batch=4、width=2、float32；atol=1e-6、rtol=1e-5。Ray Train 执行 TorchCheckpoint 保存与恢复。全部输出、梯度和更新参数均实际求值并检查 CPU 位置。

未验证：缺少匹配执行证据。部分验证：所列配置已通过。阻塞：存在待满足前置条件或待解决失败。跳过与预期失败单独记录。

[当前结果](validation.md)

CPU nightly 重跑选定的 11 个官方节点及三步数值示例。默认运行器使用同一回归范围。

## Ray worker 设备检查

在独立的 Jittor 和原生 PyTorch 环境中分别运行。CUDA 检查在已分配一张 GPU 的作业中执行。CPU 检查可以省略 `--device`。

使用 CUDA 时，在具备 CUDA 编译环境的新作业终端中保留调度器分配的 GPU。快速入门中的 CPU 环境变量会隐藏 GPU 并禁用 NVCC。Jittor 环境的 `JITTOR_SOURCE_ROOT` 应指向锁定提交的干净源码目录。

```bash
python tools/run_ray_worker.py --backend jittor --device cuda --output "$STATE/worker-jittor.json"
python tools/run_ray_worker.py --backend torch --device cuda --output "$STATE/worker-torch.json"
```

脚本启动本地 Ray 节点并在独立 worker 进程里执行 float32 前向和反向。JSON 记录 Ray 分配的 GPU ID、worker 的可见设备、解释器、框架导入路径、张量设备、loss 和梯度。Jittor 检查额外要求零后端 fallback。这项检查覆盖 Ray worker 的设备分配和基本计算。官方测试、`TorchTrainer` 和多卡通信各有独立的验收范围。

## RLlib 激活层解析

安装集成包及 Ray RLlib 2.48.0，在独立 Jittor CPU 环境中用两个新进程分别验证。开关关闭时检查临时注册及原函数恢复。开关开启时检查主进程和 Ray 工作进程中的三种激活层构造器。在未启用兼容前端的原生 CPU 环境中，将第二条命令改为 `--backend torch` 复测，原生解析函数应保持不变。

```bash
CUDA_VISIBLE_DEVICES="" JITTOR_RAY_RLLIB_ACTIVATIONS=0 python tools/check_rllib_activation.py --backend jittor
CUDA_VISIBLE_DEVICES="" JITTOR_RAY_RLLIB_ACTIVATIONS=1 python tools/check_rllib_activation.py --backend jittor
```

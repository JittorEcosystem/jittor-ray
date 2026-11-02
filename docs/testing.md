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

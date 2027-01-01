# 维护说明

[English](development.en.md)

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python tools/support_matrix.py
python tools/upstream_inventory.py --checkout "$UPSTREAM_SOURCE"
```

更新上游时，从固定提交的干净 checkout 重新生成文件/运行模块哈希并发现可执行示例。保留许可证，复核任务分组，在两个环境重跑受影响官方节点。原始产物保存在仓库外，再将源码身份、选定节点、可读结果与产物哈希写入 `support/results.json`。通过 `python tools/support_matrix.py --update` 生成双语页面。

CI 检查源码完整性、证据拒绝规则与文档一致性。首次 JIT 编译串行，每次执行使用独立缓存。生成页统一由生成器维护，中英文同步更新。

```bash
python tools/record_results.py --candidate-tests "$STATE/official-jittor.json" --oracle-tests "$STATE/official-torch.json" --candidate-example "$STATE/candidate.json" --oracle-example "$STATE/oracle.json"
python tools/support_matrix.py --update
```

支持行按官方实际任务目录分组；双语语义名称只在 `support/tasks.json` 维护，同目录的模型与脚本变体合并展示。本地训练对拍保留独立[验证记录](validation.md#offline-training)。

任务按实施优先级排列：单测固定第一，其后以 `support/tasks.json` 的键顺序为准，同时用于支持页和验证页。新增任务须明确插入位置，依次考虑常用核心链路、主流扩展、分布式规模化、专项性能或小众集成，不按名称或验证状态自动排序。

## 复核示例与单测记录

在仓库根目录运行以下命令。它们只读取已保存的证据，不需要 GPU。

```bash
python tools/support_matrix.py
python -m pytest -q tests/test_l1_baseline.py tests/test_unit_retest.py
```

[示例对照表](l1-baseline.md)读取 `support/results.json` 的 `l1_baseline` 和 [逐项记录](../support/l1_baseline.csv)。更新时先核对代表文件和原始报告的 SHA-256。按任务、设备和后端保留唯一记录，同一设备的两端使用同一官方文件。仅检查硬件的任务单独记录。对照表的源码与仓库锁定版分开统计，未选择的设备不参与判定。

[单测复测](validation.md#unit-retest)读取 `unit_retest`，分别记录 CPU、单卡和双卡两端的节点结果。按节点名核对原始报告中的 setup、call、teardown 和回退次数。保留跳过原因和失败断言。独立的正确性检查不能覆盖计时失败。离线训练结果只进入本地示例记录。

更新证据后运行 `python tools/support_matrix.py --update`，同步核对两个 README 的摘要，再运行全部主机测试。上述检查核对记录和页面，重跑实验仍需对应提交、依赖和硬件。

支持页生成器从官方源码路径、`examples/arguments.csv`、`examples/workflows.json` 和 `tools/example_routes.py` 的特殊入口生成安装包查询索引。更新这些输入后执行 `python tools/support_matrix.py --update`。使用 `python tools/check_package.py` 检查安装包、命令行与源码分发包。配对复测可用测量脚本的 SHA-256 及两端独立的报告摘要定位，原始报告保留在 Git 外。

L1 示例表按后端显示报告 SHA-256 的前 12 位，完整摘要保留在证据记录中。

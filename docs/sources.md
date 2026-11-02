# 来源与许可证

[English](sources.en.md)

官方源码: [Ray 2.48.0](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd), commit `03491225d59a1ffde99c3628969ccf456be13efd`.

`upstream/snapshot/` 原样保留官方测试、配置和 Apache-2.0 许可证。`upstream/lock.json` 记录逐文件 SHA256、运行模块哈希、选定节点和官方示例路径。`python tools/support_matrix.py` 校验快照。

Ray 保存选定 AIR 张量、Train checkpoint/工具测试及官方 fixture。任务目录涵盖 Data、Train、Tune、Serve、RLlib 示例。

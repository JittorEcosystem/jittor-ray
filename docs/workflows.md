# 运行独立的 Ray 示例

[中文](workflows.md) · [English](workflows.en.md)

在 Linux 单机上从[快速入门](quickstart.md)的独立环境开始。每次用新进程和仓库外的新输出目录。先准备 Ray 2.48.0 源码，运行器会校验[文件摘要](../examples/workflows.json)和已安装 Ray 的提交。以下命令演示手动重部署。

```bash
mkdir -p "$STATE"
export RAY_ROOT="$(mktemp -d "$STATE/ray-src.XXXXXX")"
git init "$RAY_ROOT"
git -C "$RAY_ROOT" remote add origin https://github.com/ray-project/ray.git
git -C "$RAY_ROOT" fetch --depth 1 --filter=blob:none origin 03491225d59a1ffde99c3628969ccf456be13efd
git -C "$RAY_ROOT" checkout FETCH_HEAD -- doc/source/serve/doc_code python/ray/train/examples/accelerate \
  python/ray/tune/examples/mnist_ptl_mini.py python/ray/util/collective/examples rllib/examples
python -m pip install 'ray[serve,train,tune]==2.48.0' fastapi==0.115.12 starlette==0.46.2 requests
export RAY_TRAIN_V2_ENABLED=0 RAY_USAGE_STATS_ENABLED=0 CUDA_VISIBLE_DEVICES=""
export NO_PROXY=127.0.0.1,localhost no_proxy=127.0.0.1,localhost
run="$(mktemp -d "$STATE/workflow.XXXXXX")"
python examples/run_workflow.py redeploy --ray-root "$RAY_ROOT" \
  --backend jittor --device cpu --output "$run/redeploy"
cat "$run/redeploy/report.json"
```

将命令中的 `redeploy` 换成下表入口。原生对照在单独环境使用 `--backend torch`。CPU 显式隐藏 GPU。CUDA 需先配置 CUDA 版框架、独立编译缓存及可见设备，使用 `--device cuda`。除 NCCL 需要四张卡外，CUDA 示例均使用一张卡。准备 8 个可用 CPU，确保 8000 端口空闲，服务在本地运行，逐项启动。

| 入口 | 设备 | 选定流程 |
|---|---|---|
|`translate`|CPU / CUDA|小型 T5 翻译，检查 HTTP 返回文本|
|`stream`|CPU / CUDA|小型 GPT-2，检查多个流式响应片段|
|`sentiment`|CPU / CUDA|DistilBERT 情感分类，检查标签和分数|
|`vision`|CPU / CUDA|ViT 分类，图片来自临时本地 HTTP 服务|
|`summarize`|CPU / CUDA|摘要和翻译，切换法语、德语配置|
|`accelerate`|CPU / CUDA|单进程小型 BERT，训练 8 条，评估 4 条，检查指标和保存文件|
|`multiplex`|CPU|检查两个部署间的模型 ID 传递，未加载 S3 模型|
|`protobuf`|CPU|通过部署句柄检查单次响应及流式消息，未经过 gRPC 代理|
|`redeploy`|CPU|显式删除并重新部署，比较进程 ID，未测试自动故障恢复|
|`gradio`|CPU|Gradio 界面和本地摘要请求|
|`policy`|CPU|训练 CartPole，使用保存的策略提供一个回合的本地服务|
|`appo`|CPU / CUDA|等待共享奖励写入完成，检查批次长度、设备和参数实际变化|
|`lightning`|CPU|Lightning 调参，合成灰度图，固定隐藏层宽度 32 和 64、学习率 0.001、批量 32，训练一轮|
|`whisper`|CUDA|外部框架。CTranslate2 tiny 识别一秒静音，检查返回结构|
|`nccl`|CUDA|外部框架。两个 CuPy Actor 各占两张卡，检查 NCCL 发送和接收|
|`tensorflow`|CPU|外部框架。Keras MNIST 训练一轮、保存、加载和 HTTP 推理|

### 依赖与边界

- 生成、分类、翻译和摘要使用随机初始化的小模型，验证请求和返回值，不能用于判断预训练质量。对应环境需 `transformers==4.46.3`、`huggingface-hub==0.26.5`、`tokenizers==0.20.3` 和 Pillow。`gradio` 另用 `gradio==4.44.1`。在兼容环境中安装依赖后再次核实 Torch 来源。
- `accelerate` 另用 `accelerate==1.1.1`、`datasets==3.1.0`、`evaluate==0.4.3`、`scikit-learn==1.6.1`。Jittor `92efde5b` 保存整模型时无法序列化 GELU 函数。CPU 和 CUDA 复测在此提交上单独应用了 [Jittor #19386](https://github.com/Jittor/jittor/pull/19386) 的补丁 `cd802932`。该流程只检查保存，不代表恢复后数值一致。
- `policy`、`appo` 使用 `ray[rllib]==2.48.0`、`pygame==2.6.1`。无显示器时设置 `SDL_VIDEODRIVER=dummy`。`policy` 调用的 Serve CLI 还需要 `watchfiles==1.1.1`。策略服务在副本中将监听地址限制为回环地址。APPO 仅在本次执行的采样回调中等待写入，学习器在第一次实际更新后请求停止。
- `lightning` 单独使用 `pytorch-lightning==1.9.5`、`torchmetrics==0.11.4`、`datasets==3.1.0`，Jittor 侧按快速入门设置 `VISION_SOURCE`，在导入 Lightning 前启用 Torch API 版本上报。此流程使用 Jittor `c4d276d954fcfa76fbaa3e608c10d6eb65566e64`，请单独准备环境，保留快速入门的固定版本。
- 外部框架用独立依赖环境。`whisper` 需 curl、`faster-whisper==1.1.1`、`ctranslate2==4.5.0` 和 `--whisper-model` 指定的本地 tiny 模型目录。启动 Ray 前将 cuDNN 9 和 cuBLAS 12 的库目录加入工作进程可见的 `LD_LIBRARY_PATH`。`nccl` 使用 `cupy-cuda12x==13.4.1` 和 NCCL，在本机创建独立 Ray 实例。启动前确认 `LD_LIBRARY_PATH` 包含 `libnccl.so.2` 所在目录。`tensorflow` 使用 `tensorflow-cpu==2.15.1`，离线运行需将 `mnist.npz` 放在 `~/.keras/datasets/`。这些示例中的后端参数标识运行环境，不代表框架执行了相应的张量计算。

# Run individual Ray workflows

[中文](workflows.md) · [English](workflows.en.md)

Use an isolated [quickstart](quickstart.en.md) environment on one Linux host. Use a fresh process and a new output directory outside this checkout for each run. The launcher checks the [source digests](../examples/workflows.json) and the installed Ray revision. The commands below demonstrate manual redeployment.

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

Replace `redeploy` with a workflow below. Use `--backend torch` in the separate reference environment. Hide GPUs explicitly for CPU. For CUDA, prepare a CUDA runtime, separate compilation cache and visible devices before selecting `--device cuda`. NCCL requires four GPUs and the other CUDA workflows require one. Provide eight CPUs, keep port 8000 free and run local services one at a time.

| Workflow | Device | Scope |
|---|---|---|
|`translate`|CPU / CUDA|Tiny T5 translation and nonempty HTTP response|
|`stream`|CPU / CUDA|Tiny GPT-2 with multiple HTTP chunks|
|`sentiment`|CPU / CUDA|DistilBERT sentiment label and score|
|`vision`|CPU / CUDA|ViT classification with a temporary local image server|
|`summarize`|CPU / CUDA|Summarization and translation with French and German configurations|
|`accelerate`|CPU / CUDA|One tiny BERT worker, eight training rows and four evaluation rows, metrics and saved file|
|`multiplex`|CPU|Model ID propagation between deployments without S3 model loading|
|`protobuf`|CPU|Unary and streaming messages via a deployment handle, excluding the gRPC proxy|
|`redeploy`|CPU|Explicit deletion and redeployment with PID checks, excluding automatic recovery|
|`gradio`|CPU|Gradio interface and local summarization request|
|`policy`|CPU|Train CartPole and serve a saved policy for one episode on loopback|
|`appo`|CPU / CUDA|Wait for shared reward writes and check batch lengths, devices and an actual parameter change|
|`lightning`|CPU|One Lightning trial on synthetic grayscale images, widths 32 and 64, learning rate 0.001, batch size 32, one epoch|
|`whisper`|CUDA|External framework. CTranslate2 tiny response for one second of silence|
|`nccl`|CUDA|External framework. NCCL transfer between two CuPy actors with two GPUs each|
|`tensorflow`|CPU|External framework. One epoch of Keras MNIST, save, reload and HTTP inference|

### Dependencies and limits

- Generation, classification, translation and summarization use small randomly initialized models to check requests and responses. They cannot measure pretrained quality. Use `transformers==4.46.3`, `huggingface-hub==0.26.5`, `tokenizers==0.20.3` and Pillow. Add `gradio==4.44.1` for Gradio. Recheck the Torch import after installing dependencies.
- For `accelerate`, add `accelerate==1.1.1`, `datasets==3.1.0`, `evaluate==0.4.3` and `scikit-learn==1.6.1`. Jittor `92efde5b` fails to serialize the GELU function during whole-model saving. The CPU and CUDA runs used that revision with only the `cd802932` patch from [Jittor #19386](https://github.com/Jittor/jittor/pull/19386). This checks saving only. Numerical parity after resume is outside this run.
- For `policy` and `appo`, use `ray[rllib]==2.48.0` and `pygame==2.6.1`. Set `SDL_VIDEODRIVER=dummy` on a headless machine. Install `watchfiles==1.1.1` for the Serve CLI used by `policy`. The policy example binds to loopback in a local copy. The APPO callback waits for writes during this run and requests a stop after the first learner update.
- For `lightning`, isolate `pytorch-lightning==1.9.5`, `torchmetrics==0.11.4` and `datasets==3.1.0`. For Jittor, set `VISION_SOURCE` as in the quickstart. The launcher enables Torch API version reporting before importing Lightning. Use Jittor `c4d276d954fcfa76fbaa3e608c10d6eb65566e64` in a separate environment, keeping the quickstart pin intact.
- Isolate the external frameworks. For `whisper`, supply curl, `faster-whisper==1.1.1`, `ctranslate2==4.5.0` and a local tiny model directory via `--whisper-model`. Make cuDNN 9 and cuBLAS 12 available to the Ray worker on `LD_LIBRARY_PATH` before starting Ray. The `nccl` workflow uses `cupy-cuda12x==13.4.1` and NCCL with an isolated local Ray instance. Include the directory containing `libnccl.so.2` in `LD_LIBRARY_PATH` before launch. For `tensorflow`, use `tensorflow-cpu==2.15.1` and cache `mnist.npz` in `~/.keras/datasets/` to work offline. For these checks, backend names identify the environment only. External frameworks perform the tensor operations.

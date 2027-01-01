"""Render paired example retests without replacing the original L1 totals."""
import re

from l1_baseline import BACKENDS, DEVICES, LABELS, passed

SCOPES = {
    "representative": ("代表配置", "Representative"),
    "explicit_activation": ("显式激活层", "Explicit activation"),
    "tiny_bert": ("小型 BERT", "Tiny BERT"),
    "tiny_gpt2": ("小型 GPT-2", "Tiny GPT-2"),
    "tiny_distilbert": ("小型 DistilBERT", "Tiny DistilBERT"),
    "offline_detection": ("离线检测", "Offline detection"),
    "vision_source": ("真实 torchvision", "Pinned torchvision"),
    "ax_search": ("Ax 搜索", "Ax search"),
    "tensorboard_cpu": ("双进程训练", "Two-worker training"),
    "migration": ("策略迁移", "Policy migration"),
    "synthetic_mnist": ("合成数据", "Synthetic data"),
}


SOURCE_FILES = {
    "ax_search": {"ax_example.py"},
    "tensorboard_cpu": {"lightning_exp_tracking_tensorboard.py"},
    "migration": {"migrate_modelv2_to_new_api_stack_by_config.py"},
    "synthetic_mnist": {"mnist_ptl_mini.py"},
    "tiny_bert": {"transformers_torch_trainer_basic.py"},
    "tiny_gpt2": {"streaming_tutorial.py"},
    "tiny_distilbert": {"distilbert.py"},
    "offline_detection": {"batch_inference_object_detection.ipynb"},
    "vision_source": {"torch_quick_start.py", "torch_fashion_mnist_example.py"},
}


def index(meta, config, baseline):
    revision = meta["core_commit"]
    if meta["ray_commit"] != config["commit"] or not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Invalid L1 retest revision")
    by_device = {}
    for run in meta["runs"]:
        task, device, mode = run["task_id"], run["device"], run["mode"]
        original = baseline.get(task, {}).get((device, "jittor"))
        if device not in DEVICES or not original or mode not in SCOPES:
            raise ValueError("Unknown L1 retest selection")
        if run["source_sha256"] != original["source_sha256"]:
            raise ValueError("Wrong L1 retest source")
        if mode == "explicit_activation" and not original["source"].startswith("rllib/"):
            raise ValueError("Expected an RLlib source")
        if mode in SOURCE_FILES and original["source"].rsplit("/", 1)[-1] not in SOURCE_FILES[mode]:
            raise ValueError("Incompatible retest scope and source")
        if "trial_config" in run:
            settings = run["trial_config"]
            if (mode != "synthetic_mnist" or set(settings) != {"layer_1", "layer_2", "lr", "batch_size"}
                    or not all(isinstance(v, (int, float)) and v > 0 for v in settings.values())
                    or not re.fullmatch("[0-9a-f]{64}", run.get("launcher_sha256", ""))):
                raise ValueError("Invalid Lightning trial configuration")
        if "return_thresholds" in run and (
                mode != "explicit_activation" or run["return_thresholds"] != [200, 250]
                or not original["source"].endswith("/train_w_bc_finetune_w_ppo.py")):
            raise ValueError("Invalid BC and PPO return thresholds")
        if "measurement_sha256" in run:
            if "job" in run or not re.fullmatch("[0-9a-f]{64}", run["measurement_sha256"]):
                raise ValueError("Invalid L1 measurement identity")
        elif not run.get("job", "").isdigit():
            raise ValueError("Missing L1 run identity")
        if set(run["outcomes"]) != set(BACKENDS):
            raise ValueError("Missing paired L1 results")
        for record in run["outcomes"].values():
            if record["status"] not in ("passed", "failed", "incomplete"):
                raise ValueError("Invalid L1 retest status")
            if not re.fullmatch("[0-9a-f]{64}", record["artifact_sha256"]):
                raise ValueError("Invalid L1 retest artifact")
        modes = by_device.setdefault((task, device), {})
        if mode in modes:
            raise ValueError("Duplicate L1 retest")
        modes[mode] = run
    return by_device


def paired_modes(runs):
    return {name for name, run in runs.items()
            if all(run["outcomes"][role]["status"] == "passed" for role in BACKENDS)}


def passed_tasks(retests, baseline):
    """Require one paired configuration across all selected devices in this revision."""
    completed = set()
    for task in {task for task, _ in retests}:
        modes = [paired_modes(retests.get((task, device), {}))
                 for device in DEVICES if (device, "jittor") in baseline[task]]
        if modes and set.intersection(*modes):
            completed.add(task)
    return completed


def counts(retests, baseline):
    return len(passed_tasks(retests, baseline)), len({task for task, _ in retests})


def index_revisions(results, config, baseline):
    revisions = {}
    for batch in results.get("l1_retests", []):
        revision = batch["core_commit"]
        if revision in revisions:
            raise ValueError("Duplicate L1 retest revision")
        revisions[revision] = index(batch, config, baseline)
    return revisions


def paired_passes(baseline, revisions):
    tasks, devices = set(), set()
    for revision in revisions:
        tasks.update(passed_tasks(revision, baseline))
        devices.update(key for key, runs in revision.items() if paired_modes(runs))
    return tasks, devices


def coverage_table(baseline, revisions, en):
    """Accumulate device results independently, but never assemble a pass across revisions."""
    extra_tasks, extra_devices = paired_passes(baseline, revisions)
    rows = [("| Scope | Environment | CPU | CUDA | All selected devices |" if en else
             "| 范围 | 环境 | CPU | CUDA | 所选设备均通过 |"), "|---|---|---:|---:|---:|"]
    external = {task for task, cells in baseline.items() if any(r["external"] for r in cells.values())}
    internal = []
    for cumulative, scope in [(True, ("跨版本累计", "Cumulative")), (False, ("历史基线", "Baseline"))]:
        for role, label in [("jittor", "Jittor"), ("torch", "Native PyTorch" if en else "原生 PyTorch")]:
            completed = {task for task, cells in baseline.items() if passed(cells, role)}
            if cumulative:
                completed.update(extra_tasks)
                internal.append(f"{label} {len(completed - external)}/{len(baseline) - len(external)}")
            totals = []
            for device in DEVICES:
                selected = {task for task, cells in baseline.items() if (device, role) in cells}
                successes = sum(baseline[t][device, role]["status"] == "passed" or
                                (cumulative and (t, device) in extra_devices) for t in selected)
                totals.append(f"{successes}/{len(selected)}")
            totals.append(f"{len(completed)}/{len(baseline)}")
            rows.append("| " + " | ".join([scope[en], label, *totals]) + " |")
    if external:
        note = (f"Excluding {len(external)} external framework environment checks, cumulative passes are "
                if en else f"扣除 {len(external)} 项外部框架环境检查后，累计通过数为 ")
        rows += ["", note + " · ".join(internal) + ("." if en else "。")]
    return "\n".join(rows)


def summary(retests, baseline, revision, en):
    passed, total = counts(retests, baseline)
    if en:
        note = " Includes explicit settings and offline inference." if any(
            "offline_detection" in modes for modes in retests.values()) else ""
        return (f"Retest on `{revision[:8]}` · {passed}/{total} tasks passed with both backends "
                f"using the same configuration on all selected devices.{note} "
                "The historical L1 totals are unchanged.")
    note = "含显式配置和离线推理。" if any(
        "offline_detection" in modes for modes in retests.values()) else ""
    return (f"`{revision[:8]}` 复测 · {passed}/{total} 项在同一配置下，两端均通过全部所选设备。"
            f"{note}单独统计，不改变 L1 基线总数。")


def details(run, revision, en):
    scope = SCOPES[run["mode"]][en]
    outcomes = run["outcomes"]
    torch = LABELS[outcomes["torch"]["status"]][en]
    jt = LABELS[outcomes["jittor"]["status"]][en]
    if run["mode"] == "ax_search":
        note = "Ax search, 10 trials" if en else "Ax 搜索，10 次试验"
    elif run["mode"] == "tensorboard_cpu":
        note = ("Lightning TensorBoard, two CPU workers, 5 epochs" if en else
                "Lightning TensorBoard，两个 CPU 训练进程，5 轮")
    elif run["mode"] == "migration":
        note = "Policy migration, return threshold 350" if en else "策略迁移，回报阈值 350"
    elif run["mode"] == "synthetic_mnist":
        note = ("Lightning Tune, synthetic grayscale images (128 train, 64 test), 1 trial, 1 epoch"
                if en else "Lightning Tune，合成灰度图（训练 128 张、测试 64 张），1 次试验，1 轮")
    elif run["mode"] in ("tiny_gpt2", "tiny_distilbert"):
        response = (("流式响应分块", "streamed response chunks") if run["mode"] == "tiny_gpt2"
                    else ("分类标签和分数范围", "class label and score range"))
        note = (f"{scope}, offline random weights, HTTP 200 and {response[1]}, no quality check"
                if en else f"{scope}，离线随机权重，验证 HTTP 200 和{response[0]}，不评估模型质量")
    elif run["mode"] == "explicit_activation":
        note = "Explicit ReLU in Torch model settings" if en else "在 Torch 模型配置中显式选用 ReLU"
    elif run["mode"] == "tiny_bert":
        note = ("Tiny BERT, synthetic text, two workers, three steps and a checkpoint" if en else
                "小型 BERT、合成文本、两个训练进程、3 步及检查点")
    elif run["mode"] == "vision_source":
        note = "torchvision `42603011` · " + ("local FashionMNIST" if en else "本地 FashionMNIST")
    elif run["mode"] == "offline_detection":
        note = ("4 synthetic images, random weights, resize 64, Jittor vision ops" if en else
                "4 张合成图、随机权重、缩放至 64、显式绑定 Jittor 视觉算子")
    else:
        note = scope
    if "trial_config" in run:
        note += " · " + ", ".join(f"{k}={v}" for k, v in run["trial_config"].items())
    if "return_thresholds" in run:
        note += " · " + ("return ≥ 200 before PPO, ≥ 250 after" if en else "PPO 微调前回报 ≥ 200，微调后 ≥ 250")
    evidence = (f"Jittor {jt} (`{outcomes['jittor']['artifact_sha256'][:12]}`) · "
                f"PyTorch {torch} (`{outcomes['torch']['artifact_sha256'][:12]}`)")
    return f"{revision[:8]} {scope} {jt}", f"`{revision[:8]}` · {note}", evidence

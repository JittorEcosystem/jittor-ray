"""Host checks for GPU visibility and worker identity before runtime import."""

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from run_ray_worker import probe_worker, worker_environment


def test_cpu_masks_gpus_and_cuda_keeps_ray_assignment():
    cpu = worker_environment("jittor", "cpu")
    cuda = worker_environment("jittor", "cuda")
    assert cpu["CUDA_VISIBLE_DEVICES"] == ""
    assert "CUDA_VISIBLE_DEVICES" not in cuda
    assert cpu["JT_USE_CUDA"] == "0"
    assert cuda["JT_USE_CUDA"] == "1"
    assert cuda["JITTOR_TORCH_SHIM"] == "1"


@pytest.mark.parametrize(("gpu_ids", "visible"), [([], ""), (["2"], "0"), (["2"], "2,3")])
def test_worker_rejects_invalid_cuda_placement(monkeypatch, gpu_ids, visible):
    context = SimpleNamespace(get_accelerator_ids=lambda: {"GPU": gpu_ids})
    ray = SimpleNamespace(
        __version__="2.48.0", __commit__="pin", get_runtime_context=lambda: context
    )
    monkeypatch.setitem(sys.modules, "ray", ray)
    monkeypatch.setenv("CUDA_VISIBLE_DEVICES", visible)
    expected = {"version": ray.__version__, "commit": ray.__commit__, "python_executable": sys.executable}
    with pytest.raises(RuntimeError, match="Expected one Ray GPU"):
        probe_worker("torch", "cuda", expected)


def test_worker_rejects_wrong_ray_revision(monkeypatch):
    ray = SimpleNamespace(__version__="2.48.0", __commit__="wrong")
    monkeypatch.setitem(sys.modules, "ray", ray)
    with pytest.raises(RuntimeError, match="differs from the pinned Ray"):
        probe_worker("torch", "cpu", {"version": "2.48.0", "commit": "pin"})


def test_worker_rejects_other_interpreter(monkeypatch):
    ray = SimpleNamespace(__version__="2.48.0", __commit__="pin")
    monkeypatch.setitem(sys.modules, "ray", ray)
    expected = {"version": ray.__version__, "commit": "pin", "python_executable": "other"}
    with pytest.raises(RuntimeError, match="Unexpected worker Python"):
        probe_worker("jittor", "cpu", expected)

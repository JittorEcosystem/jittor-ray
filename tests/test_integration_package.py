"""Host tests must not import Ray, Torch or Jittor."""

import json
from pathlib import Path
import subprocess
import sys
import tomllib
from types import SimpleNamespace

import pytest

from jittor_ray import register, rllib, versions
from jittor_ray._examples import EXAMPLES
from jittor_ray.cli import find
from tools.rllib_config import torch_model_config

ROOT = Path(__file__).resolve().parents[1]


def test_packaging_matches_frozen_runtime():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf8"))["project"]
    lock = json.loads((ROOT / "upstream/lock.json").read_bytes())
    pin = json.loads((ROOT / "compatibility.json").read_bytes())
    assert pin["core_commit"] == versions.CORE_COMMIT == lock["core_commit"]
    assert pin["ray_commit"] == versions.RAY_COMMIT == lock["commit"]
    assert pin["ray"] == versions.RAY_VERSION == lock["version"]
    assert pin["version"] == config["version"]
    assert config["entry-points"]["jittor.module_patches"] == {"jittor_ray": "jittor_ray:register"}
    url = "https://codeload.github.com/Jittor/jittor/tar.gz/" + pin["core_commit"]
    assert set(config["dependencies"]) == {
        "jittor @ " + url, "jittor-compat @ " + url + "#subdirectory=compat",
        "ray[train]==" + pin["ray"],
    }


def test_import_is_inert():
    subprocess.run([sys.executable, "-B", "-c",
                    "import sys, jittor_ray; assert not {'ray','torch','jittor'} & sys.modules.keys()"],
                   cwd=ROOT, check=True)
    assert torch_model_config is rllib.torch_model_config


def test_opt_in_registration(monkeypatch):
    calls = []
    monkeypatch.delenv("JITTOR_RAY_RLLIB_ACTIVATIONS", raising=False)
    register(lambda *a: calls.append(a))
    assert not calls
    monkeypatch.setenv("JITTOR_RAY_RLLIB_ACTIVATIONS", "1")
    register(lambda *a: calls.append(a))
    assert calls == [("ray.rllib.models.utils", rllib.patch_activations)]


def test_activation_scope():
    nn = SimpleNamespace(relu=lambda x: x, silu=type("Layer", (), {}))
    def original(name=None, framework="tf"):
        return name, framework

    resolve = rllib._resolver(original, SimpleNamespace(nn=nn))
    assert resolve("relu", "torch") == ("ReLU", "torch")
    assert resolve("relu") == ("relu", "tf")
    for name in [None, "ReLU", "silu", "elu", "linear", "custom", nn.relu]:
        assert resolve(name, "torch") == (name, "torch")


def test_reject_changed_ray():
    for version, revision in [("9.9.9", versions.RAY_COMMIT), (versions.RAY_VERSION, "bad")]:
        with pytest.raises(RuntimeError, match="Expected Ray"):
            versions.verify_ray(SimpleNamespace(__version__=version, __commit__=revision))


def test_changed_resolver_and_native_are_untouched(tmp_path, monkeypatch):
    ray = SimpleNamespace(__version__=versions.RAY_VERSION, __commit__=versions.RAY_COMMIT)
    torch = SimpleNamespace()
    monkeypatch.setitem(sys.modules, "ray", ray)
    monkeypatch.setitem(sys.modules, "torch", torch)
    file = tmp_path / "utils.py"
    file.write_bytes(b"changed")
    module = SimpleNamespace(__file__=file)
    assert rllib.patch_activations(module) is False
    torch._torch_compat_install_context = object()
    with pytest.raises(RuntimeError, match="source"):
        rllib.patch_activations(module)


def test_find_official_and_custom_entries(capsys):
    assert find("action_masking_rl_module.py", "cpu", False) == 1
    assert "rllib-config.md#activations" in capsys.readouterr().out
    assert find("目标检测批量推理", "cuda", True) == 1
    assert "quickstart.en.md#detection" in capsys.readouterr().out
    assert find("mnist_ptl_mini.py", "cuda", True) == 0
    assert find("ax_example.py", "cpu", False) == 1
    assert "tools/example_command.py" in capsys.readouterr().out


def test_all_indexed_sources_have_routes():
    import csv
    with (ROOT / "examples/arguments.csv").open(encoding="utf8") as f:
        commands = {r["source"] for r in csv.DictReader(f)}
    workflows = json.loads((ROOT / "examples/workflows.json").read_bytes())
    sources = {record[2] for record in EXAMPLES.values()}
    assert len(sources) == len(EXAMPLES)
    assert commands | {w["source"] for w in workflows.values()} <= sources
    for en in [False, True]:
        suffix = ".en.md" if en else ".md"
        support = (ROOT / "docs" / ("support" + suffix)).read_text(encoding="utf8")
        validation = (ROOT / "docs" / ("validation" + suffix)).read_text(encoding="utf8")
        for key, route in EXAMPLES.items():
            name, sep, anchor = route[3].partition("#")
            link = "](" + name + suffix + sep + anchor + ")"
            row = next(line for line in support.splitlines() if f".md#{key})" in line)
            section = validation.split(f'<a id="{key}"></a>')[1].split('<a id="')[0]
            assert link in row and link in section and route[4] in section

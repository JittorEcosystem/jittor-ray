"""Host contracts for the selected workflow launcher. No distributed import required."""

from hashlib import sha256
from pathlib import PurePosixPath
import sys

import pytest

from examples import run_workflow as runner


def test_workflow_paths_and_devices():
    sources = []
    for item in runner.FILES.values():
        path = PurePosixPath(item["source"])
        assert not path.is_absolute() and ".." not in path.parts
        assert path.suffix == ".py"
        assert len(bytes.fromhex(item["sha256"])) == 32
        assert set(item["devices"]) in ({"cpu"}, {"cuda"}, {"cpu", "cuda"})
        sources.append(path)
    assert len(sources) == len(set(sources))
    assert runner.EXTERNAL == {"tensorflow", "whisper", "nccl"}


def test_file_check_precedes_execution(tmp_path, monkeypatch):
    raw = b"raise RuntimeError('must not execute during verification')"
    item = runner.FILES["stream"]
    source = tmp_path / item["source"]
    source.parent.mkdir(parents=True)
    source.write_bytes(raw)
    with pytest.raises(ValueError, match="unmodified"):
        runner.source_path(tmp_path, "stream", "cpu")
    monkeypatch.setitem(item, "sha256", sha256(raw).hexdigest())
    assert runner.source_path(tmp_path, "stream", "cuda") == source


def test_protobuf_helper_checked_separately(tmp_path, monkeypatch):
    item = runner.FILES["protobuf"]
    path = tmp_path / item["source"]
    path.parent.mkdir(parents=True)
    path.write_bytes(b"")
    monkeypatch.setitem(item, "sha256", sha256(b"").hexdigest())
    path.with_name("user_defined_protos_pb2.py").write_bytes(b"not the official helper")
    with pytest.raises(ValueError, match="protobuf"):
        runner.source_path(tmp_path, "protobuf", "cpu")


@pytest.mark.parametrize("task, device", [("nccl", "cpu"), ("policy", "cuda"), ("whisper", "cpu")])
def test_inapplicable_device_rejected_before_reading(tmp_path, task, device):
    with pytest.raises(ValueError, match="device"):
        runner.source_path(tmp_path, task, device)


def test_protect_checkout(tmp_path, monkeypatch):
    path = tmp_path / "checkout"
    path.mkdir()
    monkeypatch.setattr(runner, "HERE", path / "examples")
    monkeypatch.setattr(runner, "source_path", lambda *args: tmp_path)
    monkeypatch.setattr(sys, "argv", [
        "run_workflow.py", "stream", "--ray-root", str(tmp_path),
        "--backend", "torch", "--device", "cpu", "--output", str(path / "results"),
    ])
    with pytest.raises(SystemExit) as error:
        runner.main()
    assert error.value.code == 2
    assert not (path / "results").exists()

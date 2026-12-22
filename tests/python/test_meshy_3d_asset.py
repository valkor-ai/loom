import importlib.util
import io
import json
import struct
from pathlib import Path
from urllib.error import HTTPError, URLError

import pytest

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "plugins/shared/loom/skills/threejs/threejs-3d-generator/scripts/meshy_3d_asset.py"
)
spec = importlib.util.spec_from_file_location("meshy_3d_asset", SCRIPT)
meshy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(meshy)

FILE_URL = "https://files.example.com/model.glb?signature=dummy"
GLB = struct.pack("<4sIII4s", b"glTF", 2, 24, 4, b"JSON") + b"{}  "
SUCCESS = {
    "id": "task-123",
    "status": "SUCCEEDED",
    "consumed_credits": 30,
    "output": {"model_urls": {"glb": FILE_URL}},
}


@pytest.fixture
def http(monkeypatch):
    requests = []
    responses = []

    def open_request(request, *, timeout):
        requests.append(request)
        result = responses.pop(0)
        if isinstance(result, Exception):
            raise result
        response = io.BytesIO(result if isinstance(result, bytes) else json.dumps(result).encode())
        response.headers = {"Retry-After": "1"}
        return response

    monkeypatch.setenv("MESHY_API_KEY", "not-a-real-key")
    monkeypatch.setattr(meshy, "urlopen", open_request)
    monkeypatch.setattr(meshy.time, "sleep", lambda _: None)
    return requests, responses


def test_text_polls_and_downloads_without_forwarding_key(http, tmp_path, capsys):
    requests, responses = http
    responses.extend([{"id": "task-123", "status": "PENDING"}, {"status": "IN_PROGRESS"}, SUCCESS, GLB])
    out = tmp_path / "assets/model.glb"

    assert meshy.main(["text", "--prompt", "Stone lantern", "--out", str(out)]) == 0
    assert [(req.get_method(), req.full_url) for req in requests] == [
        ("POST", f"{meshy.API}/text-to-3d"),
        ("GET", f"{meshy.API}/tasks/task-123"),
        ("GET", f"{meshy.API}/tasks/task-123"),
        ("GET", FILE_URL),
    ]
    assert json.loads(requests[0].data) == {
        "prompt": "Stone lantern",
        "ai_model": "latest",
        "should_texture": True,
        "texture_model": "meshy-7",
        "target_formats": ["glb"],
    }
    assert all(req.get_header("User-agent") == "loom/0.3.0" for req in requests)
    assert all(req.unredirected_hdrs.get("Authorization") == "Bearer not-a-real-key" for req in requests[:3])
    assert requests[-1].get_header("Authorization") is None
    assert out.read_bytes() == GLB
    stdout = capsys.readouterr().out
    assert "Meshy task ID: task-123" in stdout
    assert "SUCCEEDED; credits: 30" in stdout
    assert "signature=" not in stdout


def test_image_upload_mesh_only_omits_texture_model(http, tmp_path):
    requests, responses = http
    responses.extend([SUCCESS, GLB])
    image = tmp_path / "concept.PNG"
    image.write_bytes(b"image data")

    assert meshy.main(["image", "--image", str(image), "--mesh-only", "--out", str(tmp_path / "model.glb")]) == 0
    assert requests[0].full_url == f"{meshy.API}/image-to-3d"
    assert json.loads(requests[0].data) == {
        "image_url": "data:image/png;base64,aW1hZ2UgZGF0YQ==",
        "ai_model": "latest",
        "should_texture": False,
        "target_formats": ["glb"],
    }


def test_download_uses_existing_task_and_preserves_file_on_truncation(http, tmp_path, capsys):
    requests, responses = http
    responses.extend([SUCCESS, GLB[:-1]])
    out = tmp_path / "model.glb"
    out.write_bytes(GLB)

    assert meshy.main(["download", "task-123", "--out", str(out)]) == 1
    assert [(req.get_method(), req.full_url) for req in requests] == [
        ("GET", f"{meshy.API}/tasks/task-123"),
        ("GET", FILE_URL),
    ]
    assert list(tmp_path.iterdir()) == [out]
    assert out.read_bytes() == GLB
    assert "incomplete or corrupt" in capsys.readouterr().err


@pytest.mark.parametrize("status", ["FAILED", "CANCELED"])
def test_unsuccessful_task_does_not_download(http, tmp_path, capsys, status):
    requests, responses = http
    responses.extend([{"id": "task-123", "status": "PENDING"}, {"status": status}])
    out = tmp_path / "model.glb"

    assert meshy.main(["text", "--prompt", "Test prop", "--out", str(out)]) == 1
    assert [req.get_method() for req in requests] == ["POST", "GET"]
    assert not out.exists()
    assert f"Meshy task {status}" in capsys.readouterr().err


@pytest.mark.parametrize(
    "error, expected",
    [
        (URLError("untrusted detail"), "Could not read the Meshy API response."),
        (HTTPError(meshy.API, 402, "untrusted detail", None, None), "Meshy API HTTP 402."),
    ],
)
def test_create_errors_do_not_retry_or_print_raw_details(http, tmp_path, capsys, error, expected):
    requests, responses = http
    responses.append(error)

    assert meshy.main(["text", "--prompt", "Test prop", "--out", str(tmp_path / "model.glb")]) == 1
    assert [req.get_method() for req in requests] == ["POST"]
    stderr = capsys.readouterr().err
    assert expected in stderr
    assert "before submitting again" in stderr
    assert "untrusted detail" not in stderr


def test_missing_key_never_sends_request(http, monkeypatch, tmp_path, capsys):
    requests, _ = http
    monkeypatch.delenv("MESHY_API_KEY")
    monkeypatch.setenv("TRIPO_API_KEY", "unrelated-test-key")

    with pytest.raises(SystemExit):
        meshy.main(["text", "--prompt", "Test prop", "--out", str(tmp_path / "model.glb")])

    assert not requests
    assert "Set MESHY_API_KEY in the environment" in capsys.readouterr().err

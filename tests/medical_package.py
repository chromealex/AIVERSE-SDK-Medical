"""Smoke-test a locally built Medical SDK archive without a live Studio or patient files."""
import contextlib
import ctypes
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/medical-sdk"))
import package


def exercise_module(module, project):
    callback = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_int, ctypes.c_char_p)
    entry = ctypes.CDLL(str(module)).aiverseMedicalV1
    entry.argtypes = [ctypes.c_char_p] * 3 + [ctypes.c_void_p, callback]
    entry.restype = None

    def invoke(name, data):
        replies = []
        receive = callback(lambda _, code, text: replies.append((code, text)))
        entry(name.encode(), os.fsencode(project), json.dumps(data).encode(), None, receive)
        assert len(replies) == 1 and replies[0][0] == 0, name
        return json.loads(replies[0][1])

    assert {op["name"] for op in invoke("", {})} == {"anatomy_atlas_preview", "medical_viewer_preview"}
    hospital = invoke("anatomy_atlas_preview", {"hospital": {}, "compact": True})["route"]
    assert hospital["reachable"] and hospital["ticks"] == 20
    viewer = invoke("medical_viewer_preview", {"side": 40, "steps": 32, "cursor": [12, -6, 1]})
    assert viewer["value"] == 166 and len(viewer["views"]) == 4


def check(archive):
    with zipfile.ZipFile(archive) as source:
        for name in source.namelist():
            package.check_portable(source.read(name), name)
        assert b"## Human Creator" in source.read("medical-sdk/NOTICE.md")
    with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"AIVERSE_STUDIO_PLUGIN_HOME": tmp}):
        target = Path(tmp) / package.ID
        assert not target.exists()
        with contextlib.redirect_stdout(io.StringIO()):
            package.install(archive)
            info = package.check(target)
            assert info["version"] == package.VERSION
            package.install(archive)
            # Exercise the supported upgrade path with a synthetic older installation.
            (target / "plugin.json").write_text(json.dumps({**info, "version": "1.5.3"}))
            package.install(archive, expected_version=info["version"], replace_version="1.5.3")
            assert package.check(target) == info
            project = Path(tmp) / "synthetic"
            project.mkdir()
            exercise_module(target / "medical.module", project)
            package.remove()
            assert not target.exists()
    print("PASS archive privacy, install, upgrade, native synthetic hospital and viewer, removal")


if __name__ == "__main__":
    check(Path(sys.argv[1]))

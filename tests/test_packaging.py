"""Check the files HACS needs and the upstream source boundary."""

import hashlib
import json
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components/govee_light_local"


def test_hacs_metadata_and_single_integration():
    assert [p.name for p in (ROOT / "custom_components").iterdir() if p.is_dir()] == ["govee_light_local"]
    hacs = json.loads((ROOT / "hacs.json").read_text())
    assert hacs["name"]
    manifest = json.loads((COMPONENT / "manifest.json").read_text())
    for field in ["domain", "documentation", "issue_tracker", "codeowners", "name", "version"]:
        assert manifest[field]
    assert manifest["domain"] == "govee_light_local"
    assert manifest["requirements"] == ["govee-local-api==3.3.1"]
    assert (COMPONENT / "catalogues/H80D1.json").is_file()
    for name, size in [("icon.png", 256), ("icon@2x.png", 512)]:
        data = (COMPONENT / "brand" / name).read_bytes()
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        assert struct.unpack(">II", data[16:24]) == (size, size)


def test_only_intended_upstream_files_have_changed():
    baseline = json.loads((COMPONENT / "BASELINE.json").read_text())
    changed = {name for name, digest in baseline["upstream_sha256"].items()
               if hashlib.sha256((COMPONENT / name).read_bytes()).hexdigest() != digest}
    assert changed == {"manifest.json", "coordinator.py", "light.py"}

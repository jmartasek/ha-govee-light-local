"""Protocol vectors and offline catalogue/CLI checks."""

import asyncio
import base64
from dataclasses import replace
import json
from pathlib import Path
import sys
from unittest.mock import AsyncMock, Mock

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

# Initialise Core's voluptuous compatibility layer before custom components.
from homeassistant.core import HomeAssistant

from custom_components.govee_light_local.catalogue import find_effect, load_catalogue, parse_catalogue
from govee_local_api.message import SceneCodeMessage

from control import DEFAULT_CATALOGUE, main, query

FOREST = "AyYAAQAKAgH/GQG0CgoCyBQF//8AAP//////AP//lP8AFAGWAAAAACMAAg8FAgH/FAH7AAAB+goEBP8AtP8AR///4/8AAAAAAAAAABoAAAABAgH/BQHIFBQC7hQBAP8AAAAAAAAAAA=="
FOREST_HEX = """
a3 00 01 07 02 03 26 00 01 00 0a 02 01 ff 19 01 b4 0a 0a d9
a3 01 02 c8 14 05 ff ff 00 00 ff ff ff ff ff 00 ff ff 94 12
a3 02 ff 00 14 01 96 00 00 00 00 23 00 02 0f 05 02 01 ff 0a
a3 03 14 01 fb 00 00 01 fa 0a 04 04 ff 00 b4 ff 00 47 ff b3
a3 04 ff e3 ff 00 00 00 00 00 00 00 00 1a 00 00 00 01 02 5d
a3 05 01 ff 05 01 c8 14 14 02 ee 14 01 00 ff 00 00 00 00 92
a3 ff 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 5c
33 05 04 d4 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 e6
"""


def test_forest_matches_independent_govee2mqtt_golden_vector():
    message = SceneCodeMessage(212, base64.b64decode(FOREST))
    frames = [base64.b64decode(x) for x in message.data["command"]]
    assert b"".join(frames) == bytes.fromhex(FOREST_HEX)


def test_full_catalogue_packets_and_selected_overrides():
    effects = load_catalogue(DEFAULT_CATALOGUE)
    assert len(effects) == 89
    assert sum(e.model_override for e in effects) == 10
    assert sum(bool(e.parameter) for e in effects) == 86
    christmas = find_effect(effects, "christmas tree")
    assert christmas.parameter_id == 39102
    assert len(christmas.parameter) == 63
    for effect in effects:
        assert effect.eligible
        frames = [base64.b64decode(x) for x in SceneCodeMessage(effect.scene_code, effect.parameter).data["command"]]
        for frame in frames:
            assert len(frame) == 20
            checksum = 0
            for byte in frame:
                checksum ^= byte
            assert checksum == 0
        assert frames[-1][:5] == b"\x33\x05\x04" + effect.scene_code.to_bytes(2, "little")
        if effect.parameter:
            assert frames[0][3] == len(frames) - 1
            parameter_frames = frames[:-1]
            rebuilt = parameter_frames[0][5:19] + b"".join(f[2:19] for f in parameter_frames[1:])
            assert rebuilt[:len(effect.parameter)] == effect.parameter
            assert parameter_frames[-1][1] == 255


def test_three_firmware_scenes_and_bundled_snapshot():
    effects = load_catalogue(DEFAULT_CATALOGUE)
    assert [(e.name, e.scene_code) for e in effects if not e.parameter] == [
        ("Rainbow", 22), ("Meteor shower", 38), ("Star", 39)]
    assert DEFAULT_CATALOGUE.read_bytes() == (ROOT / "custom_components/govee_light_local/catalogues/H80D1.json").read_bytes()


def test_rules_and_unknown_commands_are_withheld():
    effect = load_catalogue(DEFAULT_CATALOGUE)[0]
    for changed in [replace(effect, restrictions={"minSoftVersion": "99.00.00"}),
                    replace(effect, command_version=99)]:
        assert not changed.eligible
        with pytest.raises(ValueError):
            find_effect([changed], changed.name)


def test_corrupt_parameter_is_rejected():
    response = json.loads(DEFAULT_CATALOGUE.read_text())
    response["data"]["categories"][0]["scenes"][0]["lightEffects"][0]["scenceParam"] = "%%%"
    with pytest.raises(ValueError):
        parse_catalogue(response)


def test_dry_run_does_not_discover_or_send(monkeypatch):
    import control
    monkeypatch.setattr(sys, "argv", ["control.py", "--dry-run", "effect", "Christmas Tree"])
    monkeypatch.setattr(control, "query", Mock(side_effect=AssertionError("network discovery")))
    monkeypatch.setattr(control, "send", Mock(side_effect=AssertionError("network send")))
    main()


def test_listener_does_not_share_occupied_port(monkeypatch):
    import control
    sock = Mock()
    sock.__enter__ = Mock(return_value=sock)
    sock.__exit__ = Mock(return_value=False)
    sock.bind.side_effect = OSError("address already in use")
    monkeypatch.setattr(control.socket, "socket", Mock(return_value=sock))
    with pytest.raises(OSError):
        query(None, 1, "0.0.0.0")
    sock.setsockopt.assert_not_called()
    sock.sendto.assert_not_called()

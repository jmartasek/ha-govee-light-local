"""Check native light behaviour using actual release-pinned integration classes."""

import asyncio
from pathlib import Path
import sys
from unittest.mock import AsyncMock, Mock

import pytest

from homeassistant.core import HomeAssistant  # initialise Core's compatibility layer
from homeassistant.exceptions import HomeAssistantError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from custom_components.govee_light_local.coordinator import GoveeLocalApiCoordinator
from custom_components.govee_light_local.light import GoveeLight
from custom_components.govee_light_local.scene_catalogue import load_effects
from govee_local_api import GoveeDevice
from govee_local_api.light_capabilities import GOVEE_LIGHT_CAPABILITIES


def native_light(sku="H80D1", catalogues=None):
    coordinator = object.__new__(GoveeLocalApiCoordinator)
    coordinator._effect_catalogues = load_effects() if catalogues is None else catalogues
    device = GoveeDevice(Mock(), "192.0.2.1", "existing-fingerprint", sku,
                         GOVEE_LIGHT_CAPABILITIES[sku])
    device._brightness = 100
    device._rgb_color = (3, 57, 255)
    device._is_on = True
    device.set_scene_code = AsyncMock()
    device.set_scene = AsyncMock()
    device.set_brightness = AsyncMock()
    device.set_rgb_color = AsyncMock()
    device.turn_on = AsyncMock()
    light = GoveeLight(coordinator, device)
    light.async_write_ha_state = Mock()
    return light, device


def test_existing_light_gets_full_list_without_identity_or_alias_changes():
    light, _ = native_light()
    assert light.unique_id == "existing-fingerprint"
    assert light.device_info["identifiers"] == {("govee_light_local", "existing-fingerprint")}
    assert len(light.effect_list) == 90  # 89 effects plus the stock "none" option
    assert light.effect_list[:4] == ["none", "rainbow", "meteor_shower", "star"]
    assert "Christmas Tree" in light.effect_list
    assert "Rainbow" not in light.effect_list  # retain the existing automation spelling


def test_native_turn_on_routes_parameters_and_brightness():
    async def run():
        light, device = native_light()
        await light.async_turn_on(effect="Christmas Tree", brightness=192)
        device.set_brightness.assert_awaited_once_with(75)
        code, parameter = device.set_scene_code.await_args.args
        assert code == 18552
        assert len(parameter) == 63  # H80D1 override, not generic app parameter
        device.set_scene.assert_not_awaited()
        assert light.effect == "Christmas Tree"
    asyncio.run(run())


def test_original_effect_and_none_restore_colour_still_work():
    async def run():
        light, device = native_light()
        await light.async_turn_on(effect="rainbow")
        device.set_scene_code.assert_awaited_once_with(22, b"")
        await light.async_turn_on(effect="none")
        device.set_rgb_color.assert_awaited_once_with(3, 57, 255)
        device.set_brightness.assert_awaited_once_with(100)
        assert light.effect is None
    asyncio.run(run())


def test_failed_send_does_not_claim_requested_effect():
    async def run():
        light, device = native_light()
        light._attr_effect = "rainbow"
        device.set_scene_code.side_effect = HomeAssistantError("send failed")
        with pytest.raises(HomeAssistantError):
            await light.async_turn_on(effect="Fall")
        assert light.effect == "rainbow"
    asyncio.run(run())


def test_other_models_and_missing_catalogue_keep_stock_behaviour():
    async def run():
        other, device = native_light("H6076")
        assert "Christmas Tree" not in (other.effect_list or [])
        assert other.coordinator.scene_names(device) == list(device.capabilities.scenes)
        light, device = native_light(catalogues={})
        assert light.effect_list == ["none", "rainbow", "meteor_shower", "star"]
        await light.async_turn_on(effect="rainbow")
        device.set_scene.assert_awaited_once_with("rainbow")
        device.set_scene_code.assert_not_awaited()
    asyncio.run(run())


def test_invalid_cache_falls_back_without_network(monkeypatch):
    from custom_components.govee_light_local import scene_catalogue
    monkeypatch.setattr(scene_catalogue, "load_catalogue", Mock(side_effect=ValueError("invalid data")))
    assert scene_catalogue.load_effects() == {}

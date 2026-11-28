"""Offline parameterised scene extension; no cloud fetch or extra transport."""

import logging
from pathlib import Path

from govee_local_api import GoveeDevice

from .catalogue import Effect, load_catalogue

_LOGGER = logging.getLogger(__name__)


def load_effects() -> dict[str, list[Effect]]:
    """Load only reviewed model snapshots, falling back to stock scenes on errors."""
    try:
        return {"H80D1": [effect for effect in load_catalogue(
            Path(__file__).parent / "catalogues/H80D1.json"
        ) if effect.eligible]}
    except (OSError, ValueError, KeyError, TypeError):
        _LOGGER.exception("Cannot load H80D1 catalogue; retaining original firmware scenes")
        return {}


def device_effects(device: GoveeDevice, catalogues: dict[str, list[Effect]]) -> dict[str, Effect]:
    """Keep existing firmware effect names as aliases, preserving automations."""
    firmware = device.capabilities.scenes if device.capabilities else {}
    result = {}
    for effect in catalogues.get(device.sku, []):
        alias = effect.name.casefold().replace(" ", "_")
        # Retain rainbow/meteor_shower/star exactly, without duplicate labels.
        if (effect.scene_type == 0 and not effect.parameter and alias in firmware
                and int.from_bytes(firmware[alias], "little") == effect.scene_code):
            result[alias] = effect
        else:
            result[effect.name] = effect
    return result

"""Offline Govee app catalogue parsing, shared with the standalone utility."""

import base64
from collections import Counter
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class Effect:
    name: str
    category: str
    scene_code: int
    parameter: bytes
    parameter_id: int
    scene_type: int
    command_version: int
    model_override: bool
    restrictions: dict
    speed_info: dict

    @property
    def eligible(self) -> bool:
        """Unrestricted in the snapshot; not a hardware compatibility guarantee."""
        return not any(self.restrictions.values()) and self.command_version in (0, 1)


def parse_catalogue(response: dict, sku: str = "H80D1") -> list[Effect]:
    if response.get("status") != 200:
        raise ValueError("Catalogue does not contain a successful Govee response")
    effects = []
    for category in response["data"]["categories"]:
        for scene in category["scenes"]:
            variants = scene["lightEffects"]
            for index, original in enumerate(variants, 1):
                overrides = [x for x in original.get("specialEffect", [])
                             if sku in x.get("supportSku", [])]
                if len(overrides) > 1:
                    raise ValueError(f"Ambiguous model overrides: {scene['sceneName']}")
                entry = {**original, **(overrides[0] if overrides else {})}
                name = scene["sceneName"]
                if len(variants) > 1:
                    name += f" / {entry.get('scenceName') or index}"
                code = entry["sceneCode"]
                if type(code) is not int or not 0 <= code <= 65535:
                    raise ValueError(f"Invalid scene code for {name}")
                effects.append(Effect(
                    name=name, category=category["categoryName"], scene_code=code,
                    parameter=base64.b64decode(entry.get("scenceParam") or "", validate=True),
                    parameter_id=entry["scenceParamId"], scene_type=entry["sceneType"],
                    command_version=entry.get("cmdVersion", 0), model_override=bool(overrides),
                    restrictions={**scene.get("rule", {}), "effect_rules": entry.get("rules", [])},
                    speed_info=entry.get("speedInfo", {}),
                ))
    counts = Counter(x.name.casefold() for x in effects)
    # Never silently select the first identically named effect.
    for i, effect in enumerate(effects):
        if counts[effect.name.casefold()] > 1:
            from dataclasses import replace
            effects[i] = replace(effect, name=f"{effect.category} / {effect.name} [{effect.parameter_id}]")
    if len({x.name.casefold() for x in effects}) != len(effects):
        raise ValueError("Catalogue still contains ambiguous effect names")
    if not effects:
        raise ValueError("Empty catalogue")
    return effects


def load_catalogue(path: str | Path) -> list[Effect]:
    return parse_catalogue(json.loads(Path(path).read_text()))


def find_effect(effects: list[Effect], name: str) -> Effect:
    matches = [effect for effect in effects if effect.name.casefold() == name.casefold()]
    if len(matches) != 1:
        raise ValueError(f"Unknown or ambiguous effect: {name}")
    effect = matches[0]
    if not effect.eligible:
        raise ValueError(f"Effect has unverified compatibility rules: {name}")
    return effect

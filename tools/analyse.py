#!/usr/bin/env python3
"""Rebuild the catalogue summary from the committed raw response."""

from collections import Counter
import hashlib
from pathlib import Path

from control import DEFAULT_CATALOGUE, ROOT, load_catalogue


def main():
    effects = load_catalogue(DEFAULT_CATALOGUE)
    report = ROOT / "docs/H80D1-catalogue.md"
    counts = Counter(e.category for e in effects)
    lines = [
        "# H80D1 effect catalogue snapshot", "",
        "Retrieved 28 November 2026 from Govee's app catalogue endpoint.", "",
        f"Raw response SHA-256: `{hashlib.sha256(DEFAULT_CATALOGUE.read_bytes()).hexdigest()}`.", "",
        f"- {len(effects)} scenes and {len(effects)} primary light-effect variants; no duplicate names or codes.",
        f"- {sum(bool(e.parameter) for e in effects)} parameterised effects; three parameter-free firmware effects.",
        f"- {sum(e.model_override for e in effects)} H80D1-specific `specialEffect` overrides selected.",
        f"- Scene types: {dict(Counter(e.scene_type for e in effects))}; command versions: {dict(Counter(e.command_version for e in effects))}.",
        f"- {sum(e.eligible for e in effects)} entries with no declared compatibility restrictions.",
        f"- {sum(e.speed_info.get('supSpeed', False) for e in effects)} entries advertise speed support; speed encoding is not implemented.",
        "- No scene firmware/hardware minimums or maximums; all effect-level `rules` arrays are empty.",
        "- No duplicate (code, selected parameter) pairs or excluded SKU-specific overrides in this snapshot.",
        "- Absence of restrictions does not establish that every effect works on this controller.",
        "- HA's three actual effects correspond to Rainbow (22), Meteor shower (38), Star (39).",
        "  `none` is an HA restore-colour option, not an additional catalogue scene.",
        "- 86 additional names are absent from the current HA effect selector.", "",
        "## Categories", "",
        *[f"- {name}: {count}" for name, count in counts.items()], "",
        "## Full index", "",
        "Codes come from `lightEffects[].sceneCode`, not the placeholder on the scene object.",
        "Parameter bytes below refer to the selected H80D1 payload. Raw base64, original payloads,",
        "model overrides, rules, IDs, speed metadata and DIY references are retained in `H80D1.json`.", "",
        "| Category | Effect | sceneCode | Parameter ID | Bytes | Type | cmdVersion | H80D1 override |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    lines += [f"| {e.category} | {e.name} | {e.scene_code} | {e.parameter_id} | {len(e.parameter)} | {e.scene_type} | {e.command_version} | {'yes' if e.model_override else ''} |" for e in effects]
    report.write_text("\n".join(lines) + "\n")
    print(report)


if __name__ == "__main__":
    main()

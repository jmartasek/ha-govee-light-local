# Development and validation

The official Core integration is copied from tag **2026.11.3**, not a moving
development branch. `BASELINE.json` records SHA-256 hashes of original files.
The library requirement remains **govee-local-api 3.3.1**; no library fork or
production package edits are required.

Only these upstream Python files have changed:

- `coordinator.py`: load the local catalogue once through HA's executor, expose
  merged scene names and dispatch code/parameter scenes via `set_scene_code()`.
- `light.py`: obtain the scene list from the coordinator and record the effect
  after the send call succeeds.

New `catalogue.py` and `scene_catalogue.py` modules parse the reviewed snapshot,
select H80D1 payload overrides and retain firmware aliases. The manifest adds a
custom component version and project links/maintainer. The existing integration
domain and discovery/network lifecycle are unchanged. Only English and Czech
translations are included.

## Run tests

Use Python >=3.14.2 for this exact Core release, in an isolated environment:

```sh
python3.14 -m venv .venv
.venv/bin/pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
```

Tests check the independent govee2mqtt Forest golden vector, all catalogue
frame checksums/parameter reconstruction, H80D1 payload overrides, firmware
aliases, native effect and brightness routing, identifier preservation,
colour restoration, failed sends, fallback and basic HACS packaging metadata.
Network device calls are substituted. No production HA instance is restarted
by the tests, and no second Govee controller is started.

These tests establish encoding and local class behaviour. They do not establish
that every catalogue animation runs visibly, that HACS has been exercised on a
live instance, or that effects survive mains power cycles.

## Updating the Core baseline

Compare the new official integration against the hashes/source recorded in
`BASELINE.json`, copy the new baseline, reapply the narrow catalogue changes,
update the Core/library test pins and metadata, then rerun tests. Verify a real
HA setup and the original light's entity/device identity before publishing a
release for a new Core series.

## Updating the catalogue

The explicit `tools/control.py fetch` command retrieves the H80D1 response with
the app headers used by existing protocol implementations, without an account
or API key. It validates the response and backs up an existing snapshot before
replacing it. Review effect rules and H80D1 `specialEffect` overrides before
committing new data. Then run `tools/analyse.py` and the tests.

## References

- [Core integration baseline](https://github.com/home-assistant/core/tree/2026.11.3/homeassistant/components/govee_light_local)
- [Released library](https://pypi.org/project/govee-local-api/3.3.1/)
- [Parameter encoder PR 369](https://github.com/Galorhallen/govee-local-api/pull/369)
- [Model catalogue discussion 370](https://github.com/Galorhallen/govee-local-api/issues/370)
- [govee2mqtt encoder and reference vector](https://github.com/wez/govee2mqtt/blob/main/src/ble.rs)
- [App catalogue endpoint/schema](https://github.com/wez/govee2mqtt/blob/main/src/undoc_api.rs)

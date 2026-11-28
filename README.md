# Govee lights local — Extended effects

A small extension of Home Assistant's official `govee_light_local` integration,
adding the cached **H80D1 RGBIC Outdoor Icicle Lights** preset catalogue to the
existing light entity's standard effect selector.

Built from **Home Assistant Core 2026.11.3**, using the released
**govee-local-api 3.3.1**. This is a custom override, not an official Home Assistant
release. Other models retain their existing behaviour.

- 89 H80D1 effects plus the original `none` option.
- 86 parameterised effects beyond the three firmware-only scenes.
- Preserves the existing `rainbow`, `meteor_shower` and `star` names.
- Applies ten H80D1-specific catalogue payload overrides.
- Retains the original integration domain, light unique IDs, device identifiers
  and single LAN controller. No new companion entities or services.
- Fully local runtime: no Govee account, API key, MQTT bridge or extra container.

## Install through HACS

1. Back up Home Assistant. If you already have a custom
   `/config/custom_components/govee_light_local` directory, save a copy outside
   `custom_components` before replacing it.
2. In HACS, open **Custom repositories** and add:
   `https://github.com/jmartasek/ha-govee-light-local`, category **Integration**.
3. Download **Govee lights local - Extended effects**, then restart Home Assistant.
4. If the official integration is already configured, keep that config entry.
   Do not remove/re-add the integration, device or entity. The same domain and
   identifiers are used by this override.
5. Otherwise, enable LAN control in Govee Home and add **Govee lights local**
   through Settings → Devices & services as usual.
6. On the existing H80D1 light, check that the effect selector has 90 choices
   (89 animations plus `none`). Verify animation execution visually.

HACS handles installation and updates. This repository does not need to be in
HACS's default catalogue to be installed as a custom repository. It contains no
device-specific configuration and requires no additional YAML setup.

## Native light action

Replace the example entity ID with your existing Govee light:

```yaml
action: light.turn_on
target:
  entity_id: light.govee_icicle
data:
  effect: Christmas Tree
  brightness_pct: 75
```

The original lowercase firmware aliases remain available to existing
automations. Additional effects use the catalogue names, including spaces and
capitalisation. The bundled catalogue has `Christmas Tree`, not `Christmas`.

## Compatibility and limits

The copied integration is based on Core 2026.11.3. A custom integration shadows
later built-in updates, so check compatibility before upgrading Core. HACS
installation alone does not establish compatibility with every newer release.

The 89-effect catalogue was downloaded on 28 November 2026. It has no declared
firmware restrictions; absence of a restriction is not proof that every effect
works on every H80D1 firmware. The parser withholds entries with nonempty or
unrecognised compatibility rules. Invalid/missing catalogue data falls back to
the original firmware scenes without disabling basic light control.

`effect` is optimistic tracking of the last command sent through this entity.
The LAN status response does not report the active scene. Changes from the
Govee app or another controller can leave that attribute stale.

Individual segments, arbitrary gradients/DIY definitions, speed/direction
editing and multi-controller synchronisation are not implemented. The released
H80D1 capability table declares no known controllable segment map.

Protocol vectors and native light behaviour have been tested locally with real
Core/library classes and mocked transport calls. Hardware discovery and status
were exercised, and two parameterised commands were sent, but their visible
execution was not observed. A complete HACS installation/restart and frontend
verification remain outstanding. See [validation details](docs/development.md).

## Update and rollback

Update through HACS, then restart Home Assistant to load the new Python code.
Direct edits in the installed component directory will be replaced by updates;
make lasting changes in this repository.

To return to the stock integration, remove this custom integration through
HACS, confirm `/config/custom_components/govee_light_local` is absent, and
restart Home Assistant. Keep the integration config entry and entity registry
intact. If you had a previous custom version, restore its saved directory
instead. A restart is required for either rollback route.

## Catalogue and standalone utility

- [Full catalogue index](docs/H80D1-catalogue.md)
- [Cached app response](custom_components/govee_light_local/catalogues/H80D1.json)
- [Standalone LAN utility](tools/README.md)
- [Development, tests and upstream provenance](docs/development.md)

The catalogue is bundled; no cloud refresh runs inside Home Assistant. The
standalone utility can explicitly fetch a new snapshot for review.

## Attribution

The integration is derived from Home Assistant Core's `govee_light_local`,
maintained upstream by Galorhallen and other Home Assistant contributors.
Its exact source baseline and file hashes are recorded in
[`BASELINE.json`](custom_components/govee_light_local/BASELINE.json).

Parameter encoding uses the released `govee-local-api` implementation, based on
the `govee2mqtt` scene encoder. The cached scene metadata originates from Govee's
publicly reachable app catalogue endpoint; this repository does not claim
ownership of Govee names, icons or effect data. Code is distributed under the
[Apache 2.0 licence](LICENSE.md). This project is not affiliated with Govee.

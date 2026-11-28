# Standalone H80D1 utility

This tool is optional; HACS installs only the component directory. Run the tool
on a separate LAN computer, not alongside HA Core's listener on the same host.

```sh
python3 -m venv /tmp/govee-venv
/tmp/govee-venv/bin/pip install -r tools/requirements.txt
python3 tools/control.py list
python3 tools/control.py discover
/tmp/govee-venv/bin/python tools/control.py --dry-run effect 'Christmas Tree'
```

Use your actual device address in place of the documentation address below:

```sh
python3 tools/control.py --ip 192.0.2.10 status
/tmp/govee-venv/bin/python tools/control.py --ip 192.0.2.10 effect 'Christmas Tree'
/tmp/govee-venv/bin/python tools/control.py --ip 192.0.2.10 brightness 75
/tmp/govee-venv/bin/python tools/control.py --ip 192.0.2.10 power on
/tmp/govee-venv/bin/python tools/control.py --ip 192.0.2.10 effect rainbow
```

Effect selection is case-insensitive in the CLI and leaves power/brightness
unchanged. `rgb R G B` can restore a known solid colour. Without `--ip`, writes
discover and require exactly one H80D1. `--dry-run` never sends a device command
or starts discovery. An explicit cached catalogue path can be passed with
`--catalogue` before the subcommand.

Discovery uses multicast UDP 239.255.255.250:4001; device commands use UDP 4003.
Read commands require exclusive local UDP 4002 without socket reuse. Writes
with `--ip` use an ephemeral socket and need no receiving listener. An occupied
4002 port causes the read command to fail rather than share another listener.

To refresh the cached catalogue explicitly using the internet:

```sh
python3 tools/control.py fetch
python3 tools/analyse.py
```

Review any changes before committing/deploying. No cloud operation happens
automatically during normal control. No Govee account or API key is required.
The LAN status reply does not acknowledge the active effect: confirm animations
visually and record any firmware-specific failures.

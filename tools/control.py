#!/usr/bin/env python3
"""H80D1 local control. No background controller or listener for writes."""

import argparse
import importlib.metadata
import ipaddress
import json
from pathlib import Path
import socket
import sys
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "custom_components/govee_light_local"))
from catalogue import find_effect, load_catalogue, parse_catalogue  # noqa: E402

DEFAULT_CATALOGUE = ROOT / "custom_components/govee_light_local/catalogues/H80D1.json"
URL = "https://app2.govee.com/appsku/v1/light-effect-libraries?sku=H80D1"


def library_messages():
    try:
        from govee_local_api import message
        if not hasattr(message, "SceneCodeMessage"):
            raise ImportError("SceneCodeMessage is missing")
        return message
    except ImportError as err:
        raise ValueError("Install govee-local-api==3.3.1 in an isolated virtualenv") from err


def send(ip: str, messages: list[dict]) -> None:
    ipaddress.IPv4Address(ip)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        # The controller replies on 4002; writes need no receiving socket.
        for index, message in enumerate(messages):
            data = json.dumps(message, separators=(",", ":")).encode()
            if len(data) > 65507:
                raise ValueError("Command exceeds UDP payload limit")
            sock.sendto(data, (ip, 4003))
            if index + 1 < len(messages):
                time.sleep(0.15)


def query(ip: str | None, timeout: float, bind: str) -> list[dict]:
    """Read scan/status replies; refuse to share another process's 4002 socket."""
    if ip:
        ipaddress.IPv4Address(ip)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((bind, 4002))  # deliberately no SO_REUSEADDR / SO_REUSEPORT
        command = "devStatus" if ip else "scan"
        data = {} if ip else {"account_topic": "reserve"}
        sock.sendto(json.dumps({"msg": {"cmd": command, "data": data}}).encode(),
                    (ip or "239.255.255.250", 4003 if ip else 4001))
        deadline = time.monotonic() + timeout
        found = {}
        while time.monotonic() < deadline:
            sock.settimeout(max(0.01, deadline - time.monotonic()))
            try:
                raw, peer = sock.recvfrom(65535)
            except socket.timeout:
                break
            if ip and peer[0] != ip:
                continue
            try:
                payload = json.loads(raw).get("msg", {})
            except (ValueError, UnicodeDecodeError):
                continue
            if payload.get("cmd") != command:
                continue
            if not ip and payload.get("data", {}).get("sku") != "H80D1":
                continue
            found[peer[0]] = {"source_ip": peer[0], **payload}
        return list(found.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalogue", type=Path, default=DEFAULT_CATALOGUE)
    parser.add_argument("--ip", help="Device IPv4 address; discover first if omitted")
    parser.add_argument("--dry-run", action="store_true", help="Print commands without network writes")
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ("discover", "status"):
        p = sub.add_parser(cmd)
        p.add_argument("--timeout", type=float, default=3)
        p.add_argument("--bind", default="0.0.0.0", help="Use only on a separate host from HA")
    sub.add_parser("fetch", help="Explicit internet refresh; never runs automatically")
    sub.add_parser("list")
    p = sub.add_parser("effect")
    p.add_argument("name")
    p = sub.add_parser("brightness")
    p.add_argument("percent", type=int, choices=range(1, 101), metavar="1..100")
    p = sub.add_parser("power")
    p.add_argument("state", choices=("on", "off"))
    p = sub.add_parser("rgb")
    p.add_argument("color", nargs=3, type=int, choices=range(256), metavar="0..255")
    args = parser.parse_args()
    if args.command == "fetch":
        request = urllib.request.Request(URL, headers={"AppVersion": "6.5.02", "User-Agent": "GoveeHome/6.5.02"})
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read(4 * 1024 * 1024 + 1)
        if len(raw) > 4 * 1024 * 1024:
            raise ValueError("Catalogue response too large")
        effects = parse_catalogue(json.loads(raw))
        args.catalogue.parent.mkdir(parents=True, exist_ok=True)
        if args.catalogue.exists():
            import shutil
            shutil.copy2(args.catalogue, args.catalogue.with_suffix(f".json.{time.time_ns()}.bak"))
        temp = args.catalogue.with_suffix(".json.tmp")
        temp.write_bytes(raw)
        temp.replace(args.catalogue)
        print(f"Cached {len(effects)} effects at {args.catalogue}")
        return
    if args.command in ("discover", "status"):
        if args.command == "status" and not args.ip:
            raise ValueError("status requires --ip")
        results = query(args.ip if args.command == "status" else None, args.timeout, args.bind)
        print(json.dumps(results, indent=2))
        if not results:
            raise ValueError("No replies; check routing/firewall/LAN control")
        return
    if args.command == "list":
        for e in load_catalogue(args.catalogue):
            print(f"{e.category}\t{e.name}\tcode={e.scene_code}\tbytes={len(e.parameter)}"
                  f"\tmodel_override={e.model_override}\teligible={e.eligible}")
        return
    message = library_messages()
    if args.command == "effect":
        e = find_effect(load_catalogue(args.catalogue), args.name)
        payload = message.SceneCodeMessage(e.scene_code, e.parameter).as_dict()
    elif args.command == "brightness":
        payload = message.BrightnessMessage(args.percent).as_dict()
    elif args.command == "power":
        payload = message.OnOffMessage(args.state == "on").as_dict()
    else:
        payload = message.ColorMessage(rgb=tuple(args.color), temperature=None).as_dict()
    if args.dry_run:
        print(json.dumps(payload, indent=2))
        return
    ip = args.ip
    if not ip:
        devices = query(None, 3, "0.0.0.0")
        if len(devices) != 1:
            raise ValueError("Expected exactly one H80D1; pass --ip explicitly")
        ip = devices[0]["source_ip"]
    send(ip, [payload])
    print(f"Sent {args.command} to {ip}; UDP delivery and visual execution are unconfirmed")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))

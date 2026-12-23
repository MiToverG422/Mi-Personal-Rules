#!/usr/bin/env python3
"""Convert source/*.list rules into all supported client rule formats."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = ROOT / "source"
RULES_DIR = ROOT / "rules"

CLASSICAL_CLIENTS = ("Loon", "Surge", "Shadowrocket", "Surfboard")
YAML_PAYLOAD_CLIENTS = ("Clash", "Mihomo", "Stash")
SINGBOX_CLIENTS = ("SingBox", "NekoBox")

QX_TYPE_MAP = {
    "DOMAIN": "HOST",
    "DOMAIN-SUFFIX": "HOST-SUFFIX",
    "DOMAIN-KEYWORD": "HOST-KEYWORD",
    "IP-CIDR": "IP-CIDR",
    "IP-CIDR6": "IP6-CIDR",
    "IP-ASN": "IP-ASN",
    "USER-AGENT": "USER-AGENT",
}


def parse_source(path: Path) -> tuple[list[str], list[tuple[str, str, list[str]]]]:
    headers: list[str] = []
    entries: list[tuple[str, str, list[str]]] = []
    seen: set[tuple[str, str]] = set()
    in_header = True

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            in_header = False
            continue
        if line.startswith("#"):
            if in_header:
                headers.append(line)
            continue
        in_header = False
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 2:
            continue
        rtype = parts[0].upper()
        value = parts[1]
        extras = [p for p in parts[2:] if p]
        key = (rtype, value)
        if key in seen:
            continue
        seen.add(key)
        entries.append((rtype, value, extras))

    return headers, entries


def detect_outbound(name: str, headers: list[str]) -> str:
    for h in headers:
        lower = h.lower()
        if lower.startswith("# outbound:"):
            val = lower.split(":", 1)[1].strip()
            if val in {"direct", "block", "proxy"}:
                return val
    lname = name.lower()
    if "direct" in lname:
        return "direct"
    if "reject" in lname or "block" in lname:
        return "block"
    return "proxy"


def format_classical(
    headers: list[str], entries: list[tuple[str, str, list[str]]]
) -> str:
    lines = list(headers)
    for rtype, value, extras in entries:
        lines.append(",".join([rtype, value, *extras]))
    return "\n".join(lines) + "\n"


def format_quantumultx(
    name: str, headers: list[str], entries: list[tuple[str, str, list[str]]]
) -> str:
    lines = list(headers)
    for rtype, value, extras in entries:
        qx_type = QX_TYPE_MAP.get(rtype)
        if not qx_type:
            continue
        row = [qx_type, value, name]
        if any(e.lower() == "no-resolve" for e in extras) and qx_type in {
            "IP-CIDR",
            "IP6-CIDR",
            "IP-ASN",
        }:
            row.append("no-resolve")
        lines.append(",".join(row))
    return "\n".join(lines) + "\n"


def format_yaml_payload(
    headers: list[str], entries: list[tuple[str, str, list[str]]]
) -> str:
    lines = list(headers)
    lines.append("payload:")
    for rtype, value, extras in entries:
        lines.append(f"  - {','.join([rtype, value, *extras])}")
    return "\n".join(lines) + "\n"


def format_egern(
    headers: list[str], entries: list[tuple[str, str, list[str]]]
) -> str:
    buckets: dict[str, list[str]] = {
        "domain_set": [],
        "domain_suffix_set": [],
        "domain_keyword_set": [],
        "ip_cidr_set": [],
        "ip_cidr6_set": [],
        "asn_set": [],
    }
    key_map = {
        "DOMAIN": "domain_set",
        "DOMAIN-SUFFIX": "domain_suffix_set",
        "DOMAIN-KEYWORD": "domain_keyword_set",
        "IP-CIDR": "ip_cidr_set",
        "IP-CIDR6": "ip_cidr6_set",
        "IP-ASN": "asn_set",
    }
    for rtype, value, _ in entries:
        target = key_map.get(rtype)
        if target:
            buckets[target].append(value)

    lines = list(headers)
    for key, values in buckets.items():
        if not values:
            continue
        lines.append(f"{key}:")
        for v in values:
            lines.append(f"  - {v}")
    return "\n".join(lines) + "\n"


def format_singbox(entries: list[tuple[str, str, list[str]]]) -> str:
    buckets: dict[str, list[str]] = {
        "domain": [],
        "domain_suffix": [],
        "domain_keyword": [],
        "ip_cidr": [],
    }
    key_map = {
        "DOMAIN": "domain",
        "DOMAIN-SUFFIX": "domain_suffix",
        "DOMAIN-KEYWORD": "domain_keyword",
        "IP-CIDR": "ip_cidr",
        "IP-CIDR6": "ip_cidr",
    }
    for rtype, value, _ in entries:
        target = key_map.get(rtype)
        if target:
            buckets[target].append(value)

    # Separate rule objects inside `rules` evaluate as logical OR in sing-box.
    rules = [{key: values} for key, values in buckets.items() if values]
    data = {
        "version": 1,
        "rules": rules,
    }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def format_v2ray(
    name: str, headers: list[str], entries: list[tuple[str, str, list[str]]]
) -> str:
    outbound = detect_outbound(name, headers)

    domains: list[str] = []
    ips: list[str] = []
    for rtype, value, _ in entries:
        if rtype == "DOMAIN":
            domains.append(f"full:{value}")
        elif rtype == "DOMAIN-SUFFIX":
            domains.append(f"domain:{value}")
        elif rtype == "DOMAIN-KEYWORD":
            # Plaintext without prefix is official V2Ray/Xray substring matching.
            domains.append(value)
        elif rtype in {"IP-CIDR", "IP-CIDR6"}:
            ips.append(value)

    # Separate domain and ip rule objects so they match as OR instead of AND.
    rules: list[dict[str, object]] = []
    if domains:
        rules.append(
            {
                "type": "field",
                "domain": domains,
                "outboundTag": outbound,
            }
        )
    if ips:
        rules.append(
            {
                "type": "field",
                "ip": ips,
                "outboundTag": outbound,
            }
        )
    return json.dumps(rules, ensure_ascii=False, indent=2) + "\n"


def write_utf8(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def build_all() -> int:
    count = 0
    for src in sorted(SOURCE_DIR.rglob("*.list")):
        rel_dir = src.parent.relative_to(SOURCE_DIR)
        name = src.stem
        headers, entries = parse_source(src)

        classical = format_classical(headers, entries)
        for client in CLASSICAL_CLIENTS:
            write_utf8(RULES_DIR / client / rel_dir / f"{name}.list", classical)

        qx = format_quantumultx(name, headers, entries)
        write_utf8(RULES_DIR / "QuantumultX" / rel_dir / f"{name}.list", qx)

        yaml_payload = format_yaml_payload(headers, entries)
        for client in YAML_PAYLOAD_CLIENTS:
            write_utf8(RULES_DIR / client / rel_dir / f"{name}.yaml", yaml_payload)

        egern = format_egern(headers, entries)
        write_utf8(RULES_DIR / "Egern" / rel_dir / f"{name}.yaml", egern)

        singbox = format_singbox(entries)
        for client in SINGBOX_CLIENTS:
            write_utf8(RULES_DIR / client / rel_dir / f"{name}.json", singbox)

        v2ray = format_v2ray(name, headers, entries)
        write_utf8(RULES_DIR / "V2Ray" / rel_dir / f"{name}.json", v2ray)

        count += 1
        print(f"Built {name} ({len(entries)} rules)")
    return count


if __name__ == "__main__":
    total = build_all()
    print(f"Done. Generated client rules for {total} source file(s).")

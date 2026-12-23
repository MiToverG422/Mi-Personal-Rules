#!/usr/bin/env python3
"""Convert source/*.list rules into all supported client rule formats."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = ROOT / "source"
RULES_DIR = ROOT / "rules"
README_PATH = ROOT / "README.md"

TABLE_START = "<!-- RULES_TABLE_START -->"
TABLE_END = "<!-- RULES_TABLE_END -->"

META_PREFIXES = ("# NAME:", "# DESC:", "# OUTBOUND:")

CLASSICAL_CLIENTS = ("Loon", "Surge", "Shadowrocket", "Surfboard")
YAML_PAYLOAD_CLIENTS = ("Clash", "Mihomo", "Stash")
SINGBOX_CLIENTS = ("SingBox", "NekoBox")

VALID_RULE_TYPES = {
    "DOMAIN",
    "DOMAIN-SUFFIX",
    "DOMAIN-KEYWORD",
    "DOMAIN-WILDCARD",
    "DOMAIN-REGEX",
    "IP-CIDR",
    "IP-CIDR6",
    "IP-ASN",
    "USER-AGENT",
    "URL-REGEX",
    "PROCESS-NAME",
}

QX_TYPE_MAP = {
    "DOMAIN": "HOST",
    "DOMAIN-SUFFIX": "HOST-SUFFIX",
    "DOMAIN-KEYWORD": "HOST-KEYWORD",
    "IP-CIDR": "IP-CIDR",
    "IP-CIDR6": "IP6-CIDR",
    "IP-ASN": "IP-ASN",
    "USER-AGENT": "USER-AGENT",
}


class RuleEntry(NamedTuple):
    rtype: str
    value: str
    extras: list[str]
    comments: list[str]


def parse_source(path: Path) -> tuple[list[str], list[RuleEntry]]:
    headers: list[str] = []
    entries: list[RuleEntry] = []
    pending_comments: list[str] = []
    seen: set[tuple[str, str]] = set()
    in_header = True

    for lineno, raw in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        line = raw.strip()
        if not line:
            in_header = False
            pending_comments.clear()
            continue
        if line.startswith("#"):
            if in_header and line.upper().startswith(META_PREFIXES):
                headers.append(line)
            else:
                in_header = False
                pending_comments.append(line)
            continue
        in_header = False
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 2 or not parts[0] or not parts[1]:
            raise ValueError(f"{path.name}:{lineno}: invalid rule syntax: {raw!r}")
        rtype = parts[0].upper()
        if rtype not in VALID_RULE_TYPES:
            raise ValueError(
                f"{path.name}:{lineno}: unsupported rule type {rtype!r}"
            )
        value = parts[1]
        extras = [p for p in parts[2:] if p]
        if rtype.startswith("DOMAIN") and extras:
            raise ValueError(
                f"{path.name}:{lineno}: unexpected extra field(s) {extras!r} "
                f"(do not put policy names inside source/*.list)"
            )
        if rtype.startswith("IP-") and any(
            e.lower() != "no-resolve" for e in extras
        ):
            raise ValueError(
                f"{path.name}:{lineno}: unexpected IP extra field(s) {extras!r}"
            )
        key = (rtype, value)
        comments = pending_comments
        pending_comments = []
        if key in seen:
            continue
        seen.add(key)
        entries.append(RuleEntry(rtype, value, extras, comments))

    return headers, entries


def extract_meta(name: str, headers: list[str]) -> tuple[str, str]:
    desc = ""
    outbound = ""
    for h in headers:
        if ":" not in h:
            continue
        k, v = h.lstrip("#").split(":", 1)
        key = k.strip().lower()
        val = v.strip()
        if key == "desc":
            desc = val
        elif key == "outbound" and val.lower() in {"direct", "block", "proxy"}:
            outbound = val.lower()

    if not outbound:
        lname = name.lower()
        if "direct" in lname:
            outbound = "direct"
        elif "reject" in lname or "block" in lname:
            outbound = "block"
        else:
            outbound = "proxy"

    return desc, outbound


def format_classical(headers: list[str], entries: list[RuleEntry]) -> str:
    lines = list(headers)
    if headers and entries:
        lines.append("")
    for e in entries:
        lines.extend(e.comments)
        lines.append(",".join([e.rtype, e.value, *e.extras]))
    return "\n".join(lines) + "\n"


def format_quantumultx(
    name: str, headers: list[str], entries: list[RuleEntry]
) -> str:
    lines = list(headers)
    body: list[str] = []
    for e in entries:
        qx_type = QX_TYPE_MAP.get(e.rtype)
        if not qx_type:
            continue
        row = [qx_type, e.value, name]
        if any(x.lower() == "no-resolve" for x in e.extras) and qx_type in {
            "IP-CIDR",
            "IP6-CIDR",
            "IP-ASN",
        }:
            row.append("no-resolve")
        body.extend(e.comments)
        body.append(",".join(row))
    if headers and body:
        lines.append("")
    lines.extend(body)
    return "\n".join(lines) + "\n"


def format_yaml_payload(headers: list[str], entries: list[RuleEntry]) -> str:
    lines = list(headers)
    lines.append("payload:")
    for e in entries:
        for c in e.comments:
            lines.append(f"  {c}")
        lines.append(f"  - {','.join([e.rtype, e.value, *e.extras])}")
    return "\n".join(lines) + "\n"


def format_egern(headers: list[str], entries: list[RuleEntry]) -> str:
    buckets: dict[str, list[tuple[str, list[str]]]] = {
        "domain_set": [],
        "domain_suffix_set": [],
        "domain_keyword_set": [],
        "domain_wildcard_set": [],
        "domain_regex_set": [],
        "ip_cidr_set": [],
        "ip_cidr6_set": [],
        "asn_set": [],
        "url_regex_set": [],
        "user_agent_set": [],
    }
    key_map = {
        "DOMAIN": "domain_set",
        "DOMAIN-SUFFIX": "domain_suffix_set",
        "DOMAIN-KEYWORD": "domain_keyword_set",
        "DOMAIN-WILDCARD": "domain_wildcard_set",
        "DOMAIN-REGEX": "domain_regex_set",
        "IP-CIDR": "ip_cidr_set",
        "IP-CIDR6": "ip_cidr6_set",
        "IP-ASN": "asn_set",
        "URL-REGEX": "url_regex_set",
        "USER-AGENT": "user_agent_set",
    }
    for e in entries:
        target = key_map.get(e.rtype)
        if target:
            buckets[target].append((e.value, e.comments))

    lines = list(headers)
    for key, values in buckets.items():
        if not values:
            continue
        lines.append(f"{key}:")
        for v, comments in values:
            for c in comments:
                lines.append(f"  {c}")
            lines.append(f"  - {v}")
    return "\n".join(lines) + "\n"


def format_singbox(entries: list[RuleEntry]) -> str:
    buckets: dict[str, list[str]] = {
        "domain": [],
        "domain_suffix": [],
        "domain_keyword": [],
        "domain_regex": [],
        "ip_cidr": [],
        "process_name": [],
    }
    key_map = {
        "DOMAIN": "domain",
        "DOMAIN-SUFFIX": "domain_suffix",
        "DOMAIN-KEYWORD": "domain_keyword",
        "DOMAIN-REGEX": "domain_regex",
        "IP-CIDR": "ip_cidr",
        "IP-CIDR6": "ip_cidr",
        "PROCESS-NAME": "process_name",
    }
    for e in entries:
        target = key_map.get(e.rtype)
        if target:
            buckets[target].append(e.value)

    # Separate rule objects inside `rules` evaluate as logical OR in sing-box.
    rules = [{key: values} for key, values in buckets.items() if values]
    data = {
        "version": 1,
        "rules": rules,
    }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def format_v2ray(outbound: str, entries: list[RuleEntry]) -> str:
    domains: list[str] = []
    ips: list[str] = []
    for e in entries:
        if e.rtype == "DOMAIN":
            domains.append(f"full:{e.value}")
        elif e.rtype == "DOMAIN-SUFFIX":
            domains.append(f"domain:{e.value}")
        elif e.rtype == "DOMAIN-KEYWORD":
            # Plaintext without prefix is official V2Ray/Xray substring matching.
            domains.append(e.value)
        elif e.rtype == "DOMAIN-REGEX":
            domains.append(f"regexp:{e.value}")
        elif e.rtype in {"IP-CIDR", "IP-CIDR6"}:
            ips.append(e.value)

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


def compile_srs(sing_box_bin: str, json_path: Path, srs_path: Path) -> None:
    srs_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [sing_box_bin, "rule-set", "compile", "--output", str(srs_path), str(json_path)],
        check=True,
    )


def update_readme(summary: list[tuple[str, str, str, int, str]]) -> None:
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")
    if TABLE_START not in content or TABLE_END not in content:
        return

    policy_label = {
        "direct": "`DIRECT`（直连）",
        "block": "`REJECT`（拦截）",
        "proxy": "代理 / 对应地区节点",
    }

    lines = [
        TABLE_START,
        "| 规则名 | 说明 | 推荐策略 | 条数 | 源文件 |",
        "| :--- | :--- | :--- | :---: | :--- |",
    ]
    for name, desc, outbound, count, rel_posix in summary:
        lines.append(
            f"| `{name}` | {desc or '-'} | {policy_label[outbound]} | {count} | [{name}.list](source/{rel_posix}) |"
        )
    lines.append(TABLE_END)

    before = content.split(TABLE_START, 1)[0]
    after = content.split(TABLE_END, 1)[1]
    updated = before + "\n".join(lines) + after
    write_utf8(README_PATH, updated)


def cleanup_orphans(generated: set[Path], has_sing_box: bool) -> int:
    removed = 0
    if not RULES_DIR.exists():
        return 0
    for existing in sorted(RULES_DIR.rglob("*")):
        if not existing.is_file() or existing.name == ".gitkeep":
            continue
        resolved = existing.resolve()
        if resolved in generated:
            continue
        # Keep existing .srs locally when sing-box isn't installed if its .json is still valid.
        if not has_sing_box and existing.suffix == ".srs":
            if existing.with_suffix(".json").resolve() in generated:
                continue
        existing.unlink()
        removed += 1
        print(f"Removed stale file: {existing.relative_to(ROOT)}")

    # Prune empty directories under rules/
    for d in sorted(RULES_DIR.rglob("*"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()

    return removed


def build_all(require_srs: bool = False) -> int:
    sing_box_bin = shutil.which("sing-box")
    if require_srs and not sing_box_bin:
        raise RuntimeError(
            "--require-srs was specified, but `sing-box` was not found in PATH"
        )

    generated: set[Path] = set()
    summary: list[tuple[str, str, str, int, str]] = []

    for src in sorted(SOURCE_DIR.rglob("*.list")):
        rel_dir = src.parent.relative_to(SOURCE_DIR)
        rel_posix = src.relative_to(SOURCE_DIR).as_posix()
        name = src.stem
        headers, entries = parse_source(src)
        desc, outbound = extract_meta(name, headers)

        classical = format_classical(headers, entries)
        for client in CLASSICAL_CLIENTS:
            out = RULES_DIR / client / rel_dir / f"{name}.list"
            write_utf8(out, classical)
            generated.add(out.resolve())

        qx = format_quantumultx(name, headers, entries)
        out_qx = RULES_DIR / "QuantumultX" / rel_dir / f"{name}.list"
        write_utf8(out_qx, qx)
        generated.add(out_qx.resolve())

        yaml_payload = format_yaml_payload(headers, entries)
        for client in YAML_PAYLOAD_CLIENTS:
            out = RULES_DIR / client / rel_dir / f"{name}.yaml"
            write_utf8(out, yaml_payload)
            generated.add(out.resolve())

        egern = format_egern(headers, entries)
        out_egern = RULES_DIR / "Egern" / rel_dir / f"{name}.yaml"
        write_utf8(out_egern, egern)
        generated.add(out_egern.resolve())

        singbox = format_singbox(entries)
        for client in SINGBOX_CLIENTS:
            out_json = RULES_DIR / client / rel_dir / f"{name}.json"
            write_utf8(out_json, singbox)
            generated.add(out_json.resolve())
            if sing_box_bin:
                out_srs = RULES_DIR / client / rel_dir / f"{name}.srs"
                compile_srs(sing_box_bin, out_json, out_srs)
                generated.add(out_srs.resolve())

        v2ray = format_v2ray(outbound, entries)
        out_v2ray = RULES_DIR / "V2Ray" / rel_dir / f"{name}.json"
        write_utf8(out_v2ray, v2ray)
        generated.add(out_v2ray.resolve())

        summary.append((name, desc, outbound, len(entries), rel_posix))
        print(f"Built {name} ({len(entries)} rules, outbound={outbound})")

    removed = cleanup_orphans(generated, has_sing_box=bool(sing_box_bin))
    update_readme(summary)

    if sing_box_bin:
        print(f"Compiled .srs binaries using: {sing_box_bin}")
    else:
        print("Note: `sing-box` not found locally; skipped .srs compilation (handled by GitHub Actions).")
    if removed:
        print(f"Cleaned up {removed} stale file(s).")
    return len(summary)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build cross-platform proxy rules.")
    parser.add_argument(
        "--require-srs",
        action="store_true",
        help="Fail if sing-box binary is unavailable for .srs compilation.",
    )
    args = parser.parse_args()
    total = build_all(require_srs=args.require_srs)
    print(f"Done. Generated client rules for {total} source file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

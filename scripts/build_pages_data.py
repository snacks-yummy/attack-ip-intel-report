#!/usr/bin/env python3
"""Build docs/data.json for the GitHub Pages dashboard.

Runs in GitHub Actions against the already-public dataset in data/.
Only a trimmed view of existing public fields is published; no private data is used.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS = ROOT / "data" / "stats.json"
IPS = ROOT / "data" / "ips.jsonl"
OUT = ROOT / "docs" / "data.json"


def main() -> int:
    stats = json.loads(STATS.read_text(encoding="utf-8"))
    records = []
    for line in IPS.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        records.append(
            {
                "ip": r.get("ip"),
                "tier": r.get("tier"),
                "country": r.get("country"),
                "region": r.get("region"),
                "city": r.get("city"),
                "asn": r.get("asn"),
                "asn_org": r.get("asn_org"),
                "events": r.get("attack_events_total", 0),
                "first": r.get("first_seen_utc"),
                "last": r.get("last_seen_utc"),
                "blocked": r.get("currently_permanently_blocked"),
                "counts": r.get("event_counts") or {},
            }
        )
    if len(records) != stats.get("total_ips"):
        print(
            f"WARNING: record count {len(records)} != stats.total_ips {stats.get('total_ips')}",
            flush=True,
        )
    doc = {
        "generated_at_utc": stats.get("generated_at_utc"),
        "record_count": len(records),
        "stats": stats,
        "ips": records,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes, {len(records):,} records)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

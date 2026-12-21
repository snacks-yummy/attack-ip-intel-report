# Public Attack IP Intelligence Report

[中文](README.md) | **English**

**Live dashboard (mobile-friendly):** <https://snacks-yummy.github.io/attack-ip-intel-report/> — filter by IP, country, ASN, or event type.

> A **privacy-minimized** public threat-intelligence dataset: per-IP observed attack/probe behavior, event counts, UTC time range and time points, evidence tier, country/ASN.
> **No** operator/server identifiers, domains, URLs, request content, accounts, credentials, configuration, or other sensitive information are published.

## What this is

- **Scope**: aggregate records of attacker source IPs (IPv4 + IPv6) permanently blocked by a single internet-facing deployment, plus a small number of network-level CIDR entries.
- **Not**: personal attribution, legal evidence, or a global census. An IP does not identify a natural person.
- **Evidence tiers**: `high` (honeypot interaction, WAF attack fingerprints, SSH/auth brute force, IDS exploit/web attacks, multi-signal auto-ban), `medium` (IDS reputation/scan/anomaly, TLS fingerprint anomaly, etc.), `probe_only` (unauthorized probing only), `unverified` (legacy blocks lacking original source/timestamp).

## Current data (SUMMARY)

- Generated at (UTC): `2026-12-21T03:40:15Z`
- Permanent-ban IPs: **5670** (IPv4 5642 / IPv6 28), still in blocklists: **5602**
- IPs with event logs: **3048**; legacy without event logs: **2622**
- Known observed events: **16650**, time range `2026-11-21T16:10:42Z` → `2026-12-21T03:32:02Z`
- Evidence tiers: high **146** / medium **727** / probe_only **2175** / unverified **2622**

Latest summary report: [`reports/2026-12-21-summary.en.md`](reports/2026-12-21-summary.en.md) (Chinese: [`reports/2026-12-21-summary.zh.md`](reports/2026-12-21-summary.zh.md)).

## Data files

| File | Description |
|---|---|
| [`data/ips.jsonl`](data/ips.jsonl) | Main dataset: one aggregate record per IP (JSONL) |
| [`data/ips.csv`](data/ips.csv) | Flat version for spreadsheets/SIEM (nested fields as JSON strings) |
| [`data/stats.json`](data/stats.json) | Aggregate stats, top countries/ASNs/IPs, time range |
| [`data/scanner_networks.json`](data/scanner_networks.json) | Network-level CIDR blocklist entries (not single-host attribution) |
| [`data/corrections.json`](data/corrections.json) | Public correction/removal log (privacy-minimized) |
| [`reports/2026-12-21-summary.en.md`](reports/2026-12-21-summary.en.md) | Auto-generated human-readable summary |
| [`schema/ips.schema.json`](schema/ips.schema.json) | JSON Schema (field constraints) |
| [`scripts/validate.py`](scripts/validate.py) | Data integrity/privacy baseline validator |

Field definitions: [`docs/en/DATA_DICTIONARY.md`](docs/en/DATA_DICTIONARY.md) (Chinese: [`docs/zh/DATA_DICTIONARY.md`](docs/zh/DATA_DICTIONARY.md)).

## Quick use

```bash
# High-confidence IPs only
jq -c 'select(.tier=="high") | {ip, attack_events_total, event_counts, first_seen_utc, last_seen_utc}' data/ips.jsonl

# Top 10 IPv4 by event count
jq -r 'select(.ip_version==4) | [.attack_events_total, .ip] | @tsv' data/ips.jsonl | sort -rn | head

# Timeline for one IP
jq 'select(.ip=="x.x.x.x") | .timeline_utc' data/ips.jsonl
```

## Privacy & safety design (summary)

- Published fields are limited to attacker source IP, observed behavior classes/counts/UTC times, blocklist source classes, Geo/ASN, evidence tier and notes.
- **Not included**: operator/server IPs, internal addresses, domains/hostnames, web paths or query strings, request bodies, cookies/tokens, raw user agents, raw logs, configuration, backups, or any credentials.
- Pre-publication selection: private/reserved/documentation/test addresses, CDN/proxy networks, visitor/partner networks, known-benign and operator-owned addresses.
- See [`docs/en/PRIVACY.md`](docs/en/PRIVACY.md) (Chinese: [`docs/zh/PRIVACY.md`](docs/zh/PRIVACY.md)). For false positives or privacy concerns, open an Issue.

## Limitations (read carefully)

1. **Single vantage point**: only traffic seen by one deployment, not a global complete census.
2. **Historical gaps**: some legacy blocked IPs lack original event times/sources (marked `unverified`); ledger history begins 2026-12-02, detailed event logging from 2026-12-09, and v1.1 backfilled earlier events from preserved evidence archives (earliest 2026-11-21).
3. **Counting semantics**: event counts accumulate across detection layers and are not unique attack counts; the same connection may appear multiple times.
4. **Low confidence is not "malicious"**: `probe_only` only indicates unauthorized probing/scanning.
5. **IP is not a person**: NAT/proxies/shared hosting are common; no personal attribution is made.
6. **Geo/ASN is approximate**: based on GeoLite2, may be stale or inaccurate.

## Additional fields & enrichment (v1.1)

- `reverse_dns` (PTR lookup), `tor_exit_node` (member of a public Tor exit-node list), `network_tags` (heuristic tags: `hosting_or_cloud_network`, `scanner_or_research_organization`, `tor_exit_node`). These are classification hints, not attribution conclusions.
- `port_probe_packet` is packet-level probe counting backfilled from preserved historical evidence archives; `port_probe` is probe-ban trigger records.
- Events were backfilled and deduplicated by (IP, UTC second, category); 2564 historical entries still lack original event evidence (`unverified`) and cannot be recovered.

## Governance, corrections & legal

- [Governance, review & data lifecycle](docs/en/GOVERNANCE.md)
- [Corrections / false-positive appeals / removal requests](docs/en/APPEALS.md)
- [Legal notice & terms of use](docs/en/LEGAL.md)

## Updates & versioning

- A new snapshot is generated daily / on major changes and recorded in `CHANGELOG.md`; historical releases are preserved via Git tags.
- Data are observations and may contain false positives. **Corrections**: open an Issue with the IP, evidence and rationale; after review, corrections are applied in the next version and recorded in `CHANGELOG.md`.

## License

- Data & documentation: [CC BY 4.0](LICENSE-DATA) (attribution required — cite this repository).
- Scripts & CI: [MIT](LICENSE).

## Sources & attribution

- This product includes GeoLite2 data created by MaxMind, available from https://www.maxmind.com.
- Behavior classes are aggregated from the operator's self-hosted multi-layer detection (honeypot, WAF, network IDS, authentication logs, permanent blocklist); raw logs and architecture are not public.

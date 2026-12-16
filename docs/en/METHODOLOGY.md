# Methodology

[中文](../zh/METHODOLOGY.md) | **English**

## Observation scope
This dataset is derived from a single internet-facing deployment's multi-layer detection and blocking pipeline. Historical detections date back to 2026-12-02; detailed per-event logs begin to be available from 2026-12-09 onward. All timestamps are normalized to **UTC**.

## Data sources (aggregated only; raw logs are never published)
1. **Honeypot interactions**: count of non-authorized connection/probe hits (`honeypot_interaction`).
2. **WAF detections**: normalized attack classes (SQLi, XSS, command injection, rule match, scanner patterns, threat-intel match, etc.) with count and time.
3. **Network IDS**: high-confidence inbound alerts/blocking decisions normalized by class (reputation hit, scan, exploit, web attack, trojan, abnormal auth, etc.).
4. **Authentication/service logs**: SSH brute force, web authentication brute force, repeated WAF blocks, rate limiting, repeat-offender bans.
5. **Permanent blocklists**: union of multi-layer blocklist sets and daily ledger. Historical entries without event logs are marked `unverified`.
6. **Additional detectors**: TLS fingerprint anomaly, multi-signal auto-ban, suspicious user-agent, etc. (normalized classes).
7. **Geo/ASN enrichment**: GeoLite2 City / ASN databases, used only for approximate IP attribution.

## Normalization & noise reduction
- All IPs are canonicalized (IPv4/IPv6 compact form).
- **Selection**: private/reserved/loopback/link-local/documentation/test ranges, CDN and visitor/partner networks, operator-owned/protected addresses, and known test/false-positive sources. 
- Raw log fields that may contain paths, Host headers, User-Agent strings, etc. are discarded. Only IP, normalized event class, UTC time and counts are kept.
- Raw requests, payloads, session IDs, browser fingerprint strings, raw TLS JA3 values and WAF rule details are never published.

## Evidence tiers
- `high`: at least one high-confidence behavioral signal: honeypot interaction, WAF attack-class hit, SSH/auth brute force, IDS exploit/web-attack/trojan alert, multi-signal auto-ban.
- `medium`: medium-confidence signals: IDS reputation/scan/suspicious-traffic/abnormal-auth, WAF scanner pattern, TLS fingerprint anomaly, suspicious UA, repeated WAF block, rate limit, repeat offender, etc.
- `probe_only`: only unauthorized port/service probing observed; no exploit or authentication-failure evidence available.
- `unverified`: only present in the permanent blocklist without original event logs/timestamps; may be legacy blocks and must not be treated as verified attack timing evidence.

## Counting semantics & limitations
- `attack_events_total` is the sum of event counts across detection layers. **The same connection can be counted by multiple layers**; it is not a count of unique attacks. `event_counts` gives per-source counts; `timeline_utc` gives known event time points (up to 300 per IP).
- `ids_alerts_reported` is the alert count recorded in block logs where available; it may be lower than actual alerts.
- `ledger_first_seen_date` / `ledger_last_seen_date` are daily ledger dates (CST, day granularity), not exact times.
- A single vantage point has inherent blind spots (traffic never reaching it, rotated old logs, disabled telemetry).

## Corrections & false positives
Open an Issue with the IP, the field(s) in question, and supporting public evidence. Maintainers review and fix in the next data version, documented in `CHANGELOG.md`. Confirmed privacy issues are removed on priority.

## Historical evidence backfill & dedup (v1.1)

- Historical events were backfilled from preserved evidence archives (daily log snapshots covering kernel probes, IDS, WAF, honeypot and auto-ban logs), keeping only IPs in the current ledger/permanent blocklists; events are deduplicated by `(IP, UTC second, category)` to avoid double counting across snapshots.
- Packet-level probes from kernel logs are counted as `port_probe_packet`; current ban-trigger logs are counted as `port_probe`.
- Original timestamps/sources for 2564 legacy entries still cannot be recovered (`unverified`), e.g. because bans pre-date log retention or old logs were rotated/not kept.
- Future daily builds incrementally read newly produced evidence archives (with caching) and keep structured historical events, reducing future loss.

## Additional enrichment fields

- `reverse_dns` (public DNS PTR), `tor_exit_node` (public Tor exit-node list), `network_tags` (heuristic ASN/PTR keyword tags: hosting/cloud, scanner/research, tor). These are classification hints only, not attribution.

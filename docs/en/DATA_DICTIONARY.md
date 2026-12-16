# Data Dictionary

[中文](../zh/DATA_DICTIONARY.md) | **English**

## `data/ips.jsonl` (one IP per line)

| Field | Type | Description |
|---|---|---|
| `ip` | string | Canonical IP address (IPv4 or IPv6), primary key |
| `ip_version` | int | 4 or 6 |
| `permanent` | bool | Whether in a permanent blocklist/ledger (all records true) |
| `currently_permanently_blocked` | bool | Whether still in a permanent blocklist at generation time (false = historical ledger record) |
| `tier` | enum | `high` / `medium` / `probe_only` / `unverified` (see methodology) |
| `confidence` | enum | `high` / `medium` / `low` / `unverified` |
| `first_seen_utc` | string/null | Earliest known event time (UTC, ISO8601, seconds) |
| `last_seen_utc` | string/null | Latest known event time (UTC) |
| `ledger_first_seen_date` | string/null | First daily-ledger record date (CST, `YYYY-MM-DD`, day granularity) |
| `ledger_last_seen_date` | string/null | Latest daily-ledger record date (CST) |
| `attack_events_total` | int | Total observed events (layered accumulation, not unique attacks) |
| `event_counts` | object | Normalized event class → count (see below) |
| `activity_by_day_utc` | object | UTC date → event count for that day |
| `evidence_sources` | array | Behavior classes observed (same keys as `event_counts`) |
| `blocklist_sources` | array | Blocklist source classes: `permanent_blocklist` / `auto_blocklist` / `honeypot_blocklist` / `temporary_blocklist` / `scanner_network_blocklist` / `log_pipeline` / `waf_log_pipeline` / `auth_ban_log_pipeline` / `threat_detection_platform` |
| `ids_alerts_reported` | int | Alert count recorded in block logs (may be lower than actual) |
| `country` | string/null | ISO country code (GeoLite2 estimate) |
| `region` | string/null | First-level subdivision name (GeoLite2) |
| `city` | string/null | City name (GeoLite2) |
| `asn` | int/null | AS number (GeoLite2 ASN) |
| `asn_org` | string/null | AS organization name |
| `reverse_dns` | string/null | PTR hostname (public DNS) |
| `tor_exit_node` | bool/null | Whether listed in a public Tor exit-node list (null when list unavailable) |
| `network_tags` | array | Heuristic network tags: `hosting_or_cloud_network` / `scanner_or_research_organization` / `tor_exit_node` |
| `timeline_utc` | array | `{ts, category}` list (up to 300 entries, truncated beyond; ascending by time) |
| `timeline_truncated` | bool | Whether truncated |
| `notes` | string/null | Quality/limitation note |

### Event classes (`event_counts` keys)
- `port_probe`: unauthorized port/service probing (probe-ban trigger records).
- `port_probe_packet`: packet-level probe counts backfilled from historical evidence archives.
- `honeypot_interaction`: honeypot interaction hit.
- `waf_sql_injection` / `waf_xss` / `waf_command_injection` / `waf_rule_match` / `waf_scanner_pattern` / `waf_empty_user_agent` / `waf_threat_intel_match`: normalized WAF hit classes.
- `ids_reputation_block` / `ids_port_scan` / `ids_suspicious_traffic` / `ids_http_auth_anomaly` / `ids_exploit_attempt` / `ids_web_attack` / `ids_trojan_activity` / `ids_alert`: normalized IDS/IPS alert classes.
- `ssh_brute_force` / `web_auth_brute_force` / `service_auth_ban`: authentication brute force / bans.
- `waf_repeated_block` / `http_rate_limit` / `repeat_offender`: repeated WAF blocks, rate limits, repeat offenders.
- `tls_fingerprint_anomaly`: abnormal TLS fingerprint (aggregate count; raw fingerprint not published).
- `multi_signal_autoban`: multi-signal auto-ban.
- `suspicious_user_agent` / `suspicious_activity`: abnormal UA / other suspicious activity.

## `data/stats.json`
Aggregate statistics (totals, versions, tiers, event class counts, top countries/ASNs/IPs, time range, etc.). `event_counts_total` is a layered count.

## `data/scanner_networks.json`
`cidrs`: network-level CIDR list; `description` notes it is not single-host attribution.

## Time & deduplication
- All event times are UTC; ledger dates are CST (UTC+8), day granularity only.
- Unique-event deduplication is not applied; treat counts as observation-intensity indicators.

## `data/corrections.json`

Public correction/removal log: `schema_version`, `updated_at_utc`, `description`, `entries` (accepted correction summaries without requester private data).

## Notes

- `reverse_dns`, `tor_exit_node`, `network_tags` are classification hints, not attribution conclusions; the Tor list comes from a public mirror and `tor_exit_node` is null when unavailable.
- Event dedup key: `(IP, UTC second, category)`; the same connection may still be counted by multiple detection layers.

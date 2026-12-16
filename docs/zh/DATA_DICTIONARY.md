# 数据字典（DATA_DICTIONARY）

**中文** | [English](../en/DATA_DICTIONARY.md)

## `data/ips.jsonl`（每行一个 IP）

| 字段 | 类型 | 说明 |
|---|---|---|
| `ip` | string | 规范化 IP 地址（IPv4 或 IPv6），主键 |
| `ip_version` | int | 4 或 6 |
| `permanent` | bool | 是否已在永久封禁名单/台账中（当前数据集均为 true） |
| `currently_permanently_blocked` | bool | 生成时是否仍在永久封禁集合中（false 表示历史台账记录） |
| `tier` | enum | `high` / `medium` / `probe_only` / `unverified`，见方法学 |
| `confidence` | enum | `high` / `medium` / `low` / `unverified` |
| `first_seen_utc` | string/null | 已知事件最早时间（UTC，ISO8601，秒） |
| `last_seen_utc` | string/null | 已知事件最晚时间（UTC） |
| `ledger_first_seen_date` | string/null | 每日台账首次记录日期（CST，`YYYY-MM-DD`，粒度到天） |
| `ledger_last_seen_date` | string/null | 每日台账最近记录日期（CST） |
| `attack_events_total` | int | 已观测事件总数（分层累加，非去重攻击次数） |
| `event_counts` | object | 归一化事件类别 → 次数（见下） |
| `activity_by_day_utc` | object | UTC 日期 → 当日事件数 |
| `evidence_sources` | array | 出现过的行为类别（同 `event_counts` 键） |
| `blocklist_sources` | array | 封禁来源类别：`permanent_blocklist` / `auto_blocklist` / `honeypot_blocklist` / `temporary_blocklist` / `scanner_network_blocklist` / `log_pipeline` / `waf_log_pipeline` / `auth_ban_log_pipeline` / `threat_detection_platform` |
| `ids_alerts_reported` | int | 封禁日志记录的告警数（可能小于实际） |
| `country` | string/null | ISO 国家代码（GeoLite2 估计） |
| `region` | string/null | 一级行政区名（GeoLite2） |
| `city` | string/null | 城市名（GeoLite2） |
| `asn` | int/null | AS 编号（GeoLite2 ASN） |
| `asn_org` | string/null | AS 组织名 |
| `reverse_dns` | string/null | PTR 反查主机名（公开 DNS） |
| `tor_exit_node` | bool/null | 是否在公开 Tor 退出节点清单中（清单不可用时为 null） |
| `network_tags` | array | 启发式网络标签：`hosting_or_cloud_network` / `scanner_or_research_organization` / `tor_exit_node` |
| `timeline_utc` | array | `{ts, category}` 列表（最多 300 条，超出截断；按时间升序） |
| `timeline_truncated` | bool | 是否截断 |
| `notes` | string/null | 质量/限制说明 |

### 事件类别（`event_counts` 键）
- `port_probe`：未授权端口/服务探测（探测封禁触发记录）。
- `port_probe_packet`：历史证据归档中回填的内核层探测包计数。
- `honeypot_interaction`：蜜罐交互命中。
- `waf_sql_injection` / `waf_xss` / `waf_command_injection` / `waf_rule_match` / `waf_scanner_pattern` / `waf_empty_user_agent` / `waf_threat_intel_match`：WAF 命中的归一化类型。
- `ids_reputation_block` / `ids_port_scan` / `ids_suspicious_traffic` / `ids_http_auth_anomaly` / `ids_exploit_attempt` / `ids_web_attack` / `ids_trojan_activity` / `ids_alert`：IDS/IPS 告警归一化类型。
- `ssh_brute_force` / `web_auth_brute_force` / `service_auth_ban`：认证类爆破/封禁。
- `waf_repeated_block` / `http_rate_limit` / `repeat_offender`：WAF 重复拦截、速率限制、累犯。
- `tls_fingerprint_anomaly`：异常 TLS 指纹（聚合计数，不发布指纹原文）。
- `multi_signal_autoban`：多信号综合自动封禁。
- `suspicious_user_agent` / `suspicious_activity`：异常 UA/其他可疑行为。

## `data/stats.json`
汇总统计（总数、分版本、分等级、事件类别计数、Top 国家/ASN/IP、时间范围等）。字段自解释；`event_counts_total` 为分层计数。

## `data/scanner_networks.json`
`cidrs`: 网络级 CIDR 列表；`description` 说明非单主机归因。

## 时间与去重
- 所有事件时间 UTC；台账日期 CST（UTC+8），仅到天。
- 不提供“唯一事件”去重；请将计数视为观测强度指标。

## `data/corrections.json`

公开更正/移除日志：`schema_version`、`updated_at_utc`、`description`、`entries`（已受理的更正摘要，不含申请者隐私）。

## 说明

- `reverse_dns`、`tor_exit_node`、`network_tags` 仅作分类参考，不是行为人归因结论；Tor 清单来源为公开镜像，若不可用则 `tor_exit_node` 为 null。
- 事件去重规则：按 `(IP, UTC 秒, 类别)` 去重；同一连接仍可能被不同检测层重复计数。

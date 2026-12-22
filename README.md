# Public Attack IP Intelligence Report（公开攻击 IP 溯源报告）

**中文** | [English](README.en.md)

**在线看板（手机 / 电脑）**：<https://snacks-yummy.github.io/attack-ip-intel-report/> — 可按 IP、国家/地区、ASN、事件类型筛选。

[![validate](https://github.com/snacks-yummy/attack-ip-intel-report/actions/workflows/validate.yml/badge.svg)](https://github.com/snacks-yummy/attack-ip-intel-report/actions/workflows/validate.yml)

> 一个**隐私最小化**的公开威胁情报数据集：按 IP 汇总可观察到的攻击/探测行为、事件次数、UTC 时间范围与时间点、证据等级、归属国家/ASN。
> **不发布**任何运营者/服务器标识、域名、URL、请求内容、账号、凭证、配置或其他敏感信息。

## 这是什么

- **范围**：单一互联网观测点采集到的、被永久封禁的攻击源 IP 聚合记录（IPv4 + IPv6）及少量网络级 CIDR 封禁项。
- **不是**：个人身份归因、司法证据、全网普查；IP 不代表特定自然人。
- **证据分级**：`high`（蜜罐交互、WAF 攻击指纹、SSH/认证爆破、IDS 利用/Web 攻击、多信号自动封禁）、`medium`（IDS 信誉/扫描/异常、TLS 指纹异常等）、`probe_only`（仅未授权探测）、`unverified`（历史封禁，缺少原始事件时间与来源）。

## 当前数据（SUMMARY）

- 生成时间（UTC）：`2026-12-22T03:38:12Z`
- 永久封禁 IP：**5879**（IPv4 5842 / IPv6 37），当前仍在封禁集合：**5817**
- 有事件日志记录：**3243**；历史封禁（无事件日志）：**2636**
- 已知观测事件：**17285**，时间范围 `2026-11-21T16:10:42Z` → `2026-12-22T03:34:00Z`
- 证据等级：high **151** / medium **733** / probe_only **2359** / unverified **2636**

最近汇总报告见 [`reports/2026-12-22-summary.zh.md`](reports/2026-12-22-summary.zh.md)。

## 数据文件

| 文件 | 说明 |
|---|---|
| [`data/ips.jsonl`](data/ips.jsonl) | 主数据集：每行一个 IP 的完整聚合记录（JSONL） |
| [`data/ips.csv`](data/ips.csv) | 扁平版（适合表格/导入 SIEM；嵌套字段为 JSON 字符串） |
| [`data/stats.json`](data/stats.json) | 汇总统计、Top 国家/ASN、Top IP、时间范围 |
| [`data/scanner_networks.json`](data/scanner_networks.json) | 网络级 CIDR 封禁项（非单主机归因） |
| [`data/corrections.json`](data/corrections.json) | 更正/移除公开记录（隐私最小化） |
| [`reports/2026-12-22-summary.zh.md`](reports/2026-12-22-summary.zh.md) | 自动生成的人读汇总报告 |
| [`schema/ips.schema.json`](schema/ips.schema.json) | JSON Schema（字段约束） |
| [`scripts/validate.py`](scripts/validate.py) | 数据完整性/隐私基线校验器 |

字段定义见 [`docs/zh/DATA_DICTIONARY.md`](docs/zh/DATA_DICTIONARY.md)。

## 快速使用

```bash
# 只看高置信 IP
jq -c 'select(.tier=="high") | {ip, attack_events_total, event_counts, first_seen_utc, last_seen_utc}' data/ips.jsonl

# 按事件数排序前 10（IPv4）
jq -r 'select(.ip_version==4) | [.attack_events_total, .ip] | @tsv' data/ips.jsonl | sort -rn | head

# 某 IP 的时间线
jq 'select(.ip=="x.x.x.x") | .timeline_utc' data/ips.jsonl
```

## 隐私与安全设计（摘要）

- 发布字段**仅限**攻击源 IP、观测行为类别/次数/UTC 时间、封禁来源类别、Geo/ASN、证据等级与说明。
- **不包含**：运营者/服务器 IP、内网地址、域名/主机名、Web 路径或查询串、请求体、Cookie/Token、用户代理原文、日志原文、配置、备份及任何凭证。
- 发布前自动筛选：私网/保留/文档/测试地址、CDN/代理网络、访客/合作网络、已知良性地址与运营者自有地址。
- 详见 [`docs/zh/PRIVACY.md`](docs/zh/PRIVACY.md)；如发现误报/涉隐私内容，请开 Issue 请求更正/删除。

## 局限性（请务必阅读）

1. **单一观测点**：仅代表一个部署点看到的流量，不是全网最完整。
2. **历史缺口**：部分老封禁 IP 缺少原始事件时间/来源（标注为 `unverified`）；台账最早 2026-12-02，逐事件日志主要始于 2026-12-09，v1.1 已从历史证据归档回填更早事件（最早至 2026-11-21）。
3. **计数语义**：事件数为多层检测累加，非唯一攻击次数；同一连接可能重复出现。
4. **低置信度不等于恶意**：`probe_only` 只是未授权探测/扫描。
5. **IP 非人**：NAT/代理/共享主机常见；不做个人归因。
6. **Geo/ASN 近似**：基于 GeoLite2，可能滞后或不准确。

## 附加字段与增强（v1.1）

- `reverse_dns`：PTR 反查（公开 DNS）；`tor_exit_node`：是否在公开 Tor 退出节点清单中；`network_tags`：启发式网络标签（`hosting_or_cloud_network`、`scanner_or_research_organization`、`tor_exit_node`），仅作分类参考，不是归因结论。
- 事件类别 `port_probe_packet`：从保留的历史证据归档中回填的内核层探测包计数；`port_probe` 为探测封禁触发记录。
- 已从历史证据归档回填事件并去重（按 IP、UTC 秒、类别去重）；仍有 2564 个历史条目缺少原始事件证据（`unverified`），无法回溯。

## 治理、更正与法律

- [治理、复核与数据生命周期](docs/zh/GOVERNANCE.md)
- [更正 / 误报申诉 / 删除申请](docs/zh/APPEALS.md)
- [法律声明与使用条款](docs/zh/LEGAL.md)

## 更新与版本

- 计划每日/每次重大更新生成新快照并追加 `CHANGELOG.md`；历史发布通过 Git tag 保留。
- 数据为观察结果，可能含误报；**更正流程**：开 Issue 说明 IP、证据与原因 → 复核后在下个版本修正，并在 `CHANGELOG.md` 记录。

## 许可

- 数据与文档：[CC BY 4.0](LICENSE-DATA)（署名 — 请引用本仓库）。
- 脚本与 CI：[MIT](LICENSE)。

## 数据来源与致谢

- 本数据集包含 GeoLite2 数据，由 MaxMind 创建，来源：https://www.maxmind.com 。
- 行为类别来自运营者自建的多层检测（蜜罐、WAF、网络 IDS、认证日志、永久封禁名单）的聚合；原始日志与架构不公开。

# Privacy & Safety

[中文](../zh/PRIVACY.md) | **English**

## What is published
- Publicly routable attacker source IPs and **aggregate observations**: normalized behavior classes, event counts, UTC time ranges/time points, evidence tier, blocklist source classes.
- Country/region/ASN organization derived from public GeoIP/ASN databases (approximate).
- A small number of network-level CIDR blocklist entries (explicitly marked as not single-host attributions).

## What is NOT published (hard constraints)
- Any operator/server identifier: public/private IPs, hostnames, cloud account/instance information, network topology, port inventories, detection/blocking rules or thresholds.
- Any internal configuration, keys, tokens, cookies, passwords, API keys, raw logs, backups, or databases.
- Any request-layer content: domains, Host headers, URLs/paths/query strings, request headers (including raw UA), request bodies, responses, CVE exploitation details, or victim information.
- Any test/false-positive sources or known-benign/partner/CDN/visitor network addresses. 
- No generated text in this repository contains information that identifies the operator.

## Legal & ethical notes
- **An IP address is not a specific natural person**; NAT, proxies, shared hosting and mobile networks mean many people share one IP.
- This dataset only states "behavior observed at a specific vantage point". It **does not constitute a characterization, accusation, or legal conclusion** against any person or organization, and must not be used for harassment, retaliation, discrimination, or unauthorized doxxing.
- Evidence tiers explicitly separate high-confidence behavioral evidence, medium-confidence signals, probes only, and unverified historical entries. Do not treat low-tier entries as confirmed malicious attacks.
- Publication of attack timing and geolocation may be subject to different jurisdiction laws (GDPR/CCPA/local law, etc.); users must assess compliance themselves.
- Corrections/removal: open a GitHub Issue with the specific IP and rationale; maintainers will verify and revise with a record, and may remove urgently for clear privacy/security risks.

## Data minimization
- Time granularity: UTC event timestamps (from logs) or dates (from the ledger). No details linking attackers to victims are provided.
- Geo/ASN data comes from public databases for coarse attribution only; no latitude/longitude is published.
- Sensitive fields are dropped during generation, not redacted after publication; the generator is not in this repository.

## Security
- This repository contains only data and documentation, no executable services. If you find the repo/data misused for offensive purposes, open an Issue or use GitHub's security reporting channel.

## Additional published fields (v1.1)

- `reverse_dns`: PTR records of public IPs (from public DNS/registration information).
- `tor_exit_node`: membership in the public Tor exit-node list (SecOps-Institute/Tor-IP-Addresses public mirror); no user data involved.
- `network_tags`: heuristic classification based on ASN organization / PTR; no contact names, emails, postal addresses or coordinates are published, and no personal contact info from RDAP/WhoIs is published.

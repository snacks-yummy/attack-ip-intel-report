# Corrections, False-Positive Appeals & Removal Requests

[中文](../zh/APPEALS.md) | **English**

If you operate or are responsible for an IP listed in this dataset and believe the record is wrong, was misclassified as an attacker, or raises privacy/legal concerns, you may request a correction or removal.

## How to submit
- Open **Issues → New issue → Correction / Removal Request** in the GitHub repository (preferred), or open a plain Issue.
- **Do not paste** victim servers/domains, internal IPs, accounts, tokens, cookies, raw logs, unpublished vulnerability details, or other sensitive data into a public Issue.
- For privacy/security-sensitive matters: use GitHub private vulnerability reporting if enabled; otherwise submit a minimal Issue without sensitive details and ask the maintainer for a private channel.

## Please provide where possible
1. The IP address (IPv4/IPv6);
2. Request type: false positive / incorrect data / privacy or removal / other;
3. Affected field(s) (e.g. `tier`, `event_counts`, `network_tags`, `reverse_dns`, `asn_org`);
4. Rationale and publicly verifiable basis (public WhoIs/RDAP, ASN, public advisory, security-research context, timeline explanation);
5. Requested outcome: correction, downgrade, clarification, or removal.

## Process & timeline
- **Acknowledgement**: within 3 business days.
- **Review**: conclusion normally within 7 business days; urgent privacy/security requests are prioritized within 24 hours (temporary removal/hiding possible).
- **Outcome**: correct data, downgrade evidence tier, add clarification, or remove the entry; a public summary is recorded in `CHANGELOG.md` and `data/corrections.json` without exposing the requester's private information.
- Entries belonging to NAT/proxy/shared hosting/CDN/security-research scanners will be adjusted or removed after review where appropriate.

## What we will do
- False positives or data errors: verify and correct in the next data version, reissuing the report where needed.
- Privacy/removal requests: verify and prioritize removal in the next version, and assess treatment of historical versions.
- Appeals will not remove **observed facts supported by clear public evidence**, but we will correct misattribution, add context, or mark uncertainty.

## What we will not accept
- Requests to delete genuine malicious-behavior records without any basis;
- Requests to attribute behavior to a specific natural person, or for internal victim/operator information;
- Harassment, retaliation, discrimination, or other unlawful use.

## Related documents
- [Governance & review](GOVERNANCE.md)
- [Privacy](PRIVACY.md)
- [Legal notice](LEGAL.md)

# Legal Notice & Terms of Use

[中文](../zh/LEGAL.md) | **English**

## Nature & disclaimer
- This repository is **observational threat-intelligence aggregate data**. It states only that "behavior was observed from an IP at a specific vantage point"; it does not characterize, accuse, or reach any legal conclusion about any person or organization, nor does it guarantee facts.
- An IP address is not a natural person; NAT, proxies, shared hosting, mobile networks, CDNs and security-research scanners can cause shared use or misclassification.
- Data, statistics and tags are provided "as is", without warranty of accuracy, completeness, timeliness or fitness for a particular purpose; use is at your own risk.

## Lawful use
- Use only for lawful network defence, research, situational awareness and false-positive management.
- **Prohibited**: harassment, retaliation, discrimination, doxxing, unauthorized access, denial of service, or any unlawful activity.
- Do not use low-confidence entries (`probe_only`/`unverified`) or heuristic tags (`network_tags`, Geo/ASN) as the sole basis for characterizing any person or organization.

## Data protection & privacy
- This dataset publishes only public IPs and aggregate observations; it contains no operator/victim identities, domains, request content, accounts or credentials; see [PRIVACY.md](PRIVACY.md).
- Jurisdictions differ on how IP addresses, logs and threat intelligence are treated (e.g. GDPR/CCPA/PIPL); users must assess and comply with applicable law themselves.
- For corrections, removal or data-rights requests: [APPEALS.md](APPEALS.md); governance and timelines: [GOVERNANCE.md](GOVERNANCE.md).

## License
- Data & documentation: CC BY 4.0 (attribution and indication of changes required); scripts & CI: MIT. See `LICENSE-DATA` and `LICENSE`.

## Third-party data & sources
- Country/region and ASN come from MaxMind GeoLite2 (https://www.maxmind.com); PTR from public DNS; the Tor exit-node flag from a public Tor exit-node list (SecOps-Institute/Tor-IP-Addresses mirror); accuracy, availability and licensing of these sources rest with their providers.
- Behavior classes aggregate the operator's self-hosted multi-layer detection; raw logs, rules and architecture are not public.

## Limitation of liability
- To the maximum extent permitted by law, the maintainers are not liable for any direct or indirect loss arising from use of or reliance on this dataset.
- If you believe content violates rights or law, submit a request per [APPEALS.md](APPEALS.md); we will review it on priority.

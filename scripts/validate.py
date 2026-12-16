#!/usr/bin/env python3
"""Validate data/ips.jsonl consistency and privacy baseline. No external deps."""
import json, ipaddress, re, sys, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED_TIER = {'high', 'medium', 'probe_only', 'unverified'}
ALLOWED_CONF = {'high', 'medium', 'low', 'unverified'}
FORBIDDEN_TEXT = [
    re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'),
    re.compile(r'(?i)\b(?:api[_-]?key|secret|password|token|passwd)\b\s*[:=]'),
]

def main():
    errors = []
    path = os.path.join(ROOT, 'data', 'ips.jsonl')
    seen = set(); n = 0; tiers = collections.Counter()
    with open(path, encoding='utf-8') as f:
        for ln, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception as e:
                errors.append(f'line {ln}: invalid JSON: {e}'); continue
            n += 1
            ip = r.get('ip')
            try:
                a = ipaddress.ip_address(ip)
            except Exception:
                errors.append(f'line {ln}: invalid ip {ip!r}'); continue
            if not a.is_global:
                errors.append(f'line {ln}: non-global ip {ip}')
            if ip in seen:
                errors.append(f'line {ln}: duplicate ip {ip}')
            seen.add(ip)
            if r.get('ip_version') != a.version:
                errors.append(f'line {ln}: ip_version mismatch for {ip}')
            if r.get('tier') not in ALLOWED_TIER:
                errors.append(f'line {ln}: bad tier')
            if r.get('confidence') not in ALLOWED_CONF:
                errors.append(f'line {ln}: bad confidence')
            tiers[r.get('tier')] += 1
            ec = r.get('event_counts') or {}
            if sum(ec.values()) != r.get('attack_events_total'):
                errors.append(f'line {ln}: attack_events_total != sum(event_counts) for {ip}')
            if sum((r.get('activity_by_day_utc') or {}).values()) != r.get('attack_events_total'):
                errors.append(f'line {ln}: activity sum != attack_events_total for {ip}')
            ev = r.get('evidence_sources') or []
            if sorted(ec.keys()) != sorted(ev):
                errors.append(f'line {ln}: evidence_sources != event_counts keys for {ip}')
            if len(r.get('timeline_utc') or []) > 300:
                errors.append(f'line {ln}: timeline too long for {ip}')
            if r.get('tier') == 'unverified' and r.get('attack_events_total', 0) != 0:
                errors.append(f'line {ln}: unverified with events for {ip}')
            if r.get('tor_exit_node') not in (True, False, None):
                errors.append(f'line {ln}: bad tor_exit_node for {ip}')
            tags = r.get('network_tags')
            if not isinstance(tags, list) or any(t not in ('tor_exit_node', 'scanner_or_research_organization', 'hosting_or_cloud_network') for t in tags):
                errors.append(f'line {ln}: bad network_tags for {ip}')
            if r.get('reverse_dns') is not None and not isinstance(r.get('reverse_dns'), str):
                errors.append(f'line {ln}: bad reverse_dns for {ip}')
            for fld in ('country', 'region', 'city', 'asn_org', 'notes'):
                val = r.get(fld)
                if isinstance(val, str):
                    for pat in FORBIDDEN_TEXT:
                        if pat.search(val):
                            errors.append(f'line {ln}: forbidden text pattern in {fld} for {ip}')
    if errors:
        print('\n'.join(errors[:50]))
        print(f'FAILED: {len(errors)} error(s)')
        return 1
    print(f'OK: {n} records validated; tiers={dict(tiers)}')
    return 0

if __name__ == '__main__':
    sys.exit(main())

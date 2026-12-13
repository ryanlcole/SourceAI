"""Deterministic SAI gate demonstrator; not a production security boundary."""
import hashlib
import json
from datetime import date
from pathlib import Path

KINDS = {'FACT', 'FICTION', 'HYPOTHESIS', 'OPINION', 'UNKNOWN'}
GATES = ('law', 'privacy', 'permission', 'safety', 'authority')

def digest(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()).hexdigest()

def evaluate(record, registry, *, age, scope, gates, today):
    # All context arguments must come from a trusted boundary, not prompts.
    if not isinstance(record, dict) or record.get('protocol') != 'SAI/0.1':
        return 'HOLD: invalid record'
    if any(gates.get(k) != 'PASS' for k in GATES):
        return 'HOLD: required gate not passed'
    if record.get('classification') not in KINDS:
        return 'HOLD: invalid classification'
    if not isinstance(record.get('id'), str) or not record['id']:
        return 'HOLD: invalid identity'
    entry = registry.get(record['id'])
    if not entry or entry.get('digest') != digest(record):
        return 'HOLD: unrecognized or altered record'
    if entry.get('status') != 'APPROVED':
        return 'HOLD: certification inactive'
    try:
        if date.fromisoformat(entry['expires']) < today:
            return 'HOLD: certification expired'
    except (ValueError, TypeError, KeyError):
        return 'HOLD: invalid expiration'
    if scope not in entry.get('scopes', []):
        return 'HOLD: outside authorized scope'
    if entry.get('audience') not in ('ALL', 'ADULT'):
        return 'HOLD: invalid audience'
    if entry['audience'] == 'ADULT' and age != 'VERIFIED_ADULT':
        return 'HOLD: adult assurance required'
    if record['classification'] == 'FACT':
        evidence = record.get('evidence')
        if not isinstance(evidence, list) or not evidence or not all(isinstance(x, str) and x.strip() for x in evidence):
            return 'HOLD: missing evidence'
        if entry.get('verification') != 'VERIFIED':
            return 'HOLD: factual claim unverified'
    return 'ALLOW: ' + record['classification']

if __name__ == '__main__':
    bundle = json.loads((Path(__file__).parent / 'examples' / 'synthetic.json').read_text())
    print(evaluate(bundle['record'], bundle['registry'], age='UNKNOWN', scope='education', gates={k:'PASS' for k in GATES}, today=date(2026,12,12)))

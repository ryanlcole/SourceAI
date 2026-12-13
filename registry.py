"""In-memory certification lifecycle; trusted operator only, synthetic credentials."""
from copy import deepcopy
from datetime import date
from sai import digest, evaluate, KINDS

class Registry:
    def __init__(self, publishers, reviewers):
        self._publishers = deepcopy(publishers)
        self._reviewers = deepcopy(reviewers)
        self._items = {}
        self._events = []

    def _event(self, key, actor, action, reason):
        self._events.append(dict(sequence=len(self._events)+1, key=list(key), actor=actor, action=action, reason=reason))

    def history(self):
        return deepcopy(self._events)

    def submit(self, actor, record, revision, scope, audience, expires):
        if actor not in self._publishers or not self._publishers[actor].get('active'):
            raise ValueError('publisher inactive or unknown')
        if not isinstance(record, dict) or record.get('protocol') != 'SAI/0.1' or record.get('classification') not in KINDS:
            raise ValueError('invalid record')
        if record.get('publisher') != actor or not isinstance(record.get('id'), str) or not record['id'] or not isinstance(record.get('claim'), str) or not record['claim'].strip():
            raise ValueError('invalid identity or claim')
        if type(revision) is not int or revision < 1 or not isinstance(scope, str) or not scope or audience not in ('ALL','ADULT') or type(expires) is not date:
            raise ValueError('invalid submission metadata')
        if record.get('revision') != revision:
            raise ValueError('revision must be bound to record')
        previous = [k for k in self._items if k[0] == record['id']]
        if previous and any(self._items[k]['publisher'] != actor for k in previous):
            raise ValueError('source identity owned by another publisher')
        if revision != 1 + max((k[1] for k in previous), default=0):
            raise ValueError('revision must be sequential')
        key = (record['id'], revision)
        fingerprint = digest(record)
        self._items[key] = dict(record=deepcopy(record), digest=fingerprint, publisher=actor, scope=scope, audience=audience, expires=expires, votes={}, status='PENDING')
        self._event(key, actor, 'SUBMIT', fingerprint)
        return key

    def _qualified(self, actor, item):
        reviewer = self._reviewers.get(actor, {})
        return bool(reviewer.get('active') and item['scope'] in reviewer.get('scopes', []) and actor != item['publisher'] and reviewer.get('organization') and self._publishers[item['publisher']].get('organization') and reviewer['organization'] != self._publishers[item['publisher']]['organization'])

    def review(self, actor, key, decision, reason, today):
        item = self._items[key]
        if item['status'] != 'PENDING' or not self._qualified(actor, item) or actor in item['votes']:
            raise ValueError('review not authorized')
        if decision not in ('APPROVE','REJECT') or not isinstance(reason,str) or not reason.strip() or type(today) is not date or today > item['expires']:
            raise ValueError('invalid review')
        if any(self._reviewers[v]['organization'] == self._reviewers[actor]['organization'] for v in item['votes']):
            raise ValueError('reviewers must be independently affiliated')
        if decision == 'APPROVE' and item['record']['classification'] == 'FACT':
            evidence = item['record'].get('evidence')
            if not isinstance(evidence,list) or not evidence or not all(isinstance(x,str) and x.strip() for x in evidence):
                raise ValueError('fact requires evidence')
        item['votes'][actor] = decision
        self._event(key, actor, decision, reason)
        if decision == 'REJECT':
            item['status'] = 'REJECTED'
        elif len(item['votes']) == 2:
            item['status'] = 'APPROVED'
            for old, other in self._items.items():
                if old[0] == key[0] and old[1] < key[1] and other['status'] == 'APPROVED':
                    other['status'] = 'SUPERSEDED'
                    self._event(old, actor, 'SUPERSEDE', str(key[1]))
        return item['status']

    def revoke(self, actor, key, reason):
        item = self._items[key]
        if not self._qualified(actor,item) or item['status'] != 'APPROVED' or not isinstance(reason,str) or not reason.strip():
            raise ValueError('revocation not authorized')
        item['status'] = 'REVOKED'
        self._event(key,actor,'REVOKE',reason)

    def appeal(self, actor, key, reason):
        item = self._items[key]
        if actor != item['publisher'] or item['status'] not in ('REJECTED','REVOKED') or not isinstance(reason,str) or not reason.strip():
            raise ValueError('appeal not authorized')
        item['status'] = 'APPEALED'
        self._event(key,actor,'APPEAL',reason)
        # Independent appeal adjudication is not implemented; remains on hold.

    def admit(self, key, record, *, age, scope, gates, today):
        item = self._items.get(key)
        if not item or item['status'] != 'APPROVED' or not self._publishers[item['publisher']].get('active'):
            return 'HOLD: certification inactive'
        if any(k[0] == key[0] and k[1] > key[1] and v['status'] in ('APPROVED','REVOKED','APPEALED','SUPERSEDED') for k,v in self._items.items()):
            return 'HOLD: newer certification history'
        if not all(self._qualified(v,item) for v in item['votes']):
            return 'HOLD: reviewer authority inactive'
        entry = dict(digest=item['digest'], status='APPROVED', expires=item['expires'].isoformat(), scopes=[item['scope']], audience=item['audience'], verification='VERIFIED' if item['record']['classification']=='FACT' else 'UNVERIFIED')
        return evaluate(record,{key[0]:entry},age=age,scope=scope,gates=gates,today=today)

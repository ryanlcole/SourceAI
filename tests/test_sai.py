import unittest
from datetime import date
from sai import evaluate,digest,GATES

class GateTests(unittest.TestCase):
    def setUp(self):
        self.r={'protocol':'SAI/0.1','id':'test:1','classification':'FICTION','claim':'synthetic','evidence':[]}
        self.e={'digest':digest(self.r),'status':'APPROVED','expires':'2027-01-01','scopes':['education'],'audience':'ALL','verification':'UNVERIFIED'}
        self.g={k:'PASS' for k in GATES}
    def check(self,age='UNKNOWN',scope='education'):
        return evaluate(self.r,{'test:1':self.e},age=age,scope=scope,gates=self.g,today=date(2026,12,12))
    def test_fiction(self): self.assertEqual(self.check(),'ALLOW: FICTION')
    def test_tampering(self):
        self.r['claim']='changed'; self.assertIn('altered',self.check())
    def test_unknown_gate(self):
        self.g['law']='UNKNOWN'; self.assertTrue(self.check().startswith('HOLD'))
    def test_missing_gate(self):
        del self.g['privacy']; self.assertTrue(self.check().startswith('HOLD'))
    def test_expiry(self):
        self.e['expires']='2020-01-01'; self.assertIn('expired',self.check())
    def test_revocation(self):
        self.e['status']='REVOKED'; self.assertIn('inactive',self.check())
    def test_scope(self): self.assertIn('scope',self.check(scope='clinical'))
    def test_age(self):
        self.e['audience']='ADULT'; self.assertIn('adult',self.check()); self.assertEqual(self.check(age='VERIFIED_ADULT'),'ALLOW: FICTION')
    def test_missing_evidence(self):
        self.r['classification']='FACT'; self.e['digest']=digest(self.r); self.assertIn('evidence',self.check())
    def test_unverified(self):
        self.r.update(classification='FACT',evidence=['synthetic reference']); self.e['digest']=digest(self.r); self.assertIn('unverified',self.check())
    def test_verified_fixture(self):
        self.r.update(classification='FACT',evidence=['synthetic reference']); self.e.update(digest=digest(self.r),verification='VERIFIED'); self.assertEqual(self.check(),'ALLOW: FACT')
    def test_self_approval(self):
        self.r['status']='APPROVED'; self.assertIn('altered',self.check())

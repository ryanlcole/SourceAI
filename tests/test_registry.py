import unittest
from datetime import date
from registry import Registry
from sai import GATES

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.day=date(2026,12,12)
        self.p={'p':{'active':True,'organization':'P'},'q':{'active':True,'organization':'Q'}}
        self.r={a:{'active':True,'organization':o,'scopes':[s]} for a,o,s in [('a','A','education'),('b','B','education'),('c','A','education'),('p','P','education'),('d','D','clinical'),('e','P','education')]}
        self.reg=Registry(self.p,self.r)
        self.record=dict(protocol='SAI/0.1',id='demo',publisher='p',revision=1,classification='FACT',claim='synthetic claim',evidence=['fixture'])
        self.key=self.submit(self.record)
    def submit(self,r): return self.reg.submit(r['publisher'],r,r['revision'],'education','ALL',date(2027,1,1))
    def vote(self,a,decision='APPROVE',key=None): return self.reg.review(a,key or self.key,decision,'fixture review',self.day)
    def admit(self,key=None,r=None): return self.reg.admit(key or self.key,r or self.record,age='UNKNOWN',scope='education',gates={k:'PASS' for k in GATES},today=self.day)
    def approve(self,key=None): self.vote('a',key=key); self.vote('b',key=key)
    def test_pending(self): self.assertTrue(self.admit().startswith('HOLD')); self.vote('a'); self.assertTrue(self.admit().startswith('HOLD'))
    def test_two_reviews(self): self.approve(); self.assertEqual(self.admit(),'ALLOW: FACT')
    def test_self_review(self):
        with self.assertRaises(ValueError): self.vote('p')
    def test_affiliate(self):
        with self.assertRaises(ValueError): self.vote('e')
    def test_scope(self):
        with self.assertRaises(ValueError): self.vote('d')
    def test_duplicate(self):
        self.vote('a')
        with self.assertRaises(ValueError): self.vote('a')
    def test_independence(self):
        self.vote('a')
        with self.assertRaises(ValueError): self.vote('c')
    def test_reject_appeal(self):
        self.vote('a','REJECT'); self.reg.appeal('p',self.key,'contest'); self.assertTrue(self.admit().startswith('HOLD'))
    def test_revoke(self):
        self.approve(); self.reg.revoke('a',self.key,'correction'); self.assertTrue(self.admit().startswith('HOLD'))
    def test_tamper(self):
        self.approve(); self.record['claim']='changed'; self.assertIn('altered',self.admit())
    def test_revision(self):
        self.approve(); r=dict(self.record,revision=2); key=self.submit(r); self.assertEqual(self.admit(),'ALLOW: FACT'); self.approve(key); self.assertTrue(self.admit().startswith('HOLD')); self.assertEqual(self.admit(key,r),'ALLOW: FACT')
    def test_hijack(self):
        with self.assertRaises(ValueError): self.submit(dict(self.record,publisher='q',revision=2))
    def test_history_copy(self):
        h=self.reg.history(); h[0]['action']='fake'; self.assertEqual(self.reg.history()[0]['action'],'SUBMIT')
    def test_no_evidence(self):
        r=dict(self.record,id='empty',evidence=[]); key=self.submit(r)
        with self.assertRaises(ValueError): self.vote('a',key=key)
    def test_revision_bound(self):
        with self.assertRaises(ValueError): self.reg.submit('p',self.record,2,'education','ALL',date(2027,1,1))

import unittest
from engine import plan,rollback
class Tests(unittest.TestCase):
    def setUp(self): self.p=dict(sku='X',name='X',forecast=[10]*14,lead=1,life=5,pack=5,stock=5,transit=5,safety=5,cap=100)
    def test_normal(self): self.assertEqual(plan(self.p)['recommended'],15)
    def test_cap(self): self.p['cap']=12; self.assertEqual(plan(self.p)['recommended'],10); self.assertTrue(plan(self.p)['exception'])
    def test_shelf(self): self.p['life']=1; self.assertEqual(plan(self.p)['recommended'],0)
    def test_overstock(self): self.p['stock']=100; self.assertEqual(plan(self.p)['recommended'],0)
    def test_invalid(self): self.p['lead']=14; self.assertRaises(ValueError,plan,self.p)
    def test_rollback(self): self.assertEqual(rollback(4,0),'base-best'); self.assertEqual(rollback(2,-3),'base-best'); self.assertEqual(rollback(3,-2),'tuned')

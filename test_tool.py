import unittest
from tool import project,compare
class TestDemo(unittest.TestCase):
 def test_growth(self):self.assertAlmostEqual(project(100,.1,2)[-1][1],121)
 def test_zero(self):self.assertEqual(project(0,.2,1),[(0,0),(1,0)])
 def test_decline(self):self.assertEqual(project(100,-1,2)[-1][1],0)
 def test_compare(self):self.assertEqual(len(compare(100,{"a":0,"b":.1},3)),2)
 def test_bad(self):
  for v in [(-1,0,1),(1,2,1),(1,0,101),(float("nan"),0,1)]:
   with self.assertRaises(ValueError):project(*v)

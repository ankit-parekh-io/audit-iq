from main import *
import unittest
class Checks(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual([route(r,POLICY)[0] for r in requests()[6:8]],['Approve','Review'])
    def test_precedence(self):
        self.assertEqual(route(requests()[8],POLICY)[0],'Return')
    def test_resume(self):
        s=Store('test');rows=run(s)['cases']
        self.assertTrue(rows[7]['resumed'])
        self.assertEqual(sum(e['key']=='R108-final' and e['op']=='write' for e in s.log),1)
    def test_bad_snapshot(self):
        s=Store('test');s.put('Intake','queue','R101-ready',dict(request=requests()[0],policy={}))
        with self.assertRaises(ValueError):resume(s,'R101')

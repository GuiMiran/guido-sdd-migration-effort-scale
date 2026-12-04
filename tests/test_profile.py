import unittest
from guido_auditor.profile import assess

class Profile(unittest.TestCase):
    layers=['- BR-001: x','- INV-001: y','### AC-001: x\nBR-001 INV-001\n- Given a\n- When b\n- Then c']
    def get(self,*children):
        xml='<testsuite>'+''.join('<testcase name="AC-001 INV-001">'+c+'</testcase>' for c in children)+'</testsuite>'
        return list(assess(self.layers,xml.encode(),'a'*40)['dimensions'].values())
    def test_duplicate(self):
        self.assertEqual(self.get('','')[3]['measured'],1)
    def test_failure_wins(self):
        self.assertEqual(self.get('','<failure/>')[2]['failed'],['AC-001'])
    def test_skipped(self):
        self.assertEqual(self.get('<skipped/>')[3]['skipped'],['INV-001'])
    def test_unknown(self):
        self.assertEqual(self.get()[2]['unknown'],['AC-001'])
        self.assertEqual(self.get()[5],'NOT_TESTED')
    def test_invalid(self):
        with self.assertRaises(ValueError):
            assess(self.layers,b'<testcase name="AC-999"/>','a'*40)

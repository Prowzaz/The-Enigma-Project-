import unittest
from bombe_starter_simplified import BombeSimulator, crib_alignments, CandidateChecker

class TestStudentBombe(unittest.TestCase):
    def test_invalid_long_crib_has_no_alignment(self): self.assertEqual(crib_alignments('ABC','ABCD'),[])
    def test_contradictory_reciprocal_assignment_rejected(self):
        a=BombeSimulator('ICXMSKDITVZQCTWTMBOYI','CRYPTOGRAPHYANDCODING')
        with self.assertRaises(ValueError): a.propagate(a.menu(0),('I','II','III'),'ABC','C','A')
    def test_short_false_crib_does_not_verify_full_text(self):
        checker=CandidateChecker('ICXMSKDITVZQCTWTMBOYI','CRYPTOGRAPHY',0)
        self.assertFalse(checker.check(('I','II','III'),'AAA',())['matches_crib'])

if __name__=='__main__': unittest.main()

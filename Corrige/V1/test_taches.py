import unittest
from copy import deepcopy
from taches import valide, ordre

class Tests(unittest.TestCase):
    def test_bornes(self):
        for p in (1, 2, 3):
            self.assertTrue(valide(p))
        for p in (0, 4):
            self.assertFalse(valide(p))

    def test_types(self):
        for p in (True, False, 2.0, '2', None):
            with self.subTest(p=p):
                self.assertFalse(valide(p))

    def test_chaine(self):
        self.assertEqual(ordre([('A',1,[]),('B',3,['A'])]), ['A','B'])

    def test_priorite(self):
        self.assertEqual(ordre([('A',1,[]),('B',3,['A']),('C',2,[])]), ['C','A','B'])

    def test_entree_intacte(self):
        lot = [('B', 3, ['A']), ('A', 1, []), ('C', 2, [])]
        avant = deepcopy(lot)
        ordre(lot)
        self.assertEqual(lot, avant)

    def test_blocage(self):
        with self.assertRaises(ValueError):
            ordre([('A',1,['B']),('B',1,['A'])])
        with self.assertRaises(ValueError):
            ordre([('A',1,['Z'])])

    def test_vide(self):
        self.assertEqual(ordre([]), [])

    def test_egalite(self):
        self.assertEqual(ordre([('C',2,[]),('A',2,[])]), ['C','A'])

import unittest
from taches import valide, ordre

class Tests(unittest.TestCase):
    def test_bornes(self):
        for p in (1, 2, 3):
            self.assertTrue(valide(p))
        for p in (0, 4):
            self.assertFalse(valide(p))

import unittest
from main import add, divide
class Tests(unittest.TestCase):
    def test_add(self): self.assertEqual(add(2,3),5)
    def test_negative(self): self.assertEqual(add(-2,2),0)
    def test_divide(self): self.assertEqual(divide(10,2),5)
    def test_zero(self):
        with self.assertRaises(ValueError): divide(1,0)

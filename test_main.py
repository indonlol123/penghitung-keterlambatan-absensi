import unittest
from main import terlambat
class T(unittest.TestCase):
    def test_telat(self): self.assertEqual(terlambat("08:00","08:25"),25)
    def test_tepat(self): self.assertEqual(terlambat("08:00","07:55"),0)
if __name__=="__main__": unittest.main()

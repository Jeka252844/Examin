import unittest
from main import measure, quick_sort, heap_sort

class MeasureTest(unittest.TestCase):
    def test_measure(self):
        data = [5, 2, 9, 1, 5, 6]
        
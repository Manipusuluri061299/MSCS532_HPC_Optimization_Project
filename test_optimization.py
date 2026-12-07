import unittest
from rating import *

class RatingTests(unittest.TestCase):
    def test_equivalence(self):
        for n in (1, 100, 1000):
            f, r = generate(n)
            self.assertEqual(baseline(f,r), indexed(build_index(f),r))
    def test_rounding(self):
        f = [(('VA',1), 10500)]
        r = [(('VA',1), 10)]
        self.assertEqual(baseline(f,r), [11])
        self.assertEqual(indexed(build_index(f),r), [11])
    def test_missing(self):
        for fn in (lambda: baseline([],[(('VA',1),10)]), lambda: indexed({},[(('VA',1),10)])):
            with self.assertRaises(KeyError): fn()
    def test_duplicate(self):
        with self.assertRaises(ValueError): build_index([(1,2),(1,3)])
    def test_empty(self):
        self.assertEqual(baseline([],[]), indexed({},[]))
    def test_repeated_requests(self):
        f,r = generate(10,1)
        self.assertEqual(baseline(f,r*20), indexed(build_index(f),r*20))

if __name__ == '__main__': unittest.main()

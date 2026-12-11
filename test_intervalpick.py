from io import StringIO
from itertools import combinations
import random
import unittest

from intervalpick import Interval, choose, read_jobs


class ScheduleTests(unittest.TestCase):
    def test_combination_beats_single_interval(self):
        a, b, c = Interval('A', 1, 4, 5), Interval('B', 4, 7, 6), Interval('C', 1, 7, 10)
        self.assertEqual(choose([c, b, a]), (11, [a, b]))

    def test_empty_and_nonpositive(self):
        self.assertEqual(choose([]), (0, []))
        self.assertEqual(choose([Interval('A', -2, 1, -3), Interval('B', 1, 3, 0)]), (0, []))

    def test_tie_is_deterministic(self):
        a, b = Interval('A', 2, 5, 3), Interval('B', 2, 5, 3)
        self.assertEqual(choose([b, a]), (3, [a]))

    def test_csv_parser(self):
        self.assertEqual(list(read_jobs(StringIO('name,start,end,weight\n"a,b",1,3,8\n'))),
                         [Interval('a,b', 1, 3, 8)])
        with self.assertRaisesRegex(ValueError, 'CSV line 2'):
            list(read_jobs(StringIO('name,start,end,weight\nA,3,3,4\n')))

    def test_brute_force_oracle(self):
        rng = random.Random(23)
        for _ in range(60):
            jobs = [Interval(str(i), start, start + rng.randint(1, 5), rng.randint(-2, 12))
                    for i in range(8) for start in [rng.randint(-4, 12)]]
            expected = 0
            for n in range(len(jobs) + 1):
                for group in combinations(jobs, n):
                    ordered = sorted(group, key=lambda j: j.start)
                    if all(a.end <= b.start for a, b in zip(ordered, ordered[1:])):
                        expected = max(expected, sum(j.weight for j in group))
            value, picked = choose(jobs)
            self.assertEqual(expected, value)
            self.assertEqual(value, sum(j.weight for j in picked))
            self.assertTrue(all(a.end <= b.start for a, b in zip(picked, picked[1:])))

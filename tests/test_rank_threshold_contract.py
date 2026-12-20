import unittest
from scoring import rank_matches


class RankThresholdContractTest(unittest.TestCase):
    def test_invalid_thresholds_do_not_silently_drop_every_job(self):
        for threshold in (-1, 101, True, 20.5, float('nan'), '20'):
            with self.subTest(threshold=threshold), self.assertRaisesRegex(ValueError, 'min_coverage'):
                rank_matches([], 'Python', min_coverage=threshold)

    def test_inclusive_boundary(self):
        jobs = [{'requirements':['Python']}]
        self.assertEqual(len(rank_matches(jobs, 'Python', min_coverage=100)), 1)
        self.assertEqual(rank_matches(jobs, 'Java', min_coverage=100), [])

import unittest
from models.statistics_lab import calibration, errors, exact_count, normal_band, sample_sd


class StatisticsTests(unittest.TestCase):
    def test_sample_denominator(self):
        self.assertEqual(sample_sd([1, 2, 3]), 1)
        self.assertEqual(sample_sd([4, 4]), 0)

    def test_normal(self):
        self.assertAlmostEqual(normal_band(0, 1, -1, 1), 0.6826894921)
        self.assertGreater(normal_band(0, 1, 9, 10), 0)

    def test_binomial(self):
        self.assertAlmostEqual(exact_count(4, 2, .5), 6/16)
        self.assertAlmostEqual(sum(exact_count(8, k, .3) for k in range(9)), 1)

    def test_errors(self):
        self.assertEqual(errors([0, 0], [0, 4]), dict(mae=2, rmse=8**.5))

    def test_holdout(self):
        for final in [10, 1000]:
            fit = calibration(range(6), [1, 3, 5, 7, 10, final], 4)
            self.assertEqual((fit["intercept"], fit["slope"]), (1, 2))
            self.assertEqual(fit["linear"]["mae"], (1 + abs(final - 11))/2)
            self.assertEqual(fit["baseline"]["mae"], (6 + abs(final - 4))/2)

    def test_invalid_inputs(self):
        for fn, args in [(sample_sd, ([1],)), (sample_sd, ([1, float("nan")],)),
                         (normal_band, (0, 0, 1, 2)), (normal_band, (0, 1, 3, 2)),
                         (exact_count, (2, 3, .5)), (exact_count, (3, 1, 1.1)),
                         (errors, ([1], [1, 2])), (errors, ([], [])),
                         (calibration, ([1, 1, 2], [3, 4, 5], 2)),
                         (calibration, (range(4), range(4), 4))]:
            with self.subTest(fn=fn, args=args), self.assertRaises(ValueError):
                fn(*args)

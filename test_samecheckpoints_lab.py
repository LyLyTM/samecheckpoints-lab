import unittest
from fractions import Fraction

import samecheckpoints_lab as lab


class TestSameCheckpointsLab(unittest.TestCase):
    def test_plain_swing_reverses_sign(self):
        self.assertGreater(lab.PLAIN_EFFECT_32_PP, 0)
        self.assertLess(lab.PLAIN_EFFECT_128_PP, 0)
        self.assertEqual(lab.plain_budget_swing_pp(), Fraction(744, 100))

    def test_implied_native_near_zero(self):
        # 7,44 (plain) - 7,46 (chênh giữa định dạng) = -0,02 điểm.
        self.assertEqual(lab.implied_native_budget_effect_pp(),
                         Fraction(-2, 100))

    def test_nearest_integer_counts(self):
        up, down, swing = lab.nearest_integer_counts()
        self.assertEqual((up, down, swing), (290, -67, 357))
        self.assertAlmostEqual(float(Fraction(290, lab.N_ITEMS) * 100),
                               6.0442, places=4)
        self.assertAlmostEqual(float(Fraction(67, lab.N_ITEMS) * 100),
                               1.3964, places=4)

    def test_ci_half_width_and_se(self):
        self.assertEqual(lab.ci_half_width_pp(), Fraction(81, 100))
        self.assertAlmostEqual(lab.ci_implied_se_pp(), 0.4133, places=4)
        z = float(lab.BUDGET_DIFF_PP) / lab.ci_implied_se_pp()
        self.assertAlmostEqual(z, 18.05, places=2)

    def test_effect_cells(self):
        self.assertEqual(lab.effect_cells_reported(), (2, 4))

    def test_ceiling_headroom(self):
        lo_head, hi_head, spread = lab.ceiling_headroom()
        self.assertEqual((lo_head, hi_head, spread),
                         (Fraction(2, 100), Fraction(3, 100),
                          Fraction(1, 100)))

    def test_relative_effect_depends_on_base(self):
        self.assertEqual(lab.relative_effect_if_base(Fraction(10)),
                         Fraction(604, 1000))
        self.assertAlmostEqual(
            float(lab.relative_effect_if_base(Fraction(90))), 0.0671,
            places=4)

    def test_tulu_identical_share(self):
        share = lab.tulu_identical_share()
        self.assertEqual(share, Fraction(46, 53))
        self.assertAlmostEqual(float(share), 0.8679, places=4)
        self.assertEqual(1 - share, Fraction(7, 53))

    def test_truncation_toy_matches_swing_scale(self):
        # 357 mục đổi trạng thái thuần cửa sổ chấm ~ 7,44 điểm.
        diff = lab.truncation_toy(4000, 3643)
        self.assertEqual(diff, Fraction(357, lab.N_ITEMS) * 100)
        self.assertAlmostEqual(float(diff), 7.4406, places=4)

    def test_rounding_interval(self):
        lo, hi = lab.rounding_interval_2dp_pp(lab.PLAIN_EFFECT_32_PP)
        self.assertEqual(lo, Fraction(6035, 1000))
        self.assertEqual(hi, Fraction(6045, 1000))

    def test_net_items_fractional(self):
        # 6,04% của 4.798 không nguyên: số in là đã làm tròn.
        net = lab.net_items_for_pp(lab.PLAIN_EFFECT_32_PP)
        self.assertNotEqual(net.denominator, 1)
        self.assertAlmostEqual(float(net), 289.7992, places=4)


if __name__ == "__main__":
    unittest.main()

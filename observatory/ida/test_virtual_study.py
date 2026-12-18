"""Run with python -B -m unittest discover -s observatory/ida."""
from dataclasses import replace
from random import Random
import unittest

if __package__:
    from . import virtual_study as study
else:
    import virtual_study as study


class DecisionTests(unittest.TestCase):
    def test_independent_readings(self):
        # Likelihoods for a positive phone cue and a negative strong band cue.
        r = study.Record(True, False, False)
        p = (.68 * .1) / (.68 * .1 + .32 * .9)
        self.assertAlmostEqual(study.forecast(r, True), 4 * (2 * p - 1))
        self.assertEqual(study.schedule([r], False), [True])
        self.assertEqual(study.schedule([r], True), [False])

    def test_uncertainty_and_fallback(self):
        r = study.Record(True, False, True)
        self.assertLess(abs(study.forecast(r, True)), study.MARGIN)
        self.assertEqual(study.schedule([r], True), [False])
        records = [study.Record(i % 2 == 0, None, True) for i in range(24)]
        self.assertEqual(study.schedule(records, True), study.schedule(records, False))

    def test_fatigue_and_cost(self):
        r = study.Record(True, None, False)
        # Phone gross value 1.44. After 8 prompts, 1.15 + .30 exceeds 1.44.
        self.assertEqual(study.schedule([r] * 10, False), [True] * 8 + [False] * 2)
        rows = [study.Moment(r, 4, False)] * 3
        values = list(study.score(rows, [True, False, True], .1))
        self.assertAlmostEqual(sum(net for net, _ in values), 8 - .35 - .45 - .30)
        self.assertAlmostEqual(values[1][0], -.1)

    def test_drift_has_no_early_information(self):
        baseline = study.episode(study.WORLDS["extra_clue"], Random(71))
        drift = study.episode(study.WORLDS["drift"], Random(71))
        self.assertEqual(baseline[:12], drift[:12])
        self.assertNotEqual(baseline[12:], drift[12:])
        self.assertEqual([m.gain for m in baseline], [m.gain for m in drift])


class ComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = {name: study.run(world, pairs=160, seed=811)
                       for name, world in study.WORLDS.items()}

    def test_replay_matches_prompts_and_burden(self):
        for row in self.results.values():
            p = row["policies"]
            self.assertEqual(p["band"]["prompt_rate"], p["replay"]["prompt_rate"])
            self.assertAlmostEqual(p["band"]["cost"], p["replay"]["cost"])
            self.assertEqual(p["self"]["net"], 0)
            for ref, contrast in row["band_minus"].items():
                self.assertAlmostEqual(contrast["net"], p["band"]["net"] - p[ref]["net"])
                self.assertGreater(contrast["mc_se"], 0)
        # Verify slot-by-slot assignment on two explicit pairs. The burden
        # cancels, leaving just the change in gross gains under the swap.
        rng = Random(39)
        world = study.World()
        gap = 0
        for _ in range(2):
            a, b = study.episode(world, rng), study.episode(world, rng)
            x = study.schedule([r.record for r in a], True)
            y = study.schedule([r.record for r in b], True)
            gap += sum((r.gain - s.gain) * (u - v) for r, s, u, v in zip(a, b, x, y))
        actual = study.run(world, pairs=2, seed=39)["band_minus"]["replay"]["net"]
        self.assertAlmostEqual(actual, gap / (4 * study.SLOTS))

    def test_cost_is_charged_on_every_slot(self):
        regular = self.results["extra_clue"]["policies"]
        costly = self.results["costly_band"]["policies"]
        self.assertEqual(regular["phone"], costly["phone"])
        for name in ("band", "replay"):
            self.assertAlmostEqual(regular[name]["net"] - costly[name]["net"], .75)

    def test_simpler_options_can_win(self):
        self.assertGreater(self.results["extra_clue"]["band_minus"]["phone"]["net"], .35)
        for key in ("phone_copy", "costly_band", "drift", "selective_gaps"):
            self.assertLess(self.results[key]["band_minus"]["phone"]["net"], 0, key)
        for name in ("phone", "band", "replay"):
            self.assertLess(self.results["little_help"]["policies"][name]["net"], 0)

    def test_bounds_and_selection(self):
        for row in self.results.values():
            low, high = row["bounds_band_minus_phone"]
            self.assertLessEqual(low, row["band_minus"]["phone"]["net"] + 1e-10)
            self.assertGreaterEqual(high, row["band_minus"]["phone"]["net"] - 1e-10)
        row = self.results["selective_gaps"]
        self.assertGreater(row["observed_only_band_minus_phone"]
                           - row["band_minus"]["phone"]["net"], .2)
        self.assertGreater(row["bounds_band_minus_phone"][1], 0)

    def test_visibility_cannot_affect_decisions(self):
        shown = study.run(study.World(hidden_good=0, hidden_bad=0), pairs=12)
        hidden = study.run(study.World(hidden_good=1, hidden_bad=1), pairs=12)
        self.assertEqual(shown["policies"], hidden["policies"])
        self.assertIsNone(hidden["observed_only_band_minus_phone"])
        for value in shown["bounds_band_minus_phone"]:
            self.assertAlmostEqual(value, shown["band_minus"]["phone"]["net"])
        low, high = hidden["bounds_band_minus_phone"]
        self.assertAlmostEqual(high - low, 8 * hidden["band_phone_disagreement"])

    def test_no_sensor_evidence(self):
        world = replace(study.World(), missing_good=1, missing_bad=1)
        row = study.run(world, pairs=12)
        self.assertEqual(row["band_phone_disagreement"], 0)
        self.assertAlmostEqual(row["band_minus"]["phone"]["net"], -world.wear)
        for value in row["bounds_band_minus_phone"]:
            self.assertAlmostEqual(value, -world.wear)


if __name__ == "__main__":
    unittest.main()

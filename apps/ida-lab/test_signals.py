"""Synthetic fixtures only. Run with python -B -m unittest test_signals."""
import csv
import json
import math
import tempfile
import unittest
from pathlib import Path

import numpy as np

from signals import alpha_uv2, read_windows


class TestAlpha(unittest.TestCase):
    def test_absolute_units_and_dc(self):
        for fs in (128, 160, 256):
            t = np.arange(4 * fs) / fs
            x = 800 + 10 * np.sin(20 * np.pi * t)
            self.assertAlmostEqual(alpha_uv2(x, fs), 50, places=5)
            self.assertAlmostEqual(alpha_uv2(2 * x, fs), 200, places=5)
            self.assertLess(alpha_uv2(np.cos(36 * np.pi * t), fs), 1e-8)
            self.assertEqual(alpha_uv2(np.zeros(len(t)), fs), 0.0)

    def test_independent_two_sided_dft(self):
        # Odd length, even length, both band edges and a Nyquist edge.
        for n, fs in ((641, 160), (640, 160), (96, 24), (100, 25)):
            t = np.arange(n) / fs
            x = np.cos(24 * np.pi * t) + 3 * np.sin(16 * np.pi * t)
            w = np.hanning(n)
            f = np.abs(np.fft.fftfreq(n) * fs)
            f = f[(f >= 8 - 1e-12) & (f <= 12 + 1e-12)]
            amps = np.exp(-2j * np.pi * np.outer(f, t)) @ (w * (x - x.mean()))
            expected = np.sum(abs(amps)**2) / (n * np.dot(w, w))
            self.assertAlmostEqual(alpha_uv2(x, fs), expected, places=11)

    def test_reject_invalid_spectrum(self):
        for x in ([], [0, 0], [[0, 1, 2]], [0, 1, math.nan], [math.inf, 2, 3]):
            with self.assertRaises(ValueError):
                alpha_uv2(x, 160)
        for fs in (None, 0, 23, math.inf, math.nan):
            with self.assertRaises(ValueError):
                alpha_uv2(np.zeros(128), fs)


class TestCSV(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.eeg = Path(temp.name) / "eeg.csv"
        self.pulse = Path(temp.name) / "pulse.csv"
        self.fs = 128
        self.n = self.fs * 4
        t = np.arange(self.n) / self.fs
        self.rows = list(zip(t, np.sin(20 * np.pi * t) * 5 + 800))

    def write(self, rows, header=("t", "TP9"), path=None):
        with (path or self.eeg).open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)

    def get(self, starts=(0,), pulse=False):
        return read_windows(self.eeg, "TP9", self.fs, starts, self.pulse if pulse else None)

    def test_ida_live_shape_precision_and_clock(self):
        start = 74000.125
        t = np.arange(1024) / 256
        header = ("t", "EEG_TP9", "EEG_AF7", "EEG_AF8", "EEG_TP10")
        self.write(((f"{start+s:.5f}", 0, 0, 0, f"{800+7*math.sin(20*math.pi*s):.4f}")
                    for s in t), header)
        a, b = read_windows(self.eeg, "EEG_TP10", 256, [0, start])
        self.assertEqual(a, {"t": 0, "alpha": None, "bpm": None, "reasons": ["eeg:missing"]})
        self.assertAlmostEqual(b["alpha"], math.log(24.5), places=5)
        self.assertIsNone(b["bpm"])
        self.assertEqual(b["reasons"], [])
        json.dumps([a, b], allow_nan=False)

    def test_half_open_independent_modalities_and_future(self):
        pulse = [(0, 60, 1), (1, 62, 1), (2, 64, 1), (3, 66, 1)]
        header = ("t", "bpm", "quality")
        self.write(self.rows)
        self.write(pulse, header, self.pulse)
        first = self.get(pulse=True)[0]
        self.assertEqual(first["bpm"], 63)
        self.assertAlmostEqual(first["alpha"], math.log(12.5), places=5)
        self.write(self.rows + [(4+t, x) for t, x in self.rows])
        self.write(pulse + [(4, 78, 0), (5, 79, 1), (6, 80, 1), (7, 81, 1)],
                   header, self.pulse)
        a, b = self.get((0, 4), pulse=True)
        self.assertEqual(a, first)
        self.assertEqual(b["alpha"], first["alpha"])
        self.assertIsNone(b["bpm"])
        self.assertEqual(b["reasons"], ["pulse:quality"])
        self.write(self.rows + [(4, "bad")])
        self.assertEqual(self.get(pulse=True)[0], first)
        self.write([])
        row = self.get(pulse=True)[0]
        self.assertIsNone(row["alpha"])
        self.assertEqual(row["bpm"], 63)

    def test_window_selection(self):
        self.write(self.rows + [(4, 9999)] + [(8+t, x) for t, x in self.rows])
        a, b, c, d = self.get((-4, 0, 8, 12))
        self.assertEqual(a["reasons"], ["eeg:missing"])
        self.assertFalse(b["reasons"])
        self.assertEqual(b["alpha"], c["alpha"])
        self.assertEqual(d["reasons"], ["eeg:missing"])

    def test_clock_roundoff_and_boundary_ownership(self):
        a, b = 0.02 + 35.387, 4.02 + 35.387
        self.assertLess(b, a + 4)
        self.write([(v+t, x) for v in (a, b) for t, x in self.rows])
        first, second = self.get([a, b])
        self.assertFalse(first["reasons"])
        self.assertEqual(first["alpha"], second["alpha"])

    def test_no_peek_past_last_window(self):
        self.write(self.rows + [(4, "bad"), ("broken later timestamp", "bad")])
        self.assertEqual(self.get()[0]["reasons"], [])

    def test_eeg_timing_and_quality(self):
        rows = self.rows
        cases = {
            "count": rows[1:],
            "duplicate": rows[:5] + rows[4:],
            "timing": rows[:1] + [(1.5/self.fs, 800)] + rows[2:],
            "range": [(0, 1300)] + rows[1:],
            "invalid": [(0, "bad")] + rows[1:],
            "flat": [(t, 800) for t, x in rows],
            "plateau": [(t, 800 if t < .25 else x) for t, x in rows],
            "mains": [(t, x + 30*math.sin(100*math.pi*t)) for t, x in rows],
        }
        for reason, data in cases.items():
            with self.subTest(reason=reason):
                self.write(data)
                row = self.get()[0]
                self.assertIsNone(row["alpha"])
                self.assertIn("eeg:" + reason, row["reasons"])
        self.write([(t, x, int(t > 0)) for t, x in rows], ("t", "TP9", "quality"))
        self.assertEqual(self.get()[0]["reasons"], ["eeg:quality"])

    def test_pulse_rejection(self):
        self.write(self.rows)
        cases = {
            "count": [(1, 70, 1), (2, 70, 1), (3, 70, 1)],
            "missing": [],
            "duplicate": [(0, 70, 1), (1, 70, 1), (1, 70, 1), (3, 70, 1)],
            "timing": [(i / 4, 70, 1) for i in range(16) if i != 7],
            "quality": [(i, 70, "") for i in range(4)],
            "invalid": [(i, "nan", 1) for i in range(4)],
        }
        for reason, pulse in cases.items():
            with self.subTest(reason=reason):
                self.write(pulse, ("t", "bpm", "quality"), self.pulse)
                row = self.get(pulse=True)[0]
                self.assertIsNotNone(row["alpha"])
                self.assertIsNone(row["bpm"])
                self.assertIn("pulse:" + reason, row["reasons"])

    def test_bad_structure(self):
        for rows in ([(0, 1), (-1, 1)], [("nan", 1)], [(0, 1, 2)]):
            self.write(rows)
            with self.assertRaises(ValueError):
                self.get()
        for header in (("t", "TP9", "TP9"), ("t", "TP10"), ("time", "TP9")):
            self.write([], header)
            with self.assertRaises(ValueError):
                self.get()
        self.write(self.rows)
        self.write([], ("t", "bpm"), self.pulse)
        with self.assertRaises(ValueError):
            self.get(pulse=True)
        for starts in ((0, 3), (4, 0), (math.inf,)):
            with self.assertRaises(ValueError):
                self.get(starts)
        for name in (None, "", "t", "quality", "missing"):
            with self.assertRaises(ValueError):
                read_windows(self.eeg, name, 128, [0])


if __name__ == "__main__":
    unittest.main()

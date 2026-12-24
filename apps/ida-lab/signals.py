"""Offline feature extraction from prealigned session CSVs. See SIGNALS.md."""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np


def _rate(fs):
    try:
        fs = float(fs)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("declare the sampling rate in Hz") from exc
    if not math.isfinite(fs) or fs < 24:
        raise ValueError("fs must be finite and at least 24 Hz")
    return fs


def alpha_uv2(x, fs):
    """One-sided Hann periodogram integrated over 8–12 Hz, in µV².

    x must be one finite, uniformly sampled channel in µV. This pure
    spectral calculation has no artifact thresholds, log transform or floor.
    """
    return _powers(x, fs)[0]


def _powers(x, fs):
    fs = _rate(fs)
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or len(x) < 3 or not np.isfinite(x).all():
        raise ValueError("expected a finite 1-D EEG vector of at least three samples")
    n = len(x)
    w = np.hanning(n)
    spectrum = np.fft.rfft((x - x.mean()) * w)
    # Density divides by fs * sum(w²). Integrating multiplies by fs/n.
    power = np.abs(spectrum) ** 2 / (n * np.dot(w, w))
    power[1:(-1 if n % 2 == 0 else None)] *= 2
    k_fs = np.arange(power.size) * fs
    keep = (8 * n <= k_fs) & (k_fs <= 12 * n)
    if not np.any(keep):
        raise ValueError("no Fourier bins in 8–12 Hz for this length and rate")
    result = float(power[keep].sum())
    if not math.isfinite(result):
        raise ValueError("nonfinite EEG power")
    line = np.zeros_like(keep)
    for hz in (50, 60):
        if fs >= 2 * hz:
            line |= np.abs(k_fs - hz * n) <= 0.5 * n
    return result, bool(power[line].sum() > 0.5 * power.sum())


def _number(text):
    try:
        return float(text)
    except ValueError:
        return math.nan


def _blocks(path, column, starts, *, pulse=False):
    """Read one layout in timestamp order, keeping only the current block."""
    # An affine clock offset can round adjacent boundaries in opposite
    # directions. Never include a sample at the start of the next block.
    ends = [min(t + 4, u) for t, u in zip(starts, starts[1:] + [math.inf])]
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        header = [v.strip() for v in next(rows, [])]
        if not header or "" in header or len(header) != len(set(header)):
            raise ValueError("missing, empty or duplicate CSV header")
        required = {"t", column}
        if pulse:
            required.add("quality")
        if not required.issubset(header):
            raise ValueError("required CSV columns: " + ", ".join(sorted(required)))
        it, ix = header.index("t"), header.index(column)
        iq = header.index("quality") if "quality" in header else None
        previous = -math.inf
        block = []
        index = 0
        for row in rows:
            if not row:
                continue
            if len(row) <= it:
                raise ValueError(f"wrong CSV row width at line {rows.line_num}")
            t = _number(row[it])
            if not math.isfinite(t) or t < previous:
                raise ValueError(f"invalid or reversed clock at line {rows.line_num}")
            previous = t
            while index < len(starts) and t >= ends[index]:
                yield block
                block = []
                index += 1
            if index == len(starts):
                return
            if len(row) != len(header):
                raise ValueError(f"wrong CSV row width at line {rows.line_num}")
            if t >= starts[index]:
                clean = iq is None or _number(row[iq]) == 1
                block.append((t, _number(row[ix]), clean))
        while index < len(starts):
            yield block
            block = []
            index += 1


def _eeg(block, start, fs):
    if not block:
        return None, ["eeg:missing"]
    t, x, quality = np.asarray(block).T
    reasons = []
    if len(t) != int(4 * fs):
        reasons.append("eeg:count")
    step = np.diff(t) * fs
    if np.any(step == 0):
        reasons.append("eeg:duplicate")
    if ((t[0] - start) * fs > 1.1 or (start + 4 - t[-1]) * fs > 1.1
            or np.any(np.abs(step - 1) > 0.1)
            or np.any(np.abs((t - t[0]) * fs - np.arange(len(t))) > 0.25)):
        reasons.append("eeg:timing")
    if not quality.all():
        reasons.append("eeg:quality")
    if not np.isfinite(x).all():
        reasons.append("eeg:invalid")
    else:
        # Use excursion, since the recorder can carry a large DC offset.
        excursion = float(x.max()) - float(x.min())
        if excursion < 0.5:
            reasons.append("eeg:flat")
        if excursion > 150:
            reasons.append("eeg:range")
        # A repeated identical code may indicate partial clipping or a stall.
        edges = np.flatnonzero(np.r_[True, x[1:] != x[:-1], True])
        if np.max(np.diff(edges)) >= max(4, math.ceil(fs / 32)):
            reasons.append("eeg:plateau")
    if reasons:
        return None, reasons
    power, mains = _powers(x, fs)
    if mains:
        return None, ["eeg:mains"]
    if power <= 0:
        return None, ["eeg:zero-power"]
    return math.log(power), []


def _pulse(block, start):
    if not block:
        return None, ["pulse:missing"]
    t, x, quality = np.asarray(block).T
    reasons = []
    if not quality.all():
        reasons.append("pulse:quality")
    if not np.isfinite(x).all() or np.any((x < 20) | (x > 250)):
        reasons.append("pulse:invalid")
    if len(t) < 4:
        reasons.append("pulse:count")
    dt = np.diff(t)
    if np.any(dt == 0):
        reasons.append("pulse:duplicate")
    if len(dt):
        step = float(np.median(dt))
        if (step > 1.05 or abs(len(t) * step - 4) > 0.5 * step
                or t[0] - start > 1.25 * step
                or start + 4 - t[-1] > 1.25 * step
                or np.any(np.abs(dt - step) > 0.25 * step)):
            reasons.append("pulse:timing")
    return (None, reasons) if reasons else (float(x.mean()), [])


def read_windows(eeg_path, channel, fs, starts, pulse_path=None):
    """Return one result per ordered, nonoverlapping [start, start+4) window.

    Times must already share one clock in seconds. A missing optional pulse
    stream is reported as bpm=None without invalidating the EEG.
    """
    fs = _rate(fs)
    if not (4 * fs).is_integer():
        raise ValueError("fs must give an integer number of samples in four seconds")
    if not isinstance(channel, str) or channel.strip() in {"", "t", "quality"}:
        raise ValueError("name one EEG channel")
    starts = [float(v) for v in starts]
    for i, t in enumerate(starts):
        if not math.isfinite(t) or t + 4 <= t or (i and starts[i - 1] + 4 - t > 1e-9):
            raise ValueError("starts must be finite, ordered and at least four seconds apart")
    result = []
    for t, block in zip(starts, _blocks(eeg_path, channel.strip(), starts), strict=True):
        alpha, reasons = _eeg(block, t, fs)
        result.append({"t": t, "alpha": alpha, "bpm": None, "reasons": reasons})
    if pulse_path is not None:
        for row, block in zip(result, _blocks(pulse_path, "bpm", starts, pulse=True), strict=True):
            row["bpm"], reasons = _pulse(block, row["t"])
            row["reasons"].extend(reasons)
    return result

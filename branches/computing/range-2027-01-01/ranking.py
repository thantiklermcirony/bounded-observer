"""Streaming unweighted binary ROC AUC and AP for finite native binary16 scores."""
from fractions import Fraction
import numpy as np

# All 31 * 1024 magnitudes per sign, with the two zeros identified.
OFFSET = 0x7BFF
K = 2 * OFFSET + 1
LIMIT = np.iinfo(np.int64).max


def _keys(x):
    bits = x.view(np.uint16)
    mag = (bits & 0x7fff).astype(np.int32)
    if (mag > OFFSET).any():
        raise ValueError("scores must be finite")
    return OFFSET + np.where(bits >= 0x8000, -mag, mag)


class BinaryRanks:
    """Two integer counts per numerical score. Call update once per batch."""
    def __init__(self):
        self._counts = np.zeros((2, K), dtype=np.int64)
        self.size = 0

    def update(self, labels, scores):
        y, x = np.asarray(labels), np.asarray(scores)
        if x.dtype != np.float16 or x.ndim != 1 or y.shape != x.shape:
            raise ValueError("equal 1-D shapes and native float16 scores required")
        if y.dtype.kind not in "iub" or not ((y == 0) | (y == 1)).all():
            raise ValueError("expected integer or boolean binary labels")
        if self.size + len(x) > LIMIT:
            raise OverflowError("int64 count limit")
        keys = _keys(x) + K * y.astype(np.int32)
        self._counts += np.bincount(keys, minlength=2*K).reshape(2, K)
        self.size += len(x)
        return self

    def merge(self, other):
        if not isinstance(other, BinaryRanks):
            raise TypeError("expected BinaryRanks")
        if self.size + other.size > LIMIT:
            raise OverflowError("int64 count limit")
        self._counts += other._counts
        self.size += other.size
        return self

    def _totals(self):
        p = int(self._counts[1].sum())
        if not 0 < p < self.size:
            raise ValueError("both classes required")
        return p, self.size-p

    def scores(self):
        """Return (ROC AUC, noninterpolated AP) rounded in binary64."""
        p, n = self._totals()
        neg, pos = self._counts[:, ::-1]
        tp, fp = pos.cumsum(), neg.cumsum()
        used = pos > 0
        mass = pos[used].astype(np.float64) / p
        wins = (n - fp[used]) + 0.5 * neg[used]
        auc = np.sum(mass * (wins / n))
        ap = np.sum(mass * (tp[used] / (tp[used] + fp[used])))
        return float(auc), float(ap)

    def exact_auc(self):
        """No floating point in this path. Uses Python integers for products."""
        p, n = self._totals()
        twice = below = 0
        for a, b in zip(*self._counts):
            twice += int(b) * (2*below + int(a))
            below += int(a)
        return Fraction(twice, 2*p*n)

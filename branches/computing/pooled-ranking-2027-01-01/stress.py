"""Finite binary16 ranking check, one CPU process. Use the sibling range study."""
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import sys
import tracemalloc
import warnings

import numpy as np
import sklearn
from sklearn.metrics import roc_auc_score, average_precision_score

base = Path(__file__).resolve().parent.parent / "range-2027-01-01"
sys.path.insert(0, str(base))
from ranking import BinaryRanks, K

if not __debug__:
    raise ValueError("Enable assertions")
print(sys.version.split()[0], np.__version__, sklearn.__version__)
for line in (base / "SHA256SUMS.txt").read_text().splitlines():
    digest, fname = line.split()
    assert hashlib.sha256((base / fname).read_bytes()).hexdigest() == digest
print("9 source hashes match the supplied study")

# A gets the last positive wrong on every negative.
# B misses two positives against one negative, including a half-loss in the tied case.
for m in [3, 2]:
    y = np.array([1]*2049+[0]*m)
    a = np.array([3]*2048+[1]+[2]*m, np.float16)
    b = np.array([3]*2047+[1 if m == 3 else 2,1]+[2]+[0]*(m-1), np.float16)
    values = []
    for name,x in zip("AB",[a,b]):
        pairs = x[:2049,None].astype(float) - x[None,2049:].astype(float)
        oracle = Fraction(2*int((pairs>0).sum()) + int((pairs==0).sum()), 2*pairs.size)
        with warnings.catch_warnings(record=True) as warn:
            warnings.simplefilter("always")
            raw = roc_auc_score(y,x)
        promoted = roc_auc_score(y,x.astype(float))
        counted = BinaryRanks().update(y,x)
        assert counted.exact_auc() == oracle
        assert abs(float(oracle)-promoted) < 1e-15
        assert abs(float(oracle)-counted.scores()[0]) < 1e-15
        print(len(y),name,"native",raw,"warnings",len(warn),"promoted",promoted,"exact",oracle)
        values.append((raw,oracle))
    assert values[0][1] < values[1][1]
    print("strict native reversal",values[0][0] > values[1][0])

for n in (32759,32760,65519,65520):
    y = np.tile([1,0],n)
    x = np.zeros(2*n,np.float16)
    with warnings.catch_warnings(record=True) as warn:
        warnings.simplefilter("always")
        raw = roc_auc_score(y,x), average_precision_score(y,x)
    counted = BinaryRanks().update(y,x)
    assert counted.scores() == (0.5,0.5)
    print("all tied, per class",n,"native",raw,"warnings",len(warn),"counted",counted.scores())

# Persistent and peak allocations. Exclude inputs. Observe update plus scores, no exact_auc call.
rng = np.random.default_rng(0)
y = rng.integers(0,2,1_000_000)
x = rng.uniform(.01,.99,len(y)).astype(np.float16)
for n in (1_000_000,16_384):
    tracemalloc.start()
    state = BinaryRanks()
    for i in range(0,len(y),n):
        state.update(y[i:i+n],x[i:i+n])
    scores = state.scores()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print("batch",n,"counters",state._counts.nbytes,"traced peak bytes",peak)
    if n == len(y):
        first = scores
    assert scores == first
v = math.comb(500000+K-1,K-1)
print("dense bits",state._counts.nbytes*8,"min fixed bits at 500k per class",(v*v-1).bit_length())

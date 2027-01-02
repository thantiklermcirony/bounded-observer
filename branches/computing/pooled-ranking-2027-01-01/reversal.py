"""Show a strict ROC AUC reversal, with exact pair scoring as oracle."""
from fractions import Fraction
import warnings
import numpy as np
from sklearn.metrics import roc_auc_score

y = np.array([1]*2049 + [0,0])
a = np.array([3]*2048 + [1] + [2,2], dtype=np.float16)
b = np.array([3]*2047 + [2,1] + [2,0], dtype=np.float16)

def exact(x):
    score = sum(2*int(p > n) + int(p == n) for p in x[:-2] for n in x[-2:])
    return Fraction(score, 2*2049*2)

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    native = [roc_auc_score(y,x) for x in (a,b)]
wide = [roc_auc_score(y,x.astype(np.float64)) for x in (a,b)]
oracle = [exact(x) for x in (a,b)]
assert oracle == [Fraction(2048,2049), Fraction(2731,2732)]
assert all(abs(float(v)-w) < 1e-15 for v,w in zip(oracle,wide))
print("Native",native,"warnings",len(caught))
print("Promoted",wide)
print("Exact",*[str(v) for v in oracle])
print("Native order reversed",native[0] > native[1] and oracle[0] < oracle[1])

"""Use the same already-quantized scores for every method. Time both metrics."""
import statistics
import timeit
import warnings
import numpy as np
import sklearn
from sklearn.metrics import average_precision_score, roc_auc_score, confusion_matrix_at_thresholds
from ranking import BinaryRanks


def reference(y, x):
    return float(roc_auc_score(y,x)),float(average_precision_score(y,x))


print("scikit-learn", sklearn.__version__, "NumPy",np.__version__)
for n in (2_000, 200_000, 1_000_000):
    rng = np.random.default_rng(0)
    y = rng.integers(0,2,n)
    x = rng.uniform(.01,.99,n).astype(np.float16)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        raw = reference(y,x)
    def wide():
        return reference(y,x.astype(np.float64))
    def stream():
        return BinaryRanks().update(y,x).scores()
    def single():
        tn,fp,fn,tp,_ = confusion_matrix_at_thresholds(y,x.astype(np.float64))
        mass = np.diff(tp,prepend=0)/tp[-1]
        neg = np.diff(fp,prepend=0)
        return np.sum(mass*((tn+0.5*neg)/fp[-1])),np.sum(mass*(tp/(tp+fp)))
    ref = wide()
    np.testing.assert_allclose(single(),ref,rtol=1e-13)
    got = stream()
    np.testing.assert_allclose(got,ref,rtol=1e-13)
    print(n,"native",raw,"warnings",len(caught),"promoted",ref,"counted",got)
    times = [statistics.median(timeit.repeat(f,number=1,repeat=7)) for f in (wide,single,stream)]
    print("median ms (two calls, one sort, counted)",*[round(t*1000,3) for t in times],
          "ratio",round(times[1]/times[2],2))

# Independent control with heavy quantization and ties on an offline dataset.
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

data = load_digits()
A,B,c,d = train_test_split(data.data/16., (data.target==8).astype(int),
                           test_size=.35, random_state=47)
model = LogisticRegression(max_iter=300).fit(A,c)
z = model.decision_function(B).astype(np.float16)
base = reference(d,z.astype(np.float64))
# Repeating a labelled set cannot change either metric. These aren't new samples.
y, x = np.tile(d,512), np.tile(z,512)
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    raw = reference(y,x)
tally = BinaryRanks()
for start in range(0,len(x),16384):
    tally.update(y[start:start+16384],x[start:start+16384])
np.testing.assert_allclose(tally.scores(),base,rtol=1e-13)
print("digits vs 8", len(d), "tiled to", len(y), "native tiled",raw,
      "base promoted",base,"streaming tiled",tally.scores())
print("digits native original",reference(d,z))

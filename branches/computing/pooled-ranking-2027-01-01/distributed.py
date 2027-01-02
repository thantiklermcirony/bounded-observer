"""Two real CPU XGBoost workers. No model training, external data, or rounding of scores."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import math
import multiprocessing
import os
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent / "deps"))
import numpy as np
import scipy
import xgboost as xgb
from xgboost import collective as coll
from xgboost.tracker import RabitTracker

LEVELS = np.array([-1, 0, 1, 2, 3], dtype=np.float32)
ROWS = np.array([(int(i < 10), 2*w + int(i < 10), 1 if i < 9 else -1 if i == 9 else 0)
                 for w in range(2) for i in range(20)], dtype=np.float32)
LAYOUTS = {"blocked": np.arange(40)//20, "striped": np.arange(40)%2,
           "class-only": ROWS[:, 0].astype(int)}


def oracle(y, score):
    p, n = score[y == 1].tolist(), score[y == 0].tolist()
    return Fraction(sum(2*(a > b) + (a == b) for a in p for b in n),
                    2*len(p)*len(n))


def evaluate(y, score):
    data = xgb.DMatrix(np.zeros((len(y), 1), dtype=np.float32), label=y,
                       base_margin=score, nthread=1)
    model = xgb.Booster({"objective": "binary:logitraw", "eval_metric": "auc",
                         "device": "cpu", "n_jobs": 1, "nthread": 1, "verbosity": 0},
                        cache=[data])
    assert model.num_boosted_rounds() == 0
    predictions = model.predict(data, output_margin=True)
    np.testing.assert_array_equal(predictions, score)
    report = model.eval_set([(data, "test")])
    return float(report.split("test-auc:")[1]), predictions


def merge(y, score):
    keys = np.searchsorted(LEVELS, score)
    np.testing.assert_array_equal(LEVELS[keys], score)
    counts = np.bincount(keys+len(LEVELS)*y.astype(int), minlength=2*len(LEVELS))
    totals = coll.allreduce(counts.astype(np.int64), coll.Op.SUM)
    n, p = totals.reshape(2, -1).tolist()
    assert sum(n) == sum(p) == 20
    return Fraction(sum(pi*(2*sum(n[:i])+n[i]) for i, pi in enumerate(p)),
                    2*sum(p)*sum(n))


def worker(index, config):
    result = {}
    with coll.CommunicatorContext(**config, dmlc_task_id=str(index), dmlc_timeout=30):
        assert coll.get_world_size() == 2
        rank = coll.get_rank()
        for name, assignment in LAYOUTS.items():
            rows = ROWS[assignment == rank]
            for model in (1, 2):
                native, pred = evaluate(rows[:, 0], rows[:, model])
                result[name, model] = native, merge(rows[:, 0], pred)
    return rank, result


def main():
    print("Python", sys.version.split()[0], "XGBoost", xgb.__version__,
          "NumPy", np.__version__, "SciPy", scipy.__version__, flush=True)
    pooled = {}
    for key in (1, 2):
        native, _ = evaluate(ROWS[:, 0], ROWS[:, key])
        pooled[key] = oracle(ROWS[:, 0], ROWS[:, key])
        print("Pooled", "AB"[key-1], "native", native, "oracle", pooled[key], flush=True)
        assert abs(native-float(pooled[key])) < 1e-12
    tracker = RabitTracker(host_ip="127.0.0.1", n_workers=2, timeout=30)
    tracker.start()
    with ProcessPoolExecutor(2, mp_context=multiprocessing.get_context("spawn")) as pool:
        tasks = [pool.submit(worker, j, tracker.worker_args()) for j in range(2)]
        results = dict(task.result(timeout=70) for task in tasks)
    tracker.wait_for(timeout=30)
    assert set(results) == {0, 1}
    for name in LAYOUTS:
        for key in (1, 2):
            expected = float("nan") if name == "class-only" else (
                1.0 if (name, key) == ("blocked", 1) else float(pooled[key]))
            actuals = [results[j][name, key] for j in range(2)]
            print(name, "AB"[key-1], "native", [v for v, _ in actuals],
                  "expected", expected, "merged", *(r for _, r in actuals), flush=True)
            for v, r in actuals:
                assert math.isnan(v) if math.isnan(expected) else abs(v-expected) < 1e-12
                assert r == pooled[key]
    print("Both workers matched all predictions. The exact merged scores survived all layouts.")


if __name__ == "__main__":
    main()

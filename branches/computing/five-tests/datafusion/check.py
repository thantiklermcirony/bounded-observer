"""Compare DataFusion's native two-row VAR_POP and a LAG expression to fractions."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isclose
from pathlib import Path

import datafusion
import pyarrow as pa


N = 2**52
SQL = Path(__file__).with_name("two_rows.sql").read_text(encoding="utf8")
PAIR_ONLY = Path(__file__).with_name("pair_only.sql").read_text(encoding="utf8")
DEMO = {
    "base": (0, 1, 1),
    "up": (N, N + 1, N + 1),
    "down": (N + 1, N, N),
    "flat": (N + 1, N + 1, N + 1),
    "gaps": (N, None, None, N + 1, N + 2),
}


def oracle(frame):
    values = [Fraction(x) for x in frame if x is not None]
    if not values:
        return None
    mean = sum(values) / len(values)
    return sum((x - mean)**2 for x in values) / len(values)


def run(series, demo=False):
    ctx = datafusion.SessionContext(datafusion.SessionConfig().with_target_partitions(1))
    if demo:
        query = SQL
    else:
        # Exercise the same SQL over one batch containing many partitions.
        rows = [(name, i, x) for name, values in series.items()
                for i, x in enumerate(values, 1)]
        names, indices, data = zip(*rows)
        batch = pa.record_batch(
            [pa.array(names), pa.array(indices), pa.array(data, type=pa.int64())],
            names=["series_id", "i", "raw_x"],
        )
        ctx.register_record_batches("readings", [[batch]])
        query = "WITH typed AS (" + SQL.split("typed AS (", 1)[1]
    table = ctx.sql(query).to_pydict()
    keys = list(zip(table["series_id"], table["i"]))
    expected_keys = [(name, i) for name in sorted(series)
                     for i in range(1, len(series[name]) + 1)]
    if keys != expected_keys:
        raise AssertionError("Missing, reordered or duplicated output rows")
    if not demo:
        separate = ctx.sql(PAIR_ONLY).to_pydict()
        if separate != {k: table[k] for k in ("series_id", "i", "pair_variance")}:
            raise AssertionError("Standalone LAG query differs from the comparison")
    counts = Counter()
    for j, (name, i) in enumerate(keys):
        frame = series[name][max(0, i - 2):i]
        if table["x"][j] != frame[-1]:
            raise AssertionError(("Unexpected cast", name, i))
        exact = oracle(frame)
        native = table["native_variance"][j]
        pair = table["pair_variance"][j]
        if pair != exact:
            raise AssertionError(("LAG disagrees with oracle", name, i, pair, exact))
        if exact is None or native is None:
            wrong = native != exact
        else:
            wrong = not isclose(native, float(exact), rel_tol=0, abs_tol=1e-12)
        counts["rows"] += 1
        counts["native_misses"] += wrong
        counts["negative"] += native is not None and native < -1e-12
        counts["empty"] += exact is None
        if demo:
            print(f"{name:5} {i}  {str(exact):>5}  {str(native):>23}  {str(pair):>5}")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="fail on native discrepancies too")
    args = parser.parse_args()
    print("DataFusion", datafusion.__version__, "PyArrow", pa.__version__)
    print("case  i  exact                   native    lag")
    demo = run(DEMO, demo=True)
    failures = demo["native_misses"]
    for offset in (0, N):
        cases = {f"s{i:02}": tuple(None if x is None else x + offset for x in triplet)
                 for i, triplet in enumerate(product((None, 0, 1, 2), repeat=3))}
        counts = run(cases)
        failures += counts["native_misses"]
        print(f"offset={offset} partitions={len(cases)} rows={counts['rows']} "
              f"empty_frames={counts['empty']} native_misses={counts['native_misses']} "
              f"negative={counts['negative']} lag_misses=0")
    if args.strict and failures:
        raise SystemExit("Native VAR_POP differed from the exact oracle")


if __name__ == "__main__":
    main()

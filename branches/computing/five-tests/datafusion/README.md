# Can a constant pair have negative variance?

Two equal readings have population variance zero. In a local run of Apache DataFusion **56.0.0**, a two-row window reported **−0.75** for an equal pair after a larger reading left the frame. Reversing the direction of the step instead gave **1** for another equal pair.

[Run the SQL example](two_rows.sql) · [Use the two-row workaround](pair_only.sql) · [Check against exact arithmetic](check.py) · [Recorded output](results.txt)

## Three readings separate two effects

Let `N = 2^52`. The inputs below are integers exactly representable as `DOUBLE`. Each frame contains the current row and at most one preceding row in its own series.

| Series | Three readings | Native variance at row 2 | Native variance at row 3 |
|---|---|---:|---:|
| Base | 0, 1, 1 | 0.25 | 5.55 × 10⁻¹⁷ |
| Up | N, N+1, N+1 | 0.5 | 1 |
| Down | N+1, N, N | 0 | −0.75 |
| Flat | N+1, N+1, N+1 | 0 | 0 |

The first three series all have exact variances **0.25 then 0**. At row 2 nothing has expired, so a repair limited to removing old rows would leave a separate accuracy question. At row 3, Up and Flat have exactly the same final readings. Only the discarded reading differs.

## A SQL workaround for two rows

For two values, the deviations from the mean are opposite halves of their difference. Their average squared deviation is therefore `((x - previous_x) / 2)²`. The [standalone query](pair_only.sql) obtains the preceding physical row with `LAG`. One non-null reading returns zero. An all-null frame returns SQL `NULL`. A missing row at the start of a partition behaves like a null predecessor.

Supply `readings(series_id, i, raw_x)` with a unique order `i` within each series. Keep null rows in place. This formula is specific to population variance over `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW`. It assumes finite values and ordinary floating-point range. Larger windows, sample variance, ties in the ordering, nonfinite values, and extreme overflow or underflow require separate treatment.

## Reproduce

In a fresh Python environment run

~~~sh
python -m pip install datafusion==56.0.0 pyarrow==27.0.0
python check.py
~~~

The checker uses exact rational means and squared deviations from the original integers. It verifies the casts and row order. In addition to the example, it enumerates all 64 length-three sequences drawn from `NULL, 0, 1, 2`, then repeats the test after adding `N` to every non-null reading. Each run includes 24 frames with no non-null values.

| Offset | Frames | Native errors above 10⁻¹² or null mismatches | Native results below −10⁻¹² | Workaround mismatches |
|---|---:|---:|---:|---:|
| 0 | 192 | 0 | 0 | 0 |
| 2⁵² | 192 | 42 | 3 | 0 |

Both SQL versions of the workaround matched the oracle exactly on this sweep. The default check fails for any workaround discrepancy and reports the native results. Run `python check.py --strict` to fail on native discrepancies too. The strict run returned exit code 1 on the tested build. The counts describe these constructed inputs only.

## Prior work and scope

Ryker-shi reported history-dependent sliding variance with five-row frames in [Apache DataFusion issue #28099](https://github.com/apache/datafusion/issues/28099). The proposed fix by kr1shhna in [pull request #28837](https://github.com/apache/datafusion/pull/28837) includes centering the running mean and selectively rebuilding a frame after retraction. Its [reviewed revision](https://github.com/apache/datafusion/commit/e39337f4acec0c24e2ef552f57dd270481561a3e) also covers covariance and related statistics. The request was open when checked on 31 December 2026 UTC.

This independent regression example adds the two-row translation and reversal checks and an executable workaround. We tested the released Python package. We did not run the proposed upstream fix or establish that the example fails on that revision.

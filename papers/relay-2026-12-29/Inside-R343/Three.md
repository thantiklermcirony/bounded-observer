# Three settings that separate two ways of receiving a phase

**Daniel John Murray · Bounded Observer · R343 · Proposed experiment, no new trials**

[Guide](README.md) · [Mathematics](Copies.md) · [Relative inputs](Relative.md) · [Replay](three.py) · [Results](three.txt)

A sharp peak between two low readings is hard to produce when the three input states are almost indistinguishable. This gives a small test that does not require an observer to reconstruct the whole apparatus.

## A retrospective choice

The following consecutive settings were chosen after inspecting the [Bao curve](../Inside-R341/Bao60.csv). Rows start at zero. The plotted means are processed quantities with readout correction. See [provenance and limitations](../Inside-R341/Sources.md).

| Row | Angle in radians | Mean | Printed bar |
|---:|---:|---:|---:|
| 56 | 2.884085059033183 | 0.04169062 | 0.00135870 |
| 57 | 2.935586577944489 | 0.35111833 | 0.00641908 |
| 58 | 2.9870880968557958 | 0.03964789 | 0.00195146 |

Use full decimals in the computation. For left, centre and right probabilities define $T=p_C-q(p_L+p_R)$. With $q=1$, the printed score is about 0.26978. **Every** response within three bars at these three settings has $T\ge0.24059211$. A [sixty-call schedule](../Inside-R341/Experiment.md) exists within that tolerance on the whole curve. An arbitrary sixty-call device need not have such a peak.

## A bound for every measurement in the restricted classes

Let $s=1$ for independent signal copies with an axis, $s=2$ for the [common-rotation invariant family](Relative.md) with two product banks. In the latter case give the reader the favourable symmetric orientation and allow arbitrary effects. Write $n$ for the total copy count. Use equally spaced settings with gap $d=0.051501518911306832$ about the printed centre. The adjacent overlaps are $a=\cos^n(d/(2s))$ and the outer overlap is $b=\cos^n(d/s)$.

The operator $M=|C\rangle\langle C|-q(|L\rangle\langle L|+|R\rangle\langle R|)$ has at most one positive eigenvalue for $q>0$, since its restriction to the orthogonal complement of the centre is nonpositive. For any effect, $\mathrm{tr}(EM)$ is at most the sum of the positive eigenvalues. The antisymmetric difference of neighbours is orthogonal to the centre and the symmetric sum. The latter sum divided by $\sqrt2$ has squared norm $1+b$ and overlap $\sqrt2a$ with the centre. On this two-vector span the positive root, or zero if there is none, solves

$$
t^2+(q(1+b)-1)t-q(1+b-2a^2)=0.
$$

This follows by taking the trace and determinant of the difference of the two rank-one terms, adjoining a zero direction if needed. The root lies in $[0,1]$. Lowering positive $a$ or increasing $b$ lowers the polynomial there, so the upper enclosure uses those endpoints. Each outer angle differs from the symmetric grid by at most $\Delta<10^{-13}$. Add $4qn\Delta$ to cover both shifts by the tensor product bound.

| $q$ | Minimum score for the target | Input limit | Maximum score bound |
|---:|---:|---|---:|
| 1 | 0.24059211 | 600 signals with an axis | 0.17259341 |
| 1 | 0.24059211 | 2,400 total, two banks | 0.17266153 |
| 1.5 | 0.19495762 | 771 signals with an axis | 0.19463360 |
| 1.5 | 0.19495762 | 3,086 total, two banks | 0.19489926 |

These upper bounds include all smaller counts by ignoring surplus inputs. The stronger exclusions rely on narrow numerical gaps. The first two rows leave more room for an actual test.

## A prospective design to freeze before new data

1. Preselect the three angles, $q=1$, devices, raw binary outcome, all quality controls and a fixed sample count. Randomize order with 12,000 independent fresh trials per angle. Reset between trials. Keep the angle labels away from the reader and include every attempted trial under an agreed binary rule. An invalid run should be reported as invalid.
2. Audit whether the preparation is an independent product, whether any shared angle reference is present, and whether control leakage, drift and readout bias permit a combined bound of 0.002 in the mean at each setting. Verify independence or replace the following analysis. These are requirements for using the bound, with no claim they have been met.
3. Compare a low-score hypothesis $T\le0.173$ against a separated high-score hypothesis $T\ge0.2405$. Use a threshold of 0.2065 on the difference of the three empirical proportions. Report all proportions and uncertainty. Intermediate true scores are possible.
4. The adverse systematic shift is at most 0.006. Under either separated hypothesis the remaining one-sided margin is at least 0.0275. The sum of squared ranges of the signed independent terms is $3/12000$. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the corresponding one-sided error by $\exp(-2\cdot12000\cdot0.0275^2/3)<1/400$. This does not bound the probability of either hypothesis or control errors for a later search over thresholds.

**Interpretation.** A high score would challenge the stated small product supplies under the audited conditions. It would also be consistent with several other ways of encoding the angle. A low score would challenge reproduction of this particular sharp target. The original corrected data cannot substitute for this fresh binary experiment. An exploratory search for a universal distinguishing intermediate angle did not establish one. The guaranteed separation here is conditional on the resource caps and the high-score requirement, within ordinary quantum theory.

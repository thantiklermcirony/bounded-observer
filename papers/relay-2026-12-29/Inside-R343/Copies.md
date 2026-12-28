# How much of a phase must reach an observer?

**Daniel John Murray · Bounded Observer · R343 · Mathematical result with finite certificates**

[Guide](README.md) · [Explore the evidence](index.html) · [Two physical inputs](Relative.md) · [Three settings](Three.md) · [Checks](Checks.md)

The same recorded signal can look inexpensive to a machine allowed to apply an unknown rotation repeatedly, and very expensive to a machine handed a tray of independent spins that have already been rotated. The difference can be quantified without reconstructing all the circuitry.

## What was fitted

Use all angles, means $m_i$ and positive bars $e_i$ in the [R341 sources and licenses](../Inside-R341/Sources.md), including repeated measurements and endpoints. The largest discrepancy allowed is $r=\max_i |p_i-m_i|/e_i\le3$. We treat the printed decimals as rational targets. The tolerance was chosen in the earlier retrospective analysis. It has no stated simultaneous confidence level. There is no claim that the means, particularly the corrected [Bao et al. data](https://doi.org/10.1038/s41467-024-53140-5), are the true underlying probabilities.

**One setting, one output.** At angle $\phi$ the reader receives $n$ independent copies of $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2$ and a fixed reference axis. A single binary measurement is used at every angle for that trace. Collective measurements, phase-independent workspace and design using the full published curve are allowed. Neither an angle label nor a selection of successful trials is available. Ancillas and processing with no fresh access to the setting give an ordinary effect $0\le E\le I$ on the input. Varying the measurement with a known setting would answer a different question.

| Signal | Minimum elementary phase calls in R341 | Minimum independent copies here |
|---|---:|---:|
| Diamond, three single-spin traces | 1, 1, 1 | 1, 1, 1 |
| Diamond, two parallel and sequential | 2, 2 | 2, 2 |
| Diamond, three parallel and sequential | 3, 1 | 3, 1 |
| Bao, 122 settings | 60 | **1,035** |

The [elementary call](../Inside-R341/Experiment.md) is $I-Q+e^{i\phi}Q$ on a freely chosen coherent input. It can prepare one fresh copy. A copy has already been prepared and does not provide such an operation on demand. Copy counts are per attempted binary result. The experimenters' hardware counts and their independent evidence are unchanged.

## 1. A test on the overlaps alone

A fixed basis change and an irrelevant phase give real coordinates $(\cos(\phi/2),\sin(\phi/2))$. Write the product state columns as $X$ and their overlap matrix as

```math
G_{ij}=(X^\dagger X)_{ij}=\cos^n((\phi_i-\phi_j)/2).
```

**Claim.** The probabilities are achievable if and only if a real symmetric $Y$ exists with

$$
0\preceq Y\preceq G,\qquad Y_{ii}=p_i .
$$

Indeed $Y=X^\dagger E X$ works after taking the real part, since the real quadratic forms stay positive. Conversely map the columns of $X$ to the corresponding columns of the stacked matrices $\sqrt Y$ and $\sqrt{G-Y}$. The two lists have identical inner products. Every vanishing linear combination maps to zero and the map on the column span is isometric. Read the first summand and pull its projection back to that span. Extend the effect by zero outside. This even handles a singular $G$. This is a binary instance of the Gram matrix method in [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227).

**Exclusion.** For any real weights $v$ choose $Z\succeq0$ with $Z-\mathrm{diag}(v)\succeq0$. The trace of the product of two positive matrices is nonnegative by sandwiching one by the square root of the other. Apply this first to $Y$ and the difference, then to $Z$ and $G-Y$. Hence

$$
\sum_i v_i p_i\le\mathrm{tr}(ZG),\qquad
r\ge\frac{\sum_i v_i m_i-\mathrm{tr}(ZG)}{\sum_i |v_i|e_i}
$$

when the denominator is positive. The four abstract steps appear in [Dual.lean](Dual.lean). The concrete matrices are checked separately.

## 2. Certificates for both directions

For Bao, [the yes matrix](witness/yes.csv) passes at 1,035 with $r\le2.99920536$. At 1,034 the [weights](witness/weights.csv) and [dual matrix](witness/dual.csv) require $r\ge3.02297049$. Fewer copies can always be simulated by discarding extras. Thus **1,035 is the minimum**. These certificates even apply for any tolerance from 2.99920536 inclusive to 3.02297049 exclusive. Outside that range the minimum may change.

For each of the seven [diamond traces](https://doi.org/10.1038/s41565-026-02254-6) the lower bound follows from the phase-call result. For the upper bound write $u_j=\cos^{n-j}(\phi/2)\sin^j(\phi/2)$ and $D_{jj}=\binom nj$. The normalized symmetric coordinates are $`\sqrt D\,u`$. Each corresponding matrix $R$ verifies $0\preceq R\preceq D$ and the answer is $u^T R u$, realized by $D^{-1/2}R D^{-1/2}$ on that subspace.

[The verifier](copies.py) reads lower triangles exactly in units of $1/S$, $S=10^{50}$. The pinned interval trigonometry and repeated squaring enclose every Gram entry within one such unit of the stored integer approximation divided by $S$. With $L$ rows this costs at most $L/S$ in operator norm, charged against the positive margin. In the trace bound we add $\sum_{ij}|Z_{ij}|/S$ with $Z$ in physical units. At each positive pivot we replace a Schur complement of size $d$ by its entrywise floor minus $dI$ in integer units. The symmetric rounding error has norm at most $d$ by the absolute row sums. The replacement is therefore a lower bound in matrix order. Positive pivots all the way certify strict positivity of the original. A failure of this conservative test would be inconclusive.

[All 273 rows](copies.txt) · [Alternate numerical reconstruction](Audit.md) · [How to repeat the search](Checks.md)

## 3. What can be returned intact?

Suppose a fixed isometry returns $k\le n$ of the original pure copies exactly, and the entire remaining output, including the answer, is $r_\phi$. Purity implies a product, with any phase absorbed in the remainder. Taking inner products gives

$$
\langle\psi_i,\psi_j\rangle^n
 =\langle\psi_i,\psi_j\rangle^k\langle r_i,r_j\rangle .
$$

Whenever the single-copy overlap is nonzero we can divide. For a device required to work on the continuous circle the equality after cancellation extends by continuity through antipodal pairs. The given rational angles have no exact antipodal pairs either. With only finitely many arbitrary angles, orthogonal pairs require separate care.

The remaining systems have precisely the overlaps of $n-k$ copies. The isometry argument above works in both directions. An answer on those systems therefore requires **at least 1,035 copies beyond the ones returned** for the Bao target. Keeping $k$ aside attains the bound. This counts the loss of a guarantee of perfect pure return. It makes no claim that the remaining spins are destroyed or that their energy is dissipated.

A related obstruction applies to using a spin as a program. If the whole pure source returns exactly, overlapping programs cannot leave distinguishable outputs for a fixed input. Programming distinct exact relative phases on two coherent test states needs orthogonal programs even when the source can change, provided the outgoing pure program for each setting is independent of the test input. This is related to [Nielsen and Chuang](https://arxiv.org/abs/quant-ph/9703032). Under the hypotheses in [Program.lean](Program.lean), joint vector error at most $\epsilon$ on both tests gives $`|z-w|\,|\langle p,r\rangle|\le4\epsilon`$ for settings $z,w$ and programs $p,r$. A small error on one probability alone gives no such joint bound.

The continuous-copy return argument and the finite data calculations are paper and computational results. The Lean files cover the stated algebraic inequalities and programming statements. A new physical question arises when even the reference axis must be built from the incoming systems. That is the [next calculation](Relative.md).

# When can a finite record exclude the law?

**R163 · Two implementations of the four-path experiment**

[Main argument](README.md) · [Exact computation](witness.py) · [Results](witness.txt) · [A different three-tick experiment](Triple.md)

The thresholds below distinguish a class of devices from one particular construction. They are conservative mathematical budgets. They are not estimates of laboratory performance.

## 1. Allow each path to drift

Choose ideal representatives $x_i$ obeying $x_1-x_2=x_3-x_4$ with unit norms. Assume each actual path can be rephased to give a unit vector $y_i$ within distance $e$ of its representative. This permits different errors in each path. Pure outputs, repeatable preparation and independent copies are assumed. For the following calculation $0\le e\le1/4$.

Against $y_1$, the real part of $\langle y_1,x_1\rangle$ is at least $1-e^2/2$. Each of the other three ideal overlaps with $y_1$ has magnitude at most the actual magnitude plus $e$. Thus

$$
\overline p_{\rm actual}\ge\frac{(1-3e-e^2/2)^2}{9}
$$

by the same triangle argument as in the main paper. The first path must have the same preparation and implementation across the three comparisons, or the same distribution coupled independently of the random choice. Pair-dependent changes to that path need a different bound. For orthogonal ideal outputs the actual magnitudes are at most $2e$.

**A sufficient timing budget.** After removal of a scalar per hold let the ideal generator have norm at most $L$. Timing error $h$ costs at most $Lh$ in vector distance by integration. For a generator perturbation with norm at most $b$ after phase removal during a hold of actual length $t'$, the variation of the unitary is at most $b t'$ by variation of constants. The four changes add by telescoping, with preparation error added once. An autonomous commuting drift cancels at equal elapsed times, but its speed can matter for timing mismatches. A uniform bound on hidden rates cannot be inferred from the reported comparison alone.

## 2. Two-copy implementation

Measure the antisymmetric outcome, with additive instrument error at most $\beta$ in its probability. On each independent trial choose one of the three comparisons against path one uniformly and independently of device preparation. Under the candidate the probability is at most

$$
u=\tfrac12-(1-3e-e^2/2)^2/18+\beta .
$$

For four orthogonal ideal outputs it is at least $l=\tfrac12-2e^2-\beta$. With $e=0.02$ and $\beta=0.002$, take 3,000 trials and reject on at least 1,425 clicks. The exact rational binomial tails give

| Risk | Upper bound |
|---|---:|
| Rejecting a candidate meeting these assumptions | 0.804% |
| Missing the orthogonal example at this error level | 0.713% |

The bounds use monotonicity in the success probability. The test and thresholds must be chosen before seeing the outcomes. The calculation does not cover searching many settings and reporting only the strongest exclusion.

## 3. Four-copy implementation

If simultaneous copies and a different joint detector are available, send one copy on each path. Project onto the completely antisymmetric subspace. Its probability is $\det(\langle y_i,y_j\rangle)/24$, by expanding the signed sum of the 24 permutations. This can require comparing the entire carrier, including auxiliary factors. A detector of exchange on one part need not measure this expression.

Use the exterior product with norm equal to the square root of this determinant. Its norm changes by at most $4e$ under the four replacements by multilinearity and the volume bound for unit vectors. The ideal volume is zero under the linear relation and one in the orthogonal example. Hence the detector rates obey

$$
u_4\le16e^2/24+\beta_4,\qquad l_4\ge(1-4e)^2/24-\beta_4 .
$$

With $e=0.02$, $\beta_4=0.0001$, use 200 independent groups and reject at two or more clicks. The two upper risks are **0.255%** and **0.645%**, respectively. The comparison spends 800 prepared systems and stricter detector accuracy. With perfect implementation one click is impossible under the target, and 109 groups suffice for a miss probability below one percent on the orthogonal example.

This tests linear dependence. The two-copy inequality can additionally fail for linearly dependent outputs with the wrong coefficients. The two detectors do not test equivalent conditions.

## 4. Why passing cannot settle the issue

There is no uniform gap between the law and its negation. For example append a third level to two Pauli axes, with zero spatial action on that level, and initially use the old seed. Give the intercept a coupling of norm $\delta$ between the extra level and the seed. For every $\delta>0$ the cyclic sector includes the added level, and the two sign eigenvalues plus zero contradict the required square law on that sector. Yet for any fixed time budget $T$ every path state changes by at most $\delta T$. A joint detector on a fixed number of copies and a fixed finite number of trials has statistics converging to those of the uncoupled model by continuity. Thus these are exclusion tests for separated alternatives. They cannot certify exact universal validity from finitely many outcomes.

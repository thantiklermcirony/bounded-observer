[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Nine readings and a test the meter can fail

**R128 · Inverse problem · Synthetic examples**

[Lean steps](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean) · [Dependency report](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder-log.txt) · [Arithmetic replay](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/check.txt)

An unknown fixed gain, bias and phase can obscure the appearance of a wave. They still leave a checkable relation between its readings. A small drift can pass every consecutive four-reading test and fail when we require the same underlying readings to work for the whole series.

## What is being tested?

For a declared series of counts $n=0,\ldots,8$, write
$$
p_n=y_n+e_n,\qquad y_n=A+B\cos(nt)+C\sin(nt),\qquad
t=2\theta,\quad |e_n|\le\eta .
$$

The recorded $p_n$ are probabilities or estimates with a simultaneous absolute error budget. The three coefficients are unknown and fixed across settings. For example an affine readout of $\sin^2(n\theta+\phi)$ has this form. The count labels, a common phase increment, a shared instrument and the error budget are substantive assumptions. Use the same sampling rule across settings, including how blank reports are counted. A setting-dependent denominator can break the model.

The test infers $x=\cos t$. With $0\le\theta\le\pi/2$ specified in advance the answer is $\theta=\arccos(x)/2$. Otherwise $\theta\mapsto k\pi\pm\theta$ gives the same data with a possible sign change of $C$. An unknown scale in the control changes the meaning of the angle. Two systems giving the same phase increment and readout are indistinguishable here. Even a classical rotating pointer with a linear projection gives the same algebra.

## What the short test knows

Adding the two shifted trigonometric terms about each centre and subtracting successive equations eliminates all three unknowns. Put $k=1+2x$. Then
$$
 y_{i+3}-y_i=k(y_{i+2}-y_{i+1}),\qquad
 |p_{i+3}-p_i-k(p_{i+2}-p_{i+1})|\le 2\eta(1+|k|).
$$
A single noiseless nonzero middle difference gives $x$ exactly. Two compatible candidates $x,z$ satisfy

```math
 |x-z|\, |p_{i+2}-p_{i+1}|\le
 \eta(2+|1+2x|+|1+2z|)\le 8\eta .
```

A flat ladder admits every angle. A weak signal or small phase advance can make every difference too small for this test to help. Even the best possible method cannot distinguish two admissible ideal ladders within $2\eta$ at every setting on their common midpoint data.

## All 126 quadruples together

Here is an exact test at any fixed $`-1<x<1`$ for the stated model with unrestricted real $A,B,C$. Construct row vectors
$$
r_0=(1,0,0),\quad r_1=(1,1,0),\quad r_2=(1,0,1),\quad
r_{j+3}=r_j+k(r_{j+2}-r_{j+1}).
$$
The rows are polynomials in $x$. A solution of the recurrence is exactly $y_j=r_j b$ for a common three-component column $b=(y_0,y_1-y_0,y_2-y_0)^\top$. This is also the trigonometric family because the first three rows in the original $1,\cos,\sin$ basis have determinant $2(1-x)\sin t\ne0$ and obey the same recurrence.

For each four-element subset $I$ of the nine settings, order the rows by count. Form four weights by taking the determinant of each remaining triple after deleting one row, with signs $+,-,+,-$ in deletion order. The weights satisfy $\sum_{i\in I}w_i r_i=0$. The exact test is
$$
 \boxed{\quad\left|\sum_{i\in I}w_i p_i\right|
 \ \le\ \eta\sum_{i\in I}|w_i|
 \quad\text{for every } I.\quad}
$$
A consecutive quadruple reproduces the short test. A quadruple with all weights zero imposes no condition by itself.

### Why the test is sufficient

Necessity follows by cancellation and the triangle inequality. For sufficiency suppose the box of possible ideal values $[p_i-\eta,p_i+\eta]$ has no intersection with the space of columns $`(r_i b)_i`$. Choose the closest box point $z$ to that space. This exists by compactness. The nonzero difference $h$ between $z$ and its orthogonal projection annihilates the three columns. Moving $z$ toward any other box point $u$ cannot decrease the squared distance at first order, so $`h\cdot u\ge h\cdot z=\|h\|^2>0`$. Minimizing over $u$ gives $h\cdot p>\eta\sum_i|h_i|$. This auxiliary projection is algebra on a finite list of reported numbers. It places no spatial metric on the world.

Normalize $h$ to have absolute sum one. If the space of annihilators on its support has dimension at least two, choose a nonzero annihilator $g$ there with $\sum_i\mathrm{sign}(h_i)g_i=0$. Choose its sign so that $g\cdot p\ge0$. Along $h+\lambda g$ the absolute sum stays one until a coordinate first reaches zero. Such a coordinate exists because the signed changes sum to zero. Stop there. Strict violation survives on a smaller support. Repeat until the space on the remaining support has dimension one.

The remaining rows have rank one less than their number, at most three. Add independent rows until their rank is three, possible by the initial triple. There are now four rows with a unique relation up to scaling, precisely the nonzero vector of alternating minors. Extending the violating relation by zeros therefore contradicts one of the 126 tests. This also handles repeated directions on periodic ladders. The same proof works for any finite number of settings at least four.

**Handle endpoints separately.** At $x=1$ a constant fits exactly when the range of readings is at most $2\eta$. At $x=-1$ apply that test separately to the even and odd readings. A linear ramp satisfies the polynomial recurrence at $x=1$ but cannot in general come from a constant.

If physics restricts the coefficients further, failure of the larger family remains decisive against the restricted one. Passing can require extra checks. For example a probability valid at every phase needs $\sqrt{B^2+C^2}\le\min(A,1-A)$. The replay verifies this extra restriction throughout the clean example using
$$
 A=\frac{y_2+y_0-2xy_1}{2(1-x)},\quad B=y_0-A,\quad C\sin t=y_1-A-Bx.
$$

## A falsifier and a held-out prediction

Use $\eta=0.0001$, $x=3/8$, $A=1/2$, $B=-1/4$ and $C=\sin t/12$. Round each ideal reading to a millionth. In millionths the data are

```
250000  477865  733398  697184  414490  238683  389523  678459  744322
```

| Test on synthetic readings | Outer enclosure of all possible $x$ | Interval passing every indicated inequality |
|---|---|---|
| Six consecutive tests | 0.37405061 to 0.37595416 | 0.37405063 to 0.37595415 |
| All 126 tests | 0.37485162 to 0.37514850 | 0.37485164 to 0.37514849 |
| Consecutive tests after drift | 0.37448329 to 0.37553225 | 0.37448330 to 0.37553224 |
| All tests after drift | Empty | Empty |

The full enclosure is about 6.41 times narrower here. The joint passing interval in the second row is a genuine ambiguity for this model. Every value in it has a fit even enforcing the probability range at every phase. Exact unknown coefficients alone do not justify narrowing it further.

For a prediction, hide count eight. Using only the first eight entries, enclose $x$ and bound $y_8=y_5+(1+2x)(y_7-y_6)$ over that enclosure and the error boxes. Add the final observation error. The ninth reported value must lie between **0.743683 and 0.744959** after outward rounding. The generated 0.744322 passes. The same first eight followed by 0.745322 would fail.

For the drift case add $0.0002(n-4)$ to the rounded readings. This models a small systematic setting bias outside the declared allowance. At the true angle the added residual on every consecutive block is just $2(1-x)\times0.0002=0.00025$, well inside the short limit of 0.00055. The whole ladder excludes every angle. A failed test locates a conflict among assumptions. It cannot attribute the conflict to a particular mechanism. A uniform error in the step can even pass perfectly with a displaced fitted angle.

## Reproduction and scope

Run `python -B check.py` with assertions enabled. The replay uses integer interval arithmetic to exclude or certify entire intervals of $x$ by subdividing $[-1,1]$. In Horner evaluation, if the working value lies within $r$ of $v$ and $x$ within $w$ of $m$, the next value $xY+c$ lies within $(|m|+w)r+|v|w$ of $mv+c$. An interval is discarded only on certified violation and accepted throughout only on certified satisfaction. Unresolved cells at the depth limit stay in the outer set. Printed angle and width ratios are approximate. The script cross-checks selected fixed angles by searching directly for a feasible vertex in three coefficient coordinates.

[Lean](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean) checks 17 steps including the trigonometric recurrence, local error and diameter bounds, cofactor cancellation, the necessary four-reading inequality, drift and an interval arithmetic step. Sufficiency by support reduction, the numerical enclosure and the held-out procedure are written or computational arguments.

These inputs are constructed probabilities. Finite samples need their own simultaneous uncertainty allowance in addition to any error from the physical model. For example, with nine independent batches of $M$ independent Bernoulli trials each and per-batch sample means, the variance is at most $1/(4M)$ per setting. Summing the nine variance-tail bounds gives failure probability at most $9/(4M\epsilon^2)$ for a sampling allowance $\epsilon$. This conservative bound illustrates the cost. Correlated revisits of a single state require a separate analysis.

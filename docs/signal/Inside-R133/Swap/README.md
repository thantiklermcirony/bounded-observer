[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Swap/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# An internal comparison that separates two nearly indistinguishable laws

**Daniel John Murray · Bounded Observer R133 · Conditional finite experiment**

[Lean](../../../../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean) · [Axioms](../../../../papers/signal-2026-12-25/Inside-R133/Swap/Swap-log.txt) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R133/Swap/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R133/Swap/check.txt) · [Change the model](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R133/index.html)

Imagine a recorder whose supply pays exactly what the target gains. A meter of total charge reports the same answer forever. Here is one way to make an informative comparison without opening the system, learning the absolute charge or reading the target on its own.

## Assumptions

Each prepared pair has target charge $F_i$ and supply charge $B-F_i$. Labels $i$ are exact charge eigenpreparations for this test. They could be the matched labels of the finite ring in R132. Assume independent identical copies, additive charges and an operation that swaps **targets alone** between two boxes. A swap is a permutation of identical target factors, hence it commutes with the global charge. It need not commute with either box's local charge. Both boxes and the memory belong to the same closed shell.

Allow one extra physical comparison. A binary meter in the first box responds with probability $h(Q)$ to the **complete local total** $Q$. Require a common strictly increasing function on the amounts tested. No other property of $h$ is required for the ordering. An example unitary on a blank degenerate bit is the real two-by-two rotation with first column $(\sqrt{1-h(Q)},\sqrt{h(Q)})$ on each local charge sector. This commutes with both local and global charge. Conservation permits it. It does not implement itself. Spatially selective access and a stable monotone response are physical premises. We assume fresh preparations and bits and do not claim free switching or erasure.

Start with $m$ matched pairs in each box. After the exchange the first local charge is

$$
Q=mB+\sum_{r=1}^m(F_{i_r}-F_{j_r}),
$$

where the incoming targets have labels $i_r$ and the outgoing targets $j_r$. The other box has charge $2mB-Q$. Comparing two such settings at fixed $m$ eliminates $B$ and the shape of $h$. If instead the reader sees only the global sum, or the swap is restricted to complete pairs, the signal vanishes. [Blind](../Blind/README.md) investigates the different resource of knowing which transitions conserve charge.

## Two short comparisons

Write $G_j=(F_{j+1}+F_{j-1})/2-F_j$.

* **Two pairs per box** yield $Q_j=2B+2G_j$ with incoming labels $j-1,j+1$ and two outgoing labels $j$. With an injective response, equality of all these readings on a consecutive finite stretch is equivalent to a quadratic table on the stretch including its two endpoints. Subtract the common $G_j$ times $j^2$ to leave zero second differences. No extrapolation follows beyond the table. Strict ordering gives the direction of any change in $G$ without knowing the response curve.
* **Four pairs per box** compare $4B+a+3c-4b$ with $4B+4d-3c-e$ for five successive charges $a,b,c,d,e$. Their difference is $a-4b+6c-4d+e$, four times the excess of the second record over the first in R132. No auxiliary levels are needed. Four is optimal for the sign of this fourth difference for arbitrary tables in one such comparison. Its coefficient vector is primitive and has positive mass eight. Any exact sign test on an open set through a generic zero must have a parallel normal, and a two-setting comparison has positive mass at most $2m$.

The first check detects deviations from a quadratic even when the second-copy inequality holds on a short range. They ask different questions.

## The same rival survives two searches

Take the family

```math
F_j=A+Lj+g j^2+z\,\mathbf1_{j\ \mathrm{odd}},\qquad g>0.
```

Compare $z=0$ to $z=g/5$. Use a finite interval and choose $A,B$ to contain the charges for a finite experiment. Use the full integer ladder for the two ideal obstructions below.

1. From label zero the best possible charge at every fixed local precision is the same in both models. Centered lotteries using only even shifts attain $g$ times their variance. [Composition](../Composition/README.md) proves this, including the distinction between local and finite phase separation.
2. Even if the observer tests **all translates** with the adjustable first record in [Floor](../Floor/Finite.md), the rival passes every averaged sign test with blur at least $0.12$. Its first failure appears below $1/\sqrt{80}$.

The same rival fails the two-pair equality comparison $Q_0=Q_1$ because the difference is $4z$. But detecting a tiny departure from equality is demanding. Can we ask a question for which both models predict **strictly opposite** outcomes?

## Seven pairs per box force a strict reversal

Write two coherent memories. The short one $S$ uses steps $-1,+1$ with equal probabilities. The wide one $W$ uses steps $-2,0,+2$ with weights $1/7,5/7,1/7$. The squared pure-state separation used in [Composition](../Composition/README.md) is one minus the squared overlap. For a phase difference $t$ put $s=\sin^2 t$. The short separation is $s$ and the wide one is $1-(1-4s/7)^2$. Thus
$$
S_W-S_S=\frac{s(7-16s)}{49}.
$$
At $t=\pi/6$ the wide memory is better by $3/196$. A twelve-site cyclic shift already provides this phase difference. Use a charge launch at site zero and separate Fourier launches for the memory calibration. A finite cycle realizes the comparisons involving these sites, without the infinite-ladder claims.

The mean charges added by these marks are
$$
C_S=g+z,\qquad C_W=8g/7.
$$
In the quadratic model the better memory costs $g/7$ more. In the rival it costs $2g/35$ less. The following two preparations compare the **means** with a nonlinear meter. They use deterministic copies in the proportions of the mark. Averaging the raw click rates of individual randomly chosen branches would give a different answer.

| Setting | Incoming targets | Outgoing targets | First box after exchange |
|---|---|---|---|
| Left | Seven at $-1$ | Two at $-2$, five at $0$ | $7B+7F_{-1}-2F_{-2}-5F_0$ |
| Right | Two at $+2$, five at $0$ | Seven at $+1$ | $7B+2F_{+2}+5F_0-7F_{+1}$ |

Subtract right from left. The result is $14(C_S-C_W)=14z-2g$. Neither the origin nor the linear slope survives. Since $h$ increases, the quadratic model predicts fewer clicks on the left. The rival predicts more. The charge comparison assumes the same branch charges really apply in the coherent experiment when the memory is ignored. Verify that separately if the writer or supply has hidden branch interactions.

### Why six cannot do this

Consider any single comparison of two deterministic settings of the indicated kind, with identical pair counts, unit multiplicities and no auxiliary levels, immune to arbitrary common offset and linear slope. Let the integer coefficients in the difference be $\beta_j$. Then

```math
\sum\beta_j=\sum j\beta_j=0,\qquad
\sum(\beta_j)_+\le2m.
```

Write $q=\sum j^2\beta_j$ and $o=\sum_{j\ {\rm odd}}\beta_j$. Since $j^2\equiv j\bmod2$, $q$ is even. Since integer squares are zero or one modulo four, $q\equiv o\bmod4$. Reverse the settings if necessary so that $q<0$ and $5q+o>0$. Now $q\le-2$. At $q=-2$ one needs $o>10$ with $o\equiv2\bmod4$, hence $o\ge14$. For $q\le-4$ one already needs more than 20. Thus $2m\ge14$. The displayed construction attains this limit. Smaller experiments remain possible when a tie counts, settings can be combined differently, or the readout is calibrated.

## A finite uncertainty budget

For illustration take $g=1,L=0$. Suppose $h(7B+u)=1/2+u/(2(4+|u|))$. The two exact click differences are $-1/5$ and $+1/11$. This example supplies a response for budgeting shots. The sign test itself does not fit this curve.

With $n$ independent Bernoulli preparations per setting, any fixed drift of at most $d$ in probability per arm reduces the absolute gap by at most $2d$. For a remaining gap $a>0$ the probability of a wrong or tied observed order is at most $2\exp(-na^2/2)$ by the one-sided bounded-mean bound in each arm at $a/2$. One proof bounds the log moment-generating function of a centered Bernoulli by $t^2/8$ since its second derivative is a tilted variance at most $1/4$. Apply the exponential inequality to the sum and minimize over $t$. At $d=0.01$, 8,192 trials per arm give a bound below $2.4\cdot10^{-9}$ for these two synthetic alternatives. Arbitrarily flat response curves allow no uniform sample size.

To decide from data without assuming that example, preselect $n$ and a two-sided family error $\alpha$. Put $e=d+\sqrt{\log(4/\alpha)/(2n)}$. Call the order only when the observed gap in magnitude exceeds $2e$. Otherwise abstain. If the response curve can change freely between settings even the exact probabilities are ambiguous. A separate offset on the right can move either prediction past the other. Calibration stability must be independently justified.

## What if a preparation has energy spread?

With independent copies having target energies $X,Y$ in $[0,B]$ and perfectly matched supplies, the same swap measures a function of $mB+\sum(X_i-Y_i)$. The charge distribution follows from the joint spectral measure. A nonlinear meter averages its response to this random sum. A sign test on means can fail for one copy. For instance $X$ equal to zero with probability $3/4$ and four otherwise has mean one. Against $Y=1/2$, a steep threshold at the common baseline favours $Y$ instead.

Here is a sufficient many-copy condition. Assume a fresh pair of settings with roles exchanged, and that for any tested magnitude $u\ge m a/2$ the gap $h(mB+u)-h(mB-u)$ is at least $\gamma>0$. Suppose $\mathbb E(X-Y)\ge a>0$. By variance at most $B^2$ per difference and Chebyshev's inequality, the chance that the sum falls below $ma/2$ is at most $\eta=\min(1,4B^2/(ma^2))$. The expected click difference is at least $\gamma(1-\eta)-\eta$. The sign is reliable in expectation if this is positive. The result requires an independently justified response gap at the operating range. It avoids an assumption that the two states commute, since the final effect reads only total local charge on distinct copies. It does require independent product preparations and the indicated matching.

There is a shorter special test for the [eight-site example](../Floor/Finite.md). Suppose the reader can compare labels but does not know their numerical energies. Check that zero is minimal. Require sites 1 and 7 to lie at most $L$ above the minimum and sites 2 and 6 at least $H$ above it. A tenfold comparison $H>10L$ can be tested by forming sums of labelled copies. The two weights in the high group total at least $8/81$ before the mark. Afterward, only the low group and site zero are populated, with low group weight $8/9$. Hence the mean strictly falls since $8H/81>8L/9$. This sign certificate uses the actual branch weights or trusted bounds on them. The nominal model has $H=16,L=1$.

A total-only reader still cannot do any of these tests. The extra resource is the ability to separate target from supply operationally while preserving the charge of the whole.

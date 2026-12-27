# A four-setting test that can reject free motion with finite counts

[Guide](README.md) · [Algebra](Mask.md) · [Simulation](shots.py) · [All trials](shots.txt) · [Explore](index.html)

The exact theorem distinguishes a zero probability from an arbitrarily small one. A finite observer cannot do that without further information. The following **one-sided test** uses a different question. Could any number-conserving free port, in any dimension and any initial state, have produced these four sets of probabilities?

## 1 · One inequality, no fitted orbit size

Fix the time window, a normalized complex vector $b$ and destination $j$ **before** the verification experiment. A separate pilot can choose them. Use the [tape](Tape.md) with a fixed gain $\eta$ that may be unknown. Let $B=\sum b_i a_i^\dagger$, and $L=\sum b_i P_{ij}$. No exact dependence is assumed.

In the free model $`\{B,B^\dagger\}=rI`$ with $r\ge0$. The time ordering formula gives $L=\eta B a_j+\mu I$ for some complex scalar $\mu$, since all mixed anticommutators are scalar. In an ideal launch with no final rejection, $p(X)=\alpha^{2T}\mathrm{Tr}(X\rho X^\dagger)$ with $`\mathrm{Tr}\,\rho=1`$. Denote the ideal reference and promotion probabilities by $p_0,p_L$. Define

$$
x=\tfrac12[p((I+L)/\sqrt2)-p((I-L)/\sqrt2)],\qquad
y=\tfrac12[p((I+\mathrm i L)/\sqrt2)-p((I-\mathrm i L)/\sqrt2)] .
$$

Let $p_H,p_P$ denote the one-hole and one-extra-particle probabilities, with amplitudes $\sqrt\eta B$ and $\sqrt\eta B^\dagger$ up to a common sign. The extra ket uses the conjugate weight convention opposite to the hole. Explicitly the two kets are $\sum\overline{b_i}d_iD$ and $\sum b_i e_i^\dagger D$. Both are readable in one basis by rotating the occupied rail and the empty rail separately. The probabilities add because total particle counts differ. Then

$$
\boxed{p_L-\frac{x^2+y^2}{p_0}\ \le\ \eta(p_H+p_P).}
$$

Indeed the left side is the minimum of $p(L-zI)$ over complex $z$. At $z=\mu$ it is bounded above by $\alpha^{2T}\eta^2 r$ because $B^\dagger B\le rI$ and $a_j^\dagger a_j\le I$. The right side equals that same bound by the anticommutator. This proves the inequality with no assumption of a tracial input, a small dimension or a lower bound on any occupied weight. Smaller upper bounds on $\eta$ give a more sensitive test.

The four readout bases are the reference and promotion pair, their two signed mixtures for each quadrature, and the hole and extra-particle pair. The first three act on two alternatives differing in just one occupied mode. All four use the same acquisition.

## 2 · Loss and uncertainty

Count **all launches**. An erasure is an explicitly recorded missing result. Mark it as such even when caused by a final filter. The ideal outcome probabilities in the inequality are those before erasure. Each accepted count must be a subset of its ideal outcome count. This allows outcome-dependent rejection. A system-only terminal filter has this property because its result commutes with the tape readout. Unknown misclassification, dark counts, pulse errors and alteration of the pre-readout state are outside this allowance.

Use $n$ independent identically prepared trials in each basis. Fix $0<\delta<1$ and a single decision rule. A conservative test uses eleven one-sided binomial bounds, each with error at most $\delta/11$, by [Clopper and Pearson](https://doi.org/10.1093/biomet/26.4.404). For $k$ successes the lower bound is zero for $k=0$ and otherwise the $\delta/11$ quantile of a beta distribution with parameters $k,n-k+1$. The upper bound is one minus the lower bound for $n-k$.

1. Lower-bound $p_0,p_L$ separately from their recorded counts. Call the bounds $d,l$.
2. For each of the two quadrature bases, bound each sign from below by its recorded count and from above by that count plus every loss in its basis. Use the corresponding binomial limits. If the limits are $l_\pm,u_\pm$, half the maximum of $u_+-l_-$ and $u_--l_+$ bounds the absolute quadrature. Call the two bounds $X,Y$.
3. Upper-bound $p_H+p_P$ from both accepted control counts plus **all** losses in the last basis. Call this $v$.

A union bound gives simultaneous coverage at least $1-\delta$ without any independence between the counts inside a basis. Equivalently one can apply the binomial limits to the unobserved ideal counts and use monotonicity after inserting the worst possible missing results. With upper gain $e$, reject only when $d>0$ and

$$
l-(X^2+Y^2)/d-e v>0 .
$$

**The same reference count can calibrate the test.** In the ideal unfiltered experiment the unchanged amplitude is $\alpha^T U^T$, hence $p_0=\alpha^{2T}$ on every normalized input. With a lower bound $d>0$ from that very experiment,

$$
\alpha\ge d^{1/(2T)},\qquad
\eta\le e=2(d^{-1/(2T)}-1).
$$

One may substitute this $e$ directly. Both inequalities use the same coverage event as the reference denominator. There is no extra probability charge for using the same lower bound twice. A tighter known gain can improve power. An unobserved number of launches, a fluctuating gain or a distorted reference would defeat this shortcut.

This controls false rejection of the specified free model at level $\delta$. It cannot confirm exact freeness. It also cannot attribute a rejection uniquely to interactions when the apparatus assumptions are in doubt. Testing multiple masks, fitting an unsupported gain estimate or stopping early requires a separate error budget.

An alternative in [the script](shots.py) uses [Hoeffding bounds](https://doi.org/10.1080/01621459.1963.10500830). Set $u=\delta/8$ and $\epsilon=\sqrt{-\log(u)/(2n)}$. For two lower frequencies subtract $\epsilon$. For each signed quadrature take the absolute observed frequency difference plus the loss fraction, halve, then add $\epsilon$. This covers four one-sided bounds on signed variables of range two. For the combined control add $\epsilon$ to its loss-inclusive frequency, capped at one. At zero control counts including losses use $1-u^{1/n}$ instead. Allocate one error term to each of the two control bounds, including the zero-count case. The script reports both methods for comparison. Choose one in advance for a real test.

## 3 · A falsifiable laboratory target

Use the three-bin swap comparison, $j=1$, $b=(-1,0,1)/\sqrt2$, $c=1/3$, $\eta=1$ and a mixed two-mode input. The ordinary swap gives $p_H=p_P=x=y=0$ and $p_L=32/729$. The fermionic swap gives zero margin. A sufficiently precise positive excess rules out **every** free implementation satisfying the measurement assumptions, including larger systems with unobserved modes.

In the [fixed-seed simulation](shots.txt), each cell below counts rejections in 1,000 independent simulated experiments on the ordinary swap. The table uses the binomial version at $\delta=0.01$. The fermionic swap gave zero rejections in every tested cell.

| Launches per basis | No loss | 0.5% loss | 2% loss | 5% loss |
|---:|---:|---:|---:|---:|
| 500 | 0 | 0 | 0 | 0 |
| 2,000 | 1,000 | 668 | 0 | 0 |
| 5,000 | 1,000 | 1,000 | 23 | 0 |
| 10,000 | 1,000 | 1,000 | 804 | 0 |
| 25,000 | 1,000 | 1,000 | 1,000 | 0 |

At 2% loss and 10,000 launches per basis, estimating the gain from the same reference reduced rejections from 804 to **601 of 1,000**. At 25,000 per basis both methods reached 1,000 of 1,000 at that loss. The two methods were evaluated on the same simulated counts. These figures quantify the cost of dropping external gain calibration in this example. Both methods still require the specified tap form.

The equal loss fractions above were simulated independently of outcomes. The confidence rule still charges every loss against rejection. The simulation also varied masks, gains, free systems and outcome-dependent losses in 4,800 control experiments. None of the three implementations returned a positive certificate on those controls. The error guarantee comes from the interval argument. Simulated frequencies estimate power for this design only.

This is a test of the dynamical description of a given port. The two swaps and their different phases already belong to ordinary quantum theory. Observing the predicted difference would validate the measurement protocol in that apparatus. It would not discriminate the Bounded Observer programme from quantum mechanics.

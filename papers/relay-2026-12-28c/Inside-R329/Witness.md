# A 450-trial test of the clock's energy spread

**R329 · Proposed experiment with a finite-sample calculation**

[Exact arithmetic](rational.py) · [Risk certificate](rational.txt) · [Model checks](dual.py) · [Results](dual.txt) · [Algebra in Lean](Stable.lean)

A light reads off at ticks 0 and 1 and on at tick 2. A device can hide extra motion between those samples. Could the readings themselves rule out a low energy spread?

**Yes, conditionally.** Randomize the order of a fixed plan using 450 identical independent preparations. Read the same calibrated binary detector once per preparation, with no intervening probes.

| Time in ticks | Trials | Required result |
|---:|---:|---|
| 0 | 100 | All off |
| 1 | 100 | All off |
| 2 | 100 | All on |
| 1/2 | 150 | At least 58 on |

If **all four conditions** hold, reject the joint model with $`\mathrm{Var}_\rho(H\tau/\hbar)\le3`$ at level 0.032. The worst-case upper bound from the calculation is below 0.031957. The model assumes a finite fixed Hamiltonian, a common launch state, the same effect at each read, trusted timing and independent trials. It needs no restriction on hidden dimension or spectrum within that finite model. It does not assume an exact word or a return. A failed condition yields no rejection. Record losses and invalidate the test if the specified readings cannot be obtained. Do not select a subset, change times after seeing results or keep repeating a failed block.

If the apparatus assumptions hold, a rejection is evidence for $`\Delta_\rho H>\sqrt{3}\,\hbar/\tau`$. This is a lower confidence statement from the readings. No independent energy measurement is needed for that direction. Certifying an upper bound on the spread is a different problem.

The [alternative already constructed](Half.md) has the same full sampled unitary as the three-position minimum clock. Its control selects the extra turn with probability $61/160$. It gives 001 with certainty, has half-tick on probability 0.45 and passes all four conditions with probability 0.950274. Both examples fit ordinary finite quantum mechanics. This tests an energy restriction inside that model. **There are no observations from a physical device here.**

## 1. Two constraints from the same excess energy

Use the centered spectral variable $z$, the coefficients $a_1,a_2$, and $b,m$ of [the half-step proof](Half.md). This time set $x=\cos(z/2)$ and $D=(1-x)(2x-1)^2$. That proof gives

```math
 g_*=z^2-A_3(z)\ge D(b+m(1-x)).
```

Let $u=\cos z$ and $v=\cos(2z)$. Two polynomial identities extract the information needed at half a tick.

```math
 \begin{aligned}
 2/3+7u/18-v/18-x &=D(2+x)/9,\\
 4x^3-3x-(-1/3+8u/9+4v/9)&=D(7+8x)/9.
 \end{aligned}
```

The right sides are bounded above by $`c g_*`$ and $`5c g_*`$ respectively, with $c=1/(3b)$. Multiply through and use $b+3m>0$ and $b>0$. The two scalar comparisons and contact identities are checked in [Lean](Stable.lean). The [rational calculation](rational.py) bounds the constants.

Write $`H_*=\mathbb E\cos(z/2)`$, $`F_*=\mathbb E\cos(3z/2)`$ and $t_j=\mathbb E\cos(jz)$. For an upper variance limit $V$, put $d=V-v_3$. Taking expectations and retaining the signs of the harmonics gives

```math
 \begin{aligned}
 H_* &\ge 2/3-cd+h_1t_1+h_2t_2,\\
 F_* &\le -1/3+5cd+f_1t_1+f_2t_2,\\
 h_1&=7/18+ca_1,\qquad h_2=-1/18+ca_2,\\
 f_1&=8/9-5ca_1,\qquad f_2=4/9-5ca_2 .
 \end{aligned}
```

This uses the same overlap observation that gives sharp predictions under [a bandwidth limit](Width.md), now without that limit. At exact integer readings the error in these overlap bounds scales **linearly** with the allowed excess variance. For $V=v_3+0.001$, the resulting on probability lies between about 0.110830 and 0.111336. With per-position errors of at most 0.0001 it lies between about 0.073757 and 0.159349. The general estimate for those error allowances covered the entire unit interval.

## 2. Integer errors have to pay for a large halfway reading

Let $q$ denote the actual on probability halfway through the first tick and $e_0,e_1,e_2$ the true probabilities of incorrect readings. Write $s_i=\sqrt{e_i}$. The [conflicting-letter bound](Stability.md) gives $|t_1|\le s_1+s_2$ and $|t_2|\le s_0+s_2$.

Purify the launch. Split the overlap between its time-$`1/2`$ vector and the sum of its time-0 and time-1 vectors using the on effect and its complement. Their real overlap is $`2H_*`$. Cauchy–Schwarz gives

```math
 H_* \le \frac{\sqrt q}2(s_0+s_1)+\sqrt{\frac{1-q}{2}}\sqrt{1+t_1}.
```

For the first term, the on component of the sum has norm at most $s_0+s_1$. For the second term the full sum has squared norm $2+2t_1$. Splitting the overlap with the time-2 vector in the same way gives $`\sqrt q\ge -F_*-s_2`$. The [numerical interval](dual.py) uses both, replacing $\sqrt q$ by 1 on the right of the first bound for convenience and bounding the harmonics by their absolute allowances.

For the finite test keep $\sqrt q$. If $q$ is in $[l,u]$, set $r=\sqrt{(1-l)/2}$ and $s=\sqrt u/2$. Since $\sqrt{1+t_1}\le 1+t_1/2$, combining the lower and upper bounds on $`H_*`$ gives

```math
 2/3-cd-r \le s(s_0+s_1)+(r/2-h_1)t_1-h_2t_2 .
```

Put $k_1=|h_1-r/2|$ and $k_2=|h_2|$. The right side is at most $(s+k_2)s_0+(s+k_1)s_1+(k_1+k_2)s_2$. Consequently

```math
 e_0+e_1+e_2\ge
 B(l,u)=\frac{[\max(0,2/3-cd-r)]^2}
 {(s+k_2)^2+(s+k_1)^2+(k_1+k_2)^2}.
```

This is the gain over the [preliminary design](Half.md). A large halfway probability forces some errors in the three integer samples under the variance restriction. The test uses that tradeoff directly.

## 3. Cover the unknown probability with rational intervals

For any fixed model, $q$ is one number. Cover $[0,1]$ by the 200 closed intervals $[j/200,(j+1)/200]$. In the interval containing $q$ the chance of getting all 300 integer readings right is at most $(1-B(l,u)/3)^{300}$ by independence and the arithmetic-geometric mean inequality. The chance of at least 58 on out of 150 is at most the binomial upper tail evaluated at $u$ by monotonicity. Multiply these bounds since the blocks are independent. Take the **maximum** across the intervals because a single fixed model determines the probability before the trials.

The [certificate](rational.py) uses outward rational estimates throughout. It replaces $2/3-c(3-v_3)$ by 0.66 from below, brackets $h_1$ in $[0.0884,0.0886]$ and uses $|h_2|\le0.0019$. In computing the numerator it rounds $r$ up with error at most $10^{-7}$. The allowance on $k_1$ includes this rounding. The largest bound occurs on $[75/200,76/200]$. All 200 bounds are less than 0.032. The script checks a looser 0.04 as well as the displayed threshold.

## 4. Physical meaning

This plan can challenge a minimum-spread account even when the usual ticks look perfect. A general generator with the same tick can survive. If independent evidence also constrains the generator, the same experiment becomes a consistency check on the whole preparation and measurement chain. The repeated launch, accurate half delay and unchanging observer response are resources that a physical theory must itself explain.

The analytic bounds and statistical argument are written proofs. The Python certificate uses integers and rationals, with an alternating series estimate for the arctangent and integer square roots. [The second script](dual.txt) checked 1,000 synthetic perturbations. Neither substitutes for executing a calibrated experiment.

## 5. If the timing reference is imperfect

Suppose an external calibration guarantees an absolute timing error at most $\xi$ ticks. Allow an unknown offset at each setting or independent deviations drawn from a fixed distribution per setting. Require independent outcomes with common probabilities within each setting and no dependence of the delay on a hidden state of the launch. Take $`\eta=1.733\,\xi`$. Under the null the purified vector with its mean phase removed moves in norm by at most $`\sqrt3\,\xi\le\eta`$, by integrating the centered speed.

Each probability changes by at most $\eta$ by the contraction argument in [Band](Band.md). Its square root also changes by at most $\eta$ by the triangle inequality after applying the square root of the effect. For a mixture of allowed times the latter uses the triangle inequality in mean square. For a measured half-time probability in $[l,u]$ therefore use $[\max(0,l-\eta),\min(1,u+\eta)]$ for the exact half-time probability. Use this enlarged interval to compute $r,s,k_1,k_2$. Each exact integer error amplitude is at most its measured counterpart plus $\eta$. Subtract $\eta(2s+2k_1+2k_2)$ inside the positive part of the numerator for $B$. Use the original $u$ in the binomial tail.

[Exact arithmetic for timing errors](jitter.py) · [Risk table](jitter.txt)

| Maximum absolute error | Trials at each integer | Half-time trials | Upper bound on false rejection |
|---:|---:|---:|---:|
| 0.001 tick | 100 | 150 | 3.69% |
| 0.002 tick | 100 | 150 | 4.25% |
| 0.005 tick | 100 | 150 | 6.34% |
| 0.01 tick | 200 | 150 | 2.83% |

Each row is a separate design requiring zero integer misses and at least 58 halfway successes. Select it in advance. The third fails to certify 5%. Include any confidence cost of the timing guarantee. Drift, correlated trials and a detector active throughout the delay can defeat the calculation.

## 6. A second design when the integer readings also have errors

The short plan has a real weakness. At fixed half-time probability 0.45, the chance of passing is multiplied by $\prod_{j=0}^2(1-e_j)^{100}$. With one percent error at each integer, the overall chance falls from about 95% to just 4.66%.

Here is an alternative at exact timing. Use **800 independent launches at each integer** and **700 independent halfway launches**. Require at most **34 total integer misses** and at least **360 halfway on readings**. Use this plan on its own. Choosing between plans after seeing the results invalidates the stated error rate.

For each interval in Section 3 round $B$ down to a multiple $E$ of $10^{-5}$. Let $N$ count integer misses. For $`0<z\le 1`$, independence, Markov's inequality and the arithmetic-geometric mean bound give

```math
 \Pr(N\le34)\le z^{-34}\mathbb E z^N
 \le z^{-34}(1-(1-z)E/3)^{2400}.
```

Take $z=1$ if $800E\le 34$ and $z=34/(800E)$ otherwise. Multiply by the corresponding upper binomial tail at the top of the half-time interval. [Exact arithmetic](tolerant.py) gives a [maximum below 0.02930](tolerant.txt).

To see what such a test could detect, consider a different alternative with one percent error at each integer and a halfway on probability of 0.55. It is realized by mixing the two clocks with weight $((0.55-0.01)/0.98-1/9)/(1-1/9)$ on the extra turn and independently flipping each detector result with probability 0.01. This fixed measurement gives a probability of 0.953975 of meeting both conditions, rounded to six decimals. The two powers quoted for the two plans refer to **different alternatives**. This example gives no general guarantee at 1% error. It is a calculation for a specific device.

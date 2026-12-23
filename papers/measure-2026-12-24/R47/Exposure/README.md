# What the clock can reveal when the exposure is unknown

**R47 · Local mathematical note · 23 December 2026**  
[Checks](check.py) · [Output](results.txt) · [R46 geometric assumptions](../Background/Geometry.md) · [Finite exposure obstruction](../Background/Exposure.md)

A clock whose **entire reduced state** ignores the source at every exposure must be static in this model. A stationary clock can still be correlated with a changing conditional body state. Such correlations alone cannot identify the source if all candidates have the same preparation. A separate opportunity arises when several systems share an exposure but have *separate* square roots. Adding their loads under one root removes that opportunity.

## 1. What is blind?

Use the dimensionless exposure $t=\Omega\Delta\alpha$ of the expanding branch. Write $k$ for the nonnegative **squared** source contribution. Body and clock have finite spaces, disjoint nonnegative operators $A,B$, a common initial state $\omega$ independent of $k$ and

$$
H_k=\sqrt{kI+A\otimes I+I\otimes B}.
$$

Restrict to positive total load on the prepared support. Evolution is $\exp(-it H_k)$. Inspections use fixed body and clock measurements. No mid-course control, external time readout or adaptive stopping detector is implicit. Product input means $\omega=\rho\otimes\sigma$. Some conclusions hold more generally.

**Full clock blindness.** Suppose the clock marginal as a function of $t$ is identical at two distinct $k$ on an open interval. Then that marginal is constant for all $t,k$. Indeed, let $P_a,Q_b$ be spectral projections of $A,B$. For $b>b'$ the clock block is

```math
\sum_a e^{-it(\sqrt{k+a+b}-\sqrt{k+a+b'})}
 Q_b\mathrm{Tr}_{\rm body}[(P_a\otimes I)\omega(P_a\otimes I)]Q_{b'}.
```

The frequencies decrease strictly with $k+a$. If a coefficient is nonzero, the smallest active $a$ at the smaller $k$ produces a unique largest frequency in the difference between the two marginals. Linear independence of exponentials contradicts equality. All such blocks vanish. Diagonal energy blocks are constant. For product input this is exactly $[\sigma,B]=0$. Even a common correlated input cannot make the full marginal both moving and source-blind.

**A single public reading is weaker.** For a pure initial clock and a rank-one clock outcome with product input the same conclusion holds for that reading. Its nonconstant terms come from pairs of clock levels with nonzero transition amplitudes $c_b=\langle w|Q_b|\psi\rangle$. The extreme active pair and the smallest body energy $a$ with positive weight give a unique highest frequency with nonzero coefficient. For more general coarse readings, cancellation is possible.

Here is an explicit binary counterexample for $k=0,33$. Fix the body at energy zero. Give the clock three disjoint pairs of levels $u^2,(u+d)^2$ with

$$
(d,e)=(3,2),(2,1),(3,1),\qquad
u=\tfrac12\left(e\sqrt{1+132/(d^2-e^2)}-d\right).
$$

The three gaps change from $d$ to $e$ on adding 33 under the root. Start in the uniform superposition of the six basis states. Click on the direct sum of the symmetric, symmetric and antisymmetric directions in the respective pairs. Its probability is $1/2+\cos(2t)/6$ for both sources, by cancellation of the other two cosines. The full clock states still differ. If a specified reading must ignore *every* $k\ge0$, even this loophole closes since all finite-level gaps vanish as $k\to\infty$ at fixed $t$.

## 2. Conditioning at an unknown exposure

For any **finite list** of sources there is one common bounded exposure law that makes the entire averaged body-clock state identical for all of them. Draw $t$ as the sum of independent uniforms on $[0,2\pi/\Delta]$, one per distinct positive gap $\Delta$ of all candidate generators. Its characteristic function vanishes on every such gap. Thus the averaged state is exactly the dephasing of $\omega$ by total $A+B$, whose eigenspaces are independent of $k$. An arbitrarily long uniform interval gives the same limit.

This equality survives conditioning on a clock event of positive probability. Joint probabilities must be averaged **before** dividing by the event rate. Even if the initial exposure is excluded, the erasing law may be translated to later times. Consequently no source-independent clock stage can guarantee a source advantage over all unknown exposure laws in this one-root setting. At a specified exposure some measurements can distinguish sources. No claim here rules out information with a restricted exposure law.

**Finite exposure bound.** Suppose a uniform interval has length $L$, with any starting point. Let $N\ge2$ be the number of distinct total loads and let $\Delta_i$ be the smallest positive energy gap for source $i=0,1$. If the clock event rates are $p_0,p_1>0$, the conditional body states satisfy

```math
D(\tau_0,\tau_1)\le
\frac{(N-1)(1/\Delta_0+1/\Delta_1)}{L\max(p_0,p_1)},
\qquad D(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1 .
```

Each off-diagonal energy block averages with a multiplier of magnitude at most $2/(L\Delta_i)$. For spectral weights $r_j$, the block trace norms are at most $\sqrt{r_j r_l}$ by factoring the initial state through its square root. Summing over unequal labels gives at most $N-1$ by Cauchy–Schwarz. Compare both averages to their common dephased state. Recording the event flag and body cannot increase distance. The two outcome blocks contribute at least $`(\|p_0\tau_0-p_1\tau_1\|_1+|p_0-p_1|)/2\ge\max(p_0,p_1)D(\tau_0,\tau_1)`$. This proves the bound and displays the cost of postselection.

For product input the dephased state is separable. It is also the long-time average generated by $A+B$, a mixture of product rotations. It can contain clock-body correlations. For any stationary state $[\omega,H_k]=0$ is equivalent to $[\omega,A+B]=0$. Clock effects $E_\theta=e^{-i\theta B}E e^{i\theta B}$ give conditional body states $\tau_\theta=e^{-i\theta A}\tau_0 e^{i\theta A}$ at constant event probability, by moving the joint symmetry through the partial trace. The parameter $\theta$ labels the chosen clock effects. This conditional evolution contains no $k$.

## 3. How much correlation is needed?

For a joint state define $C=D(\omega,\omega_{\rm body}\otimes\omega_{\rm clock})$. For any binary clock event with probability $p$ and conditional body states $\tau_1,\tau_0$, contractivity under the measurement gives

$$
C\ge 2p(1-p)D(\tau_1,\tau_0).
$$

Indeed the unconditional body state is $p\tau_1+(1-p)\tau_0$ and the two classical blocks of the measured difference contribute equally. If instead two different joint states encode two source labels but have the **same two marginals**, and the conditioned body distance at the chosen outcome is $d$, then

$$
C_0+C_1\ \ge\ D(\omega_0,\omega_1)\ \ge\ 2p d,\qquad
d\le(1-p)/p .
$$

The complementary unnormalized difference is the negative of the chosen one. Both inequalities are sharp for $`0<p<1`$. Take a classical clock with probabilities $p,1-p$, the two possible chosen body states $(I\pm dZ)/2$ and complementary states $(I\mp pdZ/(1-p))/2$. All can be energy diagonal. This option explicitly **supplies** distinct joint states. The common product initialization and subsequent one-root dephasing cannot produce them as a function of $k$.

### Sharp price of a stationary two-level clock

Suppose both gaps equal one, with any common positive load offset, and the clock is read in the $X$ basis. Let $d$ be the distance between the body states at the two clock signs. Then

$$
\boxed{\min C=d/2+\max(0,d/2-1/4),\qquad 0\le d\le1.}
$$

Stationarity allows diagonal probabilities $a,b,c,h$ in order $00,01,10,11$ and just one conjugate pair $w=\omega_{01,10}$, $\bar w$. Each clock sign occurs with probability one half and $d=2|w|$. Subtracting the product of marginals yields outer diagonal entries $v=ah-bc$ and the central block with diagonal $-v$ and off-diagonal $w$. Therefore $C=|v|+\max(|v|,|w|)$. Positivity gives $bc\ge|w|^2$ and $ah\le(1-2|w|)^2/4$, so $|v|\ge\max(0,|w|-1/4)$. Equality is attained by $b=c=\max(1/4,d/2)$, $a=h=1/2-b$, $w=d/2$.

The same formula bounds the **average** correlation cost for two stationary states with common marginals and conditioned source distance $d$ at the plus sign. Now $d=|w_0-w_1|$. Apply the preceding bound to each $|w_i|$ and use convexity and the triangle inequality. Opposite optimal coherences attain equality.

For separable states partial transposition preserves positivity, requiring also $ah\ge|w|^2$. Summing diagonal weights gives $1\ge4|w|$, hence $d\le1/2$ for either task. Product-input dephasing of $|++\rangle$ attains the stage bound $1/2$. Perfect stage contrast costs $C=3/4$ and requires entanglement here. Clock contrast alone leaves the source undetermined.

## 4. Two trials with the same exposure

**Separate roots.** Suppose two copies evolve in parallel for exactly the same unobserved $t$, with total generator $H_k^{(1)}+H_k^{(2)}$. This extra composition law is a physical assumption. Take identical $A=\mathrm{diag}(0,3)$ and $B=\mathrm{diag}(1,6)$ on both copies. Prepare independent products $|+\rangle|0\rangle$ in the first and $|1\rangle|+\rangle$ in the second. Discard the two fixed bits. The two active bits are equatorial with angular rates

$$
a_k=\sqrt{k+4}-\sqrt{k+1},\qquad
b_k=\sqrt{k+9}-\sqrt{k+4}.
$$

At $k=0$ both equal one. At $k=33$ they differ. The projection onto the antisymmetric state fires with probability

$$
P_k(t)=\frac{1-\cos((a_k-b_k)t)}4 .
$$

Thus a click excludes zero with no exposure prior and no false positives in this model. It has positive probability at 33 under **any** absolutely continuous exposure law. There is no uniform lower bound for unrestricted laws, since a law can concentrate arbitrarily near a coincidence. This comparison uses moving phases whose full states at a given $t$ are source-sensitive. It does not evade the full-clock blindness proof.

In the long uniform mean, the active state for zero is $I/4+(|01\rangle\langle10|+|10\rangle\langle01|)/4$. At 33 it is $I/4$. Their distance is $1/4$, with optimal equal-prior success $5/8$. Reading the second active bit in the $X$ basis as a clock and conditioning on its plus sign gives first-bit plus probabilities $3/4$ and $1/2$. Each averaged clock marginal is $I/2$. If the two exposures instead redraw independently under full dephasing, both active states reduce to $I/4$.

For $m$ independent pairs all sharing a single exposure, the probability of no click conditional on that exposure is $(1-P_{33}(t))^m$. The mean tends to zero for any fixed exposure law with no mass at coincidences, by dominated convergence. For a uniform interval of length $L$ at any start, writing $\delta=|a_{33}-b_{33}|$, the miss probability is bounded above by

$$
\min\left(1,\sqrt{\pi/(2m)}+\frac{2\pi}{\delta L}\right).
$$

On one phase cycle $-\pi\le u\le\pi$ the click rate $\sin^2(u/2)/2$ is at least $u^2/(2\pi^2)$. Bound the miss by a Gaussian and allow one partial cycle. If the time redraws independently *between pairs* but remains shared within each pair, full cycle averaging instead gives $(3/4)^m$.

**A coarse source-blind clock can also be used under separate roots.** Combine the six-level binary clock from Section 1 with an independent body superposition of loads 1 and 9, under two separate roots at common $t$. The body's plus probability is $(1+\cos((\sqrt{k+9}-\sqrt{k+1})t))/2$. Conditional on the clock click in the long uniform mean it is $7/12$ for zero and $1/2$ for 33. The clock's public click probability agrees at every $t$ for these two sources. Its unreported degrees of freedom are still source-sensitive.

**Co-gravitating copies.** Under one shared constraint the generator is instead $\sqrt{c(k)I+\sum_i(A_i+B_i)}$, with $c(k)=k$ for a single source or $c(k)=nk$ if the load is repeated $n$ times. Each total-load eigenspace is common to all sources. The exact finite erasure construction applies to the entire collection, including any fixed final joint test. In the two-trial example the four accessible loads before adding $c(k)$ are $5,10,8,13$. They are distinct. Full dephasing gives $I/4$ for both alternatives. The degeneracy used above was a property of the **sum of separate roots**. It cannot be inferred from a common exposure alone.

## Checks

Run the following with Python 3.12 and NumPy from this directory. Keep assertions enabled.

~~~text
python -B check.py
~~~

The tests compare full matrices and analytic expressions, including the tuned coarse clock and the difference between the two composition rules. The stationary two-level bound also has an exact rational grid check. This is a finite-model derivation. A law for timing, a self-triggered detector, or a physical justification for separate roots remains additional input.

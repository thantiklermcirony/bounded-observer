# What fixes the square root?

**Daniel John Murray · The Bounded Observer · R240 · Analytical manuscript for review**

[Guide](README.md) · [Characteristics](Cones.md) · [Test using curvature](Test.md) · [Formal proof](Record.lean)

## 1 · The failed law as a starting point

An expanding surface stretches two independent incoming waves. The physical question is whether a material can compensate for that expansion even if its shape and its clock rate change independently. In R239 a coefficient equal to the density of transverse material labels made every longitudinal wave arrive unchanged. Perturbations away from that preparation exposed a signal faster than light. Adding a simple projection to the stiff fluid led to an instability.

Here the labels get their own kinetic energy and can move independently of the station reading the signal. The change is physical. The station no longer has to carry the shear stresses of the transmitting material. Keep gravity dynamical and demand a rule for a whole range of signalling loads.

**Result.** In the factored class below, the light cone bounds the strength of two crossing signals. Requiring the strongest sustainable load through a range of backgrounds determines the nonlinear energy function on that whole range. Demanding this at just one background leaves infinitely many laws.

## 2 · The class under test

Use signature $+---$, $8\pi G=c=1$, and fixed reference units. The metric, two real or locally lifted periodic scalar labels $X^i$, and two angular signals with locally rescaled lifts $\psi_s=f_s\theta_s$ are fields. There are two additional assumptions about the signal sector. It is shift invariant and treats the locally rescaled components alike through the single trace $Q$. Define

$$
 M^{ij}=-\nabla X^i\cdot\nabla X^j,\quad b=\sqrt{\det M},\quad
 Q=\sum_s\nabla\psi_s\cdot\nabla\psi_s .
$$

Work where the label gradients span a spacelike plane, so $M$ is positive definite. The inner products use the spacetime metric. Use a matter Lagrangian per proper volume

```math
 \mathcal L=-\frac a2\,\mathrm{tr}\,M-b V(Q),\qquad a>0 .
```

The trace uses a chosen positive material metric. The two components need not have equal physical stretches. A common normalization fixes $V(0)=T>0$ and $V'(0)=-1/2$. Take $V$ twice continuously differentiable, positive and decreasing with $V'<0$ on an interval containing zero.

Here is what the area argument buys. In a transversely homogeneous geometry with area $A$ and material labels equal to the transverse coordinates, $b=1/A$ in unit label coordinates. For the reduced signal kinetic action the expansion weight is $A b=1$. If a scalar kinetic coefficient depends only on a local clock and $M$, requiring that product to be constant for all independent clock rates and transverse strain rates fixes the coefficient to a constant times $b$. This determines the coefficient at $Q=0$. Extending the same area factor to the whole function $V$ is an extra assumption. More general constitutive tensors are possible. [Flux](Flux.md) tests a distinct law.

On the prepared solution the two signals have separate null gradients, one along each axial direction. Thus $Q=0$, even in the overlap. Every member of the class gives the same equations for the background, including the gravitational stress. Nothing about measuring the outgoing profiles more accurately on that family can determine $V''(0)$.

## 3 · Two necessary tests away from that preparation

Use a local orthonormal frame in which the label gradients are purely transverse. At the event let the signal gradients have only time and axial components. Write $E=\sum_s\psi_{s,t}^2$, $Z=\sum_s\psi_{s,z}^2$, $q=E-Z$. For a sharp necessity test choose the time and axial derivative vectors orthogonal in the signal components. This includes a balanced pair of null pulses at $q=0$. For other $q$ it tests local field data, without assuming the two pulses stay null. The signal-dependent terms in the principal symbol appear in [Cones](Cones.md).

**First test.** The high-frequency modes must stay inside the spacetime light cone. On a null covector with nonzero transverse component the coupled variation of strain and signal contains the quadratic form

```math
 b\,[V u^2-4 V' u v-4V'' v^2] .
```

The sign of $u$ depends on the orientation convention. For the controlling directions, $u$ and $v$ can be varied independently, as detailed in Cones. If this form is negative in some direction, a positive time kinetic matrix forces a characteristic outside the metric cone by continuity. Hence

$$
 V'^2+V V''\le0 .
$$

This is exactly the concavity of $V^2$. The square of a positive response bends down, or is straight. The tangent at zero implies $V(q)^2\le T(T-q)$. We must stay below $q=T$. In particular $V''<0$.

**Second test.** The axial signal modes must have real nondegenerate wave speeds. For the above balanced data one branch remains luminal. The other has squared speed

$$
 c_{\parallel}^2=\frac{1-\chi Z}{1+\chi E},\qquad
 \chi=\frac{2 V''(q)}{V'(q)}>0 .
$$

The allowed axial spatial load is $`Z<V'/(2V'')`$. At zero bias the first test gives $-4 V''(0)\ge 1/T$. Thus $E=Z$ must be below a ceiling of **at most $T$**. Equality at the endpoint gives a repeated zero speed. The open range is the target.

We make a choice which deserves scrutiny. Require the law to support every balanced load $`E<T`$ at each allowed $q$ while $Z=E-q\ge0$. This means the maximum possible zero-bias ceiling continues to work when a small bias is present. Taking the limit from below at fixed $`q<T`$ gives the second differential inequality

$$
 V'(q)\le 2(T-q)V''(q).
$$

The factor $2(T-q)$ is positive. The direction of the inequality matters since $V''<0$. This uniform requirement is an optimization principle. No fact about finite memory alone compels it.

## 4 · The two inequalities leave one function

Put $D=V+2(T-q)V'$ and $W=VD$. At the matched preparation both are zero. Differentiating gives

$$
 D'=2(T-q)V''-V'\ge0,\qquad
 W'=2(T-q)(V'^2+V V'')\le0 .
$$

To the right of zero, $D$ is nonnegative and $W$ is nonpositive. To the left the signs reverse. Because $V$ is positive, $W$ and $D$ have the same sign everywhere. Therefore both are identically zero on the entire connected interval. Now $(V^2/(T-q))'=VD/(T-q)^2=0$. Its value at zero is $T$. We obtain

$$
 \boxed{V(q)=\sqrt{T(T-q)}} .
$$

The [Lean theorem square_root_selection](Record.lean) proves this continuous implication on any convex real domain containing zero with ambient derivatives at the tested points. It does not take the conclusion or either monotonicity as an axiom. The assumptions entering the inequalities remain in the physical argument.

## 5 · Converse and the hidden freedom at zero bias

Direct substitution saturates both inequalities. On balanced data the axial speed becomes

$$
 c_{\parallel}^2=\frac{T-E}{T+Z}.
$$

[Cones](Cones.md) shows that the same threshold works at every angle with arbitrary positive transverse stretches. The domain with strict margin persists under small changes of the prepared gradients. The literal square-root kinetic law is familiar from Dirac–Born–Infeld scalar models. The present action multiplies a single trace square root by an independent label density and adds dynamical rods. It is not the usual multifield determinant action. For related results about different conditions on scalar theories see [Mukohyama, Namba and Watanabe on planar simple waves](https://arxiv.org/abs/1605.06418). Nothing here establishes absence of shocks in general.

A counterexample keeps the role of the extended load test explicit. In units $T=1$ choose

$$
 V_\eta(q)=\sqrt{1-q-\eta q^4},\qquad \eta>0 .
$$

On a small interval around zero it is positive and decreasing. Its square is concave and it has exactly the same value, slope and second derivative at zero as the selected law. Even the linear signal speeds of all the zero-bias pulses are identical. At nonzero bias it must give up part of the uniform range. A second family $V_\eta(q)=\sqrt{1-q-\eta q^2}$ already loses capacity at zero, while keeping every prepared waveform and its geometry unchanged. These alternatives are checked in [the test calculation](test.py).

## 6 · What has been fixed

The calculation fixes one response function. It also gives a sharp pressure threshold for that law. It leaves the scales $a,T,f_s$, the matter representations, the type of action, the existence of the area labels and the uniform performance criterion undetermined. A stronger physical theory would have to derive or test those choices. [The parameter-free comparison](Test.md) shows what an observer could distinguish before knowing the scales.

## 7 · If nature leaves some capacity unused

A law that works well may have no reason to reach the largest mathematically allowed threshold. Replace $T$ in the **performance criterion only** by an independently required load $`0<L\le T`$. Keep $V(0)=T$. Require balanced axial transmission for every $`E<L`$ and all tested biases $`q<L`$ as before. The two tests now force the sharp interval

$$
 \boxed{T-L+\sqrt{L(L-q)}\ \le V(q)\le\sqrt{T(T-q)}} .
$$

The upper curve follows from the same concavity. For the lower curve the axial inequality gives $2(L-q)V''-V'\ge0$. Thus $V'(q)\sqrt{L-q}$ is nondecreasing and equals $-\sqrt L/2$ at zero. It follows that $V(q)-\sqrt{L(L-q)}$ is decreasing on the negative side and increasing on the positive side, with minimum $T-L$ at zero. Monotonicity here is weak. The proof works on either side independently.

Both endpoints are attainable. The upper is the original law. The lower adds a constant tension term $-(T-L)b$ to the selected action with threshold $L$. This adds $(T-L)b(l+|p|^2)|U|^2$ to the symbol in [Cones](Cones.md). It is nonnegative on timelike covectors and nonpositive on purely spatial ones, so the all-direction estimates persist. At $q=0$ every intermediate load between $L$ and $T$ is realized by using it as the threshold in the same construction. At each fixed $`q<L`$ the resulting values of $V(q)$ vary continuously between the two curves.

The Lean theorem **near_selection_from_tests** derives both bounds directly from the null polarization and strict axial tests over real intervals. This makes a loss of uniqueness quantitative. At $T=1$, $L=0.9$, $q=0.5$, the entire permitted band is $[0.700000,0.707107]$ to the displayed precision. This number is a bound on a response function in chosen units, not a measured probability. Demanding a range of performance to finite margin can say quite a lot without asserting that an optimum must occur.

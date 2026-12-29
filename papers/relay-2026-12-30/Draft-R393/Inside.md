# The same price when the reader lives inside the dynamics

**Daniel John Murray · R393 · Main synthesis · Written proof**

[Finite energy record](Pointer.md) · [Time window theorem](Layers.md) · [Reversible controls](Access.md) · [Checks](inside.py) · [Results](inside.txt)

The initial question was whether having to read a physical world from the inside selects how that world moves. We can now answer a precise version. For a family of clocks, even an observer allowed to design the most revealing fixed interaction cannot distinguish all laws at a low memory budget. The cheapest convincing imitation has an exact leading price. A single physical register can enforce that price without any switches during the experiment.

## 1. The experiment and the quantifiers

Use thermal units, natural logarithms and $G=\beta g>0$. The reference source is $n$ independent clocks, tracial on $d=2^n$ dimensions, with dimensionless generator $A_0=-G\sum_iY_i$. The competing source has an arbitrary generator $A$ on the same space with the same tracial input. Price its calibration by

```math
 C(A)=D(I/d\Vert e^{-A}/\mathrm{Tr}\,e^{-A}).
```

The reference fixes the sign labels of the comparison class. We are **testing** this particular form of motion. No claim that independent rotations or a site geometry follow from boundedness is needed.

Give the reader at most $D_n$ dimensions, any initial state independent of the source and a single constant total generator

```math
 A\otimes I+I\otimes B+K,\qquad \|K\|\le\eta,\qquad\eta>0.
```

Here $B$ and $K$ are common to the two installations, with no limit on the reader's internal energies. $B$ includes all clock, program and register dynamics. The interaction strength bound is on the full joint space. The reader can be designed with knowledge of both candidates. It may act collectively on all clocks. There is no time-dependent control, new blank memory or entropy outlet during a run. The experiment ends with an arbitrary measurement. A single read of the register alone will suffice for the lower bound.

Let $T_n\to\infty$, $\log T_n=o(n)$, and $\log D_n/n\to b\ge0$. The time unit is $\beta$ with $\hbar=1$. The result works even if the actual first inspection can occur **anywhere** in the last interval $[T_n/3,T_n]$. For definiteness let $\Delta_n$ be the supremum of total variation over allowed preparations, generators, final measurements and times in $[0,T_n]$. A smaller experiment class may instead require a single fixed readout that works throughout the last interval and measure the worst contrast in that interval for each readout. Both versions give the same theorem.

**Theorem.** For every sequence of alternatives with $\Delta_n\to0$,

```math
 \liminf C(A)/n\ \ge\ R_G(b)
   =\max_{0\le q\le 1,\ I(q)\le b}\{Gq-I(q)\}
```

where $I(q)=\frac12[(1+q)\log(1+q)+(1-q)\log(1-q)]$. There is an explicit sequence with $\Delta_n\to0$ attaining that limit, having the same local instantaneous rates and energy span as the reference. This holds without a locality or spectral bound on the alternatives. Even when the reference price $\log\cosh G$ is forced, no uniqueness of dynamics follows.

## 2. Why every reader can be fooled below a threshold

First suppose the two generators coincide on the complement of a common reducing projection $P$ of rank $r$ on the source. Write $\Pi=P\otimes I$, and delete the two cross blocks of $K$ between $\Pi$ and $I-\Pi$. Call their sum $J$. It has rank at most $2rD_n$ and norm at most $\eta$, the latter by its off-diagonal form. The deleted generator means the full generator minus $J$.

Every joint state evolved by either unitary from the specified input has operator norm at most $1/d$. The variation-of-constants identity for density matrices bounds the trace distance between a full run and the run with these blocks deleted, at time $t$, by

```math
 \frac12\int_0^t \|[J,\sigma(s)]\|_1\,ds\le
 t\|J\|_1/d\le 2t\eta rD_n/d.
```

Here $\sigma$ follows the evolution with the blocks deleted. The remaining propagator in the integral is a unitary conjugation. Without the cross blocks, the two installations agree on the complement and have no initial coherence across the split. They can differ only on the initial mass $r/d$. Apply the triangle inequality, paying once for each installation, and contract under the final measurement. We get

```math
 \boxed{\Delta_n\le \min\{1,(1+4\eta T_n D_n)r/d\}.} \tag{1}
```

The energy discrepancy on the exceptional subspace can be arbitrarily large. An extremely fast hidden phase alone cannot bring more of the tracial input into that subspace.

For $b<\log2$ set $b_n=(\log(1+4\eta T_n D_n)+\sqrt n)/n$, eventually below $\log2$. Take the smallest allowed threshold $a\ge n I^{-1}(b_n)$ of the parity of $n$. The [explicit alternative](Layers.md) has

```math
 A_a=-G S+G(|S|-a)_+,\qquad S=\sum_iY_i .
```

It differs only on a fraction at most $2e^{-nb_n}$ of the reference space by the sign tail bound. Thus (1) gives $\Delta_n\le2e^{-\sqrt n}$. The price per clock tends to $R_G(b)$ by the binomial calculation in [Layers](Layers.md). The even correction preserves the signed rates. For $b\ge\log2$ the reference itself attains the bound.

## 3. Why one physical register can enforce the threshold

Fix $`0<q<1`$ with $`I(q)<b`$ and $Gq>I(q)$. In the reference word basis shift the count of plus signs by $l=\lfloor qn/2\rfloor$ on every word in $|k-n/2|\le n^{2/3}$. Assign distinct target word and register pairs by the ranking construction of [Pointer](Pointer.md). The least common multiplicity is

```math
 d_*=\max_{|k-n/2|\le n^{2/3}}\left\lceil
       \binom nk/\binom n{k+l}\right\rceil
     =\exp(n I(q)+o(n)).
```

All these words fit eventually and their reference probability tends to one. Each transition releases dimensionless energy $\lambda=2Gl$. Use one ready state and $`L d_*`$ excited states at gap $\lambda$. For large $n$ take
$$
 L=\left\lfloor\frac{4\eta T_n}{3\pi}\right\rfloor,
 \qquad \kappa=\frac{3\pi L}{4 T_n}\le\eta .
$$
Build the [resonant path](Pointer.md) for each word with coupling norm $\kappa$. Then $L\to\infty$, $\log L=o(n)$ and $`1+L d_*\le D_n`$. The guaranteed inspection interval is precisely $[T_n/3,T_n]$. In the reference the excited record has probability approaching one uniformly there, even on every inspection of a finite list of coarse reads.

For the rival generator there is no assumption of resonance, commutation, spatial geometry or memoryless behaviour of its visible parts. If it passes, its first-read probability $p$ must approach one. In the worst-time version even one time of asymptotically vanishing contrast for this reader suffices. The energy certificate [Pointer, equation (1)](Pointer.md) implies at any such time

```math
 \frac{C(A)}n\ge
 p\frac{2Gl-\log(Ld_*)}n-\frac{\log 2+\eta}n.
```

Taking the lower limit gives $Gq-I(q)$. Approximation from below and $C\ge0$ prove the theorem. The argument gives a **single family** of tests independent of the rival. For $b>0$ take a sequence of $q$ increasing to $`\min(I^{-1}(\min\{b,\log2\}),\tanh G)`$ slowly enough that each successive construction fits. More explicitly, for each fixed member choose an increasing size cutoff beyond which it fits and its multiplicity rate is within the reciprocal of its index of $I(q)$. Use the latest applicable member. For $b=0$ the lower bound is already zero.

The charged register's ready-state cost is $`\log(1+Ld_*e^{-\lambda})=o(1)`$ for a fixed positive output rate. Adding the interaction changes the initial joint cost relative to the sum of the bare costs by at most $\eta$. Thus the enforcing reader contributes vanishing initial excess free energy per clock under this accounting. It still requires exponentially many nearly empty orthogonal states and an engineered collective coupling. Dimension, energy and complexity of manufacture are distinct resources.

## 4. A specific alternative and a finite check

For fixed $`0<q_0<q<1`$, compare the modified law with threshold $a/n\to q_0$ to the detector aiming at $q$. Every typical input starts inside the agreement region, while its target ends above the cut. In the rival the dimensionless upward detuning is $G(S_{\rm target}-a)=Gn(q-q_0)+o(n)$ uniformly on those inputs. For the two-position version of [Pointer](Pointer.md), the excitation probability in such a pair is at most $4\eta^2/(\mathrm{detuning}^2+4\eta^2)$ at every time. The reference reaches the full typical weight at $\pi/(2\eta)$. This direct detuning test does not need a thermal price gap. At a smaller memory exponent $`b<I(q_0)`$ equation (1) rules out detection by **any** allowed reader in subexponential time.

[The computation](inside.py) uses the typical band $|k-n/2|\le n^{0.60}$ with endpoints rounded to nearest integers (another sublinear band growing faster than $\sqrt n$), threshold $a/n=0.3$, target $q=0.5$, $T_n=n$ and $\eta=0.1$. It bounds the small reader at dimension $\lfloor e^{0.02n}\rfloor$ using the unrounded exponential upper bound, compares the mechanism on explicit sign layers, checks (1) on random joint matrices and retains the finite case in which the nominal bound is vacuous. This is a model calculation. Neither the threshold nor the coupling has been measured in nature.

## 5. What has been joined

* [Layers](Layers.md) and [Infer](Infer.md) quantify how the precision of local records constrains unseen dynamics.
* [Access](Access.md) proves the same limiting price when the observer has reversible controls and a specified number of calls.
* [Pointer](Pointer.md) obtains that function from the energy and entropy of a record actually carried by the apparatus.
* This proof places the reader inside a single generator and provides a converse against every reader of the allowed size and strength. The control budget is different from the query model. The proof here does not give a matching converse for exponentially long waits.
* [Local](Local.md) shows how much the answer changes if the number of sites involved in a single interaction is bounded. The reader used in this proof is allowed to violate precisely that restriction.

All four appearances of $R_G$ share one counting argument. They are not independent experimental confirmations. The next question is whether an observer can **construct** the enforcing reader with the interactions actually being tested. This would require charging the mechanism that recognizes and redirects a large set of configurations, explaining its preparation and recovery, and deriving the permitted interactions from the same physical law. The theorem assumes the ability to specify the coupling. It gives no reason yet for a shared spacetime, a particle spectrum or experience.

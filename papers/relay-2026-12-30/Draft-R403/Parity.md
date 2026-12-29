# When two joint readings suffice

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · An experimentally simpler consequence**

[Repeated measurements](History.md) · [Network](Loops.md) · [General triangle test](Tests.md) · [Numerical checks](parity.py) · [Results](parity.txt)

## 1. A classical record of the obstruction

Start from a normalized identity, read all the commuting signs together at time zero, then read them together at $T$. Use the joint projective update. Write $\delta_i$ for the product of station $i$'s two outcomes. It is $+1$ for a repeat and $-1$ for a change. The procedure keeps the joint distribution of changes. For any $i,j$,

```math
 E(\delta_i\delta_j)=\tau\!\left(S_i S_j S_i(T) S_j(T)\right)=:p_{ij}.
```

The summed postmeasurement operator, weighted by the product of the two initial outcomes, is $S_i S_j$ divided by dimension. This proves the identity even for degenerate joint projectors. It is crucial to use the same preparation and update. A stronger read that disturbs degrees of freedom inside a sector requires its own check.

Under the exact hypotheses of [Loops](Loops.md), within a group the product is conserved at all times. Across groups its equation (1) gives $S_i(T)=\sigma S_i S_j(T) S_j$. Since $S_j$ anticommutes with $S_j(T)$ we obtain
$$
 (S_i S_j)(T)=-\sigma S_i S_j .
$$
For **even $d$**, $N=d+1$ is odd, hence the symmetric frequency set contains zero. The signed return at $2T$ must be positive because the zero-frequency component is fixed. Consequently in every joint trial the entire group on one side changes together and the other side does precisely the opposite. Any one joint trial identifies the two groups up to interchange in this ideal model. Every station changes with probability one half since $C(T)=0$. Therefore there are exactly two complementary change patterns, each with probability one half.

For odd $d$, the $N$ frequencies occur in nonzero pairs. The two middle frequencies are negatives of one another and their phases at $T$ are opposite by the alternating phase argument in [R402](../Draft-R402/Echo.md). Thus their phases are imaginary and $\sigma=-1$. Every station changes together or none changes. These two patterns are equiprobable as well. This particular experiment cannot then identify the groups.

An odd cycle of $m$ stations has at most $m-1$ disagreements in each joint trial, because the number of disagreements is even. Thus its mean per-edge probability of opposite changes is at most $1-1/m$. For a triangle the bound is $2/3$. This count is deterministic and applies to any common joint record. It also gives an explicit check against combining data from incompatible apparatus settings.

## 2. The whole distribution at any delay

Repeat the protocol at a general wait $t$. Let $U_i=S_i(t)S_i$, $V_i=S_i(t+T)S_i(T)$ as in [Tests](Tests.md). By cycling the trace,
$$
 p_{ij}(t)=\tau(S_i S_j S_i(t) S_j(t))=\langle U_i,U_j\rangle .
$$
Within a group $p_{ij}(t)=1$. Across groups $U_j=V_i$, hence by the four-sign pairing identity,
$$
 p_{ij}(t)=p(t)=C(t)^2-\sigma C(t-T)^2 .
$$
All change bits within each group agree almost surely. Both representative means are $C(t)$. Those two means and one correlation fix the entire joint law of the changes, irrespective of how many actual stations there are. For representative changes $`a,b\in\{+1,-1\}`$,

```math
 \boxed{\qquad \Pr(\delta_L=a,\delta_R=b)=
 \frac{1+(a+b)C(t)+ab\,p(t)}{4} .\qquad}
```

The initial signs require separate information. [History](History.md) shows that the transition rule remains valid conditional on the initial signs, even without tracial preparation. The single-group case $d=1$ just has one bit of mean $C(t)$.

This supplies a way to identify the groups even for odd $d\ge3$. Use a lag where $p(t)<1$. Such lags exist by section 1 of Tests. The first trial with two distinct change values labels the groups, up to exchange. For $n$ independent trials the chance of seeing no split is $((1+p(t))/2)^n$. For $C(t)=\cos^3 t$, $T=\pi/2$, $t=T/2$, this is $(5/8)^n$, less than 1% at ten trials. Preselect the lag and model. Subsequent trials showing a different split would refute the ideal assignment. Whenever $|C(t)|<1$, **three stations cannot change independently** in this model, because at least two share the same nondeterministic change bit. There are at most four allowed patterns across the entire component.

These predictions use no pulses. They are stronger than a two-station fit. However, at each fixed delay the formula itself provides a classical sampler with shared randomness. Seeing the predicted records cannot by itself establish the mechanism that made them.

## 3. A sharp improvement of the four-time bound

Take three stations that have the individual Clifford orbits with $C(t)=\cos^2(\omega t)$ and $T=\pi/(2\omega)$. We no longer assume any pair qualifies, and require no hypothesis on cross influences. At $t=T/2$ each self score is zero. The general bound on the mean $v$ in Tests is $3/4$. Here it improves to **$2/3$**, sharply.

Write $S_i(s)=D_i+X_i\cos(2\omega s)+Y_i\sin(2\omega s)$. The anticommutator identity equated at each pair of frequencies shows that these three components anticommute in pairs and square to $I/2$. At the half step,
$$
 y_i=(U_i-V_i)/2=D_i X_i+Y_i D_i,\qquad 2D_i X_i=-S_i S_i(T).
$$
Evolution by $T/2$ sends $D_i X_i$ to $-Y_i D_i$ and $Y_i D_i$ to $D_i X_i$. Hence the two sums over $i$ of these terms have equal length and are orthogonal in the real inner product. Cyclicity and joint measurability now give

```math
 \left\|\sum_i y_i\right\|_2^2=
 \tfrac12\left\|\sum_i S_i S_i(T)\right\|_2^2
 =\tfrac12 E\!\left[\left(\sum_i\delta_i\right)^2\right]\ge\tfrac12.
```

The changes here are from the two joint readings separated by $T$. Three binary signs sum to an odd integer. The added slack of at least $1/4$ in (2) of Tests reduces the sum of the three pair scores from at most $9/4$ to at most $2$. The $d=2$ realization with two stations on the left and one on the right has scores $1,1,0$, so the new bound is attained.

The general score bound in Tests permits a much larger class of dynamics. A violation of the sharper bound while satisfying the general one would call into question at least one added orbit, timing or measurement assumption. The proposal is untested on physical hardware.

## 4. An exact maximum on any graph

The triangle result has a stronger form. Retain just the individual $\cos^2(\omega t)$ Clifford orbits with the same frequency, commuting signs at equal times and one common evolution. Choose any nonnegative weights $w_{ij}$ on unordered pairs. Let $`W=\sum_{i<j}w_{ij}`$ and let $M$ be the maximum weight of edges between two groups, over all assignments to the groups. This is the weighted maximum cut.

For $0\le t\le T$ put $s=\sin(\omega t)$ and $c=\cos(\omega t)$. **With no limit on the number of factors per term**, the exact maximum over these physical models is

```math
 \boxed{\quad \max\sum_{i<j} w_{ij} v_{ij}(t)
   = W-2s^2(W-M).\quad} \tag{2}
```

In particular the half-step maximum is $M$. The weights describe which scores we care about, independently of the interaction terms of $H$. The maximum for a specified graph requires a common assignment, even though each pair by itself can score one.

Use the components from section 3. Now

```math
 x_i=c^2 I+2sc\,Y_i X_i,\qquad
 y_i=2s^2 D_i X_i+2sc\,Y_i D_i .
```

The common quarter rotation sends $D_i X_i$ to $-Y_i D_i$ and $Y_i D_i$ to $D_i X_i$. It follows that the mixed inner products in $\langle y_i,y_j\rangle$ cancel, and the two remaining inner products of unscaled terms both equal $p_{ij}/4$. Here $p_{ij}=E(\delta_i\delta_j)$ uses the **full** tick $T$. Thus $\langle y_i,y_j\rangle=s^2p_{ij}$ and $`\|x_i\|^2=c^2`$. In particular,

```math
 v_{ij}(t)=c^2-s^2 p_{ij}-\tfrac12\|x_i-x_j\|^2
 \le 1-2s^2\Pr(\delta_i=\delta_j).
```

Every joint trial has at most $M$ weight of opposite changes. Summing and averaging proves the upper bound. For equality choose the $d=2$ realization of Loops with groups given by a maximizing cut. For nonzero weights both groups can be nonempty. Across the cut $v=1$, and within a group the self score is $\cos^4(\omega t)-\sin^4(\omega t)=1-2s^2$. This attains (2). Zero weights throughout give equality trivially.

At the half step the mean on an odd cycle of length $m$ is therefore at most $1-1/m$, sharply. This proof does not provide an efficient way to find a maximizing assignment. It also does not apply the sharper bound to clocks outside the stated family.

# When separate records require one wave equation

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Conditional reconstruction**

[Local theorem and notation](Root.md) · [Departures from equality](Near.md) · [Cycle phases](Cycles.md) · [Finite clocks](Clocks.md) · [Checks](ports.py) · [Output](ports.txt)

If the strongest possible record at a single stationary launch isolates it, how can a wave ever get out? A common experiment on several starting states has a different maximum. **The cost of a specified transfer can be calculated exactly. At that cost the accessible interaction is determined by one positive matrix.** Part of what we might be tempted to call space can then be read from its entries.

## 1. An extra reading with no new location

Write $m=d^2-1$, $k=1-1/m$, and $\Delta=k\mu^2-\gamma$ as in [Root](Root.md). During a two-pulse test make just one intermediate binary measurement, agreement with the reference or its full orthogonal complement, preserving superpositions within each outcome. Call the joint probabilities of agreement then agreement and disagreement then agreement $U$ and $V$. The latter must keep the whole disagreement space coherent. Resolving the individual labels changes this experiment.

In equation (2) of Root we now know

```math
 U=\|u\|^2,\quad V=\|v\|^2,\quad
 e=\|z\|^2=2(U+V)-f,\quad
 E=U-a-c+1-V/m,\quad \mathrm{Re}\,\langle y,z\rangle=U-V .
```

Indeed the two histories have agreeing amplitudes $u,v$ and add before squaring in the uninterrupted run. All three terms of the finite deficit are now available. Equivalently $e$ is the success probability for a sign flip on disagreement at the boundary. As $t\to0$, equation (3) gives

```math
 \beta=\lim (1-e)/t^4=\sum_i\|J_i\|_\rho^2,\qquad
 \boxed{\Delta-\beta/2=\sum_{ij}\|V_jV_i-\delta_{ij}\mu I/m\|_\rho^2+
 \|S-\mu I\|_\rho^2\ge0.}
```

At fixed $\mu>0$ and $\beta$, equality forces the equal couplings of Root section 4 on the starting support and its first images. It leaves $K$ free subject to the measured $\beta$. On that support $J_i=[K,V_i]$. Here and below a maximum describes an experimentally falsifiable condition. There is no premise of a universal drive towards a maximum.

Take a single stationary root coupled equally to $m$ labels and put $K=0$ at the root. Giving every label energy $\kappa$ or coupling each to a new orthogonal state at strength $\kappa$ gives the **same** $\beta=\mu\kappa^2$ and the same maximum $\gamma=k\mu^2-\beta/2$ in both cases. This realizes every $\beta\ge0$. In the first example the signal stays inside the first layer. In the second it can leave.

### Separating the two in the scalar family

Suppose, as in [Site](../Draft-R404/Site.md), the visible coupling reduces at launch to a scalar wave with generator

```math
 D=\begin{pmatrix}0&g b^\dagger\\g b&L\end{pmatrix},
 \qquad \|b\|=1,\quad g^2=\mu>0 .
```

Here $L$ acts equally on all directions, and there is no further visible coupling away from the root. With $A(t)=\langle o|e^{-itD}|o\rangle$, $a=|A|^2$, $U=a^2$ and $V=|A(2t)-A(t)^2|^2$. The determinant of the Gram matrix of the initial, one-step and two-step vectors is
$$
 W=(1-a)^2-V\ge0.
$$
Orthogonalize the two endpoint vectors against the middle one to see this. Hence $\sqrt V\le1-a$, and the reverse triangle inequality gives
$$
 1-e=\big[1-(a+\sqrt V)^2\big]+\big[f-(a-\sqrt V)^2\big]\quad\text{with both brackets nonnegative}.
$$
Write $\delta=\langle b,Lb\rangle$, $`\sigma^2=\|Lb\|^2-\delta^2`$. Successive finite differences of the three vectors give $W/t^6\to\det\mathrm{Gram}(o,Do,D^2o)=g^4\sigma^2$. Since $\sqrt V/t^2\to g^2$, factor the first bracket as $(1+a+\sqrt V)W/(1-a+\sqrt V)$. After division by $t^4$ the two brackets tend to $g^2\sigma^2$ and $g^2\delta^2$ respectively, using $`\beta=g^2\|Lb\|^2`$. This separation uses the scalar-family premise.

A positive $W$ at any time rules out confinement to a single exterior direction in this family. A zero can be an alias. In the root spectral measure the three columns are $1,z,z^2$ with $z=e^{-itE}$. Their rank is below three exactly when at most two distinct phases occur. Three exact zero readings at $t,\sqrt2 t,\sqrt3 t$ with $t>0$ force at most two energies. Otherwise among any three energies a pair must coincide in phase at each time. A repeated pair contradicts irrational ratios. Using each pair once would make a nontrivial integer relation among $1,1/\sqrt2,1/\sqrt3$ by adding signed differences. These numbers are rationally independent by squaring and irrationality of $\sqrt{2},\sqrt{3},\sqrt{6}$. Two times can miss three energies $0,2\pi/t_1,2\pi/t_2$ for irrational $t_1/t_2$. Center by subtracting their mean for a uniform root. The exact-zero conclusion is unstable without additional scale information.

## 2. One apparatus with several starting states

Let $P$ project onto the span of distinguishable orthonormal hidden preparations called ports $v$. Use **one** visible system, reference, time unit and Hamiltonian at every port. Define

```math
 M=PSP|_P,\qquad \mu_v=M_{vv},\quad R_v=\sum_{w\ne v}|M_{wv}|^2,\quad h=1+1/m.
```

$M$ is positive semidefinite. Its entries follow by polarization of $\mu$ on coherent superpositions, if available. There is also a route using only classical launches and arrival detection. Require $Kv=\kappa_v v$ for each $v$. One way to check this condition is to read the port along with the agreeing pair. Let $p_{wv}=|\langle w|B(t)|v\rangle|^2$. Expansion of $B$ gives

```math
 \lim_{t\to0}\frac{a_v(t)-p_{vv}(t)}{t^2}=\|(I-|v\rangle\langle v|)Kv\|^2 .
```

When this vanishes, $|M_{wv}|=\lim_{t\to0}2\sqrt{p_{wv}(t)}/t^2$ for $w\ne v$. No metric or list of neighbours enters.

The following bound holds even before the stationarity test. For each launch set
$$
 \boxed{\eta_v=k\mu_v^2-\gamma_v-hR_v\ \ge0.}
$$
In fact the slack is exactly

```math
 \eta_v=\sum_{ij}\|(V_jV_i-\delta_{ij}S/m)v\|^2+
 h\|(I-P)Sv\|^2+\tfrac12\sum_i\|J_i v\|^2 .
```

This is Root (3) with the variance of $S$ split into its port and other parts. A bound that uses $R_v$ alone already tests a proposed shared network without choosing any phases.

**Equality at every port, with $Kv=\kappa_v v$, fixes the full interaction on the occupied sector.** All real times then satisfy

```math
 B(t)|_P=e^{-itK_P}\cos(t\sqrt M),\qquad
 a_v(t)=[\cos^2(t\sqrt M)]_{vv},\qquad
 p_{wv}(t)=|[\cos(t\sqrt M)]_{wv}|^2 .
```

To prove this, equality gives $SP\subseteq P$ (in subspace notation), $`V_j V_i|_P=\delta_{ij}M/m`$ and $`[K,V_i]|_P=0`$, using the same basis sum as Root. These equations imply $[K_P,M]=0$ by the following argument. Set $`W_i=\sqrt m\,V_i|_P`$. Then $KW_i=W_iK_P$, so $W_i^\dagger W_i=M$ commutes with $K_P$. In particular $\kappa_v$ is constant along each connected component of the nonzero off-diagonal entries of $M$.

$W_j^\dagger W_i=\delta_{ij}M$. Each image is perpendicular to $P$. Indeed the kernel of $M$ is killed by all $V_i$, and any vector of $`\mathrm{ran}\,M`$ has the form $m V_j^2 x$ for $x\in P$ and any $j\ne i$. Move one factor to the other side to obtain zero. Write $W_i=T_i\sqrt M$ with $T_i$ an isometry on $`\mathrm{ran}\,M`$. The images are orthogonal copies of that range. On their sum with the ports the entire action is

```math
 V_i x=T_i\sqrt{M/m}\,x,\qquad
 V_j T_i z=\delta_{ij}\sqrt{M/m}\,z,\qquad
 KT_i z=T_i K_P z .
```

This follows by writing $z=\sqrt M x$. The subspace reduces every generator. The dimension required is at least $`\dim P + m\mathrm{rank}\,M`$. The visible-dependent part of $H$ squares on port inputs to $I\otimes M$ by $\sum_i F_i^2=mI$. Its odd powers have zero visible trace there. Exponentiation gives the predicted rates. Conversely take the displayed action on this direct sum with $K=0$ for **any** positive semidefinite $M$. It realizes equality. Unvisited dimensions remain undetermined.

[Near](Near.md) gives a perturbation bound. [Pool](Pool.md) uses a different experiment when stationarity cannot be certified. [Clocks](Clocks.md) replaces derivatives by ideal coherent readings at several times.

## 3. A real incompatibility and an extra test

Consider unit $\mu_v$ and $M=I-A$ with $A$ nonnegative symmetric and zero on its diagonal. Then $`R_v=(A^2)_{vv}`$. For a qubit the old [Site](../Draft-R404/Site.md) construction has $\gamma_v=2/3-R_v/2$. The common-port upper limit is $2/3-4R_v/3$. **They disagree by $5R_v/6$ wherever there is transport.** In Site the other vertices are outside the agreeing root and carry vector labels. Giving each of them the status of a starting root of the same apparatus changes what is measured. Copying the original single-root law to every port, with that same transfer matrix, is ruled out. This illustrates why the location of the observer in an experiment matters.

If $M_{vv}=1$, set $`A_{vw}=|(I-M)_{vw}|`$. Phase compatibility is a separate question, resolved conditionally by [Cycles](Cycles.md). If $M$ is diagonally gauge-equivalent to $I-A$ and a connected $A$ has largest eigenvalue one, a positive eigenvector $g$ satisfies $Ag=g$. Define $n_{vw}=A_{vw}g_vg_w$ and $s_v=\sum_w n_{vw}=g_v^2$. Then $A_{vw}=n_{vw}/\sqrt{s_vs_w}$. Conversely every connected, symmetric, loopless normalized adjacency with positive edge weights has this form, with $g$ unique up to scale by Perron–Frobenius. This recovers a weighted graph up to one weight scale per component. A tetrahedral complex, distances, a continuum, particle content and universal matter coupling are additional demands. Arbitrary positive matrices are still possible before those extra tests.

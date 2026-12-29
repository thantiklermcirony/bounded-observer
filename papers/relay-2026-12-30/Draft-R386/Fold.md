# A detector that erases its own copies

**Daniel John Murray · Bounded Observer · R386 · 29 December 2026 · Exploratory secondary design**

[Wiring checks](fold.py) · [Results](fold.txt) · [Field estimates](../Draft-R384/Scale.md) · [Origin of the weights](Count.md) · [Time and contact bounds](../Draft-R385/Local.md)

An apparatus can start at one place, spread a sign coherently, test a field and bring the interference back to the same place. This version gives the moving front extra space to travel after it has erased all the copies of the sign. That supplies a long interval for one local reading. The front and its surroundings evolve under a fixed Hamiltonian. There is no external sequence of pulses and no clock phase to align between sites.

This is a written construction for review. It assumes an engineered apparatus and the two prepared media of R384. It uses the unpinned case $h=0$ only. Its guarantees are conditional on the earlier field estimates. The argument has no laboratory confirmation or full Lean formalization.

## 1. Claim and resources

Take even $L\ge256$, $N=L^3$, spin $S=512$ in the fast field and the full normalized ground projector at zero selection. Use the slow exchange preparation and the calibrated local observables $C_i$ of R384. All contacts lie in one coordinate plane of the assumed periodic cubic graph. Set

$$
 T=L/2500,\qquad g=\pi/(2T).
$$

The apparatus uses $L(L-1)$ distinct contact sites, each with strength below $25/N$. The number of apparatus registers at each site and the norms of its local and nearest-neighbour terms have bounds independent of $L$. The bound on aggregate bond norm, including the field, fits $10^6$ as in R385. The initial apparatus is a stationary product of blank registers. The experiment starts by preparing one three-level register at the origin in $(|+\rangle+|-\rangle)/\sqrt2$ instead of its idle state. Here $+$ and $-$ are orthogonal labels.

At any one chosen time in $[T-0.02/g,T]$ measure the root effect projecting onto $(|+\rangle-|-\rangle)/\sqrt2$. For this outcome the bounds below give

$$
 \sqrt{P_{\rm fast}}>0.19,\qquad \sqrt{P_{\rm slow}}<0.00003 .
$$

Consequently 160 independent trials, calling the preparation fast if the effect occurs at least once, give each ideal error below $0.003$. The bounds are $(1-0.19^2)^{160}$ and $160(0.00003)^2$. Each trial needs fresh preparations. The number of contacts and elapsed time have the R385 orders for the budget $m=L^2$. This says nothing about the time needed to prepare either field.

## 2. The clock as a growing set of cells

One clock is a rectangle of $L$ rows and $5L$ columns. A legal configuration consists of occupied cells $(i,j)$ with $1\le j\le\lambda_i$, where

$$
 5L\ge\lambda_1\ge\cdots\ge\lambda_L\ge0 .
$$

A cell can toggle if both its immediate predecessors above and to the left are occupied and both successors below and to the right are empty. Omit neighbours beyond the rectangle. This is a reversible growth rule. The Hamiltonian connects a pair of legal configurations differing by one cell with real amplitude

$$
 J_{ij}=g\sqrt{x(6L-x)},\qquad x=L+j-i .
$$

Only the top left corner can move initially. For each of two copies of the rectangle, condition that first cell's toggle on the same root being out of its idle state. All other cells initially have a missing predecessor. This makes the initial blank configuration stationary until the one-site trigger.

To see the free motion, put $L$ particles at the distinct positions $x_i=\lambda_i+L+1-i$ on a line of $6L$ sites. A cell toggle is a nearest-neighbour hop allowed only when the destination is empty. On the ordered exterior product the sign of an allowed hop is positive because no particle passes another. The one-particle generator is $2gJ_x$ for angular momentum $(6L-1)/2$ in the $J_z$ basis ordered from lowest to highest. At $T$ the rotation through $\pi$ reverses the line with a common phase. This follows directly by using the symmetric space of $6L-1$ spin halves, each acted on by $-iX$. The packed left end therefore becomes the packed right end, filling the entire rectangle. Reordering adds the same sign in both root branches.

The construction uses known ideas from [perfect state transfer](https://arxiv.org/abs/quant-ph/0309131) and [Hamiltonian circuits with moving fronts](https://arxiv.org/abs/1409.7745). The particular routing, contact estimate and readout bound are the questions here.

## 3. Fitting two rectangles into a physical plane

In a rectangle use vertex coordinates $(p,q)$ with $0\le p\le L$, $0\le q\le5L$. Call a vertex black when $p+q$ is even. Store a copy of a cell's binary occupancy flag at each of its two diagonally opposite black corners. Each of the four immediate neighbours shares one of those corners. A two-site term can thus check all the toggle conditions and change both flags together. Use just the transition between matching zero flags and matching one flags, and its adjoint. On legal configurations this exactly preserves the encoding.

Fold each black vertex into coordinates $(P,Q)$ by

```math
 (P,Q)=
 \begin{cases}
 (p,q),&0\le q\le L,\\
 (p,2L-q),&L\le q\le 2L,\\
 (L-\max(u,v),\min(u,v)),&q\ge 2L,\quad u=L-p,\quad v=q-2L .
 \end{cases}
```

Then send the two copies A and B to the following physical positions modulo $L$ in the plane:

$$
 A:\ \left(\frac{P+Q}{2},\frac{P-Q}{2}\right),\qquad
 B:\ \left(\frac{-P+Q}{2},\frac{-P-Q}{2}\right).
$$

Both origins are the physical origin. Keep coincident registers separate except for the single shared trigger. Parity makes both coordinates integral. Each black diagonal has coordinate differences of absolute value one in both directions before the final map. It retains this property under the folds, since the seams at $L,2L$ have integer coordinates and $u-v$ is even at black vertices and changes by at most two along a diagonal. Hence each toggle acts on a physical nearest-neighbour bond.

For a fixed physical vertex the final map fixes $P,Q$ modulo $L$ separately. The ranges $-2L\le P\le L$ and $0\le Q\le L$ give at most eight pairs of representatives. Each pair has at most four antecedents from the three pieces, counting both orders in the last fold. Each vertex therefore holds boundedly many virtual corners, each with a bounded number of flags and data registers. The same count on a physical bond uses a black diagonal's midpoint, with half-integer coordinates. There is only one possible $Q$ and at most three values of $P$, one positive and two negative. The positive value has at most four antecedents. Each negative value has only one, because $v>L\ge u$. Thus each bond supports at most six toggles per copy. The combined bound on the norm is $12(3gL)+S(S+1)<10^6$. This counts the full toggle as a partial isometry between orthogonal flag spaces plus its adjoint, of norm one before multiplication by $J_{ij}$.

## 4. The sign travels and is erased

Each forward toggle carries a reversible gate, with the inverse on the backward toggle. For copying a sign, the control is unchanged and conditional on label $s$ the target swaps its blank state with $s$. A blank control does nothing. In each copy use the following gates.

1. For $j=1$, propagate down the first column. The gate on row $i$ takes the sign from the black corner at $p=i-1$, $q=(i-1)\bmod 2$ to a new register at $p=i$, $q=i\bmod 2$. The first source is the root.
2. For $2\le j\le L$, propagate along row $i$ from its left black corner to a new data register at the right black corner, $q=j$. The first horizontal gate uses the first-column data at $q=1$. Two rows can share this control. Later horizontal registers are distinct for each row.
3. For $L+1\le j\le2L-1$, undo the horizontal gate in the same row at column $2L+1-j$. The first fold places both required registers at the endpoints of this toggle. Column $2L$ is idle.
4. On row $L$ only, at column $2L+r$, $1\le r\le L$, undo the first-column gate at row $L-r+1$. The second fold places its endpoints at the first-column black corners with $P=L-r+1$ and $L-r$, each with $Q=P\bmod 2$. The first of these reverse gates requires every row to have finished its horizontal reversal. All remaining gates act as the identity.

Two moves with neither a prerequisite for the other have commuting gates. The only shared data in such moves are controls. The gates attached to an occupied set therefore give the same data regardless of the order used to build it, since one ordering can be changed into another by interchanging adjacent incomparable moves. Every removal undoes the corresponding gate. This supplies an isometry from the free configuration space onto the legal clock and data states for each root label. In these coordinates the free generator is just the pair of independent clocks. Once cell $(L,3L)$ is occupied in both, all sign copies are gone. The growing sets can continue moving on the rest of the rectangles.

Use only the right-end horizontal data registers of columns $2\le j\le L$ as sensors. For row $i$ and column $j$ choose A if $i+j$ is odd and B if $i+j$ is even. In A the target has $p=i-1$, and in B it has $p=i$. For each $j$ the signed first coordinates before the half-rotation range in $[0,L-1]$ and $[-L,-1]$ respectively, all of parity $j$. They are distinct. Equal physical positions would require $j$ equal modulo $L$ and these signed coordinates equal modulo $2L$ once $j$ agrees. Thus every selected sensor has its own site. There are $L(L-1)$ of them. A sensor in row $i$, column $j$ is active exactly for $j\le\lambda_i\le2L-j$ in its chosen clock.

## 5. Dose, fluctuation and time to read

Let $\alpha(t)$ denote the free two-clock state, $A_\ell$ the binary indicator of activity for sensor $\ell$, $F=\sum_\ell A_\ell$, $\mu(t)=\langle F\rangle_{\alpha(t)}$ and $`I=\int_0^T\mu(t)\,dt`$. These are free-clock quantities used to design a constant strength. The actual dynamics may perturb the clocks.

**A lower bound on exposure.** Fix one row and a threshold $q$. The probability of $\lambda_i\ge q$ grows from zero to one between launch and perfect transfer. Its instantaneous rate in absolute value is at most

$$
 3gL\big(\Pr(\lambda_i=q-1)+\Pr(\lambda_i=q)\big).
$$

Indeed every transition across the threshold toggles the same cell. It pairs distinct configurations one-to-one and $2|ab|\le |a|^2+|b|^2$. Sum the integrated bounds for $q=j+1,\ldots,2L-j$ for one sensor. Both row lengths in each pair have the sensor active. Each length occurs at most twice. This gives exposure at least $(L-j)/(3gL)$ per sensor. Summing gives

$$
 I\ge\frac{(L-2)(L-1)}{6g}>0.104 L^2T .
$$

Choose $b=0.001/I$. Thus $bN<25$ and $bTL^2<0.00962$. No observed outcome is used to set $b$.

**A fluctuation bound.** In one copy write $F_c$ for its part of the count. The free clock state at $t$ is the unique ground vector of $`H_t=U(t)J_z^{\rm tot}U(t)^*`$ with gap one, where $U(t)$ is its free evolution on the exterior power and $J_z^{\rm tot}$ sums the one-particle $J_z$ operators. This follows from filling the lowest $L$ equally spaced levels. Therefore

$$
 \mathrm{Var}(F_c)
 \le \tfrac12\langle[F_c,[H_t,F_c]]\rangle
 \le \tfrac32 L^2 .
$$

For the second bound, the only off-diagonal entries of $H_t$ arise from the rotated $J_y$ term, of magnitude at most $6L/4$ per hop. There are at most $2L$ hops per configuration. A single hop changes $F_c$ by at most one, so taking the double commutator multiplies each such entry in absolute value by at most one. Use the maximum absolute row sum. The two free variances add to at most $3L^2$.

**A late interval with blank data.** For $|g(t-T)|\le0.02$, the free probability that some copy has not yet occupied $(L,3L)$ is at most

```math
 p_{\rm bad}\le 2L\big(2^{6L-1}\,0.02^{2L+1}\big)^2 .
```

At $T$ the occupied particle positions are $5L+1,\ldots,6L$. An incomplete rectangle in this sense requires a particle at position at most $3L$. In the symmetric tensor representation, traveling back that far requires at least $2L+1$ single-spin flips. Expand the residual rotation as a sum over subsets of flips. Each term capable of the transition has norm at most $0.02^{2L+1}$. There are at most $2^{6L-1}$ terms. Summing the squared transition bound over the $L$ occupied orbitals gives a bound on the expected number of particles too far back, since the one-particle density of an exterior product is the sum of the occupied projectors. Sum over both copies. In particular $\sqrt{p_{\rm bad}}<10^{-7}$ for the indicated sizes.

## 6. Comparing the driven and free clocks

Use the fixed contact $-b C_\ell$ times the sign read from each selected data register, with value zero on blank. This is diagonal in the legal data states. In the coordinates of section 4, the two sign branches of the joint evolution have generators

$$
 H_{\rm clock}+K\mp V,\qquad K=H_{\rm field}-E_0,\qquad
 V=b\sum_\ell A_\ell\otimes C_\ell .
$$

The same apparatus is used for both choices of medium. Let $\Omega$ purify its initial ground preparation and write the exact normalized branch vectors as $\psi_\pm(t)$.

For the slow field, direct comparison with $\alpha(t)\otimes\Omega$ costs at most $bTL/\sqrt2$ in vector distance per branch, by the Gram bound $G\le I_{\rm sites}/2$ in [R384](../Draft-R384/Scale.md). In each clock configuration at most $L^2$ sites have unit weight.

For the fast field put $X_s=\sum_i C_i/\sqrt N$ and

```math
 \theta(t)=\frac{b}{\sqrt N}\int_0^t\mu(v)\,dv,\qquad
 z_\pm(t)=\alpha(t)\otimes e^{\pm i\theta(t) X_s}\Omega .
```

Over the read interval,
$0.00087\le\sqrt N\theta(t)\le0.001$ because $\mu\le L^2$ and $bTL^2<0.00962$. At zero pin, the normalized ground projector is invariant under common spin rotations. The three-component second moment bound in R384 therefore gives $`\|X_s\Omega\|\ge S\sqrt{0.98N/3}`$. Also $`\theta\|X_s\|\le0.512`$. The ideal half-distance satisfies

```math
 \frac{\|z_+-z_-\|}{2}=\|\sin(\theta X_s)\Omega\|
 \ge0.95\theta\|X_s\Omega\|>0.24 .
```

We must still control the effect of coupling to a moving quantum clock. Set $W(t)=V-b\mu(t)X_s/\sqrt N$, with identities understood. The operators $C_i$ commute. Split the activity vector into its spatial average and the remainder independently in each configuration. The nonconstant covariance bound in R384 is $231L$. The mean part differs from the trial average by $(F-\mu)/\sqrt N$ times $b X_s$. The variance bound of section 5 then gives

```math
 \|W(t)z_\pm(t)\|\le w=b\left(\sqrt{231 L^3}+S\sqrt3 L\right).
```

No factorization of the actual state is assumed. For $a=S(S+1)$ the double commutator with $K$ has $`\|[V,[K,V]]\|\le13a b^2 L^2`$ by the bond estimate of R384 applied on each clock configuration. The clock generator commutes with $K$. Positivity after a rotation by $V$ thus bounds the rate of the true field energy by $\sqrt{26a b^2 L^2\langle K\rangle}$. Integrating and using a Taylor bound on the trial rotation gives

$$
 \langle K\rangle_{\psi_\pm}\le13a b^2 L^2 t^2/2,\qquad
 \langle K\rangle_{z_\pm}\le13a b^2 L^4 t^2/(2N).
$$

In the derivative of their overlap, the common clock generator cancels. Bound the mixed $K$ element by the geometric mean of those energies. For $W(t)$ subtract its real trial expectation before taking the imaginary part. Then $`d=\|\psi_\pm-z_\pm\|`$ obeys at positive distance

$$
 d d'\le \frac{13a}{2}b^2 L^3 N^{-1/2}t^2+w d .
$$

The comparison in R384, section 5, gives throughout $0\le t\le T$

```math
 d\le wT+\sqrt{13a/3}\,bL^{3/2}N^{-1/4}T^{3/2}
 \le0.00962\left(\sqrt{231/L}+\frac{S\sqrt3}{L}
             +\frac{\sqrt{13a/3}}{50 L^{3/4}}\right)<0.047 .
```

Finally undo the coordinate description, retaining the physical sign copies. The root effect has square root of probability equal to half the distance between the two physical conditional states of everything except the root. On configurations with every copy erased, their trial data registers coincide. The good projection therefore gives a fast trial half-distance at least $`\sqrt{1-p_{\rm bad}}\,0.24`$. For the slow trial only the bad projection contributes, by at most $\sqrt{p_{\rm bad}}$. The vector errors enter the half-distance at most once. Hence

$$
 \sqrt{P_{\rm fast}}\ge0.24\sqrt{1-p_{\rm bad}}-0.047>0.19,\qquad
 \sqrt{P_{\rm slow}}\le\sqrt{p_{\rm bad}}+bTL/\sqrt2<0.00003 .
$$

## 7. What remains supplied

The trajectory removes the requirement for aligned ticking at distant sites after preparation. A physical route for the sign and an interval of agreement at the root are part of the model. Reading the root is still an ideal operation. The clock can eventually undo its own progress. There is no guarantee of indefinite storage or of reliability under repeated inspections.

We have specified the fold, the couplings, the sign basis, the initial blank state, the ground preparations and a local launch. The bond values depend on size and position. Bounded register counts do not impose a finite precision on their calibration. We have not derived these resources from the comparison law or obtained a common causal geometry for nature.


# When do smaller ticks actually give a continuous motion?

**R522 · Sharp test for a nested clock**  
[Main result](Root.md) · [Lean inequality](Angle.lean) · [Checks](angle.py) · [Output](angle.txt)

The first theorem forces an ability to approximate rotations by composing different operations. It leaves a separate question about time. If a device keeps subdividing its tick, does this sequence itself come from one continuous evolution? An exact law for the mean return separates the two questions.

## Theorem

On one fixed complex space of dimension $d\ge2$ let unitary channels $U_0,U_1,\ldots$ obey $U_{j+1}^3=U_j$ up to phase. The same basis space, physical calibration, full input sector and nesting must apply at every level. No Hamiltonian is given. Write

```math
s_j=\frac{d+|\mathrm{tr}\,U_j|^2}{d(d+1)},\qquad
c_d=1-\frac{2(d-1)}{d(d+1)} .
```

Here $s_j$ is the mean probability of returning to the same pure state on one application, over the uniform pure-state measure or any calibrated second-moment design. The formula follows by tracing $U_j\otimes U_j^\dagger$ against $(I+\mathrm{Swap})/[d(d+1)]$.

The following conditions are equivalent.

1. A fixed Hermitian $H$ gives $U_j=\exp(-iH/3^j)$ projectively for all $j$.
2. $s_j\to1$.
3. $\liminf_j s_j>c_d$.
4. $s_j>c_d$ at every sufficiently late level.

In four levels the cutoff is **$7/10$**. No positive uniform margin above it is needed in condition 4. It is the best constant. After any finite observed prefix, a compatible noncontinuous continuation can have returns converging to the cutoff. The stricter comparison at each late level matters.

**Finite version.** Two consecutive scores both above the cutoff imply that all relative eigenphases at the finer step are precisely one third of the corresponding principal relative phases at the coarser step. A chain of such scores fixes the rate consistently throughout that interval of levels.

## Proof

Representatives of different levels commute since every earlier one is proportional to a power of a later one. Choose a common orthonormal eigenbasis. For a single level write $z_a=e^{i\theta_a}$ for the eigenvalues and

```math
L=\sum_{a<b}(1-\cos(\theta_a-\theta_b))
=\frac{d^2-|\sum_a z_a|^2}{2}.
```

The score condition is exactly $`L<d-1`$. It implies $|\sum z_a|>d-1$. If two points were at circular distance at least $2\pi/3$, their sum would have magnitude at most one, a contradiction. All points then lie in a single arc of length below $2\pi/3$. To see this, take one as origin, unwrap the others within $\pm2\pi/3$ and compare the two extremes. A span between $2\pi/3$ and $4\pi/3$ would violate the pair bound.

Use these arcs to choose angles $\theta_a$ at the finer level and $\phi_a$ at the coarser one. For some common phase $\alpha$ and integers $k_a$,

$$
3\theta_a=\phi_a+\alpha+2\pi k_a.
$$

The span bounds allow at most two adjacent integer values. Suppose both occur. For any cross pair the fine-level angular difference in absolute value is greater than $4\pi/9$, so its cosine is less than $\sin(\pi/18)<1/5$. If both groups have size at least two, there are at least $2(d-2)$ cross pairs. Their loss alone exceeds $8(d-2)/5>d-1$ for $d\ge4$.

Thus one group is a singleton. Let $u_i$ be the fine cosines from this point to the $h=d-1$ other points. Denote their sum by $S$, mean by $m$, sum of cubes by $C$, and the internal fine loss of the other points by $W$. The total fine loss is $`h-S+W<h`$, so $S>W\ge0$ and $`0<m<1/5`$. At the coarser level the cross cosines sum to $4C-3S$ by the triple-angle identity. Its loss bound requires $4C-3S>0$.

But the dispersion $v=\sum_i(u_i-m)^2$ satisfies

```math
v=\frac1h\sum_{i<j}(u_i-u_j)^2\le \frac{2W}{h}.
```

Indeed each $u_i$ is the projection of a unit vector on the singleton direction, and the squared chord length between two unit vectors is twice their loss. Thus $v\le W$ for $h\ge2$, with $v=0$ for $h=1$. Now

$$
C=m^2 S+\sum_i(u_i-m)^2(u_i+2m)
\le S/25+3v/5\le16S/25.
$$

So $4C-3S<0$, a contradiction. [Angle.lean](Angle.lean) checks this final scalar and finite-sum argument. There is only one integer branch for the entire spectrum. Subtract any one angle from the others, eliminating the common phase. Every principal gap is divided by three, as claimed.

Under condition 4 start at any level $J$ from which the scores stay above the cutoff. In the common eigenbasis let the eigenvalues of $H$ be $-3^J$ times the principal gaps relative to the first eigenvalue at level $J$. The consecutive-level conclusion gives condition 1 for all later levels and exact cubing gives every earlier level. The spectral width is below $3^J 2\pi/3$. Conversely 1 implies 2 by convergence to identity up to phase, and 2 implies 3 implies 4. The generator is unique up to a scalar since two continuous projective flows agreeing on the dense triadic times agree everywhere. Differentiating the identical conjugation actions at zero leaves only a scalar difference.

## Sharpness and a limit that never goes away

After any finite prefix take its last angles in turns to be $t_i$. Choose $b_i=1$ on one eigenvector and zero on all others. For $l\ge0$ choose the next angles in turns as

$$
t_{i,l}=\frac{(-1)^l b_i}{4}+\frac{t_i-b_i/4}{3^l}.
$$

The formula starts at $t_i$ and $3t_{i,l+1}-t_{i,l}$ is an integer. Relative phases of the exceptional point approach alternating quarter turns. Its $d-1$ pair losses tend to one and all others tend to zero, so $s_{J+l}\to c_d$. This violates continuity while satisfying every earlier measurement and every exact power law. For a continuous continuation use $t_i/3^l$ instead. Even the entire last unitary matrix at any finite stage cannot decide between these futures. A valid **tail** premise or physical bound is indispensable.


## Classification at the boundary

There is a second proof of the two-level test which also identifies the only way to reach the cutoff with a wrap. Here a wrap includes a tie at a principal half turn. Write $a\in[0,\pi]$ for the largest principal distance between two fine eigenphases. A wrap is possible exactly when $a\ge\pi/3$ in this convention.

* If $\pi/3\le a<\pi/2$, all points lie on the short arc between two extreme points. A point at angle $t$ from the first endpoint gives coarse cosines with the endpoints adding to $2\cos(3a/2)\cos(3t-3a/2)\le1+\cos(3a)$. Each such point contributes at least $1-\cos(3a)$ to the coarse loss from these two comparisons. Including the endpoint pair gives $L_{\rm coarse}\ge(d-1)(1-\cos(3a))>d-1$.
* If $a\ge\pi/2$, combine the fine and coarse losses with weights $3/4,1/4$. The combined loss for angle $t$ is $1-\cos^3 t$. For each other point its two cosines with the endpoint directions have cubes summing to at most one. This is immediate if one is nonpositive. If both are positive, project the two endpoint vectors on the radius of the point. Their dot product is nonpositive, hence the product of the projections is at most the product of the orthogonal lengths. Squaring gives that their squared projections sum to at most one. The sum of their cubes is smaller still. Thus the combined loss is at least $d-1-\cos^3 a$.

If both scores are at least $c_d$ during a wrap, equality forces $a=\pi/2$, all other points at an endpoint and all those others coincident. One eigenvalue is a quarter turn from all the rest. Both scores equal $c_d$. If the starting channel has order three this exact tie is impossible at any finite stage, since all relative eigenvalues have order dividing a power of three. In that case eventual weak inequalities also suffice. This does not change the sharp asymptotic cutoff.

Suppose now $\liminf_j s_j=c_d$. There must be infinitely many wraps, since otherwise repeated unwrapping would give a continuous motion and limit one. At every sufficiently late wrap the fine spectrum is arbitrarily close up to common phase to the exceptional configuration just found. Otherwise compactness gives a limiting wrap with both scores at least $c_d$ elsewhere. The coarse spectrum at each such wrap is also close to a quarter-turn configuration by cubing.

After a late wrap, a subsequent nonwrapping step would shrink the largest principal gap from near $\pi/2$ to near $\pi/6$. Any further nonwrapping steps shrink it again. The next wrap would need a coarse gap near $\pi/2$, which is impossible. Hence all sufficiently late steps wrap. Fix the simultaneous eigenbasis and remove the common phase using one of the clustered points. The exceptional index then stays fixed and its sign alternates, since cubing maps each exact configuration to the one with reversed sign. For $d=2$ fix either index as reference. The finitely many configurations modulo phase are separated, so this assignment is unambiguous sufficiently late. Subtract the corresponding exact quarter-turn pattern. The remaining small angular errors satisfy ordinary division by three, with no integer jumps. This gives precisely the preceding alternating family on the tail, up to signs, names and phase lifts.

## If the power identities are only approximate

Use the projective operator distance $`d_P(U,V)=\min_{|\lambda|=1}\|U-\lambda V\|_{\rm op}`$ and let $\epsilon_j=d_P(U_j,U_{j+1}^3)$. If $\sum_{j\ge0}3^j\epsilon_j<\infty$, there is a unique exact tower $V_j$ with $d_P(U_j,V_j)=o(3^{-j})$. Indeed $U_k^{3^{k-j}}$ converges projectively for fixed $j$ as $k$ grows, by telescoping consecutive powers. Its limit is $V_j$ and

$$
d_P(U_j,V_j)\le\sum_{k\ge j}3^{k-j}\epsilon_k.
$$

Cubing preserves the limit relation. Two such towers have distance bounded at a fixed level by $3^{k-j}$ times their distance at level $k$, which tends to zero. Their return scores differ from the supplied ones by at most twice the corresponding distance by the trace formula. Therefore a strict limiting margin above the cutoff gives an exact continuous flow tracking the measured steps with the displayed error. The same telescoping works on a finite interval by taking the finest available step and its powers. Require each measured lower score bound to clear $c_d$ plus twice its accumulated error to apply the no-wrap conclusion on that interval.

Merely taking $\epsilon_j\to0$ need not give a common limiting rate. On two levels use $U_j=\mathrm{diag}(1,e^{ij/3^j})$. The returns tend to one and the power error tends to zero, but $U_j^{3^j}$ has no projective limit. This rules out any single continuous flow at the stated tracking accuracy.

## Consequence for the two-reader test

In the four-level clock application take $U_0=A\otimes I$ and a high-score tail starting at $J\ge1$. The eigenspaces of the coarse step are fixed. Within each of its two blocks the absolute eigenphase gap either vanishes forever on that tail or shrinks by precisely a factor of three at each refinement. Nontrivial block eigenlines are unchanged. Thus noncommuting blocks stay noncommuting and the equality or inequality of their two absolute gaps is decided at the first level of this tail. The [symplectic versus full-unitary distinction](Closure.md) cannot keep switching as the resolution increases.

For the calibrated [pair return experiment](Two.md), if the absolute within-block gaps at $J$ differ by $\Delta$, the best possible loss at level $J+l$ is

```math
\sin^2\!\left(\frac{\Delta}{2\cdot3^l}\right).
```

The group distinction persists while the signature of an individual fine step shrinks roughly ninefold per refinement. Applying three steps before comparing recovers the previous signal under exact nesting. A physical observer can trade retained sequence length for contrast.

The real time parameter here is defined relative to the chosen coarse tick. The proof does not supply physical seconds, synchronization between different devices, an arrow of time or a reason the world implements a compatible tower.

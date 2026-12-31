# How long until the flag describes the joint state?

**R480 · [Guide](README.md) · [Flag theorem](Flag.md) · [Computation](finite.py) · [Output](finite.txt) · [Selected estimates](Finite.lean) · [Axiom check](Finite-log.txt)**

Let $T$ be uniform on any $N$ consecutive integer ticks. Use the stationary controlled source and launches of [R477](../Draft-R477/Main.md), with one physical device for each listed age. Fixed integer offsets are allowed if ages remain nonnegative. Keep the source, displays and passive references and discard the moving carriers. Write $`D_{\rm tr}(A,B)=\|A-B\|_1/2`$.

**The finite average is within $\min(1,C/N)$ in trace distance of the limiting flag state.** This holds jointly, including the source coherence, for every allowed preparation. The spin and display states may be entangled across devices and with arbitrary passive registers. The constants are certified upper bounds.

| Ages before offsets | $C$ | Error at $N=10^6$ at most |
| --- | ---: | ---: |
| $T$ | 273 | 0.000273 |
| $T,2T$ | 1,331 | 0.001331 |
| $T,3T$ | 375 | 0.000375 |
| $T,4T$ | 373 | 0.000373 |
| $T,2T,4T$ | 2,413 | 0.002413 |

The width controls the error of the ensemble average. At a known tick the joint state can be far from that average. This estimate also bounds the change in probability of any fixed event or the change in optimal deterministic recovery fidelity, since postprocessing cannot increase trace distance.

## 1. Checking the limit with spin indices intact

Use the simultaneous display flip basis with labels $A,B=\pm1$. A local index $i=(s,A,B)$ includes the source sign $s$. Let $K_i(t)$ be the isometry from initial spin to the complete final carrier at that fixed index. The matrix multiplying each input spin block on tracing out the carrier is
$$
 M_{ji}(t)=K_j(t)^\dagger K_i(t).
$$
An input block $X$ becomes $`\mathrm{tr}_{\rm spin}[(M_{ji}\otimes I)X]`$. In an array take the tensor product of these matrices with **one common source index on each side**. The two sides can differ.

Call $A=-B$ left. In a two-component spin sector put $\chi=X$, $\alpha_4=Z$ and $K=(7X+\sqrt5 Z)/3$. The constant Fourier term of $M_{ji}$ can be written explicitly.

* For the same index it is $I$. The same holds for identical left flip labels across different sources. On a left branch the compression cannot move the launch off vertex zero. The only other term applies the route involution once to such a vector. It can cross a bond, but its phase route sees only vertex zero. Thus **the full left carrier vectors agree across the sources at every tick**.
* For reversed left flip labels, regardless of source, it is
$$
 \sum_{\lambda=\pm\sqrt6}
 \left(1-\frac{1}{8\sin^2\theta_\lambda}\right)
 \frac{I+K/\lambda}{2},
 \qquad \cos\theta_\lambda=\frac{8+\lambda}{16}.
$$
Reversal conjugates the evolution by the vertex sign $Z_z$. In spin eigenspace $\lambda$ the weight on vertex one is $\sin^2(t\theta_\lambda)/(8\sin^2\theta_\lambda)$ from the two moving routes. The overlap is one minus twice that weight. Distinct eigenspaces give no common phase.
* Every other constant term is zero. Distinct families have disjoint angles, including the two different sources on the right. For reversed right labels at one source the symmetry $X_z$ for $s=+$ or $\chi X_z$ for $s=-$ fixes a unique symmetry sign at each launched eigenphase. Its anticommutation with $Z_z$ kills every matched-phase overlap. See [the one-source calculation](../Draft-R477/Time.md).

For [distinct subset sums](../Draft-R478/Clock.md), the signed-angle projection in [Flag](Flag.md) forces equality of the two signed phase indices at **every** site. The argument uses the joint list of ten angles even for cross-source terms. Thus the retained product is the product of the constants just listed. This is a direct local check of the flag theorem on arbitrary spin matrix entries. In the full spin representation the negative second-spin sector is conjugate to the positive one by $X$. A fixed basis change makes the overlap the displayed matrix tensored with an identity.

In particular, for an input $\rho_{SQ}$ independent of the apparatus, let $D$ be the common limiting display and passive-register state and $P$ project onto all-left sectors. The limit is

```math
 \rho_{SQ}\otimes PDP+
 (\Delta_S\otimes\mathrm{id}_Q)(\rho_{SQ})\otimes(I-P)D(I-P).
```

The probability $p$ of $P$ and the conditional survival of the source on this branch are already exact at every tick. The record inside that branch can still depend on the time. For the error estimate below even initial correlations with the source are allowed if the comparison is made with the limiting **map** on that same input.

## 2. A uniform bound without counting passive states

Let $i,j$ now denote entire source and flip strings. Purify the input as $\sum_i |i\rangle\xi_i$, with $\xi_i$ in spin times passive registers, and $`\sum_i\|\xi_i\|^2=1`$. Let $B_{ji}$ be the finite averaged overlap matrix minus the limiting matrix. Choose $`b_{ij}\ge\|B_{ji}\|_{\rm op}`$. Then
$$
 D_{\rm tr}\ \le\ \frac12\max_i\sqrt{\sum_j b_{ij}^2}.
$$
Indeed for a contraction $H$ on the kept registers, the trace against the difference is the sum of inner products of $(I\otimes H_{ji}^\dagger)\xi_j$ with $(B_{ji}\otimes I)\xi_i$. The first vectors have total squared norm at most one by $HH^\dagger\le I$. The second have total squared norm at most $`\sum_i\|\xi_i\|^2\sum_j b_{ij}^2`$. Apply Cauchy–Schwarz and trace-norm duality. This removes any dependence on the dimensions of the passive registers.

For a local expansion $M_{ji}(t)=\sum_k M_{ji,k}z_k^t$ use $`m_{ji,k}\ge\|M_{ji,k}\|_{\rm op}`$. In the one-counter table, with rates $r_l$, a valid $b_{ij}$ is
$$
 \frac{2}{N}\sum_{\mathbf k\ne\mathbf0}
 \frac{\prod_l m_{j_l i_l,k_l}}{|1-\prod_l z_{k_l}^{r_l}|}.
$$
All nonconstant products have nonzero denominator. The geometric sum bound uses only its chord, so the start and offsets cost nothing. For several independent counters of lengths $N_h$, with rate rows $r_{lh}$, replace the geometric weight by the product over $h$ of
$$
 \min\left(1,\frac{2}{N_h |1-\prod_l z_{k_l}^{r_{lh}}|}\right),
$$
using one at a zero denominator. At least one denominator is nonzero for every nonconstant tuple when distinct subsets have distinct sums. For independently timed groups another simple bound adds the corresponding table errors by replacing one averaged group at a time. The controlled groups commute, and the estimate allows all other registers as passive inputs to the replaced group.

## 3. Reproducing the coefficient calculation

Write $S_i$ for the route involution in [R477](../Draft-R477/Main.md) and $V$ for inserting the route. For each eigenvalue $\lambda$ of $8V^\dagger S_i V$, denote by $P,Q$ the vertex-zero and vertex-one spin matrices of its projector applied to a launch at zero.

* Left. For $\lambda=\pm\sqrt6$, $P=(I+K/\lambda)/2,\ Q=0$.
* Right, $s=+$. For $u=\pm1$, $\lambda=\pm\sqrt{10-28Au/3}$, $P=[I+(K-2AuX)/\lambda]/4,\ Q=uP$.
* Right, $s=-$. For $u=\pm1$, $\lambda=\ell-2Au$ with $\ell=\pm\sqrt6$, $P=(I+K/\ell)/4,\ Q=uXP$.

The two right formulas project onto the symmetry sign $u$ used in Section 1. At signed phase $\epsilon\theta_\lambda$ define $h=\lambda/8$, $d=\epsilon/\sin\theta_\lambda$, $r=1/2+(h-1)d/4$. The rotation in the launched two-plane gives the amplitude map
$$
 [rV+(1+i)d(S_iV-hV)/4]\binom{P}{Q}.
$$
For index $j$ use primed variables. The equal-route contribution to the overlap at phase $\epsilon\theta_\lambda-\epsilon'\theta_{\lambda'}$ is
$$
 P'^\dagger (L+fG_0)P+Q'^\dagger(L+fG_1)Q,\qquad
 f=d'd/8,\quad L=(r'r-fh'h)I .
$$
The mixed terms vanish on each projector by compression. Here $G_0,G_1$ are the vertex blocks of $V^\dagger S_jS_iV$. For $j=(t,C,D)$,
$$
 G_0=(6+AC+BD)I/8,\quad
 G_1=[(5+AC+BD)I+H_t H_s]/8,\quad H_s=(-2X+s\sqrt5 Z)/3.
$$
The program adds all matrices for the same signed frequency before taking norms. For a real matrix with rows $(a,b),(c,d)$ use the upper bound
$$
 \frac{\sqrt{(a+d)^2+(b-c)^2}+\sqrt{(a-d)^2+(b+c)^2}}{2}.
$$
Splitting into a scaled rotation and a scaled reflection proves this bound. Real and imaginary parts of a complex input obey the same squared estimate separately.

## 4. Checks and rounding

Run **python -B finite.py** with NumPy and the adjacent R477 and R478 folders. The [R478 interval code](../Draft-R478/clock.py) encloses local matrices and phases at scale $2^{192}$. For each tuple the program groups the first sites into one phase $p$ and the last into $q$. It rounds each real and imaginary coordinate down at scale $L=2^{29}$, checking the true scaled coordinate is in $[x,x+2]$. From $|1-pq|=|p-\bar q|$ it lower-bounds the two absolute coordinate differences by subtracting 2 from the real difference and 4 from the imaginary sum and clipping at zero. A floating square root proposes the integer chord lower bound. The code verifies its square with integers and checks that a zero occurs exactly for the all-constant tuple. Norms are rounded up, and each norm product divided by the chord is rounded up at scale $L$.

The coordinate squares and sums fit signed 64-bit integers since coordinates have magnitude at most $L+2$. Each scaled weight is at most $2L$. The product sum is separately checked against $2^{63}$ before summation. Final squared row sums and square roots use unbounded integers. [Lean](Finite.lean) checks the contraction estimate, chord identity, real matrix inequality and geometric bound. The concrete spectral coefficients and integer enumeration are separate.

**Independent numerical diagnostic.** The [physical matrices](../Draft-R477/direct.py) reproduce every carrier overlap between all eight local labels for all four input spin components through tick 512. This tests arbitrary entangled spin and display inputs by linearity. In a two-device example the source shares a Bell pair with one reference. Separately, the spins and displays are entangled with a three-level passive register. The sampled spin vectors include nonorthogonal pairs. The calculated all-left probability is 0.24290188. Direct propagation agrees with the finite spectral sums on ticks 1 through 256. At one million ticks the spectral sums give trace distance 0.00003803 for rates $1,2$. Changing to the repeated rates $1,1$ gives 0.06195859 against the same flag formula. That negative control violates the distinct-subset premise.

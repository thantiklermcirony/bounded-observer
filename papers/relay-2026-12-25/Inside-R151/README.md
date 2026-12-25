# What can four reflections tell us about matter?

**Daniel John Murray · The Bounded Observer · R151 · 25 December 2026 · Research draft**

[Run the comparison](index.html) · [Lean proof](Mirror.lean) · [Three spatial dimensions](Four.md) · [Measurement check](Spectra.md) · [Reproduction](Checks.md)

Suppose the measuring instrument is light enough to move each time a signal hits it. Can its recoil tell us what law of motion it obeys?

Prepare the same mirror in either of two states. From each starting state aim for either of two higher momenta. Measure the ratio of returned to incident momentum in the four reflections. If all four ratios can be calibrated using just one factor per starting state and one per finishing state, one number must be exactly one. This test uses no distant clocks, change of frame or prior space metric.

**Result under explicit assumptions.** Repeat that test over an interval and a strictly convex energy curve must have the relativistic square-root form on the interval, allowing a drift and translations of the energy and momentum origins. In three momentum dimensions **four suitably chosen directions** suffice when the two signal slopes in each direction stay fixed on all parallel lines. Three axes can pass with a different law. This last statement is a [written proof](Four.md) with a continuum of data per direction. Four individual shots test one identity. They cannot verify a continuum.

The starting point is a physical hypothesis about the reproducibility of readings. It is stronger than bounded memory or conservation. A [reversible mechanical counterexample](Balance.md) explains why we need to say so.

## 1. An observer could keep this record

Let $`a<b<c<d`$ label four signed momenta of one body on a line. For $`i<k`$, choose a pulse that takes the body from $i$ to $k$ and denote the measured ratio by $S_{ik}>0$. Consider

$$
\mathcal C=\frac{S_{ac}S_{bd}}{S_{ad}S_{bc}}.
$$

| Initial state | Finish at c | Finish at d |
|---|---:|---:|
| a | $S_{ac}$ | $S_{ad}$ |
| b | $S_{bc}$ | $S_{bd}$ |

Multiplying either row or column by an arbitrary positive constant leaves this number unchanged. If $S_{ik}=u_i v_k$, then $\mathcal C=1$. Conversely, on a complete positive rectangular table, the comparisons against one row and column suffice to factor the table. With entries fixed in that row and column every other entry is then predicted. In particular the first three measurements above predict $S_{bd}=S_{ad}S_{bc}/S_{ac}$. Set the choice of states and the precision target before inspecting the fourth measurement.

**Why try this?** Imagine assigning a pulse an additive positive reading before and after a reflection. The initial state sets the incident scale and the final state sets the return scale. If each scale acts additively on arbitrary positive amounts of its own channel, positivity and rational approximation make it linear. If the assigned readings match at each reflection, the gains must factor. There is no requirement that the mirror keep the same momentum or that the laboratory measure equal pulse energies. Exact transport of that particular reading is the bet. Reversible dynamics alone allows more complicated response laws. If the reading can depend on both states together, on the incident strength in a nonlinear way, or on an unobserved control, the explanation loses its force.

**Finite precision.** For one positive rectangle the smallest worst error in log gain against any row and column fit is $|\log\mathcal C|/4$. Summing the four signed errors proves the lower bound. Splitting the signed discrepancy equally with alternating signs attains it. A measurement with four bounded log errors can exclude factorization when $|\log\mathcal C|$ exceeds their sum. Include state preparation, uncertainty about the underlying momenta and any pulse selection in the error model. A common row or column calibration cancels. An arbitrary error in each entry does not.

## 2. Let the mirror move

Assume an additive energy and an additive momentum. The body stays on one branch $E(t)$ with no unaccounted outgoing particles, heat or internal changes. Two channel energies are linear. Positive momentum $p$ has energy $Rp$ and negative momentum $-q$ has energy $-Lq$, with $`L<0<R`$. For the strict convex case assume the body slopes lie between $L$ and $R$. A free velocity is identified with the derivative of energy only where explicitly used.

In the collision $i\to k$ conservation says

$$
i+p=k-q,\qquad E(i)+Rp=E(k)-Lq.
$$

Let $g=R-L$ and define two energy coordinates $X(t)=E(t)-Lt$ and $Y(t)=E(t)-Rt$. Then

$$
gp=X(k)-X(i),\qquad gq=Y(i)-Y(k),\qquad
S_{ik}=\frac{q}{p}=\frac{R-w_{ik}}{w_{ik}-L},
\qquad w_{ik}=\frac{E(k)-E(i)}{k-i}.
$$

So both incident and reflected pulses exist kinematically for every allowed pair. No scattering probability follows. On the interval $X$ increases, $Y$ decreases, and $Y$ is strictly convex in $X$. The last assertion follows because the gain decreases as the secant velocity increases. No notion of a perpendicular axis is needed to draw this graph.

## 3. One proof from the four physical transfers

After clearing denominators the comparison $\mathcal C=1$ says that the determinant with rows

$$
(1,\ X_i,\ Y_i,\ X_iY_i),\qquad i=a,b,c,d
$$

is zero. This follows by expansion. It is also the familiar invariance of the cross-ratio under a fractional linear map. A permutation of the states may change the sign of the determinant but preserves its vanishing.

Choose any three anchor states. Strict convexity makes the first three columns on them independent. They fix unique constants $A,B,K$ such that

$$
(X_i-A)(Y_i-B)=K.
$$

Every further state that passes the anchor comparison satisfies the same equation. To see the error cost, let $D$ be the determinant of the first three columns on the anchors. Subtract the fitted combination of those columns from the fourth. The four-row determinant is exactly

$$
D\big[(X_d-A)(Y_d-B)-K\big].
$$

Nearly collinear anchors amplify error. For a fixed calibrated $X_d$, converting a determinant error to error in $Y_d$ also costs a divisor $|X_d-A|$. Perturbed anchors change the fitted constants too.

For three increasing anchors let $m=S_{ab}>n=S_{bc}>0$. The equal products imply $Y_b-B=m(X_a-A)=n(X_c-A)$. Thus $(m-n)(X_a-A)=n(X_c-X_a)>0$, giving $K>0$ and the positive branch. All other points occupy the same branch because $Y$ decreases. Rearranging gives

$$
\boxed{E(t)=\frac{A+B}{2}+\frac{R+L}{2}t+
\sqrt{K+\left(\frac{R-L}{2}t+\frac{B-A}{2}\right)^2}.}
$$

Conversely this graph has $S_{ik}=K/[(X_i-A)(X_k-A)]$. Every comparison passes.

[Mirror.fromImpacts](Mirror.lean) checks a single implication from the four actual momentum and energy balances per extra state, the multiplicative test and noncollinear anchors to the **squared** energy law on the tested set. It uses two fixed initial anchors, a third anchor and any number of additional states accessible from both initial anchors. Positivity on ordered anchors and the converse chord calculation are separate Lean statements. Permuting the determinant to cover the whole interval and the extension in [three dimensions](Four.md) are written steps.

**What a finite run cannot do.** On $1/4\le X\le3/2$, set $Y=1/X+10^{-3}\prod_i(X-X_i)$ for $X_i=1/4,1,5/4,3/2$. The absolute perturbations of the first two derivatives are at most $0.004(5/4)^3$ and $0.012(5/4)^2$, preserving decrease and strict convexity. The four original points pass perfectly. Replacing the fourth by $11/8$ gives a nonzero discrepancy. [Exact check](check.txt)

## 4. Can a second outward speed pass with the same return?

Take the **same four momenta on the same body branch**, a common return slope $L$, and two outward slopes $`C<R`$. Both must exceed the relevant secant velocities. They may have different calibration factors, pulse energies and distinguishable labels. Write

$$
p=w_{ac},\quad q=w_{bd},\quad r=w_{ad},\quad s=w_{bc}.
$$

Here the four letters denote slopes, replacing the pulse notation of section 2. Strict convexity gives $`L<p<r<q<C<R`$ and $`p<s<q`$. For a proposed outward slope $j$, the cleared test is

$$
H(j)=(j-p)(j-q)(r-L)(s-L)-(j-r)(j-s)(p-L)(q-L)=0 .
$$

This quadratic already vanishes at $j=L$. It is strictly negative at $j=r$. It therefore cannot vanish at both $C$ and $R$. At most one can pass. [Mirror.onePair](Mirror.lean) proves the obstruction even when the calibration factors for the two tables are unrelated.

**A quantitative version.** Let $\delta_j=\mathcal C_j-1$. With

```math
\begin{aligned}
D_*&=(r-p)(q-r)(r-L)(s-L)(C-L)(R-L)(R-C),\\
a_*&=(r-L)(C-r)(C-L)(R-r)(R-s)(p-L)(q-L),\\
b_*&=(r-L)(R-r)(R-L)(C-r)(C-s)(p-L)(q-L),
\end{aligned}
```

interpolating the quadratic at $r$ gives $`D_*=a_*\delta_R-b_*\delta_C`$. Hence the larger absolute discrepancy is at least $`D_* /(a_*+b_*)`$. All three coefficients are positive. Near-coincident slopes or poor anchors can make the bound very small.

For $E(t)=\sqrt{1+t^2}$, choose the same four $X_i$ as in section 3 with $X_i=E(t_i)+t_i$. Use $L=-1$. The [replay](check.py) gives

| Outward slope | ac | bd | ad | bc | Comparison |
|---|---:|---:|---:|---:|---:|
| 1 | 16/5 | 2/3 | 8/3 | 4/5 | 1 |
| 1/2 | 43/20 | 1/4 | 7/4 | 7/20 | 43/49 |

The lower bound on the larger discrepancy is $6/133$. The actual discrepancy on the slower route is $6/49$. The body can scatter both sorts of signal. They cannot both serve as exact standards in this sense. The test by itself does not require *either* route to pass.

## 5. Three dimensions and clocks

**[Four directions](Four.md).** The spatial extension takes three independent momentum directions and a fourth combining all three with nonzero coefficients. For each direction require fixed channel slopes on all parallel lines. Assume positive definite energy Hessian on a connected open set. Every ordered quadruple on each such interval must pass. The line descriptions then share one affine part and one positive quadratic form. In suitable notation,

```math
E(P)=e_0+w(P)+U(P),\qquad
U(P)=\sqrt{m^2+G(P-P_*,P-P_*)}.
```

Here $m>0$ is an energy scale. The three-dimensional proof is independent of spatial isotropy, a postulated Euclidean norm and a transformation law for boosts. The affine momentum space, linear channels, fixed slopes, regularity, access to the states and the multiplicative rule carry the content.

Three axes alone leave $E(P)=\sum_i\sqrt{1+P_i^2}$ possible. Even the centred diagonal of that rival passes with slopes $-3,3$. Translate it through $(0,1,0)$ and use parameters $-1,-1/4,1/2,5/4$. Its comparison differs from one by about **−2.505%**. Translation of the experiment matters. The [second proof](Many.md) allows the endpoints to vary between parallel lines, at the cost of more directions and smoothness.

**One body versus many.** The result for a single body does not force every species to share its $G$. The endpoint midpoint fixes $w(n)$ and the squared half-width fixes $G(n,n)$. For two bodies satisfying the theorem, matching on a basis and its three pairwise sums fixes both forms by polarization. Four shared directions in general leave two independent quadratic coefficients undetermined. For instance the identity matrix and the identity with symmetric off-diagonal additions $G_{12}=t,G_{13}=-t$ have the same values on the axes and $(1,1,1)$, and are positive definite for $|t|<1/\sqrt{2}$. Additional matching conditions are physical tests.

**A clock picked out by the reflection.** Along a tested line put $x=X-A,\ y=Y-B$ and $v=E'$. The product law gives $(v-L)y=(R-v)x$. It follows that $(R-v)(x+y)=(R-L)y$ and $(v-L)(x+y)=(R-L)x$. A comoving phase measurement of a wave with frequency $Rp$ and signed momentum $p$ reads $p(R-v)$ per unit chart time. On return it reads $q(v-L)$. Divide each by the local clock rate at that end. Equal readings before and after the kick require

$$
S_{ik}=\frac{R-v_i}{r_i}\frac{r_k}{v_k-L}.
$$

The solution is $r_i$ proportional to $1/(x_i+y_i)$, unique up to scale on a connected comparison graph. In the three-dimensional formula $x+y=2U$ for every tested line. Thus one normalized rate $r=m/U$ works on all of them. It satisfies

$$
r^2=1-G^{-1}(dE-w,dE-w).
$$

This follows by differentiating $U$ and using the inverse form on velocities. The quadratic form on space and the rate now have the same origin. A small rest-level splitting at fixed momentum would have that first-order phase rate **if** the two states share $`e_0,w,G,P_*`$ and differ just in $m$. For a finite splitting the ratio of differences is $(m_1+m_2)/(U_1+U_2)$. A physical clock has to meet those conditions. An arbitrary internal oscillator need not do so.

## 6. What is distinctive and what is still open?

* **A real test with one starting state.** The shell also predicts that the ratio of incident to returned momentum is affine in the incident momentum. This is an alternate route to the same curve. A [check against published gamma spectra](Spectra.md) keeps a failed consistency comparison visible. This energy relation is shared with ordinary relativistic scattering. No new observation of a fundamental law is claimed.
* **Recoil alone.** In the [moving cavity](Balance.md) energy and momentum are conserved and the body is stable against spontaneous pulse emission. Two different slopes still produce different stationary ratios. The pulse returns the kick on the second leg. This answers a loophole left by R150 in a rigid model.
* **Reflection probability.** An [engineered quantum interaction](Band.md) returns a whole band with probability one even for an energy law that fails the comparison. Finite spatial support obstructs exact return in this class, while allowing arbitrary accuracy on compact interior bands. The [quantum example](Quantum.md) realizes an ideal unitary map and separately studies a contact interaction. In the latter, softer probes can have excellent conditional timing and an unconditional return probability tending to zero. A table containing only successes can hide the loss.
* **What if only arrival order is available?** The [error certificate](Margin.md) strengthens the earlier echo test, including a near-extremal schedule with variable waits. It requires a spacing bound within the chart being tested.

**Connection to the programme.** [R136](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/signal-2026-12-25/Inside-R136) used repeatable affine changes of the transfer accounts. Here there is one chart, one recoiling branch and an experimentally contestable product of four measurements. [R146](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2026-12-25/Inside-R146) used protected channels to restrict a first-order wave operator. Here the curved law concerns matter itself. It forces the fitted signal endpoints on those lines where the comparisons hold. No identification of every field mode with a usable signal was proved. [R135](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/signal-2026-12-25/Inside-R135) explains why the shifts in energy cannot simply be erased in reactions that change the particle content.

Finite-mass mirror recoil has a long history. See [a photon calculation](https://arxiv.org/abs/2005.09697) and [a treatment of moving mirrors](https://arxiv.org/abs/1207.6155). The converse proved here uses classical projective geometry. No priority claim is made. The question now is **why there should be a physically realizable pulse standard with these gains, on every required line, at a usable return probability**. The mathematics identifies the price of that condition. Neither boundedness nor reversibility yet pays it.

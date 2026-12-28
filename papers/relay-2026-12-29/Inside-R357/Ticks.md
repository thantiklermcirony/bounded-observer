# Can an observer calibrate its own unreliable clock?

**R357 · A finite clock with one unknown parameter**

[Earlier one-detector reconstruction](../Inside-R356/Signs.md) · [Exponential waits](../Inside-R356/Events.md) · [Scalar proof in Lean](Calibrate.lean) · [Exact checks](ticks.py) · [Output](ticks.txt)

A single microscopic tick is a fixed unitary $U$ on $n$ labelled sites. An observer never sees that tick. Its own bell sometimes rings after one tick and sometimes after two. The chance $q$ of taking two ticks is fixed but unknown. Each decision is independent, with no phase coherence between the alternatives in the records. There is no timestamp. The observer can count its own bells.

**The sharp universal upper bound on the unknown two-tick probability for the inference below is one third.** The threshold concerns this specified clock. It says nothing about a universal constant of nature.

## 1. Three levels of inference

Let $n\ge2$. Prepare and test only the root projector $P_r$. Each event optionally reverses a sign at a labelled site, then the clock takes one or two ticks. The observer knows $n$ and has access to exact ensemble probabilities. The sign panel can omit one reference switch. The system and the clock must preserve these assumptions throughout each instruction.

* With no switches, if $U$ moves the launch out of its ray and $0\le q\le1/3$, return probabilities through $2n(n-1)$ bells determine $q$ exactly. If $U$ preserves the root ray every instruction always returns yes. No estimate of $q$ is then possible.
* With the sign panel, all probabilities through $2n^2-3$ bells determine every return experiment with an **ideal one-tick control interval**. No spectral bound is used in these two claims.
* Suppose further $U=\exp(-iH)$ with spectral width of $H$ strictly less than $\pi$ in tick units. If the Hamiltonian support is connected then the launch moves. The same finite data recover $H$ up to scalar shift, site phases and $H\mapsto-\overline H$. This last claim uses the written reconstruction in R356. Without a branch restriction the continuous generator need not be unique.

Thus the observer can separate a clock parameter from an unknown system frequency without initially knowing either one. The model presupposes a common reversible tick and a specific family of timing errors. The tick duration in seconds remains undetermined.

## 2. How an unobserved delay leaves a measurable signature

On density matrices let $T(X)=UXU^\dagger$. Each observed wait is the channel

$$
W=(1-q)T+qT^2 .
$$

The phase $z$ of an eigenmode of $T$ lies on the unit circle. Its observed multiplier is $w=(1-q)z+qz^2$. The phase changes how fast the mode turns. The uncertainty of the clock also changes how much of it survives averaging. Together these two effects determine both unknowns in the stated range.

Put $\mu=|w|^2$ and $c=\Re z$. For $q>0$,

$$
1-\mu=2q(1-q)(1-c),\qquad
1-\Re w=(1-c)(1+q+2qc).
$$

If $w\ne1$ and $q\le1/3$ the ratio obeys

$$
\frac{2(1-\Re w)}{1-\mu}
=F_q(\mu)=\frac{1+3q}{q(1-q)}-\frac{1-\mu}{q(1-q)^2}.
$$

Here $\mu\ge(1-2q)^2\ge1/9$. For fixed $\mu$ the derivative in $q$ is

$$
\frac{(3q-1)(\mu-q^2)}{q^2(1-q)^3}.
$$

It is strictly negative for $`0<q<1/3`$. Thus the ratio fixes $q$, including at the right endpoint by continuity. If $|w|=1$ and $w\ne1$ then $q=0$ and $z=w$. For known $q$ use

$$
w+q=z(1-q+2qc).
$$

The real factor is nonnegative. Normalize $w+q$ to unit length unless it vanishes, in which case $q=1/3$ and $z=-1$. Only $z=1$ gives $w=1$, for every admitted $q$. [The Lean result](Calibrate.lean) proves the equality criterion, including the exceptional cases. Even at equal rates the reconstruction need not be well conditioned near the endpoint.

## 3. Extract the multiplier without knowing any eigenvectors

Write $U=\sum_a u_a P_a$ with distinct phases $u_a$ and spectral projections $P_a$. Let $p_a=\langle r|P_a|r\rangle$. With no intervening controls, the return probability after $k$ bells is

```math
s_k=\sum_{a,b}p_a p_b\, f_q(u_a\overline{u_b})^k,\qquad f_q(z)=(1-q)z+qz^2 .
```

Every weight is nonnegative. Equal multipliers merge by adding their weights. There are at most $m=n(n-1)$ nonconstant terms. If the launch is not an eigenstate it overlaps at least two distinct phases. At least one nonconstant multiplier is then present, since $w=1$ requires $z=1$ in the allowed range. Conversely a launch on an eigenray cannot be moved by root-diagonal signs or any number of ticks.

Take the first differences $s_{k+1}-s_k$. This removes the constant and leaves a sum of at most $m$ exponentials with distinct bases and nonzero complex coefficients after merging. If two such sums agree for $k=0,\ldots,2m-1$, their difference is supported on at most $2m$ bases. The Vandermonde matrix on those bases has full column rank. Thus the bases and coefficients coincide. Apply Section 2 to any surviving base. The list can also be recovered constructively by solving for its shortest linear recurrence. For $l$ distinct bases the leading $l$ by $l$ Hankel matrix is the square Vandermonde times the diagonal coefficient matrix times the transposed Vandermonde, and so is nonsingular. The full $m$ by $m$ matrix has rank $l$.

In the two-phase case $m=2$ suffices even for a larger space. For a single nonreal conjugate pair, $d_k=s_{k+1}-s_k$ obeys $d_{k+2}=2\Re(w)d_{k+1}-\mu d_k$. Four observed probabilities after launch give both real coefficients by a two-by-two solve. A single real base instead needs the first ratio $d_1/d_0$. [The nonnegative spectral weights](Three.md) actually let us reduce four lengths to three. The [formal result](Calibrate.lean) named calibrates_from_returns covers general finite exponential expansions given their number of terms and one nonconstant visible mode.

## 4. Recover the motion at one tick

Each letter has matrix $W C_i$ on the traceless Hermitian space, where $C_i$ is a supplied sign conjugation. On the direct sum of two models compare the difference of outputs as in [R356](../Inside-R356/Window.lean). The span through $2(n^2-1)-1$ letters is invariant under every letter, and the output difference vanishes there. The preceding calibration fits inside that bound for $n\ge2$.

On the union of the two spectra the map $w\mapsto z$ of Section 2 is single valued. Interpolating on those finitely many points gives a polynomial that takes $W$ to $T$. Both blocks are normal and the polynomial may be taken real by conjugate pairing. Likewise no eigenvalue of $W$ vanishes, so the inverse preserves the same finite span and isolates each $C_i$. Thus equal observed tables imply equal outputs on all ideal tick instructions. For the unmoved root the ideal answers are all one for both models.

With the strict width assumption, the principal logarithm of $T$ is $X\mapsto-i[H,X]$. The same interpolation argument applies, so the one-detector reconstruction of [Signs](../Inside-R356/Signs.md) gives the final claim of Section 1. A connected Hamiltonian with at least two sites cannot have the root as an eigenvector, and its eigenspaces are preserved without merger when exponentiated at this width. The width is a real premise. In two sites a swap of strength $J$ and one of strength $J+\pi$ give identical tick channels and identical delayed tables for all $q$.

## 5. Why no higher universal bound works

Even with strict spectral width below $\pi$ there are ambiguities arbitrarily close above one third. Take $`1/3<y<1/2`$ and $x_0=(1-y)/2$. Write

$$
A_q=\frac{1+3q}{q(1-q)},\quad B_q=\frac{1}{q(1-q)^2},\quad
F_q(\mu)=A_q-(1-\mu)B_q.
$$

At $x_0$ we have $`B_{x_0}<B_y`$ since $x_0(1-x_0)^2-y(1-y)^2=(1-y)(1-3y)^2/8>0$. This persists for nearby $x$. At the left endpoint $\mu_x=(1-2x)^2$ the difference is

$$
F_x(\mu_x)-F_y(\mu_x)=
\frac{(1-y-2x)^2(y-x)}{xy(1-y)^2}.
$$

Consequently for $x$ sufficiently close to $x_0$ but distinct, the two straight lines intersect at some $\mu>\mu_x$, tending to $y^2$ as $x\to x_0$. Since $y^2>(1-2y)^2$ this intersection lies strictly inside both accessible intervals of squared moduli, and below one.

For each $q$ equal to $x$ or $y$ take

$$
c_q=1-\frac{1-\mu}{2q(1-q)},\qquad z_q=c_q\pm i\sqrt{1-c_q^2}.
$$

Choose the sign so that $\Im f_q(z_q)>0$. For $x<1/3$ the image is nonreal, and the equal real part and modulus ensure the other image is nonreal too. The two complex multipliers now agree despite different rates and different $c_q$. Both phase angles lie strictly between $-\pi$ and $\pi$.

Choose a projector $P$ onto the uniform vector at all $n$ sites and $U_q=I-P+z_q P$. The generators $H_q=-(\arg z_q)P$ have connected support and different spectral widths. Their event channels coincide on both diagonal blocks relative to $P$ and on the two off-diagonal blocks, where their multipliers are the common value and its conjugate. **Every intervention between bells therefore gives the same statistics**, even with additional detectors, auxiliary systems and adaptive choices. Between the two generators a single true tick gives different transition probabilities. This is an ambiguity in assigning a change to the clock or to the motion.

For example $x=3/10$ and $y=3/8$ give $\mu=9/44$, with cosines $-59/66$ and $-23/33$. Both can be verified without floating point. The construction above works for $y$ arbitrarily near one third.

The formal result nonreal_overlap also proves intersection for every $`1/3<y<1/2`$ and every $`(1-y)/2<x<1/3`$. In that interval no closeness condition is needed.

## 6. When extra frequencies remove the ambiguity

Assume only $`0<q<1`$. Two visible nonconstant multipliers with **different squared moduli** suffice to determine $q$ on this whole interval. In this range a nonconstant multiplier has modulus below one. The two observations determine the line $F_q$ and hence $A_q,B_q$. If two parameters $x\ne y$ gave the same line then equality of $A/B=(1+3q)(1-q)$ would force $x+y=2/3$. Equality of $1/B=q(1-q)^2$ would then give $xy=1/9$, forcing equality after all. Complex conjugates count only once for this purpose.

The clock can therefore be identifiable beyond the worst-case boundary. That alone need not recover each microscopic phase. For known $q$ two distinct unit phases give the same multiplier only when their sum equals $-(1-q)/q$. For $`0<q<1`$ this requires a conjugate pair and gives the real value $-q$. If this ambiguous value and zero are absent on the relevant spectra, the interpolation and inverse arguments apply again. A vanishing multiplier at $q=1/2$ can prevent access to the switches through the averaged idle step.

## What is left

This analysis uses exact probabilities, independent timing choices and a trusted two-duration family. A single delayed exponential measured with finite precision need not resolve the rate reliably. The clock and the motion could have a common cause, the memory could run out, or the observer could have a third kind of delay. The next tests must account for those possibilities. No continuous energy scale, material clock, or universal physical dynamics has been inferred from the assumption of boundedness alone.

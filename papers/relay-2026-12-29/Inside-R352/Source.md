# How a common source can replace a count of the whole apparatus

**R352 · Prediction from a third preparation**

[Main theorem](Share.md) · [Finite errors](Margin.md) · [Numerical checks](source.py) · [Output](source.txt) · [Guide](README.md)

A person inside a system may never learn how many directions the whole system has. Can the observer obtain a useful bound without that number, and without sending the signal from one tested port to the other first?

**Yes, given one more physical resource.** Supply the same reproducible preparation to the two observers. The state may be unknown. The sameness matters. It cannot be verified by assuming the desired conclusion. Each observer uses only its own test words on fresh preparations. In the exact frame model, private coverage of 90% and 80% forces between 50% and 98% transmission on a perfect reference route. Both endpoints and every intermediate value occur.

## 1. The new experiment

Assume the finite tests and symmetry condition of [Share](Share.md). No upper bound on $d$ is needed. For observer $i$ let $P_i=T_iT_i^\ast$ project onto its verified $n$-dimensional space. Supply an identical state $\rho$ for each test. A single additional self-adjoint idempotent with trace one in the programme gives a pure preparation. A classical mixture with fixed mixing weights also works.

For each of the $n$ read words $L_k^{(i)}$, start from this source instead of the usual launch. Sum the probabilities of detecting a return at $i$ over these settings. The verified read rays are an orthonormal basis of the frame, so the result is

$$
w_i=\mathrm{Tr}(\rho P_i).
$$

These are separate experiments. No simultaneous measurement of noncommuting projections is required. For two observers let $u=w_i$, $v=w_j$, $c=|B_{ij}|$. In the main theorem this is the modulus of the scalar overlap of their frames. Set

$$
A=\sqrt{uv},\quad D=\sqrt{(1-u)(1-v)} .
$$

For **any** word whose model probability for the proposed transfer is $p$, the actual probability belongs to

```math
\boxed{\quad p\, [\max(0,A-D)]^2\ \le\ P_{\rm actual}\ \le\ p\,(A+D)^2 .\quad}
```

The interval is exact given the two sums, with unrestricted finite dimension. It does not claim optimality given every individual source reading or many different sources.

## 2. Proof and exact dimension dependence

Write $P=P_i$, $Q=P_j$. From the scalar overlap, $PQP=c^2P$ and $QPQ=c^2Q$. Purify the state by appending an idle space and extend both projections by identity. The same identities hold. For the resulting source vector $\psi$ and $u>0$, define $x=P\psi/\sqrt u$. We have $`\|Qx\|=c`$. Splitting $\langle x,\psi\rangle$ by $Q$ and applying Cauchy-Schwarz gives

$$
\sqrt u\le c\sqrt v+\sqrt{1-c^2}\sqrt{1-v}.
$$

Put $\alpha=\arccos\sqrt u$, $\beta=\arccos\sqrt v$ and $\gamma=\arccos c$. This says $|\gamma-\beta|\le\alpha$. Exchanging projections gives $|\alpha-\beta|\le\gamma\le\alpha+\beta$. The cases of zero coverage follow from the other inequality or are trivial. Take cosines in the first quadrant and use the transfer formula of [Share](Share.md).

**Sharpness.** In the two-launch experiment take a unit label $t=(1,0,0)$ and labels

$$
a_i=(\sqrt u,\sqrt{1-u},0),\quad
a_j=(\sqrt v,\sqrt{1-v}\cos f,\sqrt{1-v}\sin f).
$$

Use the tensor construction of Share with source $t\otimes z$ for a fixed unit reference vector $z$. The coverages are $u,v$, while $c=|A+D\cos f|$ sweeps the full interval. Only the span of the two labels tensored with the reference is needed for the tested gates, plus at most one direction for the part of this source outside it. Give that direction any unitary phase action. Thus $2n+1$ dimensions suffice.

**Exactly $2n$ dimensions.** If $c<1$, the two frame spaces span the whole apparatus. In coordinates on their two copies, the complementary projections have the same scalar-angle property with parameter $c$. Indeed one can take isometries $T_i$ and $(T_j-cT_i)/\sqrt{1-c^2}$ as the two orthogonal parts after choosing phases. Replacing $u,v$ by $1-u,1-v$ therefore strengthens the lower bound to $|A-D|$ on $c$. If $c=1$, $u=v$ and the same bound holds. All intermediate values follow using two complex labels $(\sqrt u,\sqrt{1-u})$ and $(\sqrt v,e^{if}\sqrt{1-v})$ against the first label axis. For $n\le d<2n$, $c=1$ and the two coverages must coincide. At $d=n$ they must both be one.

This also proves why a separate source per observer fails. In orthogonal copies send each observer a state in its own copy. Both would report coverage one, while no transfer is possible.

## 3. Many observers and one source

Let $B$ now be the entire candidate matrix of frame overlaps with unit diagonal and rank $r$. Take any factorization $B=L^\ast L$ with $r$ rows and columns $a_i$ indexed by observer. The frame Gram $B\otimes I_n$ identifies the joint space isometrically with $\mathbb C^r\otimes\mathbb C^n$. Within it $P_i$ becomes $a_i a_i^\ast\otimes I_n$. A mixed common source exists for the given sums exactly when $nr\le d$ and there is a positive semidefinite $r$-square matrix $S$ with

```math
a_i^\ast S a_i=w_i\quad\text{for all }i,\qquad
\mathrm{Tr}\, S\le1,\qquad \mathrm{Tr}\,S=1\ \text{if }d=nr .
```

Necessity follows by compressing the state to the joint space and tracing out the reference factor. Conversely use $S\otimes zz^\ast$ and put any missing mass in a spare direction. This works with the private reference schedules of Share. For a pure source one needs and suffices to add $`\mathrm{rank}\,S\le n`$, by expanding a single source vector in a reference basis, or building such a vector from the eigenvectors of $S$. If an untrusted source has an extra label chosen according to which observer requested it, this test no longer applies.

## 4. A lower bound even without exact calibration or a dimension limit

Use only the imperfect two-launch schedule of [Margin](Margin.md) with its notation. For each launch add the four source readings. The observed sums $s_i$ need no longer equal the mass $w_i$ in the prepared span. But for its projection $P_i$,

```math
w_i\ge w_i^-=\frac{[\sqrt{s_i}-2\sqrt2\eta]_+^2}{1+3\delta}.
```

The four read rays have pair overlaps at most $\delta$ by splitting along a prepared ray. Their synthesis matrix therefore has norm at most $\sqrt{1+3\delta}$. Each read ray is within $\sqrt2\eta$ of its prepared counterpart up to phase. On the perpendicular space the analysis matrix therefore has norm at most $2\sqrt2\eta$. Apply these two estimates to a purification of the source and use the triangle inequality. Certified lower limits on $s_i$ also suffice. A purported lower bound above one signals inconsistent inputs.

Let $c_0$ be the nonnegative part of $A-D$ evaluated at the two lower masses. The largest overlap of the two prepared subspaces is at least $c_0$. To see this, project the purified vector onto each and normalize. Their mutual absolute overlap is at least $c_0$ by splitting along the original vector. Tensoring the projections by an identity leaves their product norm unchanged. Consequently some unit vector in the first prepared span has distance at most $q=\sqrt{1-c_0^2}$ from the second.

Repeat Section 4 of Margin with $z_k=Qu_k$ and write this vector as $\sum_k x_k u_k$. Put $`X^2=\sum_k|x_k|^2\|z_k\|^2`$. That section's off-diagonal overlap inequality gives

```math
q^2\ge\left\|\sum_k x_k z_k\right\|^2
\ge X^2-(6b/\Delta)X\|x\| .
```

Indeed the matrix with zero diagonal and every other entry one has norm three. Thus $`X\le(6b/\Delta)\|x\|+q`$ and $`\|x\|\ge1/\sqrt{1+3\delta}`$. Some column has norm at most $6b/\Delta+q\sqrt{1+3\delta}$. Use precisely the same transposition and alignment estimates as before. The robust bound holds with

$$
Z=b(6/\Delta+1)+q\sqrt{1+3\delta}.
$$

Clip the resulting probability lower bound at zero. If the sources are only known to be within trace distance $\tau$ of each other, reduce one lower mass by $\tau$ before comparing to the other source, clipping at zero. Only the private part of this experiment has the trial budget of Margin. The extra source readings need their own statistics. For example $N$ independent trials per added word give simultaneous lower limits on all eight probabilities by subtracting $\sqrt{\log(8/\xi)/(2N)}$ from each frequency and clipping below at zero, with failure probability at most $\xi$.

The shared preparation is an explicit physical premise. This derivation makes its role visible and testable against a subsequent exchange. It does not explain the origin of a common environment or of conscious experience.

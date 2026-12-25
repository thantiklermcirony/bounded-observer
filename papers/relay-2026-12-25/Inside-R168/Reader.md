# A bit with a genuine blank

**R168 · A stationary local channel attaining the diffusive time scale**

[Overview](README.md) · [General constraint](Front.md) · [Uniform bath](Wire.md) · [Replay](reader.py) · [Results](reader.txt)

We construct a finite line carrying an unknown spin state. A receiver at a single site can tell whether the state is there without knowing which contacts occurred. For a prescribed success strictly below one the delivery time can be of order distance squared, with a bounded preparation cost relative to the prescribed stationary background. There is no first-arrival trigger to operate.

## 1. The collision

There are $d+1$ sites numbered from zero to $d\ge2$. A site has three states, blank and a two-dimensional occupied sector. Give site $i$ a positive activity $z_i$. Its reference probabilities are proportional to $(1,z_i/2,z_i/2)$. Use the product reference.

Every tick each edge proposes independently with probability one half. Use just the proposed edges whose immediate neighboring edges did not propose. Thus selected edges are disjoint. The probability $r_i$ that edge $(i,i+1)$ is used equals $1/4$ on the two outer edges and $1/8$ on the others. The coins are fresh and no coin record goes to the receiver. The selection uses local coordination of classical randomness independent of the message. A tick includes this coordination.

On an active edge separate the sector of exactly one occupant from its complement, discarding coherence between the two. Leave the complement unchanged. Within the single sector trace out the location and set it to left or right with probabilities proportional to $z_i,z_{i+1}$, keeping the spin density matrix unchanged. This is a quantum channel even with an external reference entangled with the spin. On observables it averages the two diagonal location blocks with those weights and copies the spin result into both diagonal blocks. The off-diagonal location blocks are removed.

The Heisenberg operation is an orthogonal projection for the reference inner product. Indeed the reference on that sector is the same location mixture times the uniform spin, so the discarded subspace is orthogonal to the retained algebra. The complementary sector and the cross terms verify this directly as well. Products over disjoint active edges are commuting projections. Averaging over proposals gives one stationary self-adjoint channel with spectrum in $[0,1]$. It satisfies the hypotheses of [Front](Front.md) with $p=1/2$. This is a reduced stochastic dynamics that consumes fresh random choices and location resets. It is not a closed reversible universe.

## 2. Delivery without a timed catch

Put a single occupied spin at zero and blanks on all other sites. The total occupation stays one. On this sector the receiver has the spin with probability $P^t(0,d)$ and otherwise a genuine blank. Here the row-stochastic nearest-neighbor matrix has entries

$$
P_{i,i+1}=r_i\frac{z_{i+1}}{z_i+z_{i+1}},\qquad
P_{i+1,i}=r_i\frac{z_i}{z_i+z_{i+1}},
$$

with diagonal completing each row. Its equilibrium probabilities are $\pi_i=z_i/Z$, $Z=\sum_i z_i$. The measurement of presence is independent of the spin. Reading two opposite spin states and guessing on a blank gives bit success $(1+P^t(0,d))/2$.

The following estimate also applies to [the second construction](Wire.md). Let $z_{\min}$ denote the smallest activity. The edge conductance is at least $z_{\min}/(16Z)$ since $r_i\ge1/8$ and $ab/(a+b)\ge\min(a,b)/2$. For any real function $f$ on the sites,

```math
\begin{aligned}
\mathrm{Var}_\pi f
&=\sum_{i<j}\pi_i\pi_j(f_i-f_j)^2\\
&\le d\sum_{k<d}\pi([0,k])\pi([k+1,d])(f_{k+1}-f_k)^2\\
&\le(d/4)\sum_{k<d}(f_{k+1}-f_k)^2.
\end{aligned}
```

The first inequality sums the telescoping Cauchy–Schwarz bound on each path. Thus the gap from one is at least $g=z_{\min}/(4Zd)$. The spectrum is nonnegative, also clear by restricting each matching to the one-particle sector as a weighted projection. For $`H=\mathrm{diag}(\sqrt z)\,P\,\mathrm{diag}(1/\sqrt z)`$, the normalized vector $w_i=\sqrt{z_i/Z}$ is fixed. The remaining operator on its orthogonal complement has norm at most $1-g$. Hence

```math
|H^t_{d0}-w_dw_0|\le e^{-gt},\qquad
|P^t(0,d)-\pi_d|\le\sqrt{z_d/z_0}\,e^{-gt}.
```

Use $z_0=1$, $z_d=18$ and $z_i=1/(d-1)$ in the interior. Then $Z=20$, $\pi_d=0.9$. At every integer time

$$
t\ge 80d(d-1)\log(10\sqrt{18})
$$

the receiver has the spin with probability at least 0.8. An unknown readout time beyond this deadline works in probability. The spin can leave the endpoint again, so the statement does not guarantee an irreversible record. A larger fixed receiver activity brings the limiting probability arbitrarily close to one.

The response increases monotonically from the left endpoint. Adjacent rows of $P$ are stochastically ordered since $P_{i,i+1}+P_{i+1,i}\le1$. Thus the initially minimal point mass increases in stochastic order under iteration. The [replay](reader.txt) uses this to find the first integer threshold numerically and compares eigendecomposition with direct matrix powers. It uses a conservative upper search limit twice the displayed time bound.

## 3. Cost of the input

For either encoded basis spin, the negative log reference probability of the whole input is

$$
\log\left(2\prod_i(1+z_i)\right)\le\log 76 +1 .
$$

This is its relative entropy. Its dual preparation norm in [Front](Front.md) for the opposite encodings is $K=\sqrt{\prod_i(1+z_i)}$, uniformly bounded. A fixed positive bias therefore requires at least order $d^2$ ticks. The two bounds match in order with a three-state local space.

The background is part of the construction. Its interior occupancy approaches zero as the distance grows. Preparing blanks relative to a uniform background would instead cost an amount growing with the length. [The uniform wire](Wire.md) removes that advantage with coherent local reflections and tests exactly when their effect is lost.

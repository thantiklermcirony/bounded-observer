# The minimum number of angular boundaries

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md) · [Identical-particle selection](Cluster.md) · [Checks](masks.py) · [Numerical output](masks.txt)

Here is an explicit way of recovering complex amplitudes in a finite angular band with a binary measurement of unit gain. It gives a sequence of approximations when the higher waves approach free propagation.

## 1 · A filter that sends every active mode outside the active space

Use the scalar distribution $dx/2$ on $`-1<x<1`$, where $x$ is the internal angle cosine of [Angular](Angular.md). The normalized even waves are $f_j(x)=\sqrt{2j+1}P_j(x)$, with $P_j$ the Legendre polynomial. For a nonnegative **even** degree $d$ call their span through $d$ the active space $V_d$ and its projection $\Pi_d$. Choose

```math
 M=2d+3,\qquad J(x)=\mathrm{sgn}\,\sin(M\arccos x).
```

It is even, so the pair can be unordered. It is the sign of a Chebyshev polynomial of the second kind, $U_{M-1}$. The classical polynomial background is discussed by [Foucart and Lasserre](https://arxiv.org/abs/1903.04335). We give the argument needed here directly.

**Claim.** $\Pi_d J\Pi_d=0$. Among even binary step functions achieving this simultaneously on $V_d$, the minimum number of switches on $0<|x|<1$ is **$d+1$**. This filter attains it.

Put $x=\cos\theta$. For a polynomial $p$ of degree at most $2d$, $`\sin\theta\,p(\cos\theta)`$ is a sum of sines of integer frequencies $1$ through $2d+1$. The square wave $`\mathrm{sgn}\,\sin(M\theta)`$ contains only odd multiples of $M$, by its ordinary Fourier sine expansion in mean square. Orthogonality on $[0,\pi]$ proves that $`\int Jp\,dx=0`$. Apply this to all products $f_i f_j$ from the active space.

Conversely those products span all even polynomials through degree $2d$. Each even monomial through $2d$ is a product of two even monomials through $d$. If an even binary mask changed sign at only $k\le d$ positive points $a_i$, the polynomial $\prod_{i=1}^k(x^2-a_i^2)$ or its negative would have the same sign almost everywhere. Its integral against the mask would be strictly positive, a contradiction. Our positive switch points are exactly $\cos(i\pi/M)$ for $1\le i\le d+1$. The lower bound is for simultaneous exact cancellation, not for all possible experiments.

## 2 · Unit gain for the active block

Suppose the pair scattering block $S$ acts freely on every wave above $d$, and is any contraction on $V_d$ with no coupling to its complement. Then $S Jg=Jg$ identically for any $g\in V_d$. For normalized $f,g\in V_d$, incoming $f$ and $Jg$ are orthogonal. Prepare $(f+\lambda Jg)/\sqrt2$ and count the same sign on output. On loss give a fair bit. [Reconstruction §1](Reconstruction.md) gives

$$
 p_1-p_{-1}+i(p_{-i}-p_i)=\langle Sf,g\rangle .
$$

The complex conjugate is the requested matrix element $\langle g,Sf\rangle$. In fact the diagonal signed expectations vanish for both branches, since $\Pi_dJ\Pi_d=0$. Thus each probability is $[1+\mathrm{Re}(\lambda\langle Sf,g\rangle)]/2$. For a single active isotropic wave, $d=0$, there is just one switch at $|x|=1/2$. The positive and negative real settings then prepare complementary angular regions. A sign reversal of the isotropic wave exchanges two deterministic outcomes.

When the unknown contraction is diagonal in the even waves and the high waves differ from identity, put $c_\ell=\langle f_\ell,Jg\rangle$. The squared norm of the failure of the reference in the pair block is $\sum_{\ell>d}|c_\ell|^2|S_\ell-1|^2$. The interference error is at most its square root. For $f=g=f_j$ the measured complex value is exactly $\overline{S_j}\sum_{\ell>d}|c_\ell|^2 S_\ell$.

## 3 · Replacing the ideal spectator with an identical particle

Use [the invariant tag and displacement of Cluster §§2–3](Cluster.md). On that window the tag is unique. Write $C_R$ for its isometry at separation $R$. The observed sign acts on the tagged outgoing triple and is zero outside. Thus it carries $C_R Jg$ to $C_Rg$ with no error. Take $f,g$ as normalized fixed angular functions with a common smooth mass density $\rho$ supported on a compact interval $I$ above threshold, and the same spectator envelope. The high-wave reference error in physical vector norm squared tends at fixed $d$ and $R\to\infty$ to

```math
 2\sum_{\ell>d}|c_\ell|^2\int_I \rho(w)(1-\mathrm{Re}\, S_\ell(w))\,dw.
```

This follows by expanding the difference of the two wave isometries on $C_R Jg$ and applying the weak cluster limit to its cross term. The expression is bounded by twice $`\|\rho\|_\infty`$ times the supremum of the unweighted integrals over $\ell>d$. By [Cluster §4](Cluster.md) this goes to zero faster than any inverse power of $d$ on the given band. After replacing the incoming reference by its outgoing counterpart, the signed comparison reduces to the weak cluster limit with $g,f$. Take $R$ large for each fixed $d$, then send $d$ through the even integers. The result is the mass-averaged amplitude, without a decreasing angular gain. Nothing here supplies a uniform finite displacement or the constants in the large-wave estimate.

## 4 · What perfect gain costs

This rule uses the same signed boundaries in **two places**, the prepared phase and the later classification. With angular uncertainty $\eta$ in radians a mistake requires the true polar angle to lie within $\eta$ of a boundary, apart from events where the uncertainty estimate fails. The fraction in this union must be bounded for the actual output distribution. With a density bounded by $B$ on the folded half-angle, a conservative bound is $2B(d+1)\eta$. Clustering of the switches in $x$ near one costs finer resolution still in the cosine coordinate. Discontinuous masks can be approximated on a prescribed finite family of square-integrable packets in norm, by smoothing the transitions on narrow bands. The ideal identity alone cannot justify a finite detector.

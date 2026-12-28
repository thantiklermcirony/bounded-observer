# A fourth site can be invisible at rest and detectable in motion

[Classification](Shares.md) · [Computation](shares.py) · [Output](shares.txt)

All readings here are in the calibrated power coordinate. We write $d$ for the **calibrated** inserted reading. Angles are measured in radians, so the conversion from unit shares is multiplication by $\pi$.

## 1. Existence of a refinement

Make three new reports $(a,b,d),(b,c,d),(c,a,d)$. The sum of the angles at $d$ decreases strictly and continuously from $3\pi$ to zero as $d$ increases from zero to infinity. It must be $2\pi$ to preserve the old shares. The unique solution makes the three triangles fit around one interior point. Indeed each central angle is less than $\pi$, their sum is a full turn, and shared radial edges have matching lengths. The outer boundary is the original triangle by its three side lengths. Consequently the old angles really are the sums of the pieces. This proves existence and uniqueness in [the main theorem](Shares.md).

If $\alpha=1/a,\beta=1/b,\gamma=1/c$, the solution is the inner tangent-circle radius

$$
d_0=\frac1{\alpha+\beta+\gamma+2\sqrt{\alpha\beta+\beta\gamma+\gamma\alpha}}.
$$

One way to obtain the formula is to put the three mutually tangent circles of radii $a,b,c$ at the old sites. The three new lengths are $a+d,b+d,c+d$. The inserted circle touches all three in the inner gap. The positive inner solution follows from the [Descartes relation](https://arxiv.org/abs/math/0101066). The preceding existence proof needs no formula for that radius.

## 2. A second test using only boundary responses

Define the response on a face as minus the log derivative of its three angles. This is a weighted Laplacian with positive pair weights

$$
w_{ab}=\rho(a,b,c)/(a+b).
$$

Sum these matrices when faces are joined. Hold the outer log readings fixed and let the new site's response balance. The direct weight on $ab$ is now $\rho(a,b,d)/(a+b)$. The spoke from $a$ has weight

$$
\lambda_a(d)=\frac{\rho(a,b,d)+\rho(a,c,d)}{a+d},\qquad
s=\lambda_a+\lambda_b+\lambda_c.
$$

Eliminating the new site by minimizing the quadratic cost gives the effective pair weight

```math
w'_{ab}(d)=\frac{\rho(a,b,d)}{a+b}+\frac{\lambda_a(d)\lambda_b(d)}s.
```

This is the elementary star elimination, a case of [Kron reduction](https://arxiv.org/abs/1102.2950). At $d_0$ every effective weight equals the original. To see this, differentiate the three identities for old angles in section 1 while varying the three old inputs. The new log reading follows the condition that the central sum stays $2\pi$. Its own derivative is $-s<0$, so the implicit derivative eliminates precisely the central row by a Schur complement. Equivalently any infinitesimal boundary change relaxes to the same three responses. This applies on an arbitrary background, without requiring a flat torus. Iterating neutral splits therefore preserves all static boundary measurements at the original sites.

### Converse with the central value clamped for calibration

Consider a candidate $d$ at which the linear response is taken. A constant force may hold the center at that value while an infinitesimal perturbation still permits its response to balance. Assume no other new interactions. **All three effective pair weights agree with their originals only at $d_0$.**

If $d\ge\min(a,b,c)$, take an edge opposite a smallest original reading. The direct weight alone reaches or exceeds the original by monotonicity of the inradius in the third reading. The positive spoke term makes equality impossible.

For $d<\min(a,b,c)$ compare each piece of a spoke with its value at $d_0$. Up to a fixed positive factor its square is

$$
h(d)=\frac{d}{(a+b+d)(a+d)^2}.
$$

The derivative has the sign of $(a-d)(a+b)-2d^2$, which decreases from positive to negative. Put $m=\min(a,b)$ and $t=\max(a,b)/m\ge1$. The inner formula gives $`r=d_0/m<t/(1+\sqrt t)^2`$. For fixed $m,t,r$ the ratio $h(m)/h(d_0)$ is smallest when $a=m$, since $(a+d_0)/(a+m)$ increases with $a$. There it equals

$$
\frac{(1+r)^2(1+t+r)}{4r(2+t)}.
$$

It exceeds one because $(1-r)(1+t)>r(r+3)$. Indeed the displayed bound on $r$ gives $(1-r)(1+t)>4r$ via $(1+2\sqrt t)(1+t)>4t$. Thus $d_0$ lies before the maximum. Every spoke contribution is smaller below $d_0$ and larger between $d_0$ and $m$. The direct weights increase strictly. For any nonconstant boundary values the minimum of the full quadratic cost over the center is therefore strictly below its value at $d_0$ for $`d<d_0`$ and strictly above for $`d_0<d<\min(a,b,c)`$. The direct terms alone give strictness after minimization. This proves the converse. The argument does not assert that every effective pair is individually monotone on the whole positive line.

## 3. Why time reveals the new site

Add a positive diagonal inertia $m$ at the new site and allow arbitrary diagonal inertias at the old sites. Use a lossless linear harmonic probe with $z$ the squared angular frequency. Let $R_{ij}(z)$ be a calibrated cross entry of the boundary force response per unit displacement with the center free. For $i\ne j$,

```math
R_{ij}(z)=-w^{\rm direct}_{ij}-\frac{\lambda_i\lambda_j}{s-zm}.
```

Old diagonal masses cannot change this off-diagonal entry. A triangle without an internal site and with only static bonds and diagonal inertia has constant off-diagonal response. One nonzero frequency away from the pole separates these two models even if all static readings agree. This is a frequency-domain comparison under a specified access model, with transients removed or accounted for.

**Recover the hidden inertia.** For two distinct squared frequencies $p,q$ below the pole define

$$
D_{ij}(z)=\frac{R_{ij}(0)-R_{ij}(z)}z
=\frac{\lambda_i\lambda_j/s}{z_0-z},\qquad z_0=s/m .
$$

Measure $r=D_{12}(p)/D_{12}(q)$. Then $z_0=(q-rp)/(1-r)$. The three products $A_{ij}=D_{ij}(p)(z_0-p)$ determine $v_i=\sqrt{A_{ij}A_{ik}/A_{jk}}$ for distinct $i,j,k$. Hence $\lambda_i=v_i\sum_j v_j$ and $m=(\sum_j v_j)^2/z_0$. A common time and calibrated response units are essential. Frequency-dependent direct interactions, nonlocal inertia and additional hidden sites can mimic or spoil this inference.

For inputs $(1,2,4)$ the inserted reading is about $0.276180$. At 80%, 100% and 120% of this value, the first effective pair weight is about 0.32842, 0.35635 and 0.37925. The middle one equals the unsplit value. The [test script](shares.py) also checks the two-frequency recovery on 500 positive triples. The simulated frequencies were chosen using the pole to keep the test well conditioned. This is a verification, not a blind measurement.

# A trace-free response to all twenty curvature coordinates

**R590 · A conditional four-dimensional uniqueness calculation**

[Exact integer test](source.py) · [Transcript](source.txt) · [Independent reconstruction and material alternative](Reach.md) · [Original quotient argument](Gravity.md) · [Observable sections](Triangle.md)

One objection to an equation derived from a limited observer is particularly serious. If the observer learns to measure something new, was the old equation forced only by ignorance? For the response below, allowing the missing curvature component makes the intermediate calculation substantially less restrictive. The final family of equations stays the same.

## Precise statement

Let $\mathcal R$ be the 20-dimensional vector space of algebraic curvature tensors in a four-dimensional Lorentz frame. In common local units let the trace-free part of total stress be one twice continuously differentiable map $\Phi:\mathcal R\to S^2_0$, compatible with changes of orthonormal frame. Its arguments exclude curvature derivatives, other physical fields and history. This is an assumption of an algebraic constitutive law. The actual stress may include clocks and measuring equipment.

Suppose that on every smooth trial metric a locally defined scalar $p$ can complete $\Phi(R)$ to a conserved tensor $\Phi(R)+p g$. We do **not** assume that $p$ is an algebraic function of curvature. Then, for a constant $k$,

```math
 \Phi(R)=k\,\mathrm{Ric}(R)^\circ.
```

In particular the scalar curvature direction does not affect this response. Zero coupling in this relation, $k=0$, remains possible absent a witnessed nonzero stress contrast. The result is local and a connected open Lorentz-invariant domain would suffice.

## Proof and finite certificates

**1. Test the derivative.** For $D_b=\nabla^a\Phi_{ab}$ the existence of $p$ locally implies $dD=0$. Change the fourth metric jet in normal coordinates by $H_{ij}(\xi\cdot x)^4/24$. This leaves the metric, connection, curvature and first curvature derivative unchanged at the origin. The only new term in the curl is linear in $L=d\Phi_R$. Polarizing $H$ gives the necessary tests

```math
 \xi\wedge\big[L(C)\,g^{-1}\xi\big]=0,\qquad
 C=(\xi\wedge u)\otimes(\xi\wedge v)+(\xi\wedge v)\otimes(\xi\wedge u).
```

The sign and nonzero common factor in the linearized curvature cancel in this zero test. Every algebraic base curvature occurs by a quadratic normal metric jet. See [Gravity, section 5](Gravity.md) for the variation and [Reach](Reach.md) for a different sufficient hypothesis on actual matter histories.

**2. A ten-dimensional ambiguity at a point.** Use ordered pairs $01,02,03,12,13,23$ for the bivector coordinates. Symmetry leaves 21 entries, and $R_{03,12}=R_{02,13}-R_{01,23}$ leaves 20. Drop the time-time entry in the symmetric trace-free output. There are 180 unknown derivative coefficients. The code takes the 40 nonzero ternary covectors up to sign and ten unordered coordinate choices of $u,v$. Each gives six wedge rows. The integer matrix of size $2400\times180$ has rank 170 by integer pivot elimination. Nineteen listed covectors also suffice.

Here are ten actual kernel directions. With the alternating volume tensor in an orthonormal frame put
$$
 U^{acbd}(R)=\tfrac14\epsilon^{acuv}\epsilon^{bdxy}R_{uvxy},\qquad
 P_W(R)=4\big(g_{ia}g_{jb}U^{acbd}(R)W_{cd}\big)^\circ
$$
for arbitrary symmetric covariant $W$. Before trace removal the contraction on $\xi$ vanishes for $C$ by antisymmetry. Afterwards it is parallel to $\xi$. The ten symmetric coordinate choices give independent maps, verified by rank ten. Their span must therefore be the entire derivative kernel. Acting on the constant-curvature direction these maps still span nine outputs. It would be incorrect to select just the invariant coefficient here since a coefficient can depend on $R$.

**3. Mixed derivatives.** Write $d\Phi_R=\sum_{\ell=1}^{10}t_\ell(R)P_\ell$. The coefficients are continuously differentiable since this expansion is a fixed injective linear map with a linear left inverse. At every point and for every $`s<t`$ in a curvature basis $E_i$,

```math
 \sum_\ell\partial_s t_\ell\,P_\ell(E_t)-\sum_\ell\partial_t t_\ell\,P_\ell(E_s)=0.
```

This gives $190\cdot9=1710$ scalar rows on 200 unknowns. The integer rank is 200. Thus every first derivative of every coefficient vanishes. The map is affine. The elimination uses fixed small integer arrays for construction and arbitrary precision integers for the pivot steps. [An independent calculation](reach.py) checks the ranks modulo 1009 and [the geometric argument](Reach.md) proves constancy by complementary bivector planes.

**4. Frame invariance and conservation.** A constant trace-free offset invariant under all spatial rotations and boosts is zero. Since the parameterization by $W$ is injective and the two volume tensors transform together, a constant equivariant derivative requires $W$ invariant, thus proportional to $g$. The resulting one-dimensional space contains the nonzero trace-free Ricci map by the contracted Bianchi identity. This proves the stated form. Conversely that identity supplies a conserved completion for every $k$.

For $k\ne0$ the physical relation $`T^\circ=k\,\mathrm{Ric}^\circ`$ gives

```math
 G+\frac{\mathrm{tr}_g(T)/k+\mathrm{Scal}}4\,g=k^{-1}T .
```

Conservation of actual total stress makes the scalar coefficient constant on each connected region. This recovers the Einstein form with a free integration constant, including the cosmological term. The sign and size of the coupling, the value of the constant, the matter action and the background spacetime are all open here. A conservation equation along a single observed history does not license the trial variations in step 1.

For comparison, standard classification starts with natural divergence-free tensors. See [Navarro and Navarro, Lovelock's theorem revisited](https://arxiv.org/abs/1005.2386) and [Navarro, On second-order, divergence-free tensors](https://arxiv.org/abs/1306.4354). The calculation above tests a trace-free response by taking a curl before making any local ansatz for its missing trace. It is a paper argument with reproducible integer checks. Only the concluding algebraic rearrangement is included in [Angles.lean](Angles.lean).

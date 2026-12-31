# Different global indices, the same local Dirac equation

**R473 · [Finite field](Field.md) · [Twenty-component walk](../Draft-R472/Walk.md) · [Calculation](wave.py) · [Record](wave.txt)**

A perfectly conserved fourth phase is excluded by nonzero index in [R472](../Draft-R472/Index.md). Exact conservation where an observer can reach is another matter. Here two single-register systems have different indices, agree on the entire accessible experiment and realize the same prescribed local field equation in a scaling limit.

## Finite observation first

Place the start away from the $x$ boundary and the varying strip of [Field](Field.md). On the intervening region all three spatial links are ordinary shifts and the fourth is the scalar $e^{i\mu}$. The full twenty-component tick moves by at most one edge. If every site reached in $n$ ticks is in this region and every traversed edge is ordinary, the state through tick $n$ is exactly that of the free model with a passive clock. The comparison includes every route and allows local measurement, conditioning and failure registers. Induction on histories proves equality. It applies equally to a superposition of inputs supported in the starting patch. It does not allow an apparatus already extending into the strip.

With a **uniform** winding the agreement is approximate instead. For launch support $|x-L/2|,|z-z_0|\le R_0$ and $`R_0+n<L/2`$, compare to the free evolution with the central phase $\mu$. On the free state at step $t$, the two disturbed moving routes differ by operator norm at most $\theta(R_0+t)$ because $|e^{iu}-1|\le |u|$. They act on orthogonal routes. Multiplication by the tick factors introduces $1/\sqrt2$. Telescoping gives

```math
 \|(U^n-U_{\rm free}^n)\psi\|\le
 \frac{\theta}{\sqrt2}\left[nR_0+\frac{n(n-1)}2\right]\|\psi\| .
```

This does not require a momentum eigenstate. [The finite matrices](lattice.txt) include a point launch with all twenty input components.

## Add the same local fields to both systems

Take the two strip profiles of [Turns](Turns.md) with winding one and zero. Let $h=1/n$ be the spacing and tick duration, and let $L$ grow through even values of order $n^2$, $N=L^2$. Centre coordinates in the quiet region with both boundaries receding in physical units. Keep a fixed allowed strip width, for example 128. For every finite physical time the causal neighbourhood of any fixed compact set eventually avoids both boundaries.

Prescribe smooth real functions $A_1,A_2,A_3$ of compact support on $\mathbb R^3$, and $m=m_0+\delta m$ with $\delta m$ smooth of compact support. The following modifications are identical in the two systems.

* Multiply spatial link $j$ by $e^{ih A_j(r)}$ at the arrival site $r$. Use its true adjoint for the reverse leg.
* Set $\mu=hm_0$. Multiply the fourth phase at $r$ by $e^{ih\delta m(r)}$.

This is a time-independent external field. If the added mass varies in space, local passivity can be lost. Exact agreement between the two systems persists. Each modified system keeps its original index for sufficiently small $h$. In fact, while turning on the changes continuously, the kernel norm change is at most $`h(\sum_j\|A_j\|_\infty+\|\delta m\|_\infty)`$. This is eventually smaller than the dimension-independent gap of [Field](Field.md). The two systems remain exactly identical for every local record on the chosen causal neighbourhood.

They also remain irreducible. Their diagonal observables include the fourth link, the first shift raised to $L$ and the first pair's commutator loop. Conjugation by link products translates diagonal functions independently of the phases. If a common translation period existed, choose an $x$ column with both it and its translate outside the compact changes. This forces the $z$ translation to preserve the original fourth phase, hence to vanish by the proper strip of nonzero increments. Now take a $z$ slice away from all local changes. The original first pair there forces both remaining translations to vanish. On a finite translation group, translates of functions with no common nontrivial period separate the sites. Their diagonal algebra therefore contains all point projections. Connectivity again gives the full matrix algebra.

## Scaling statement and proof

Write $\alpha_j=-i\chi\Gamma_j$, $v=1/(8\sqrt3)$ and use the fixed local isometry $E$ from [R472](../Draft-R472/Walk.md). With plane waves $e^{-ip\cdot r}$ define $P_j=i\partial_j+A_j$ for $j\le3$ and $P_4=m$. For smooth compact initial spinors, the common limiting equation is
$$
 i\partial_t\psi=v\left[\sum_{j=1}^3\alpha_j(i\partial_j+A_j)+\alpha_4 m\right]\psi .
$$
Both signs in the orientation example and the zero-turn case have this same local equation. In constant fields the four matrices anticommute, and for zero spatial potentials the squared energy at momentum $p$ is $v^2(|p|^2+m_0^2)$. The speed, masses, roles of the links and background potentials have been supplied by the construction.

Let $J_h f$ sample the smooth function at lattice points with amplitude factor $h^{3/2}$. For any fixed $T$ we have

```math
 \sup_{0\le a h\le T}
 \|U_h^a E J_h\psi(0)-E J_h\psi(ah)\|_2=O_T(h)
```

over nonnegative integer $a$. The norm includes all output components. We give details because simply projecting every tick onto the encoded sector would define a different evolution.

The continuum solution is smooth on bounded time intervals with support in a fixed compact set. For example the free Fourier group is unitary on each integer Sobolev space. Multiplication by the smooth bounded potential with bounded derivatives is bounded there by the product rule. Iterating the integral equation in each such space gives the smooth solution. The density has flux $`-v(\psi^\dagger\alpha_j\psi)_{j=1}^3`$ since the onsite term is Hermitian. Its normal component has magnitude at most $v|\psi|^2$ by anticommutation. Integrating the conservation law outside an enclosing ball expanding at speed $v$ gives finite propagation. One may truncate the exterior integral and take the outer radius to infinity using square integrability. These estimates give uniform bounds for the finitely many derivatives used below.

In the reached region the forward link acts by $e^{ihA_j(r)}f(r-he_j)$. Its expansion is $f+ihP_j f+O(h^2)$, and the adjoint uses the negative linear term. The phase link has the analogous expansion with $P_4$. Let $U_0$ be the zero-command internal matrix and $D_j'$ the derivative of the free tick in phase $j$ at zero. Then
$$
 U_h J_h f= J_h(U_0 f+h Df)+O(h^2),\qquad D=\sum_{j=1}^4D_j' P_j .
$$
The remainder is in norm because of the sample factor and compact support. This expansion acts on twenty-component smooth functions. From R472, $U_0E=E$, $Q=I-EE^\dagger$ is invariant, $I-U_0$ is invertible there, and $E^\dagger D_j'E=-iv\alpha_j$. Put

```math
 F=(I-U_0)^{-1}_{Q} QDE,\qquad G=E^\dagger DE .
```

These are fixed first-order differential operators. In particular $G\psi=\partial_t\psi$. The first-order identity $DE+U_0 F=EG+F$ gives
$$
 U_h J_h(E+hF)\psi(t)=J_h(E+hF)\psi(t+h)+O_T(h^2).
$$
Telescope at most $T/h$ steps using unitarity. Removing the auxiliary correction at the two endpoints costs $O_T(h)$. This proves the statement for the original encoder. There is no adjustment or reset between ticks.

[The numerical example](wave.txt) checks all four first-order identities and evolves a periodic slice with a variable mass, nonconstant vector terms and two transverse Fourier labels. An independent continuum spectral calculation uses 64 and 96 modes. At elapsed time $2\pi$ the largest spinor error across the specified four-dimensional input space falls from 0.27863 at 24 steps to 0.01773 at 384 steps. The slice tests the local integrator. It is separate from the compact-support proof and from the small finite-index examples.

## Interpretation and references

Dirac limits and gauge couplings of walks are established subjects. See [Arrighi, Forets and Nesme](https://arxiv.org/abs/1307.3524) and [Arnault and Debbasch](https://arxiv.org/abs/1508.00038). Here the point is the controlled coexistence of the same local evolution and inequivalent global indices. Neither local agreement nor the continuum equation alone fixes the global answer. The construction assumes spatial links, a scaling, a field, a particular reversible step and an initial preparation. It supplies no field equation for $A$ or $m$, no dynamical backreaction, no selection of particle species and no empirical test of fundamental physics.

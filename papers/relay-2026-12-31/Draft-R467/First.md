# What could pay for a bound on the unseen response?

**R467 · [Previous study](../Draft-R466/Main.md) · [Minimum cost](Minimum.md) · [Tests](Settings.md)**

Suppose a microscopic tick in the marked momentum picture is a product of phase-independent unitaries and finitely many charge operations
$$
 \exp(i k\cdot J_\ell).
$$
Each triple of charges is simultaneously diagonal with integer eigenvalues in its own layer. No common basis between layers is needed. Let $`R_j=\sum_\ell\|J_{\ell j}\|`$. Charge in the spatial rephasing of preparation and readout must also be included. This is an independent statement about implementing one tick, measured in translation labels. It is stronger than finite memory. Let $F(k)$ be the launch-to-edge block with $F(0)=0$. Write $`P=F^*F`$. Then

```math
 Q(p)=\lim_{h\to0}P(hp)/h^2=(\partial_p F(0))^*\partial_p F(0),
 \quad L=\sum_j\|\partial_j F(0)\|_F^2\le d\sum_j R_j^2 .
```

The product rule and unitarity give this directly. In fact even a differentiable control mechanism with independently bounded first derivatives gives the cap. It need not have integer frequencies. The cost assumption must apply to the entire interaction, including all paths hidden inside the tick.

**A danger.** Finite charge layers imply a stronger property. Along any axis the entries of $P$ are trigonometric polynomials with frequencies bounded by $2R_j$. The R466 incidence law violates this property whenever any active port moves along that axis. To see it, analytically continue its trace function

```math
 \mathrm{tr}\,P(z e_j)=\mathrm{tr}\, f\left(2\sum_a(1-\cos(z v_{aj}))A_a\right),
 \quad f(x)=\tfrac12(1-\cos(2\sqrt x)).
```

The power series makes this entire, with no square-root branch choice. At $z=it$ the argument is negative semidefinite. The largest eigenvalue of its negative is at least $`2(\cosh(t v_{aj})-1)\|A_a\|`$ for any single active moving port. Every term in the trace is nonpositive and one grows in magnitude at least as the square of the hyperbolic sine of the square root of this bound. This exceeds any fixed exponential in $t$. A finite Fourier polynomial has at most exponential growth. Equality on a dense set of dyadic phases would imply equality on the real line and therefore in the entire plane. Thus a finite-depth circuit of the stated kind cannot supply the old tick exactly. This concerns all marked settings, not a single untwisted room.

**A route to a different microscopic law.** Use primitive rotations of angle $k_j$ between launch and edge subspaces, conjugated by fixed gates. The sum of the first derivatives fixes $Q$. Ordered products with different higher responses can have the same derivative. Finite grids of more than $4R_j$ points in each coordinate suffice for exact reconstruction of all Fourier coefficients of $P$ at population level. Then $Q(p)$ is half its directional second derivative. A finite-count proof must price the noise amplification of differentiation. The integer budget also gives an opportunity to compare exact observational power with the old continuous flow at finite resolution.

[The minimum-cost proof](Minimum.md) gives a construction for every acoustic law with a linear Gram factorization, including all the incidence laws considered here. [The finite-count result](Cost.md) gives matching powers for the cost in binary edge readings.

### Meaning of charge here

Each phase layer acts by a known basis change, integer shifts in the periodic labels, and the inverse basis change. The word charge here denotes the integer generator of a periodic phase. It has no assumed connection with electric charge. For a fixed input subspace at the vertex and a fixed outgoing sector, the measured block is the compression of the complete product between them. The off-diagonal derivative can be complex, so the tensor convention uses conjugate transpose.

These results treat the microscopic implementation as a resource promise. They do not infer an upper bound on the word length of an unknown black box. The first-derivative inequality can instead follow from an independent bound on an integrated current generator. A continuous incidence with large unknown displacements does not supply that information merely by being finite.

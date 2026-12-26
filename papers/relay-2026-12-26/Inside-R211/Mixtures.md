# Two channels, one hidden speed

**R211 · Shared cones and a counterexample in four spacetime coordinates**

[Guide](README.md) · [Interactive comparison](index.html) · [Calculation](cycles.py)

## 1 · Why use more than one mixture?

Suppose $m$ probes with positive connected measures $\mu_j$ are compared by the [triangle test](Triangle.md). Fix an invertible $m$ by $m$ matrix $A$ with strictly positive entries. Take spectra $\nu_i=\sum_j A_{ij}\mu_j$ by adding independently recorded intensities in fixed calibrated ratios. This is an incoherent sum. A superposition of fields can introduce interference. Apply the test to every $\nu_i$ on a common open patch, with spanning union of supports and no vacuum atoms.

**Claim.** If all pass, the individual spectra are invariant in one geometry. No choice of $m$ different fitted light cones is allowed.

Every mixture has the same support by positivity, hence the same closed convex conic hull. By the first theorem that hull is each fitted future dual cone. Two Lorentz forms with the same null cone are proportional. In coordinates of the first, write the second on $(1,u)$ as $a+2b\cdot u+u^TCu$. It vanishes for every unit $u$. Compare $u$ and $-u$ to get $b=0$. The coordinate axes and pairwise bisectors give $C=-aI$. Common interior fixes the sign. Apply this on the dual side and invert. Finally invert $A$ on the measures to obtain the same invariance for each $\mu_j$. The argument requires no matrix inversion in the laboratory if only the existence claim is wanted.

For two probes the settings $(1,1)$ and $(1,2)$ suffice. One setting is insufficient. And even agreement of every possible two-point comparison of a generating family does not by itself settle the higher correlations.

## 2 · An explicit hidden direction

In energy and three momentum coordinates define

```math
C_c=\{E>\sqrt{k_1^2+k_2^2+c^2 k_3^2}\},\qquad
d\mu_c=\mathbf1_{C_c}\,dE\,d^3 k,\qquad c>1 .
```

Use $\mu_1$ for the ordinary cone. Each $\mu_c$ is a generalized free scalar spectrum after rescaling the third axis. The constant density equals the integral of positive mass-shell measures over squared mass. The commutator has support in $X_1^2+X_2^2+X_3^2/c^2\le t^2$ by the mass-shell commutator support or by taking the boundary values below. It obeys the first two directional limits of [the wedge theorem](Wedges.md) exactly. The last one is faster.

For $`0<a<1`$ take independent centered Gaussian fields $\phi_\pm$ with measures $\mu_1\pm a\mu_c$. Both are positive since $C_c\subset C_1$. Incoherent equal weights remove the anisotropy. Any unequal positive weights leave a nonzero signed step inside $C_1$. The cone hull still fixes the ordinary geometry. A boost in the third direction moves the step, so the second mixture must fail some triangle. The scale $c$ is a propagation speed in the chosen coordinates.

The Laplace functions are explicit. For $x=(t,X)$ strictly inside the ordinary future cone, let $G_c(x,y)=t y_0-X_1 y_1-X_2 y_2-X_3 y_3/c^2$ and $q_c=G_c(x,x)$. Rescale $k_3$, then evaluate at rest by integrating the volume of the momentum ball against $e^{-Et}$.

```math
Z_c(x)=\frac{8\pi}{c\, q_c^2},\qquad
b_{c,x}(y)=\frac{32\pi G_c(x,y)}{c\, q_c^3}.
```

For real-time correlations use the distributional limits from positive time tilt. The imaginary part across the squared denominator is proportional to a derivative of a delta function on the rescaled cone away from the tip. Thus the enlarged propagation front is present even when the interior commutator happens to vanish.

## 3 · Every linear two-point check can pass

Form $F=(\phi_++\phi_-)/\sqrt{2}$ and $Y=(\phi_+-\phi_-)/\sqrt{2}$. Their diagonal spectra equal $\mu_1$, with cross measure $a\mu_c$. Hide the linear $Y$ channel and instead supply the observable $B={:}Y^2{:}$, the vacuum-normal-ordered square. Wick contraction gives

```math
\mu_{FF}=\mu_1,\qquad \mu_{FB}=0,\qquad
\mu_{BB}=2\,\mu_1*\mu_1.
```

The convolution is locally finite with polynomial growth by positive energy. All linear two-point tests of the supplied pair are therefore ordinary Lorentz covariant, including coherent superpositions and all spacetime smearings. This concerns two-point tests of the **listed generators**. Allowing arbitrary composite probes changes the question.

Now take the ordered triple. Writing $W_c$ for the two-point function of $\mu_c$ gives

$$
\langle F_1 F_2 B_3\rangle=2a^2 W_c(1-3) W_c(2-3).
$$

For positive imaginary-time *gaps* $x,y$ in the Laplace convention this means $2a^2 Z_c(x+y)Z_c(y)$. Choose $x=y=e=(1,0,0,0)$. The ratio after boosting both by rapidity $r$ in the third direction is

$$
R_c(r)=\left[1+(1-c^{-2})\sinh^2 r\right]^{-4}. \tag{1}
$$

At $c=2$ and $\sinh r=1$ it is $256/2401$, about **10.66%** of the original, while both individual two-point functions are unchanged. Boosts along either of the first two axes give ratio one. This is a prediction for analytic correlations of a constructed model. Real distributional covariance would imply covariance of their Laplace transforms, so the violation also rules out exact real-distribution covariance. The number is not a laboratory observation.

The missing hypothesis is visible directly. The cross commutator $[F(x),Y(y)]$ is a scalar distribution proportional to $a$ on the faster front. On the finite-particle domain $[F(x),B(y)]=2[F(x),Y(y)]Y(y)$. Its vacuum mean vanishes. Its matrix elements against a further field need not vanish. Take supports near a nonzero point of the faster front on axis three, still strictly outside the ordinary cone, and choose a further smear with nonzero smooth two-point function there. This detects the nonzero normal derivative of delta. No failure occurs for separation along either of the other two wedge normals.

## 4 · Operator and domain check

One can realize this example on symmetric Fock space over two copies of the positive cone with the indicated densities. The ordinary Gaussian fields are linear creation and annihilation sums. For a compact smooth smear of the square, the pair creation kernel is Hilbert–Schmidt since its squared norm is controlled by $\int|\widehat f(p+q)|^2 d\mu_1(p)d\mu_1(q)$ and $E_p+E_q$ bounds both momenta. Its adjoint is pair annihilation. The one-creation one-annihilation kernel is bounded on one-particle space by the convolution bound with $`\|\widehat f\|_1`$ after extending by zero, since the densities are bounded. These estimates also hold in the direct sum realization with bounded mixing factors.

Each real smear therefore maps at most $N$ particles to at most $N+2$, with norm there at most $C_f(N+2)$. Finite-particle vectors are analytic for each such smear and for mixed words of a fixed finite family for sufficiently small parameters by the resulting factorial bound. The real symmetric smears are essentially self-adjoint there. In the two allowed directions the vanishing distributional commutators on this domain give commuting exponentials by the convergent two-variable series on finite-particle vectors and iteration in the two parameters. Series for each fixed order of initial particle number have a common positive radius since the extra dependence on that number is polynomial in the series index after division by the factorial. The violating third direction already fails on the polynomial domain.

One may restrict to the cyclic sector of the generated bounded observables. Each wedge has cyclic vacuum in that sector. For a bounded word deep inside a wedge, orthogonality to all wedge words implies orthogonality to every simultaneous translate of the word by the positive-spectrum continuation argument of [§1](Wedges.md), since the full Fock spectrum lies in the ordinary future cone. Any word can first be translated deep inside. Thus this example really tests the missing direction even in the polynomial version with cyclicity.

## 5 · What agreement still leaves free

Take instead the ordinary scalar $Y$ alone. Its centered square has the same two-point function as a centered generalized free field built with measure $`2\mu_1*\mu_1`$. Both obey the ordinary directional commutations. The square has a nonzero three-point contraction $8W_1(1-2)W_1(1-3)W_1(2-3)$ while the comparison Gaussian field has zero. The common symmetry constrains the arguments of a correlation function. Its value and the scattering law require additional input. A nonzero three-point function of a composite of a free field is itself no proof of scattering.

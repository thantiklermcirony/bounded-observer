# Do we need scalar waves to test gravity?

**R592 · Massive vector and spinor probes**

[The response test](../Draft-R591/Response.md) · [Polynomial span lemma](../Draft-R591/Probe.md) · [Exact checks](vector.py) · [Output](vector.txt)

A massive vector with only gradient Cauchy controls, or a massive Dirac field, supplies the entire local stress span used in R591. For the vector even transverse waves in an arbitrarily narrow open frequency band suffice in flat space. For the spinor in flat space one can keep the entire momentum distribution fixed and vary only phases. The price is coherent control. None of these facts implies that the coupled metric admits the preparations.

## 1. Local theorem

Use a smooth four-dimensional Lorentz metric of signature $+---$ in a sufficiently small Cauchy neighbourhood. Fix a point and an order $n\ge0$. Write $`T^\circ=T-g\,\mathrm{tr}_g T/4`$ and take its whole Taylor jet, including the metric in this projection. Consider the real linear span over separate free-field solutions on this fixed background. The dimension is

| Minimally coupled classical test field | Dimension |
|---|---:|
| Real Proca, $m>0$ | $A=10\binom{n+4}4-4\binom{n+3}4-1$ |
| Complex commuting Dirac, $m>0$ | $A$ |
| Maxwell or massless Dirac | $B=9\binom{n+4}4-4\binom{n+3}4$ |

The first two spans are precisely the projections of all conserved symmetric jets. The last span consists of all trace-free conserved jets. Conservation through order $n-1$ suffices. Linear combinations are taken across trials. Polarized products are differences of ordinary quadratic measurements, with relative phases $1,i$ in the complex case.

Here is the common algebra. The space of homogeneous scalar terms of degree $j$ has dimension $c_j=\binom{j+3}3$, with $c_{-1}=0$. At the first unmatched degree of a conserved jet the equation is flat divergence. Its kernel has dimension $10c_j-4c_{j-1}$, or $9c_j-4c_{j-1}$ with the trace fixed to zero. It is spanned by
$$
 S_{ab}(z\cdot x)^j,\qquad z^a S_{ab}=0,
$$
with any open timelike set of $z$, requiring zero trace in the second case. Indeed the dual annihilator polynomial must take values $z\odot u(z)$ plus an optional multiple of the metric, with $\odot$ symmetric product. The columns have full rank for every complex nonzero $z$ since a symmetric product has rank at most two and multiplication by $z$ is injective. Solving by minors gives polynomial coefficients since no irreducible denominator can divide all maximal minors. This proves the span and the injectivity of the transpose divergence, as in [R591](../Draft-R591/Probe.md). Summing gives the bounds above since only constant multiples of the metric are lost from conserved jets under projection. It remains to attain each leading term with all lower coefficients zero.

## 2. A massive vector with only two potential functions for initial data

Take $F=dA$, $\nabla^a F_{ab}+m^2 A_b=0$ with $m>0$. The conserved tensor is
$$
 T_{ab}=-F_{ac}F_b{}^c+\tfrac14g_{ab}F_{cd}F^{cd}
       +m^2(A_aA_b-\tfrac12g_{ab}A^2).
$$
The trace is $-m^2 A^2$. The Lorenz condition follows by divergence. Choose the initial slice $x^0=0$ in spacetime normal coordinates, unit normal $\nu$, positive intrinsic metric $\gamma$, connection $D$. Freely give
$$
 A_i=D_i f,\qquad E_i=F_{\nu i}=-m^2D_i b,\qquad A_\nu=-D^i E_i/m^2=\Delta_\gamma b .
$$
The last relation is Gauss's constraint. The electric data and Lorenz condition determine normal derivatives. The wave equation on one-forms with mass propagates both constraints since the divergence satisfies the scalar wave equation with mass and has zero data by Lorenz and Gauss. See [Schambach and Sanders, Theorem 2.5](https://arxiv.org/pdf/1709.01911#page=5) for the Cauchy problem.

For a future null covector $p$, set $\ell=p_i x^i$. Choose near the event, with a smooth spatial cutoff outside,
$$
 f=\frac{\ell^{r+1}}{(r+1)!},\qquad b=\frac{\ell^{r+2}}{p_0(r+2)!},\qquad r\ge0.
$$
Then
$$
 A_a=p_a\frac{(p\cdot x)^r}{r!}+O(|x|^{r+2}),\qquad F=O(|x|^{r+1}).
$$
Indeed $\Delta_\gamma b$ starts with $p_0\ell^r/r!$ by nullity. Slice values match the displayed leading polynomial through degree $r+1$. The normal derivative matches through degree $r$ by the electric data and Lorenz condition. Metric and normal corrections start at degree two and connection corrections at degree one. The wave recursion fixes all remaining terms through degree $r+1$ since its flat principal part annihilates the polynomial and the residual starts at degree $r$. The leading potential is a gradient, which accounts for the extra vanishing of $F$.

Polarize with another null $q$ and degree $s$ and sum over $r+s=j$. The first possible degree is $j$, with coefficient

```math
 m^2\left(p\odot q-\tfrac12g\,p\cdot q\right)\frac{((p+q)\cdot x)^j}{j!}.
```

In the rest frame of $z=p+q$, put $p,q=(E,\pm E v)$ with $|v|=1$. Apart from $m^2$ the tensor has zero time row and spatial block $E^2(I-vv^T)$. These span all six spatial symmetric matrices by taking axes and bisectors. This proves the massive assertion by successive matching. No extra gauge polarization was counted. The would-be gradient gauge mode carries physical stress for every nonzero mass.

### Maxwell limit and a concrete ambiguity

At zero mass the previous controls lose the signal. Instead solve $(d\delta+\delta d)C=0$ on two-forms with $\delta$ negative divergence. Prescribe Cauchy data from $(u\wedge e)(p\cdot x)^{r+2}/(r+2)!$, with $p\cdot u=1$, $p\cdot e=0$. The same wave recursion preserves the leading term. Then $F=-d\delta C$ obeys both Maxwell equations with leading term $(p\wedge e)(p\cdot x)^r/r!$. Pair as before with the same unit spatial $e\perp v$ in the rest frame. The Maxwell spatial block is $E^2(I-vv^T-2ee^T)$, with time row zero. Differences of orthogonal axis squares span all five trace-free spatial components. This proves the Maxwell assertion.

The shortfall is exactly $A-B=\binom{n+4}4-1$. It persists for any number of independent traceless conserved probes. For example on an Einstein-Maxwell branch with fixed scalar curvature $R_0$ the laws $`T^\circ=c\,\mathrm{Ric}^\circ`$ and $`T^\circ=[c+\lambda(R-R_0)]\,\mathrm{Ric}^\circ`$ agree on every solution of that branch, even though their curvature derivatives can differ. Here $R$ denotes scalar curvature. This is a failure of identification from that restricted branch alone.

## 3. Flat experiment with transverse modes only

Take $p,q=(\omega,\pm k v)$ with $`0<k`$, $\omega^2=k^2+m^2$. Use the same purely spatial unit polarization $e\perp v$ and let $w$ complete the spatial triad. Form the polarized cosine–cosine stress minus the sine–sine stress. This isolates the sum harmonic, with time row zero and spatial coefficient
$$
 X=\omega^2(ee^T-ww^T)-m^2 vv^T .
$$
This follows by inserting $F=i p\wedge e$ and $i q\wedge e$ in the bilinear stress. For each cyclic triple of coordinate axes $(i,j,l)$ choose $v=l$ and either $e=i$ or $e=(i+j)/\sqrt2$. In the six independent spatial entries the absolute determinant is
$$
 m^2(3\omega^4+m^4)\omega^6 .
$$
Indeed the first three diagonal rows are cyclic permutations of $(\omega^2,-\omega^2,-m^2)$, and the other three off-diagonal entries are $\omega^2$ on distinct pairs.

For positive mass independence persists for an open set of sum momenta near $(2\omega,0)$. Vary the rest energy and boost the momenta, reprojecting each polarization separately onto its new spatial transverse plane in the original laboratory frame. Conservation makes the six tensors transverse to the sum. Continuity gives the whole six-dimensional space, within any open annulus around the original momentum radius. Mixed sine–cosine products supply the other quadrature. Along each ray one can therefore hold the tensor fixed while varying frequency on an interval. Vandermonde inversion on distinct positive frequencies separates the even and odd Taylor powers through any finite order. Section 1 applies. Finite-energy smooth transverse packets approximate the plane waves in any prescribed finite jets, and a linear subspace of finite jet space is closed.

A strictly monochromatic menu fails at order three since $\partial_t(\partial_t^2+4\omega^2)$ kills every stress in it. Small bandwidth can also make interpolation extremely ill-conditioned. A direct contrast is
$$
 \rho=-\frac{2X_{vv}}{X_{ee}-X_{ww}}=\frac{m^2}{\omega^2}.
$$
Recover $X_{ij}=X^\circ_{ij}+\delta_{ij}X^\circ_{00}$ from the projected harmonic. An operator norm error at most $\eta\omega^2$ in the reconstructed block, $0\le\eta<1$, gives absolute ratio error at most $\eta(1+\rho)/(1-\eta)$. This is a prediction for the specified free fields, with no claim of a detector resolving the contrast.

## 4. Dirac fields and the missing trace

Use a local spin frame and $(i\gamma^a\nabla_a-m)u=0$. The symmetric sesquilinear stress, conserved on solutions, is

```math
 T[u,v]_{ab}=\tfrac i4\left(\bar u\gamma_a\overleftrightarrow{\nabla}_b v+
 \bar u\gamma_b\overleftrightarrow{\nabla}_a v\right),\qquad
 \mathrm{tr}\,T=mU,\quad U=\bar u v .
```

These identities follow from the Dirac and adjoint equations and the spin curvature commutator. For conventions and the distinction from renormalized quantum stress see [Dappiaggi, Hack and Pinamonti](https://arxiv.org/abs/0904.0612).

Prescribe leading terms $a(p\cdot x)^r/r!$, $b(q\cdot x)^s/s!$ with $\slashed p a=\slashed q b=0$. Arbitrary smooth spinor Cauchy data with cutoff are allowed. First-order recursion preserves these leading terms. Sum over $r+s=j+1$. Then $U$ vanishes below degree $j+1$ and stress below $j$. The first terms are
$$
 U_{j+1}=(\bar a b)\frac{(z\cdot x)^{j+1}}{(j+1)!},\qquad
 T_j=\tfrac i2[J\odot(q-p)]\frac{(z\cdot x)^j}{j!},\qquad
 J^\mu=\bar a\gamma^\mu b,\quad z=p+q .
$$
In the rest frame take axis 3 along the spatial covector of $p$. In the usual Dirac representation choose $a=(\alpha,-\sigma_3\alpha)$ and $b=(\beta,\sigma_3\beta)$. Then $J^0=J^3=0$, $J^i=\alpha^\dagger[\sigma_i,\sigma_3]\beta$ and $\bar a b=2\alpha^\dagger\beta$. The two commutators and the identity are independent matrices. Thus across polarized products one can prescribe both transverse components and the scalar independently. Rotating the axis gives all five trace-free spatial components since orthogonal dyads include off-diagonals and, after rotation, diagonal differences.

For $m>0$ match $U_0$ first by constant initial spinors. At step $j$, $U$ is matched through $j$ and $T^\circ$ through $j-1$. Since $`\mathrm{div}\,T^\circ=-m\,dU/4`$, the residual degree $j$ is divergence-free and trace-free. The construction matches it and simultaneously matches $U_{j+1}$ since powers of timelike forms span homogeneous polynomials. The induction targets any conserved jet with $`U=\mathrm{tr}\,T/m`$ and can discard the final unused scalar degree. At zero mass the trace-free part alone gives exactly $B$.

### A positive-energy preparation with frozen momentum probabilities

In flat space set $N=n+1$, $D=4\binom{N+3}3$. Positive-energy one-particle modes in **any open momentum box** span the $D$ complex Cauchy coefficients through degree $N$. To see this, a dual relation gives a polynomial row $L(k)$ of degree at most $N$ annihilating the positive eigenspace of the free Hamiltonian $H=\boldsymbol\alpha\cdot k+\beta m$. Thus

```math
 LH=-\sqrt{|k|^2+m^2}\,L.
```

A nonzero component would make the square root rational, impossible since the quadratic has rank-three leading part and cannot factor into linear factors even over the complex numbers. The same proof works on a grid of $2N+3$ distinct values per axis inside the box. Square each component identity, then use polynomial interpolation through degree $2N+2$. A sufficiently large flat spatial torus with periodic spin structure supplies such grids in two disjoint boxes.

Select $D$ independent normalized plane-wave spin modes from each box, using orthonormal spin bases at each momentum. Fourier-mix each bank by a unitary matrix of constant entry modulus $D^{-1/2}$, giving states $U_j,V_l$. In all trials prepare
$$
 (|U_j\rangle\pm e^{i\phi}|V_l\rangle)/\sqrt2,\qquad \phi=0,\ \pi/2 .
$$
Every trial puts probability $1/(2D)$ on each selected mode. The full distributions of free energy, momentum and charge agree. Yet differences of the two signs in the vacuum-subtracted one-particle stress expectation give twice the corresponding real cross term with phase. This follows by the free mode expansion, for which the one-particle matrix element of the normal ordered bilinear is the displayed polarized stress. Since either bank spans every local Cauchy jet, the contrasts span the entire asserted space. This controls the global distributions for the free system. Relative phases, local stress, apparatus state and preparation cost can still differ.

At $n=23$ the construction uses $`D=11\,700`$ per bank. Existence says little about signal size, conditioning or feasible coherent preparation. Coupling the expectation to gravity would additionally require a law for that coupling and its state dependence. For example a mixture with one-particle weight $s^2$ gives the required stress scaling on fixed flat space, conditional on access to that ensemble and a common vacuum subtraction. A curved-space interacting electron or an arbitrary quantum state need not obey this model. The classical commuting-spinor result by itself supplies no quantum preparation theorem on the responding metric.

## 5. Cost when a first probe becomes a companion

For the [R591 response argument](../Draft-R591/Response.md), retain its assumptions on the curvature law, common coordinates, induced responses, and absence of uncounted independent stresses. Either massive field can replace its input scalar at the level of the span. An independent second test on each perturbed solution still requires availability. Two decoupled real Proca copies, equivalently one free complex Proca split into real and imaginary parts, are one conditional example. The transverse and fixed-distribution refinements above apply only to the indicated flat backgrounds.

Condition on metric variations through order $n+2$. A previously excited free massive vector costs at most
$$
 b_P(n)=6\binom{n+3}3+3\binom{n+3}2-\binom{n+4}2+\binom{n+2}2.
$$
Indeed evolve $(A,F)$ to order $n$ by the first-order equations $dA=F$, Lorenz, $dF=0$ and Proca divergence. Spatial $A_i,E_i$ through $n$ cost the first term. At degree $n+1$ only the spatial curl of $A_i$ and the divergence of $E_i$ enter the initial $F_{ij},A_\nu$ through degree $n$. The curl kernel consists of gradients of homogeneous degree $n+2$ potentials. Divergence takes values in scalar degree $n$. This gives the remaining three terms. Varying the background coefficients contributes only known metric terms. A commuting Dirac companion costs at most $b_D(n)=8\binom{n+4}3$ real coefficients by evolving its complex four-component Cauchy data through $n+1$ in a fixed local tetrad gauge. This latter budget does not count freely variable quantum correlations.

For the fourth-order obstruction the excess is
$$
 A-\left[10\binom{n+6}4-4\binom{n+7}4+10-\binom{n+2}4+b(n)\right].
$$

| Other responding data | First positive order | Previous excess | Excess |
|---|---:|---:|---:|
| None | 23 | −231 | 449 |
| One Proca | 46 | −4371 | 140 |
| One Dirac | 55 | −5839 | 1937 |

Independent extra budgets add. The numbers are sufficient orders for this dimension comparison. They are neither lower bounds on all possible tests nor counts of measurable derivatives in a laboratory. The counting argument needs spanning families on solutions and a common linear extraction. It does not need positive pointwise energy for every spinor. Any further requirement of such positivity must be checked separately.

## 6. Reproduction

Run **python vector.py** with Python 3.11 and its standard library. The independent monomial Cauchy calculation propagates the flat equations in Taylor coefficients. It checks Lorenz, forms projected products, and gives ranks modulo 1009 with $i$ mapped to a square root of $-1$ and the conjugate spinor evolved with the opposite root. Nonzero minors give lower bounds in characteristic zero, and the analytic bounds give equality. At order four the massive rank is 559 and the massless rank is 490 for both spins. Additional tests check the transverse determinant over rationals, the positive-energy mode banks at Cauchy orders two to four, and the first positive margins. The mode-bank checks use rational mass-shell examples in disjoint regions, separate from the periodic grid proof. The all-orders and curved arguments are on paper.

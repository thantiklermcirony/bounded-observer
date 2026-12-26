# When finitely many moving readings suffice

**R211 · A conditional test of a common geometry · [Guide](README.md)**

[Triangle](Triangle.md) uses an open patch of readings and derives a geometry. [Wedges](Wedges.md) uses directional commutation to carry two-point symmetry through a whole experiment. If those commutations are available earlier, they also constrain the shape of a *single* moving reading. With a bound on the growth of the spectrum, its dependence on rapidity has only finitely many coefficients.

The result concerns exact readings of an entire spectral measure. The directional commutations, spectral inequalities and growth bound are physical assumptions. The distinction matters. Even complete agreement on a finite list of rays can hide a local field with the wrong symmetry if the growth order is unrestricted.

## 1 · The test

Use a candidate Lorentz form $G$ of signature $(1,d)$, $d\ge 2$. For one scalar probe let $\mu$ be its positive tempered connected two-point measure, with spanning support and no vacuum atom. As in [Triangle](Triangle.md), write

```math
Z(x)=\int e^{-p(x)}\,d\mu(p),\qquad b_x(y)=\int p(y)e^{-p(x)}\,d\mu(p).
```

For each chosen wedge take a future time unit $v$ and an orthogonal space unit $n$. Let $P$ be their plane. Write $L_s$ for the boost in this plane fixing $P^\perp$, with

```math
x_s=L_s v=v\cosh s+n\sinh s,\qquad x'_s=v\sinh s+n\cosh s.
```

The pairs can have **different rest frames**. Require their boost groups to generate the connected Lorentz group. Stationary spanning normals work, as do the two planes in [Skew](Skew.md) in four dimensions.

For each pair assume the vacuum commutator vanishes as a distribution for displacements $X$ with

$$
|G(n,X)|>|G(v,X)|.
$$

The strong opposite-wedge commutation of [Wedges](Wedges.md) suffices. Indeed opposite real field smearings have a real vacuum inner product by their joint spectral measure and the finite vacuum norms. Their displacement differences fill the indicated wedges. To obtain the distributional statement locally, fix one support near one endpoint, approximate a delta there and vary the other test near the other endpoint.

There are two versions.

**Finite version.** On the support of $\mu$ require, separately for each pair,

```math
E=p(v)\ge |p(n)|,\qquad Z(tv)\le C t^{-N}\quad(0<t\le1). \tag{1}
```

Here $N>0$ is a known growth bound, allowed to depend on the pair. The spectral inequalities follow from future support for $G$ if already available. They concern momentum. The wedge commutations concern displacements. Neither is being inferred from the other. Put $q=\lfloor N/2\rfloor$. For each pair use **one** of these exact tests at a single proper scale.

* At $2q$ distinct real rapidities require $`b_{x_s}(x'_s)=0`$.
* At $2q+1$ distinct real rapidities require the same value of $Z(x_s)$.
* At $q+1$ distinct real rapidities require both a common value and zero derivative.

If $q=0$ no samples are needed. For example $N=2$ allows two derivative settings per plane. With stationary normals the rest setting can be shared. Section 4 handles unknown separable gains on the derivative readings.

**Unbounded range version.** In place of (1) and the finite tests, require that $Z(x_s)$ be bounded on one sequence $s\to+\infty$ and one sequence $s\to-\infty$ in each plane. The bound can depend on the plane. There is no prior growth order or support inequality in this version. It uses arbitrarily large boosts and calibrated values up to a common factor.

**Conclusion.** Either version forces $\mu$ to be invariant under the connected Lorentz group of $G$ and supported in the closed future dual cone. Conversely that invariance and future support give constant $Z(x_s)$ and vanishing rapidity derivative. They give some polynomial growth bound by temperateness, though a particular proposed $N$ still needs justification. Applying the test to each generator for the same $G$ supplies the two-point premise of [Wedges](Wedges.md). Its stronger operator commutations, cyclicity and domain hypotheses remain necessary inputs to that argument.

## 2 · Why the moving reading is a finite sum

First work in one plane. In the unbounded range version positivity already implies $p(v)\ge |p(n)|$. If $p(v)+p(n)<0$ at a support point, a bounded neighborhood of positive measure has this sum uniformly negative. Its contribution to $Z(x_s)$ grows without bound as $s\to+\infty$. The other sign uses $s\to-\infty$. In either version,

$$
p(x_s)\ge e^{-|s|}E\ge0. \tag{2}
$$

The plane estimate need not control transverse momenta. To avoid restricting a singular distribution to a plane, take a smooth compactly supported transverse test $\psi$ on $P^\perp$. Define $\check\psi(y)=\psi(-y)$, $`\widehat\psi(p_\perp)=\int e^{-ip(y)}\psi(y)\,dy`$ and

```math
Z_\psi(w)=\int e^{-p(w)}\widehat\psi(p_\perp)\,d\mu(p),\qquad w\in P_{\mathbb C},\quad \Re w\text{ future timelike in }P.
```

The weighted projection onto the two plane coordinates is a complex measure of tempered total variation. Indeed for some integer $M>0$ we have

```math
\int (1+E)^{-M}|\widehat\psi(p_\perp)|\,d\mu(p)<\infty
```

by rapid transverse decay, (2) and temperateness. This gives absolute convergence and holomorphy. On compact subsets of the tube the real exponent controls a positive multiple of $E$.

For $a>0$ put $f_\psi(z)=Z_\psi(a x_z)$ with $x_z=v\cosh z+n\sinh z$. This is holomorphic for $|\Im z|<\pi/2$. For $z=s+i\theta$ there,

$$
|f_\psi(s+i\theta)|\le C_{a,\psi} e^{B|s|}|\cos\theta|^{-B}. \tag{3}
$$

Use $\Re x_z=x_s\cos\theta$ and (2). In the finite version take $B=N$ by (1), monotonicity along $v$ and $`|\widehat\psi|\le\|\psi\|_1`$. Otherwise take $B=M$ using the preceding weighted integral. Use the same bound for $\check\psi$.

**Joining the strips.** For complex plane coordinates $\zeta$ consider $Z_\psi(i\zeta)$ in the tube with past imaginary part and $Z_{\check\psi}(-i\zeta)$ in the tube with future imaginary part. Their distributional boundary values are the two orders of the vacuum function tested against the same transverse $\psi$. Convergence follows by the rapid decay of the plane test transform against the weighted projection. The values agree on both open spacelike wedges in the plane, since the original commutator vanishes there for **all** transverse displacements. [Browder, Theorem 1, p. 126](https://doi.org/10.4153/CJM-1963-015-4) gives a common holomorphic continuation near those real edges.

Now substitute $\zeta=-ia x_z$. At $z=s+i\pi/2$ this is the real spacelike vector $`a x'_s`$. Just below the seam the first tube gives $f_\psi(z)$. Just above it the second gives $f_{\check\psi}(z-i\pi)$ since $x_{z-i\pi}=-x_z$. The lower seam uses $`-a x'_s`$ and $z+i\pi$. Repetition produces an entire function of period $2\pi i$, with period $i\pi$ for even $\psi$. The continuation is performed in two coordinates before the substitution.

**Bounding the seams.** Estimate (3) holds off the seams throughout the plane by reflection of the test and translation of the strips. Choose $0<\alpha<1/B$. The disk submean inequality for $|f_\psi|^\alpha$ on unit disks gives

```math
|f_\psi(z)|\le C'_{a,\psi} e^{B|\Re z|}.
```

Indeed $|\cos\theta|^{-\alpha B}$ has uniformly bounded integral on intervals of length two. The seam lines have area zero. Periodicity makes $f_\psi$ a single-valued holomorphic function of $u=e^z$ on the punctured plane. Cauchy estimates at zero and infinity leave only Laurent powers $u^j$ with $|j|\le B$. For even $\psi$ only even powers occur.

## 3 · Why a single scale controls the full measure

In the finite version take even, nonnegative transverse approximate identities of integral one. At $a=1$ their real-rapidity functions converge pointwise to $Z(x_s)$ by (1), (2) and dominated convergence. All lie in the same finite-dimensional space. Evaluation at $2q+1$ distinct rapidities determines the coefficients by ordinary polynomial interpolation after multiplying by $e^{2qs}$. Thus

$$
Z(x_s)=\sum_{j=-q}^{q} c_j e^{2js}. \tag{4}
$$

The derivative is $`-b_{x_s}(x'_s)`$ by the exponential margin in $E$. A nonzero real sum of $k$ distinct real exponentials has at most $k-1$ distinct real zeros. Divide by the lowest exponential, differentiate and apply Rolle's theorem inductively. The derivative of (4) has at most $2q$ terms. The first test therefore forces it to vanish identically. For the other two tests subtract the common value and multiply by $e^{2qs}$. The result is a polynomial of degree at most $2q$ in $e^{2s}$, with $2q+1$ roots or $q+1$ double roots. Either forces the same constancy.

Now take **arbitrary** transverse $\psi$ and any $a\ge1$. Positivity gives

```math
|Z_\psi(a x_s)|\le\|\psi\|_1 Z(x_s).
```

In the finite version the right side is constant. In the unbounded range version it is bounded along the two given sequences. Either suffices. A Laurent polynomial in $e^s$ bounded along both tails has only its constant term. This step restores the transverse information and an open interval of proper scales.

Fix a boost $L_r$ in the plane. We have $Z_\psi(L_r w)=Z_\psi(w)$ on the real open set $w=a x_s$, $a>1$. Both functions are holomorphic on the same connected two-dimensional tube. Uniqueness follows by applying the one-variable identity theorem in each coordinate on a small real rectangle and continuing. At $w=v+iY$ with $Y\in P$, Fourier uniqueness for the finite tilted complex plane measures now gives equality of the weighted projections of $\mu$ and its pushforward by $p\mapsto p\circ L_r$. Remove the positive tilt on compact plane sets. This works because $L_r$ fixes the transverse coordinates.

For clarity, the difference of those two full measures therefore annihilates every product $`\phi(p|_P)\widehat\psi(p_\perp)`$ for compact smooth plane and transverse tests. For each fixed $\phi$ this says a tempered transverse distribution has zero Fourier transform. Products of compact smooth tests determine the full distribution. Thus the full measures agree, even if the unsmeared projection originally had no polynomial bound.

Apply this in each plane and use generation of the connected group. Its orbits through spacelike or nonzero past covectors would violate $p(v)\ge0$. Only future support remains.

## 4 · Calibration and the cost of the test

The derivative setting is feasible algebraically even with the [Triangle](Triangle.md) gains $r_{xy}=a_x d_y b_x(y)$. In one plane take columns $v,v+tn,v+un$ with distinct nonzero $t,u$ of modulus less than one. For a row $x=x_s$ define

$$
R_t(x)=\frac{r_{x,v+tn}}{r_{x,v}}=\lambda_t[1+t c(x)],\qquad
c(x)=\frac{b_x(n)}{b_x(v)},\qquad \lambda_t=\frac{d_{v+tn}}{d_v}.
$$

The denominator is positive by spanning and (1). For two rows solve the linear system in the inverse gains

$$
\frac{R_t(x)}{t\lambda_t}-\frac{R_u(x)}{u\lambda_u}=\frac1t-\frac1u .
$$

Its determinant is nonzero when the two $c$ values differ. Equal ratios on distinct rapidities already fail the required $c(x_s)=-\tanh s$. For $q\ge1$ two of the test rows therefore calibrate all rows. This uses the same row and column gains throughout.

If a geometry has yet to be proposed, an independently calibrated gradient and Hessian at a stable rest label $v$ give a candidate. Normalize $G(v,v)=1$, set $G(v,\cdot)=b_v/b_v(v)$ and on $\ker b_v$ set $G=-D^2 Z(v)/b_v(v)$. The latter form is negative definite by spanning. These identities are necessary by differentiating a radial $Z$ at $v$. Common overall normalization cancels. They supply no evidence by themselves for the wedge laws or for invariance of the spectrum.

When the stronger estimate $Z(tv)=o(t^{-N})$ is justified, a possible endpoint power $|2j|=N$ in (4) drops out by $Z(x_s)\le Z(e^{-|s|}v)$ and passage to the two tails. One may then count only nonnegative $j$ with $`2j<N`$ in defining the largest index $q$. A sufficient input for that improvement is $`\int(1+E)^{-N}\,d\mu<\infty`$, by dominated convergence applied to $t^N e^{-tE}$. None of these counts supplies a noise tolerance or a way to certify an ultraviolet bound from finitely many low-energy samples. See [Measurement](Measurement.md) for the aperture issue.

## 5 · Why a fixed finite list cannot work at unrestricted order

Prescribe **any** finite nonempty list of future timelike rays $u_j$ and any finite number of derivatives to be checked on each entire ray. There are two positive spectra, one invariant and one anisotropic, with identical data there. Both have full future support and local generalized free field realizations.

Use coordinates with $G=\mathrm{diag}(1,-1,\ldots,-1)$, dimension $D=1+d$, covector components paired by $p^T x$, $Q(x)=x^TGx$ and $`Q^*(p)=p^TG^{-1}p`$. For $J$ listed rays choose a positive integer $r$ large enough and put

$$
R(x)=\prod_{j=1}^J\big[G(u_j,x)^2-Q(u_j)Q(x)\big]^r,\qquad L=2rJ .
$$

Each factor before raising to $r$ is a positive multiple of the squared spatial length in the corresponding rest frame. Thus $R$ vanishes to order at least $2r$ on each listed ray and is strictly positive at every nonzero future null vector.

Lebesgue measure on the future dual cone has transform $cQ^{-D/2}$ for $c>0$, by a change to rest coordinates and scaling. The linear map on homogeneous degree-$`L`$ polynomials

$$
P\longmapsto Q^{D/2+L}P(-\partial_x)Q^{-D/2}
$$

is invertible. Differentiating gives a homogeneous polynomial of degree $L$. A zero image makes the transform of the polynomial density on the cone vanish. Laplace uniqueness as in [Triangle](Triangle.md) forces that density to vanish on an open cone, hence identically. The domain and range spaces have equal finite dimensions.

Choose $P$ mapping to $R$. Modulo multiples of $Q$ only the terms differentiating the power of $Q$ at every step survive. They give $`2^L(D/2)_L P(Gx)`$ with the positive rising factorial. Consequently $P$ is positive on nonzero future null covectors. On the future dual cone take the densities with respect to Lebesgue measure

```math
(Q^*(p))^{L/2}+\epsilon P(p).
```

They are nonnegative for all sufficiently small $\epsilon\ge0$. On the compact section $p_0=1$, $P$ is positive near the null boundary and the first term is bounded below by a positive constant away from it. Homogeneity finishes the check.

The change from $\epsilon=0$ in the transform is exactly $c\epsilon R(x)/Q(x)^{D/2+L}$. All derivatives through order $2r-1$ agree on every selected ray. The change vanishes there and is positive at other future timelike directions, so invariance fails for $\epsilon>0$. The full support cone also fixes the candidate null cone. The growth order here is $D+L$, increasing with the number of imposed matches.

These examples are genuinely local. The unweighted cone commutator is the integral over squared masses of the causal free scalar commutators, as follows by integrating $`\mathrm{sgn}(p_0)\delta(Q^*(p)-m^2)`$ over $m^2\ge0$. Even polynomial weights apply constant-coefficient derivatives and preserve causal support. The positive measures give the symmetric Fock construction and commuting Weyl operators at spacelike separation. See [Gaier and Yngvason, §2, equations (1)–(7)](https://arxiv.org/pdf/math-ph/9910032#page=3). Polynomial words on the vacuum exist. The wedge test transforms have dense complex span by the positive-energy argument of [Wedges, §1](Wedges.md). Their coherent vectors are total by expanding in real multiples of finitely many tests and polarizing each particle sector. Thus even wedge cyclicity and full spacelike commutation leave this ambiguity.

## 6 · Why omitting an anchor can fail on an open patch

There is a separate obstruction for the triangle test itself. Put the rest anchor $o$ and all retained second-slot labels in a proper timelike subspace $S$. Choose a unit spacelike $n\perp S$. On a positive massive scalar shell weight the invariant measure by

$$
1+\epsilon p(n)^2,\qquad \epsilon>0 .
$$

For any future timelike $x$, its projection onto $S$ is timelike. Rotations and reflections inside $S$ fixing that projection force $b_x(y)=\beta_x G(x,y)$ for $y\in S$. For $y\in S$ timelike, reversal of all transverse components also fixes the weight, so $b_y(x)=\beta_y G(y,x)$ for arbitrary $x$. The factors are positive and cancel in every retained triangle, even as $x$ ranges over the whole future timelike cone.

A boost mixing $n$ with time changes the weight. This local example can be realized by $`\phi+\sqrt\epsilon\,\partial_n\chi`$ for two independent free scalars of the same mass, in the cyclic sector of the combined probe. Thus the spanning condition in [Triangle](Triangle.md) has content. The finite result above replaces the open scan by additional physical information about propagation and spectral growth. It does not make an untested direction disappear.

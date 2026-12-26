# When the same charge measures both sides of the cone

**Daniel John Murray · The Bounded Observer · R197 · Combined result**

[Guide](README.md) · [Analytic continuation](Continuation.md) · [Current and finite tests](Current.md) · [Lean chain](Common.lean) · [Calculation](soft.py) · [Results](soft.txt)

A massive particle that outruns a wave can radiate. A wave that outruns massive particles can create a pair of them. The same charge can prevent both processes from being hidden by interference. This paper combines the two processes with the analytic continuation argument. **In the specified class, exact low-momentum laws for the two branches force the same drift and squared speed form.** We need no observed particles of arbitrarily large momentum, no independent control of a bare frequency and no minimum-energy postulate for moving clocks.

The cost is a shared analytic model. It specifies the free outgoing spectra, the effective transverse coupling, a regular infrared behavior and the relation between the current in the two channels. A sharp energy eigenstate at each tested momentum is a strong physical premise. The implications do not apply automatically to real electrons or to an arbitrary finite-duration clock.

## 1 · Precisely which model?

Use additive, jointly calibrated momentum and energy. Calibrate the radiation drift away and use a linear choice of coordinates that makes the radiation dispersion $|k|$. This assumes a positive quadratic radiation form and two transverse polarizations. Write the matter proposal as

$$
 E(p)=d\cdot p+\sqrt{m^2+p^T A p},\qquad m>0,\quad A=A^T>0,\quad d^TA^{-1}d<1 .
$$

Both branches use three space dimensions. The last condition gives positive energy in this calibration. Antimatter has the same positive dispersion. The assumptions are as follows.

1. **Matter.** In a nonempty open set of momenta with $|\nabla E|<1$, a scalar input component sees an exact line at $E(p)$. Its free output channel has energy $E(p-k)+|k|$. With $k=ru$ its source is $r^\alpha G(p,r,u)\Pi_u j(p,ru)$, $\alpha>0$, $\Pi_u=I-uu^T$. The scalar $G$ is regular and nonzero near the relevant soft directions. The normalized current is smooth down to zero and continuous from all directions with conserved nonzero charge $Q$. Additional distant contributions to the scalar equation are allowed only if analytic and real across the opening.
2. **Radiation.** In each tested direction $n$ there is a nonempty low interval of $t>0$ with a sharp line at $t$ below the pair continuum. The two input polarizations have a free pair channel of energy $E(p)+E(tn-p)$ with the crossed source of [Current sections 3–4](Current.md). The source from a polarization $w$ is a nonvanishing scalar factor at the specified test points times $w^T\mathbf J$ on the two signed legs. It is the same charged polynomial current, after the stated external normalizations, or has the analytic extension of its odd differences specified there. The bare two-by-two block may mix the polarizations.
3. **One law.** The real bare terms, profiles and current factors depend analytically on total momentum along the paths below, with the convergence conditions of [Continuation](Continuation.md). In the matter integral impose uniform smoothness in $(r,u)$ near $r=0$ after removing $r^\alpha$, and integrable domination at large $r$ under small complex changes of total momentum. There are no intervening unaccounted singular channels. The candidate expressions for the constituents are used throughout those paths. Normalized states, their energy denominators and the effective sources are assumptions on this reduction.

For example these conditions can be realized in a direct sum of two specified continuum blocks. In a full theory they would have to be derived after accounting for all other excitations. A shared symbolic current alone is insufficient if eliminating other channels changes the source on the surface.

## 2 · The forward direction, including a soft threshold

Charge conservation gives $j(p,0)=Qv(p)$ with $v=\nabla E$. The directional proof is in [Current](Current.md). For the matter problem a massless emitted quantum leaves no strict energy gap at $k=0$, so simply reusing the massive threshold argument would leave a gap in the proof. Instead divide the denominator by $r$.

```math
 H(p,r,u)=1+\frac{E(p-ru)-E(p)}{r}
 =1-\int_0^1 v(p-\theta r u)\cdot u\,d\theta.
```

It extends smoothly to $r=0$ and is strictly increasing in $r$ by the positive definite Hessian of $E$. In particular $\partial_r H(p,0,u)=u^T\nabla^2 E(p)u/2>0$. The eigenvalue condition below the velocity opening is

```math
 f(p)=B(p)-E(p)-
 \int_{S^2}\!\int_0^\infty
 \frac{r^{1+2\alpha}|G(p,r,u)|^2|\Pi_u j(p,ru)|^2}
 {H(p,r,u)}\,dr\,du=0 .
```

For $|v|<1$, $H\ge1-|v|$, and the corresponding outgoing component is square integrable at zero. The expression is analytic in $p$ there under assumption 3, complexifying the two factors of each absolute square separately.

Suppose some momentum had $|v|>1$. Travel on a straight segment from an interior measured point toward a nearest point of $`\{|v|\ge1\}`$. This is a transverse contact because $\nabla |v|=(\nabla^2 E)v/|v|\ne0$ on the boundary. At the first contact $`p_*`$, $H=0$ only at $`r=0,u=v(p_*)`$. The derivative along the segment parameter is strictly negative there. Restricting that segment to the initial open set gives zeros accumulating in the complex domain of analyticity.

Continue the determinant, here the scalar $f$, just above that parameter as in [Continuation section 3](Continuation.md). Near contact the negative parameter derivative separates the complex denominator from zero. Outside the small patch it is uniformly separated, using monotonicity in $r$ and compactness of the angular variables. On the far side there is an open cap $u\cdot v(p)>1$ with a unique positive small root $r_0(p,u)$ on each ray in the cap. The first positive radius tends uniformly to zero as the contact is approached.

The boundary limit of the imaginary part of $f$ is

```math
 -\pi\int_{u\cdot v>1}
 \frac{r_0^{1+2\alpha}|G(p,r_0,u)|^2|\Pi_u j(p,r_0u)|^2}
 {\partial_r H(p,r_0,u)}\,du .
```

To justify the rim of the cap, use $x=H$ as the local radial coordinate. Extend the transformed weight by zero below the endpoint $x=H(p,0,u)$. Its radial factor vanishes as $r^{1+2\alpha}$, giving a uniformly continuously differentiable extension for $\alpha>0$. The subtraction and dominated limit in the proof of [Continuation](Continuation.md) now work up to the rim. No pole prescription at negative physical radii is needed.

At the rim $u\cdot v=1$, the projected current at zero has magnitude $|Q|\sqrt{|v|^2-1}>0$. By continuity a strip **inside** the cap contributes strictly positively to the integral. Hence the imaginary part is negative. The analytic identity from the low interval gives zero instead. This contradiction excludes any $|v|>1$.

In particular along a unit ray $n$, taking the large-argument limit of the *specified function* $v(Pn)\cdot n$ gives

$$
 d_n+h_n\le1,\qquad d_n=d\cdot n,\qquad h_n=\sqrt{n^T A n}.
$$

The limit locates a finite contact in a hypothesized model. It assumes neither existence of a sharp state nor an observation at that large momentum.

## 3 · The reverse direction

If $d_n+h_n<1$, the minimum pair energy minus the radiation energy is

$$
 \mu(t)=\sqrt{4m^2+h_n^2 t^2}-(1-d_n)t .
$$

It has a simple zero at $`t_*=2m/\sqrt{(1-d_n)^2-h_n^2}`$. At the minimizing relative momentum $p=tn/2$ the Hessian is positive definite. [Continuation](Continuation.md) therefore applies directly along this ray with the two polarization profiles as the columns of $U$, $V=I$ and $C=0$. It requires a nonzero polarization with zero amplitude all around the pair shell for **every** $t$ in a short open interval above $`t_*`$.

At four points of that shell, take odd differences of the transverse current between opposite relative momenta along two independent directions. [Current section 4](Current.md) gives a matrix $D(t)$ whose determinant must then vanish. Its analytic continuation has $D(0)=2Q I$. The determinant cannot vanish on an interval. This second contradiction excludes $d_n+h_n<1$. Polarization mixing at the port cannot remove it.

## 4 · Recovering the geometry

Combining the two results gives $d_n+h_n=1$. The reversed ray gives $-d_n+h_n=1$. Three signed coordinate directions determine zero drift and the three diagonal entries of $A$. The three normalized pair sums determine the off-diagonal entries, once drift is known. Thus $d=0$ and $A=I$ in radiation units. Undoing the linear calibration gives identical drift and quadratic form in the original units. No absolute speed, spatial dimension, masses, charges or particle multiplicities were determined by this argument.

[Common.geometry](Common.lean) combines both contradictions using [analytic identity and the boundary kernel](Continuation.lean) and [the cancellation implication](Profiles.lean). The Lean objects called Band, Soft and Pair carry explicit data. Construction of these data from the physics, including the current crossing relation, boundary integral, nonzero soft strip and four-point polynomial calculation, is analytical. In particular the comparison premise requires the stated boundary data whenever a slope is larger or smaller. It is not a deduction of a physical Hamiltonian from the definition of an observer.

## 5 · Existence, failure and measurement

With $A=I,d=0$, the linear charged vertex, $\alpha=1/2$ and Gaussian form factors, the construction in [Current section 6](Current.md) chooses analytic bare matrices in both blocks. At each finite subcritical momentum the same uniform gap after dividing by $r$ proves local analyticity of that correction. The pair gap is strict at any finite positive radiation momentum. This verifies compatibility in the reduced model, with designed bare terms.

A factor behaving as $r^{-1/2}$ on the matter side gives a logarithmic divergence in the outgoing norm for a moving charge even at matched speeds. The regular-block theorem cannot validate that case. Infrared dressing, exact reduction to one current, and derivation of analytic bare terms in a genuinely local common Hamiltonian are open physical problems.

[The numerical check](soft.py) compares continuation with explicit angular integration in a rotationally symmetric example. [Current section 7](Current.md) gives a finite test in the pair channel when the coupling is calibrated. [Reading](Reading.md) shows why a low-energy fit with otherwise unrestricted bare terms cannot settle the matter.

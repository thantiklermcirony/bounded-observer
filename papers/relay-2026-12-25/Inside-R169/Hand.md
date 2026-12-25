# A test for the interactions that a common wave speed misses

**R169 · Two waves in quadrature · From a characteristic cone to a scalar action**

[Overview](README.md) · [Static theorem](Cost.md) · [Lean algebra](Hand.lean) · [Exact replay](hand.py) · [Output](hand.txt)

Two fields oscillate a quarter cycle apart. Reverse their relative phase. An interaction that cannot be seen by measuring the very fastest wave can make this reversal change the available energy. We use the effect to isolate a further condition connecting the geometry of waves to that of a body made of the fields.

The result is local in field space and conditional on what can be measured. The additional condition is an energy comparison at the two **signed boundaries** of the admissible velocities. The comparison has to include the term one order below the leading wave energy. Positivity only at leading order cannot answer the question.

## 1. Setting and result

Use the regular, unconstrained real scalar class of [the static theorem](Cost.md), now on a translation-invariant patch with three spatial coordinates. Suppose that test passes throughout a connected open region of first derivatives at each field value. The same spatial coframe, support values and reconstructed form apply throughout. Include an open neighborhood of zero derivatives. The fields and the first derivatives of different components can be varied independently in that neighborhood. Use smooth coefficients depending on the fields with no explicit coordinate dependence.

From the principal calculation choose a constant coframe in which the form is $\mathrm{diag}(1,-1,-1,-1)$. The Lagrangian is a sigma-model kinetic term with positive field metric $K(\phi)$, a potential and terms of the following form, indexed by ordered subsets $I$ of $`\{0,1,2,3\}`$ in increasing order:

```math
L_I=\alpha_I(\phi)(X_{\mu_1},\ldots,X_{\mu_r}),\qquad
X_\mu=\partial_\mu\phi,\quad |I|=r\in\{1,2,3,4\}.
```

Each $\alpha_I$ is an alternating $r$-form on the field space. There need be no spacetime invariance of its coefficients. The time and spatial indices in $I$ are precisely the preferred directions we want to test.

**Additional access.** At a chosen local background take the quadratic fluctuation operator in the frame of the Levi-Civita connection of $K$ in field space. Use a frame parallel at that point. Read the frozen principal and first-derivative coefficients after forming the linearized equations, including derivatives of background-dependent coefficients. Assume that these coefficients can be isolated from apparatus, boundary and gradient-of-envelope effects. Use the same energy, momentum and phase conventions through the comparison. Section 3 specifies the cost test.

**Conclusion.** Apply that test at backgrounds of derivative rank at most two for each field value. Equivalently one may use the finite set of derivative patterns in Section 4 at each value. Then, up to local total divergences, the Lagrangian is

```math
\boxed{L=\tfrac12 K_{AB}(\phi)\,m^{\mu\nu}\partial_\mu\phi^A\partial_\nu\phi^B
       -U(\phi)+\alpha_{0123}(\phi)(X_0,X_1,X_2,X_3).}
```

Here $m$ is the spacetime form just found. Every term respects its connected Lorentz group. No boost transformation of the unknown interactions was assumed. The last term depends on orientation. A rank-three version of the same test removes even its local force, a stronger conclusion than Lorentz invariance requires. This distinction matters for a theory containing rods, clocks and labels that act on one another.

## 2. How an invisible term enters the measured force

Vary a term $L_I$ with a compactly supported field variation $h$. Integrating the differentiated $h$ by parts gives, up to a divergence,

$$
\delta L_I=(d\alpha_I)(h,X_{\mu_1},\ldots,X_{\mu_r}).
$$

Indeed the terms with two derivatives of the background cancel in pairs by antisymmetry, and the derivatives of the coefficient are exactly the alternating exterior derivative. Linearize again with a fluctuation $\eta$. The first-order part of this force at index $\mu$ is the antisymmetric matrix

```math
B^\mu_{AB}=\sum_{I\ni\mu}(-1)^{\mathrm{pos}(\mu,I)-1}
(d\alpha_I)(e_A,e_B,X_{I\setminus\{\mu\}}).
```

Position is counted from one. Changing the sign convention for all forces reverses the measured orientation consistently. The sigma term contributes no independent first-order matrix in the parallel frame at the chosen point. To see this, take field normal coordinates there, so the first derivatives of $K$ vanish. Its second derivatives contribute at order zero. The potential also contributes only at order zero. This derivation is why the variation must precede freezing.

In these conventions one can represent the frozen principal and first-order terms by the constant-coefficient quadratic Lagrangian

$$
L_2=\tfrac12(\dot\eta^TK\dot\eta-\partial_i\eta^TK\partial_i\eta-\eta^TM\eta)
       +\tfrac12\eta^TB^\mu\partial_\mu\eta.
$$

Here $M$ is any bounded symmetric zero-order term for the test. Lower-order ambiguity in freezing an inhomogeneous equation is harmless for the limit below if it contributes only bounded cost. An uncontrolled term of order wavenumber is not harmless.

## 3. Comparing the two orientations

Take one unit spatial axis $n$ in the reconstructed frame. Write $B^n=\sum_i n_i B^i$. At a fixed time take $\eta=a\cos(r n(x))+b\sin(r n(x))$ and put $`\dot\eta=-u\,\partial_n\eta`$. This velocity minimizes $H_2-uP_n$ over the conjugate momentum for the given spatial pattern, since $\partial H_2/\partial\pi=\dot\eta$ and $P_n=-\pi^T\partial_n\eta$. Equivalently the cost is $-L_2$ at that velocity. Average over one spatial period. Four times the cost is

```math
M_{ab}+r^2(1-u^2)K_{ab}-2r\,a^T(B^n-u B^0)b,
\tag{1}
```

where $M_{ab}=a^TMa+b^TMb$ and similarly for $K_{ab}$. Changing the sign of $b$ changes only the last term. This probes an antisymmetric coefficient that a single real polarization cannot see.

**Test.** At each of $u=1,-1$, require the lower limit of this cost divided by $r$ as $r\to+\infty$ to be nonnegative, for either orientation and all basis pairs $a,b$. The condition would follow from full nonnegative moving cost at each wavenumber up to the boundary, by continuity in $u$ before taking the limit. It suffices to bound the negative part by $o(r)$. Equivalently the signed difference at order $r$ must vanish. Compare both orientations directly if it is undesirable to use a velocity at the boundary as a physical lab.

The quadratic term drops out. Either sign of any nonzero coefficient would give a strictly negative limit for one preparation. Thus $B^n-B^0=B^n+B^0=0$. Three independent spatial axes give all four matrices. In unshifted coordinates the two constraints take the form $V-aU=0$, $V+bU=0$ with positive endpoint magnitudes $a,b$. [Hand.separate](Hand.lean) checks this separation for exact nonnegativity at all signed wavenumbers. The limit version follows directly by division.

At a finite wavenumber and with both costs nonnegative, the bound is only

$$
|a^T(B^n-u B^0)b|\le
\frac{M_{ab}+r^2(1-u^2)K_{ab}}{2r}.
$$

If the leading calibration has residual allowance $\delta K_{ab}$ in place of the factor $(1-u^2)K_{ab}$, the second term grows as $r\delta K_{ab}/2$. Taking shorter waves can make the estimate worse. A velocity interval strictly inside the edge can hide a real violation for every wavelength.

## 4. How much background is needed?

Fix $\phi,\mu,A,B$. Each summand of $B^\mu_{AB}$ is separately linear in a subset of the other three derivative columns. Degree zero comes from a one-form, degree one from a two-form, degree two from a three-form and degree three from the spacetime volume term. The kinetic contribution is already removed by the specified frame.

For arbitrary small values of the three other columns, sample with all off, then one on, then each pair on. Subtraction determines every coefficient through degree two. For example the pair experiment minus both singles plus the zero experiment isolates the bilinear term. Every sample has rank at most two. [Hand.planes](Hand.lean) proves the corresponding multi-affine identity. Using individual field basis vectors times a fixed small amplitude recovers each coefficient. Alternation leaves only distinct field directions other than $A,B$. For $m$ fields and one fixed $(\mu,A,B)$, a sufficient number of scalar readings through degree $k\le3$ is

$$
\sum_{j=0}^k \binom{3}{j}\binom{m-2}{j}.
$$

Use one ordering for the assigned directions. This is a count per component at one field value, excluding repeated measurements and calibration. It does not sample all possible field values. For five fields the counts are 1, 10, 19 and 20. [The integer test](hand.txt) checks the triangular inverse.

Consequently $d\alpha_I=0$ for each $|I|\le3$. Locally a closed form has a potential, for example by contraction along straight lines in a small field coordinate ball. Its pullback in the specified slots is a total divergence. Removing it changes no local equations with fixed boundary conditions. Global topology and boundary effects can retain information lost by this operation.

A three-column sample also isolates $d\alpha_{0123}$. The rank distinction is sharp for at least five fields. Put $`\alpha_{0123}=\phi^5\,d\phi^1\wedge\cdots\wedge d\phi^4`$. Its derivative is a nonzero five-form. The first-order change vanishes on every rank-two background. Three distinct derivative directions can reveal it. Conversely a term $`\alpha_{012}=\phi^4\,d\phi^1\wedge d\phi^2\wedge d\phi^3`$ passes every rank-one test and fails at rank two. It selects the 012 directions. The same construction one degree lower distinguishes ranks zero and one.

## 5. A sign check with a threshold

Take two unit-mass fields with unit leading speed and add $\kappa(\phi^1\dot\phi^2-\phi^2\dot\phi^1)/2$, with $\kappa=1/5$. At rest the two positive frequencies are

$$
\omega_\pm(r)=\sqrt{r^2+1+\kappa^2/4}\pm\kappa/2 .
$$

Both asymptotic slopes are one. The lower frequency falls below $r$ exactly when $r>5$. At $u=1$ the two values of (1) for the coordinate polarizations are $2\pm2r/5$. At $r=6$ one is negative. Yet for $|u|\le0.99$ the quadratic has no negative region even after optimizing the orientation, since $4(1-u^2)>u^2\kappa^2$. [Exact checks](hand.py) reproduce both conclusions.

A time-dependent field rotation can exchange such a coupling for a different time generator. That changes which energy the moving-cost test uses. The term is only operationally identified relative to a physical phase reference and a specified momentum and energy current.

## 6. Scope of the result

The logical gain over imposing a boost law on a scalar action is an explicit family of local wave and cost tests, with a control that passes the leading test but fails the next one. Even a Lorentz-invariant action can have non-passive backgrounds. We make no inference from bounded memory to passivity of all fluctuations. We have not proved that independently adjustable, spatially varying jets admit stationary thermodynamic preparations or that instantaneous frozen coefficients describe a long trip. A material clock, an unknown medium connection or an external drive can supply an extra order-$`r`$ term. Such effects must be measured or excluded. The calculations assume no extra fields carrying away the difference.

The conclusion constrains local scalar dynamics. Selecting $K$, $U$, field content and the response of spacetime itself remains separate. Gauge constraints, fermions and nonlocal actions require additional arguments.

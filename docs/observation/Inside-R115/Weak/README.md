[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Weak/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A local test of the interaction independent of the gravitational law

[R115](../README.md) · [Instrument and error budget](Meter.md) · [Field replay](../../../../papers/observation-2026-12-24/Inside-R115/Weak/drive.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R115/Weak/drive.txt) · [R112 action](../../Inside-R112/Equations/README.md)

**Two integrated quantities identify the coefficient of a specified interaction.** The identity needs neither the expansion equation nor the pressure of the observer. It can also test whether a single coefficient describes several runs. The price is access to local field values and their first derivatives, with their relative units calibrated. A reader restricted to the expansion history has no such data.

## 1. A field identity on a spacetime region

Use signature $(-,+,+,+)$ and scalar components $X^I$. Write

$$
 C^I=d\phi\wedge dZ\wedge dX^I,\quad
 S=-\sum_I C^I_{\mu\nu\rho}C_I^{\mu\nu\rho}/6,\quad
 R=F\sum_I \partial_\mu X^I\partial^\mu X^I,\quad
 T=F\sum_I X^I\partial_\mu X^I\partial^\mu\phi .
$$

Suppose all dependence of the action on these waves is

```math
 I_X=\frac12\int[-R+(\eta+g)S]\,d{\cal V},\qquad
 d{\cal V}=\sqrt{-\det g_{\mu\nu}}\,d^4x .
```

Here $g$ without indices denotes a known change to the interaction introduced by the device. $F$, $g$ and the coefficient $\eta$ are fixed under variation of $X$. The other fields and geometry can evolve. They need not be the same when a different device is attached. A constant $\eta$ is the first hypothesis to test.

Choose a smooth weight $\chi(\phi)$ and vary $X^I$ by $\delta X^I=\chi X^I$. Assume this variation has compact support, or that all boundary terms vanish. A compact spatial section and vanishing weight on the final slice suffice if $X$ itself is zero on the initial slice. Product differentiation gives

$$
 \delta R=2\chi R+2\chi_\phi T,\qquad
 \delta C^I=\chi C^I,\qquad \delta S=2\chi S.
$$

The derivative of the weight in the second identity vanishes because $d\phi\wedge d\phi=0$. On a solution stationarity therefore yields

```math
 \boxed{A_\chi=\eta B_\chi},\qquad
 A_\chi=\int(\chi R+\chi_\phi T-g\chi S)\,d{\cal V},\quad
 B_\chi=\int\chi S\,d{\cal V}.
```

An extra mass term, direct absorption or unmeasured boundary flux changes the equation. For the stated action let $\Pi^\mu_I=\partial \mathcal L_X/\partial(\partial_\mu X^I)$ using the scalar Lagrangian without volume factor. On shell, $`\eta B_\chi-A_\chi=\int_{\partial\Omega}\sum_I\chi X^I\Pi^\mu_I\,d\Sigma_\mu`$. This term cannot be discarded for an arbitrary local box.

If $d\phi$ is timelike, choose its rest frame. Then $S$ is the sum of squared spatial areas spanned by $\nabla Z$ and each $\nabla X^I$, times $-\partial\phi\cdot\partial\phi$. Thus $B_\chi>0$ if the weight is nonnegative and that area is positive over a set of positive spacetime volume inside its support. Fields confined to a common spatial line are blind to this interaction. This condition is local. No Euclidean background on the whole region has been imposed.

## 2. When a single material element can perform the integral

Take $Z=x$ and the paired waves of R112 on a torus. Let $V=abc$, $P=\dot\phi$, $K=\sum\dot u_i^2$, $W=b^{-2}\sum k_i^2u_i^2$. On this family,

$$
 S=P^2W/a^2,\qquad R=F(W-K),\qquad T=-FP\sum_i u_i\dot u_i .
$$

All are homogeneous. Hence the spacetime integrals per initial proper volume equal the proper-time integrals of these local combinations multiplied by $e^s=V/6$. An element knows $e^s$ from the ratio of launch density to current density. We use $A,B$ for these normalized quantities below. For an independent check, multiply

```math
 \frac{d}{dt}(VF\dot u_i)=-V[F-(\eta+g)P^2/a^2]\,(k_i/b)^2u_i
```

by $\chi u_i$, sum and integrate by parts. This gives the same ratio including the sign of the term containing $\dot\chi$. On a general inhomogeneous solution the field identity still holds, but it requires integration over the region and control of flux. A single worldline no longer suffices.

An alternative calibration is possible if a separately readable cyclic field obeys $VF\dot Y=q\ne0$. In the terms $e^s R,e^s T$ the combined factor $e^s F$ may then be measured as $q/(6\dot Y)$ on the homogeneous history. This trades knowledge of $F$ for a known conserved normalization and a velocity measurement. If that normalization is absent and $g=0$, this version by itself recovers a ratio to $q$.

## 3. Recovering a law instead of a constant

Suppose the coupling is an unknown function $\eta(\phi)$. Push the measure $`S\,d{\cal V}`$ on the observed region forward to a calibrated scalar coordinate $x=(\phi-\phi_0)/d$ with $d>0$. With timelike $d\phi$ this gives a positive measure $\nu$. The same variation gives

```math
 A_\chi=\int\chi\,\eta\,d\nu,\qquad B_\chi=\int\chi\,d\nu.
```

These identities use the **actual** fields, including their response to the interaction. They do not hold a field trajectory fixed while changing the equation of motion.

* If two readings with distinct weights yield different ratios after accounting for their errors, a single constant fails under the stated action and calibration assumptions. For $x\in[0,1]$ and $\chi\ge0$, the contrast $A_{x\chi} B_\chi-A_\chi B_{x\chi}$ equals half the integral of $(x-y)(\eta(x)-\eta(y))$ against $`\chi(x)\chi(y)\,d\nu(x)d\nu(y)`$. A strictly increasing law gives a positive result whenever the weighted measure has at least two support points. A strictly decreasing law gives a negative one. A zero contrast alone allows nonmonotone alternatives.
* For a degree at most $m$ polynomial law take weights $x^j\chi$. Collect $m+1$ numerators $a_j$ and $2m+1$ denominators $b_j$. The coefficients solve $a_j=\sum_{l=0}^m b_{j+l}\eta_l$ for $0\le j\le m$. The matrix is positive definite if $`\chi\,d\nu`$ has at least $m+1$ support points. Its quadratic form integrates the square of a polynomial. Extra weights give consistency tests. Use a common trajectory, or separate devices that preserve it. If readout changes the action, include the same known $g$ for every moment on that trajectory.
* With all smooth weights supported inside the observed interval one recovers $\eta$ up to equality $\nu$-almost everywhere, by uniqueness of integration against test functions. Continuous laws are determined on the illuminated interior support. A dark region carries no information by this test.
* A nonlinear alternative with wave Lagrangian $(-R+H(S))/2$ replaces $\eta$ by $H'(S)$. At one value of $\phi$ the reading then combines the sampled values of $S$. A unique $H'$ follows only if those values are controlled, for example a homogeneous monotone scan of $S$ with a known map from $\phi$.

The polynomial result concerns finitely many real integrals. The explicit quantum error budget below is for the constant case only. A poorly conditioned moment matrix can make the higher coefficients unstable.

## 4. Change the action and try to fool the comparison

An unmodeled potential $-m^2\sum_I(X^I)^2/2$ gives

```math
 A_\chi=\eta B_\chi-m^2 L_\chi,\qquad L_\chi=\int\chi \sum_I (X^I)^2\,d{\cal V}.
```

For a single weight an exact answer for the wrong model is possible. Two weights identify both coefficients when the columns $B,L$ are independent. A third checks the resulting prediction. A sufficient condition is that the ratio $S/\sum_I(X^I)^2$ be strictly monotone in $\phi$ on a homogeneous illuminated interval. Apply the previous contrast identity with measure weighted by $\sum_I(X^I)^2$. This is a measured rank condition. If the ratio is constant, all such weights leave a line of indistinguishable parameters in these equations.

More generally, for any finite collection of local action terms and any allowed compact field variations, the integrated variations give a linear system for the coefficients. With the normalization of the conventional kinetic term supplied, uniqueness in these tests is equivalent to full column rank for unconstrained coefficients. Without normalization, rescaling every term leaves stationarity unchanged. Total divergences with no boundary variation also remain invisible. Rank loss is a statement about the chosen tests. It does not prove that all possible experiments would agree.

[The numerical replay](../../../../papers/observation-2026-12-24/Inside-R115/Weak/drive.txt) includes an unseen mass, a varying coupling, unilluminated waves, calibration of the known instrument contribution and independent forward evolution. No experimental data enter these calculations.

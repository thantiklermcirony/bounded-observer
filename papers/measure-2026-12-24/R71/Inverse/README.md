# Can a bounded response recover an unknown geometry?

**R71 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Finite quantum reader](../Signal/Robust.md) · [Classical source](../Source/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Inverse.lean) · [Compiler](Lean-log.txt)

Four fixed hypotheses make a useful test. A more demanding question is what an observer can infer before choosing a curvature. In a specified class of radial field models there is an exact inverse. Even the launch speed and the magnitude of the twist are recoverable. There is also a constructive reason that finitely many response values alone cannot settle the general question.

## 1. Statement and assumptions

Use the classical, leading-trajectory response of the [compensated reader](../Signal/Robust.md). This is a calibrated real integral. A finite quantum observation supplies a distribution with finite precision. No single quantum measurement is assumed to give the entire curve.

Let $u$ be geodesic distance in fixed units on a smooth rotationally symmetric field target with metric $du^2+S(u)^2d\phi^2$. A smooth pole gives $S(0)=0,S'(0)=1,S(u)=u+O(u^3)$. Assume $S>0$ on $`0<u\le U`$. Use the unit conventions of [the reduced action](../Signal/Dynamics.md). A helical velocity with spatial twist $k\ne0$ gives

$$
\ddot u=-k^2e^{2s}S(u)S'(u),\qquad u(0)=0,\quad\dot u(0)=v>0 .
$$

Dots refer to log area time $s$. Take a single outward leg reaching $U$ with positive speed. Let $\rho(u)=ds/du$, $s(0)=0$. The available ideal record is

```math
P(y)=16y^4(1-y^2)^2,\quad
J(R)=\int_0^R P(u/R)\rho(u)du,\qquad
C(R)=\tfrac12J(R)-J(R/2),\quad 0<R\le U .
```

The instrument is zero beyond each response radius. The data require a common launch, radial scale, area clock, spatial convention and known response shape. They could be approached by a family of compatible probes or replicated preparations. Total load and calibration of arbitrarily many probes are outside this theorem.

**Theorem.** The exact curve $C$ determines $v$, $|k|$ and $S$ on the probed interval. It therefore determines the intrinsic Gaussian curvature there. It leaves the twist sign free. Other field content and equations of motion could change the conclusion.

## 2. Recover a travel-time density

A constant $\rho$ contributes zero. To recover the missing offset we will need the dynamics. First write $d(u)=\rho(u)-\rho(u/2)$ and $A_j(R)=\int_0^R u^j d(u)du$. Changing variables in the second reading gives

$$
L(z)=\frac{z^4}8 C(\sqrt z)
=z^2 A_4(\sqrt z)-2z A_6(\sqrt z)+A_8(\sqrt z).
$$

The boundary terms cancel in the first two differentiations. In fact $L'=2z A_4-2 A_6$, $L''=2 A_4$ and $L'''(u^2)=u^3 d(u)$. Thus the density difference is observable on the open interval. Continuity at zero and telescoping give
$$
\rho(u)-\rho(0)=\sum_{j=0}^\infty d(u/2^j).
$$

This is a uniqueness result even without a convergence rate. Differentiating noisy data three times can be unstable.

## 3. The term that fixes the missing offset

The equation of motion yields
$$
\rho'=k^2 e^{2s} S S'\rho^3,\qquad s'=\rho .
$$

Writing $\rho=\rho_0+\rho_2 u^2+\rho_3 u^3+O(u^4)$ gives
$$
\rho_2=k^2\rho_0^3/2,\qquad \rho_3=2 k^2\rho_0^4/3,\qquad
\rho_0=3\rho_3/(4\rho_2).
$$

The second and third coefficients are available from the recovered density difference. Equivalently the coefficient of $R^{j+1}$ in $C$ equals $(1/2-2^{-j-1})m_j\rho_j$, where $m_j=\int_0^1 P(y)y^jdy=128/[(j+5)(j+7)(j+9)]$. Therefore $v=1/\rho_0$ and $k^2=2\rho_2/\rho_0^3$. The cubic term in $\rho$ depends on the area factor $e^{2s}$. A different time law changes this calibration. At zero twist both coefficients vanish and the inference fails.

Finally

```math
s(u)=\int_0^u\rho(z)dz,\qquad
S(u)^2=\frac2{k^2}\int_0^u e^{-2s(z)}\frac{\rho'(z)}{\rho(z)^3}\,dz .
```

Use the positive square root away from the pole. For data from the class this recovers the input. An inadmissible sign, singular center, or disagreement with an independently known twist can refute the model assumptions.

## 4. The UHL test

The radial and angular Christoffel symbols are $\Gamma^u_{\phi\phi}=-SS'$ and $\Gamma^\phi_{u\phi}=S'/S$. Thus the Gaussian curvature in radial units is $K=-S''/S$. On a connected interval from the pole with $S'>0$ put $B=S/S'$. The measured function obeys

$$
B'=1+K(u)B^2.
$$

Consequently the following conditions are equivalent in those fixed units.

1. The reconstructed ratio satisfies $B(u+w)=(B(u)+B(w))/(1+B(u)B(w))$ whenever the radii and sum lie in the interval.
2. The reconstructed curvature is identically $-1$.
3. The angular scale is $S(u)=\sinh u$.

Differentiate condition 1 at $w=0$, using $B(0)=0$ and $B'(0)=1$. Then $B'=1-B^2$. Since $B>0$ away from zero we obtain $K=-1$. This gives $S''=S$ with the pole data and hence condition 3. Conversely $B=\tanh u$ gives condition 1 by addition. Flat space gives $B=u$ and ordinary addition. Positive unit curvature gives $B=\tan u$ and the opposite denominator sign before the equator.

Here the ratio is **computed from the recovered angular scale**. Directly declaring a bounded variable to be $\tanh u$ would guarantee the addition rule for any geometry. This distinction is essential to the test. Near a smooth pole $B=u+K(0)u^3/3+O(u^4)$. The leading linear result is shared by all three cases.

The theorem identifies the geometry of the field's values in the assumed model, not the spatial curvature of our universe. The radial calibration, the spatial twist law, the areal time factor and the physical interpretation of the measured bit all carry information.

## 5. A finite-data obstruction

Fix any finite set of positive radii below or equal to $U$. Choose an open interval strictly inside $(0,U)$ avoiding those radii and their halves. In that interval take a nonzero smooth compact bump $b$ and perturb $\rho$ by $\epsilon b^{(9)}$. All moments of the perturbation through order eight vanish by integration by parts. For each probed endpoint either none of the support is included or the entire support is included. In the latter case the kernel is a polynomial of degree eight in $u$. Thus **every recorded $C$ and $J$ remains exactly unchanged**, as does the arrival time at each endpoint. The two curves also agree to all orders near zero.

For a baseline such as the hyperbolic solution on a short outward leg, $\rho,\rho'>0$ on the chosen compact support. Take $\epsilon$ small enough to preserve positivity and monotonicity there. Reconstruct the metric using section 3 with the original speed and twist. The pole is unchanged. The new $S$ stays positive away from it, is smooth, and yields exactly the perturbed density by substitution. It must differ somewhere because the forward initial value problem for a fixed smooth metric is unique. This gives infinitely many alternatives in the unrestricted smooth class. The construction need not preserve additional observables such as the entire continuous metric response or finite-mass quantum corrections.

The [numerical study](results.txt) also uses a target with variable curvature. It fits a smooth representation of the integrated response, differentiates it, sums the resulting density differences and infers the metric without a constant-curvature fit. The calculation uses known synthetic data and a high-precision origin calibration. The finite reconstruction is an illustration. It has no uniqueness guarantee from its finite grid. The exact polynomial check illustrates the moment cancellation mechanism separately.

## 6. Exactly what Lean proves

The [formal development](Inverse.lean) defines the compensated measurement as the actual integral against the polynomial response. The main hypotheses are grouped in `ClockLeg`. They include the second-order physical motion along the leg, a regular pole, positive continuous travel-time density, its inverse relation with the trajectory and nonzero spatial twist.

- `measuredTransform` connects the two integrals to the moment formula and `thirdDerivative` establishes the inversion step.
- `launchFromMotion` and `integratedRadius` derive the origin derivatives and integrated metric scale.
- `clockLegInverse` proves equality of launch speed, density, squared twist and angular scale from equality of the measured response at every positive radius.
- `readingToHyperbolic` transfers that result to a second candidate and proves its second angular-scale derivative equals the scale on the interior, given the ratio identity and composition rule for the first reconstruction, normalized at the pole with nonzero slope and positive scale where used.

These are uniqueness and implication statements. They assume admissible realizations exist. They do not infer the composition law from the mere existence of a bounded measurement. The solution of the final linear differential equation, the finite-data counterexample and the physical interpretation are written arguments. [One-sided rigidity](../Rigidity/README.md) gives a separate condition under which fewer measurements suffice.

[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Let the other matter tell time

**Daniel John Murray · Bounded Observer R132 · 25 December 2026 · Conditional mathematical result**

[Lean](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean) · [Axiom reports](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation-log.txt) · [Replay](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/check.py) · [Synthetic results](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/check.txt)

Radiation supplies the same addition at every scale of a homogeneous cell. How large a fraction it adds depends on what else gravitates there. That distinction is enough to defeat a one-clock test. A second clock can recover the missing information.

**Four settings suffice to reject a logarithmic response in a synthetic two-fluid example.** The zero of the radiation charge, relative clock calibration and spatial weighting can all be unknown. With readings along the route, six settings also suffice in a second example allowing unknown curvature and vacuum coefficients. These claims concern classical trajectories under specified constraints. Neither experiment has been performed.

## Why radiation nearly works

Let the volume be $a^3$ with $a>0$. In proper lapse the integrated energy is $a^3\rho$. Multiply the constraint by $a$ and write $U=a^4\rho$ for this source contribution. For a conserved component, $`d(a^3\rho)=-p\,d(a^3)`$ gives

$$
\frac{dU}{d\log a}=a^4(\rho-3p).
$$

With $p=w\rho$ and constant $w$ this yields $J a^{1-3w}$. Radiation adds a constant $q$, dust adds $D a$, and vacuum energy adds a multiple of $a^4$. The proper-lapse gravitational curvature potential proportional to $a$ contributes a signed multiple of $a^2$ after rescaling. The radiation and dust constraint and both Hamiltonian clock rates have a direct precedent in [Pinto-Neto, Santini and Falciano, equations 18–24](https://arxiv.org/pdf/gr-qc/0505109#page=7).

In R131 the bias must be uniform **after division by the positive starting background** wherever the test load acts. A uniform radiation increment $\delta>0$ gives precisely $\delta/U(a)$. The ratio is constant exactly when the full background is constant there. For fluids alone on a connected interval this requires zero *total* trace $\rho-3p$ throughout. With curvature or other potentials one must also include their derivatives. A lapse change multiplies both contributions equally and leaves their ratio unchanged. Independent prepare-and-reset access to the radiation charge is an additional assumption.

A checkable tolerance follows. If $L\le U\le H$ with $`0<L\le H`$, the best constant gain for the two extremes is the midpoint of $\delta/H$ and $\delta/L$. The worst fractional error relative to that midpoint is $(H-L)/(H+L)$. For fluids alone, the oscillation of $\log U$ is bounded by the integral of $|1-3p/\rho|$ against $d\log a$ along the interval. This yields an independent upper bound on the error by applying $\tanh$ to half the integral. Inferring that bound from the very echo being tested would undermine the calibration.

## A conserved hidden source can fake all six times

Use two separately adjustable radiation contributions, with total increment $s=n+j/3$, $n=0,1,2$ and $j=0$ or $n+1$. Both enter uniformly. For unit starting radiation and unit total weight the square-root phase gives times $(1+s)^{-1/2}$. Consider a logarithmic phase with local derivative $\kappa(a)/(1+s+a)$ where the extra $a$ comes from a unit conserved dust charge. The kinetic weighting $\kappa$ is free and fixed across runs.

Set $t_i=(1+a_i)^{-1}$ to the six numbers $0.017,0.146,0.371,0.629,0.854,0.983$. Choose route weights $w_i/t_i$ at those scales. The time is

$$
\sum_i\frac{w_i}{1+s t_i}.
$$

The replay inverts the rational six-by-six matrix, verifies the inverse exactly and encloses the solution for the six square-root targets using integer square roots. All weights exceed $0.15$. Thus **all six absolute times agree exactly**, with R131 savings ratio between 1.93185165 and 1.93185166. This is an instance of the R131 design with uniform test load. It does not reproduce the particular tapered wave apparatus. The logarithmic model violates R131's normalized bias condition.

Even smooth positive weights suffice. On a fixed interval containing the six scales in its interior replace each point mass by a smooth nonnegative unit-area bump times its coefficient. Add a small positive constant background. As bump widths and background approach zero, the linear system for the coefficients approaches the invertible system above. By continuity all six coefficients solving the adjusted equations remain positive. This construction allows a free kinetic profile and uses a classical time functional. A specified gravitational kinetic term or bounds on its variation can exclude such profiles.

## The response identity

Take canonical pairs $(a,p_a)$ and $(T_i,J_i)$ and the constraint

$$
C=U(a,J)-K(a,p_a),\qquad U=\sum_i J_i f_i(a)>0.
$$

The charges are conserved on each run. Use fixed scale endpoints on an expanding branch with $K_p<0$. Write $K(a,-\pi(a,U))=U$ and $G=\partial_U\pi=-1/K_p>0$. Hamilton's equations for multiplier $n$ give $\dot T_i=n f_i$ and $\dot a=-nK_p$. Hence a clock increment is $`T_i=\int f_i G\,da`$. From here $T_i$ denotes the accumulated increment. A common lapse cancels. A clock and its charge may be rescaled inversely without changing their product. Arbitrary clock redefinitions, charge-dependent kinetics, moving endpoints and unaccounted delays need separate tests.

For $K=p_a^2/(4P)$ with $P$ fixed one obtains $`G=\sqrt P\,U^{-1/2}`$. A logarithmic phase gives $G=\kappa(a)/U$. One competing kinetic model on the chosen branch is $`K=U_*\exp(-p_a/\kappa(a))`$ with $`0<U_*<\min U`$. This is a mathematical rival without an established gravitational interpretation. More generally assume $G=\kappa(a)U^{-r}$ with $\kappa>0$ independent of charges. Take $q$ to be one charge, with clock $R$ and positive profile $f_R$. Form

```math
W=\sum_i J_iT_i=\int U G\,da,\qquad
\frac{dW}{dq}=\int f_R(G+UG_U)\,da=(1-r)R.
```

The proof uses differentiation on a compact route with continuous profiles and $U$ bounded away from zero over the control range. Thus

```math
W(q_1)-W(q_0)=(1-r)\int_{q_0}^{q_1} R(q)\,dq .
```

The log law forces the weighted sum to stay constant. The square-root law makes its increase exactly half the area under the radiation-time curve. Even an unknown nonuniform $f_R$ works if the control and its clock are conjugate and the other assumptions hold. The same argument works for differentiable source energies homogeneous of degree one in the charges, by Euler's identity with $f_i=\partial_{J_i}U$. Convexity of $R$ used below requires additional conditions.

For a general smooth response the extracted exponent is the weighted mean of $-UG_U/G$ with weight $`f_R G\,da\,dq`$. If the same constant is recovered on every arbitrarily small route and charge interval, continuity and positive weight force that elasticity pointwise. Integration in $U$ then gives the power law on each connected sampled range. Finite agreements alone allow varying elasticity.

**Missing-source bound.** If a charge-independent term $b(a)$ is omitted from $W$, the observed integrand becomes $(U-b)G$. For a power law the apparent exponent becomes $r_{\rm app}=r(1-\langle b/U\rangle)$ with the same weights. If $0\le b/U\le h<1$ and $r\ge0$, then $r_{\rm app}\le r\le r_{\rm app}/(1-h)$. A logarithmic response faking one half by this mechanism needs half of the weighted background missing. Signed curvature requires separate treatment. A fixed term such as $P G_{\rm cell}(a)$ in a cell constraint cannot simply be called a clock. Varying a parameter that also changes the kinetics spoils the argument.

## Four settings remove two unknown calibrations

Write $q=x+z$ where $x$ is the controlled increase in charge units and $z$ its unknown baseline. Let $Y$ be the measured companion time with unknown fixed gain. For two sources $W=(x+z)R+mY$ with constant $m$. Overall time and charge units can be absorbed into this equation. At four increasing settings define three-component rows of adjacent differences

```math
A=\Delta(xR),\quad B=\Delta R,\quad C=\Delta Y,\quad
I_i=\int_{x_i}^{x_{i+1}}R(x)\,dx.
```

Since $A+zB+mC=(1-r)I$, multilinearity gives

$$
\det(A,B,C)=(1-r)\det(I,B,C).
$$

A nonzero left determinant excludes the log law with **only the four endpoint pairs**. If the right determinant factor excludes zero, division estimates $r$. Proportional clock traces give zero determinants and the test is inconclusive. Unknown additive delays in the measured increments would add columns and must be controlled.

For a synthetic example take $U=1+x+a$, $1\le a\le4$, $G=U^{-1/2}$ and $Y$ half the dust time. With $q=1+x$ the generator gives

$$
R=2[\sqrt{q+4}-\sqrt{q+1}],\quad
W=\tfrac23[(q+4)^{3/2}-(q+1)^{3/2}],\quad
Y=(W-qR)/2.
$$

At $x=0,3,15,63$, each increment may be displaced by $10^{-5}$ and reported with a further radius $10^{-5}$. The determinant lies in $[0.10430948,0.10790666]$. For linear sources and $r>0$, direct differentiation gives $`R''=r(r+1)\int f_R^3\kappa U^{-r-2}\,da>0`$`. Composite midpoint and trapezoidal sums therefore bracket the area. With four panels per interval, 25 radiation readings and four companion readings give **`$`0.47854<r<0.52279`$**. The replay also solves for the two nuisance constants. High precision on $r$ can coexist with weak calibration of those constants.

## Let curvature and vacuum energy vary between candidate explanations

Now assume the standard radiation and dust profiles $1,a$ with fixed positive clock gains. Along the route $v=dY/dR$ is proportional to $a$. Define $`M_j=\int v^j\,dR`$, so $M_0=R$ and $M_1=Y$. With curvature and vacuum contributions the weighted integral is

$$
W=(x+z)R+mY+kM_2+lM_4 .
$$

The four nuisance coefficients absorb fixed units and signs. This follows by integrating the total source against $dR$ and needs no conjugate curvature meter. Under the log law, for **six** settings the five-row determinant with rows $\Delta(xR),\Delta R,\Delta Y,\Delta M_2,\Delta M_4$ must vanish. The signs and sizes of $k,l$ are unrestricted subject to positive total source. The model still specifies the allowed shapes and a common route across runs.

### Finite readout bound

The second synthetic generator uses $a\in[0.1,16]$, $q=1+x$, $x=0,1,3,8,20,60$, $G=(q+a)^{-1/2}$ and $v=a$. Its own curvature and vacuum coefficients vanish. Put $t=\sqrt{q+a}$ with endpoints $u,b$. Then $`dR=2\,dt`$ and the true moments are integrals of $2(t^2-q)^j$, evaluated exactly up to square-root enclosures. Use $N$ equal steps $h=(b-u)/N$ in $t$ plus one guard step on each side. Each segment supplies both clock increments with absolute error at most $e=10^{-10}$ each.

Here is why the replay can bound every compatible competitor without enumerating segments. Its two increments differ from the generating increments by at most $2e$ each. With $`A_*=(b+h)^2-q`$, each segment ratio therefore differs from the generating mean by at most $`\eta=e(1+A_*)/(h-e)`$. On an increasing route the instantaneous ratio is bracketed by the preceding and following segment means. The generating means on those two segments differ by at most $4h(b+h)$ by integrating the quadratic. Consequently any compatible ratio has range width at most $s=4h(b+h)+2\eta$ on each interior segment and lies in $[0,H]$ with $`H=A_*+\eta`$.

For $j=2,4$ the difference between the mean power and the power of the mean is between zero and $j(j-1)H^{j-2}s^2/8$ by Taylor's bound and variance at most $s^2/4$. Both systems have a nonnegative remainder in that same interval. Comparing the means and segment durations therefore bounds the absolute moment difference by

$$
2NeH^j+(R+2Ne)\left[jH^{j-1}\eta+j(j-1)H^{j-2}s^2/8\right].
$$

For $R,Y$ use $2Ne$ directly. The replay evaluates the determinant at the box center, groups linear deviations by cofactors and bounds all higher products by absolute values. At **4,096 segments per route** it gives $[96.32468056,311.76387211]$, excluding zero across that family. At 1,024 and 16,384 segments this enclosure contains zero. Subdivision improves moment resolution while fixed absolute errors accumulate and the segment ratios become less reliable. These counts are design bounds for a synthetic generator. Actual traces would require direct bounds from measured neighboring ratios and uncertainties.

## Independent checks and limits

1. Establish the separately conserved charges, the clock gains' stability, the endpoint landmarks and absent hidden sources independently. Check that the local dust-to-radiation rate tracks scale up to one common factor. A simulation that implements the formula by construction only checks the analysis.
2. Record both clocks on the same traversals. Randomize the charge order, repeat baseline runs and retain drift, cross-talk and timing errors. Fit the constants on one set of intervals and predict held-out intervals, including a changed companion charge with known relative scaling. A varying exponent or failed prediction tests the joint assumptions.
3. A laboratory analogue with two independent phase readouts could test the response identity if its generator and readout errors were separately established. Astronomical observations of a single expansion history do not supply independently reset radiation charges. Finite quantum clocks, wave packets and backreaction need their own comparison with these classical times. The R131 packet calculation does not automatically cover this experiment.

[The 12 Lean statements](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean) check lapse cancellation, trace algebra, the uniformity criterion, clock weighting, the derivative including a hidden term, a finite route sum, the interval fundamental theorem step, hidden-source bounds and two calibration eliminations. The continuum route argument, synthetic construction, five-row extension and measurement bounds are given above. Run **python check.py** with the standard library to reproduce [the transcript](../../../../papers/signal-2026-12-25/Inside-R132/Radiation/check.txt).

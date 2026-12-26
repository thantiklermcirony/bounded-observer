# One comparison in three independent readings

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Allowed rates](Band.md) · [Equal charges](Pair.md) · [Signal experiment](Radar.md) · [Formal identities](Radar.lean)

When two devices disagree we normally want to know which one was calibrated incorrectly. In this example both can agree at rest and disagree in motion because their own construction depends differently on the underlying waves. Here is how to distinguish the effects in the model.

## 1 · A prediction at one velocity with no large-charge limit

Use the independent phase system, with both charges positive. At a minimizing pair from [Pair](Pair.md), each component has a real positive profile after removing its own phase ramp and one constant angle. Indeed the modulus with its prescribed ramp also minimizes and thus satisfies the elliptic profile equation. The positive-mass Green kernel for $-H_i:D^2+2$ is strictly positive by transforming to the usual three-dimensional kernel. The equation with this operator on the left has a nonnegative, nonzero right side, since $2-(1-\omega_i^2/\tau_i^2)+2\gamma f_i>0$. The modulus is therefore positive everywhere. Local regularity follows by the constant elliptic equation and smooth force, beginning with $H^2$ from an $L^2$ source. Equality in the gradient bound then implies zero gradient of the remaining phase. The same reasoning applies to [Band](Band.md) minimizers, since one can reset each component to the optimal ramp at its own given mass and charge without changing the weighted constraint.

At site label $\xi$ write the position as $X=X_0+bt+B\xi$. Let the time unit read $a t$, with a possible site offset. Divide the unwrapped phase by its measured angular rate $\omega_i/a$ in those units. From the ramp identity, the result at the same event is

```math
 T_i=a t-p_i^T\xi+\text{constant}_i,\qquad
 p_i=aB^TG_i^{-1}(b-\alpha_i)/\tau_i^2 .
```

Subtract the two values locally and then compare that difference across sites. All phase origins and offsets cancel. On an edge with displacement label $\xi$ the result is exactly

$$
 \boxed{\Delta(T_2-T_1)=D^T\xi
 =\frac{(d_1^+-d_1^-)-(d_2^+-d_2^-)}2 .} \tag{1}
$$

The right side comes from the [timing experiment](Radar.md), using pulses in opposite directions. The left comes from a spatial variation of the rotating profiles, without a timing pulse in the trial itself. This is a **finite-charge identity**. It uses measurements on the same coherent pair, a common orientation convention per field at all stations and enough intermediate samples or a short enough baseline to resolve spatial winding. Different local choices of phase zero would spoil this test. It does not require synchronizing clocks at different sites.

## 2 · Change the motion

Put $C=\tau_2^2/\tau_1^2$. In the reciprocal coordinates of [Radar §3](Radar.md) a change of velocity to $V$ gives

$$
 \frac{C'}C=
 \frac{(1+D^T V)^2-V^TR_2 V}{1-V^T R_1 V}
 =\left(\frac{J'}J\right)^{1/4},\qquad J=\det R_1/\det R_2.
$$

Consequently the derivative of $\log\sqrt{C'}$ with respect to $V$ at zero is exactly the vector $D$ in (1). A spatial comparison of phases predicts the first change of the **centre** of allowed log rate ratios. A zero first derivative can hide curvature. The two round-trip matrices supply that curvature. Finally, fixed charges predict an individual limiting rate ratio by [Pair §5](Pair.md). That preparation removes the need to exhaustively locate the two edges of the band. A third laboratory can supply a held-out test using the first network's prediction of motion. These are comparisons within a family of proposed laws, without physical measurements yet.

## 3 · Exactly what would force one geometry?

Within the specified independent phase model, each of the following statements implies the other two.

1. The two principal propagation forms coincide in the common normalization.
2. The allowable phase-ratio interval is unchanged with motion in the common interior.
3. At a fixed positive charge ratio, the large-charge limiting rate ratio of minimum-cost pairs is unchanged with motion in that interior.

The forward direction follows by substitution. For the converse use injectivity in [Pair §5](Pair.md) or the geometric mean in [Band](Band.md). Constancy of $C$ on an open set is sufficient. In exact measurements, nine changes from one reference motion suffice by [Radar §3](Radar.md) and [the formal polynomial calculation](Radar.lean).

There is a sharp count if **only the scalar comparisons of $C'/C$** are available. The difference of the numerator and denominator above is a linear plus quadratic polynomial in three variables with nine coefficients and zero constant. Fewer than nine fixed tests always leave a nonzero kernel. Start at $R_1=I,D=0,R_2=I$. For an invisible polynomial $L^TV+V^T A V$ take $D=\epsilon L/2$ and $R_2=I+DD^T-\epsilon A$. Small enough nonzero $\epsilon$ preserves positivity and interiority at each fixed tested velocity. These are genuine wave forms. In the first lab coordinates complete the spatial square in $(dt+D^Tdx)^2-dx^TR_2 dx$ using $R_2-DD^T>0$, then normalize the maximum at $dt=1$ to one. At rest the ratio is normalized to one in the prediction independently of that rescaling. Thus eight such scalar tests cannot force agreement. A protocol with additional directional data can do better.

The same argument gives a noise test. Write $P(V)=L^TV+V^TAV$. If each of the nine values of $P$ has absolute error at most $\eta$ at step $h$, then the inferred linear coefficients have error at most $\eta/h$, the diagonal coefficients at most $\eta/h^2$ and the off-diagonals at most $3\eta/(2h^2)$ by differencing the two positive axes from their sum setting. The errors in velocities, denominators and observables must first be propagated into $\eta$. Finite precision constrains differences, with exact equality still undecided.

## 4 · A quantitative comparison

For the two untilted speeds one and two use $\rho=(4-b^2)/(1-b^2)$, the repeated relative eigenvalue of the inferred matrices. Then $C=\rho/4$, $J=\rho^4/4$. The same transit data lead to two distinct tests, conditional on the interaction.

- **Independent phases.** At $\gamma=1/4$ a matched pair exists exactly for $\rho<8$, equivalently $J<1024$. It requires no assumption that a given pair has already matched. At $b=0.8$, $C=7/3$ and $J\simeq1897.09$. In this case [the charge calculation](test.txt) predicts $`Z_*=1.61018`$ for equal charges. The [exact bounds](bounds.py) put the ratio strictly between $1.46$ and $1.78$ for charges $10^{10}$ each. In contrast, rest gives a limiting ratio of one and a finite interval inside $(0.91,1.10)$ at those charges.
- **Exchanging phases.** At $\ell=1$ a single joint phase is possible at every fixed $b<1$ with sufficient charge. By [Limit](Limit.md), for $\rho\ge300000001$ the minimum charge for these minimizers lies between $10^{-15}$ and $2\cdot256^3$ times $\gamma^{-3/2}(\rho-1)^3/27$. The bounds fix the exponent but are far apart. No useful numerical threshold for ordinary speeds follows from this asymptotic estimate. [Beats](Beats.md) gives a separate failure of a single metric rate law in the large-charge limit.

All charge and time values are dimensionless model quantities. Changing $\ell$ changes the law. It is possible to distinguish the two regimes within the specified family by the presence of off-diagonal coupling in the linearized field equation.

The proposed equivalence isolates the extra physical assertion that still needs a reason. The ability to prepare a moving bound state does not require its internal comparisons to be invariant under changes of motion. Only with that invariance or another sufficient condition can these two signal geometries be forced to agree.

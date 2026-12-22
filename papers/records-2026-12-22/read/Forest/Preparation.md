[All studies](../../ORDER.md) · [Original source](../../collection/Forest/Preparation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can local physics prepare the shared record?

[Guide](README.md) · [Causal theorem](Domain.md) · [Calculation](../../collection/Forest/prepare.py) · [Numbers](../../collection/Forest/prepare.txt) · [Conditional implications](../../collection/Forest/Prepare.lean)

One way to exclude the highly organized hidden spectra is to require that the initial randomness itself was made locally. **The simplest version also excludes the original Early law.** Here is a quantitative form of that obstruction. It is a version of the cosmological horizon problem, a longstanding subject in cosmology. See [Guth, 1981](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.23.347). The numerical factor below is specific to the adopted background, preparation epoch and separation.

## A sufficient restriction, and why it fails here

Suppose every seed at a position is a function only of innovations in a ball of radius $r$ about that position. Suppose disjoint input regions carry independent randomness, with no common latent input. Two outputs at separation larger than $2r$ then have zero covariance. If two isotropic laws both satisfy this range restriction and the complete covariance is known through separation $2r$, then its extension is unique. Beyond that distance it is zero.

This conclusion presupposes exact knowledge of the local law. A single sky gives samples, not exact knowledge. The [Lean file](../../collection/Forest/Prepare.lean) proves the ball separation, consequence of zero covariance for disjoint balls, uniqueness of the extension given the range, and a scalar comparison. Independence of the innovations and locality of the seed map remain physical assumptions.

Use [the same initial potential](Domain.md) with $Y=10^6$. The accessible diameter today is 0.060862 radians. Consider two points separated by **0.05 radians** on the initial sphere, within the diameter. The Early covariance there must be positive. To see this without trusting a sum of very many nearly cancelling terms, use the following three bounds.

1. For $3\le j\le20$, $Z_j(0.05)\ge5/6$ by the first two terms of the sine series on $[0,1]$. Also $A_j/A_3\ge0.9(3/j)$. Indeed $b_j/b_3<8$, $8^{-1/25}>0.91$, $1-n_s<1/25$ and the potential factor relative to the shell at $j=3$ exceeds 0.999 because $J>4\cdot10^5$. Their contribution exceeds $4.71 A_3$.
2. For $21\le j\le62$ the numerator sine is positive.
3. For $j\ge63$, $A_j/A_3\le3/j$ and $|Z_j|\le1/(j\sin(0.05))$. The absolute tail is at most $3 A_3/(62\cdot0.049)<0.99 A_3$.

Thus $C_P(0.05)>3.7 A_3$. Direct summation through 150,000 gives about $7.19964 A_3$ with omitted magnitude below $0.00041 A_3$. The sign proof also works for the curvature-seed spectrum with the potential factor omitted throughout. The two changes of [Domain](Domain.md) and [Bands](Bands.md) leave this covariance unchanged.

Now require the preparation radius in comoving rulers to satisfy
$$
 r\ge\frac{0.05}{2\sqrt w}=79.05694\ldots .
$$
This is a necessary range for **independent** local inputs to generate that nonzero covariance. It is not a fitted correlation length. For access today, even a lower sum of the decreasing post-seed integrand from 1 to 1,000 in steps of 0.125 gives more than 92 rulers.

Extrapolate the specified expansion **backwards beyond the starting slice** with the same coefficients and light-speed limit. Even granting all the earlier time in that extrapolation, the greatest one-way propagation radius obeys
$$
 r_{\rm pre}=\int_Y^\infty\frac{dy}{\sqrt{A+C y^3+R y^4}}
 \le\frac{1}{Y\sqrt R}=0.00313714476\ldots .
$$
The necessary radius is **more than 25,000 times this upper bound**. This rules out the conjunction of that past extrapolation, local finite propagation, disjoint independent innovations, and these seed statistics. It is a contradiction inside a specified recipe for preparing the model. It is not a measured speed, a discrepancy between DESI and the universe, or evidence that observation causes structure.

## The next decision for the theory

A previous epoch with a longer conformal past, correlated initial data, common constraints or a different preparation are all logically possible. An elliptic constraint or a shared random parameter could violate the independent-input premise. A latent source need not involve communication after the starting slice. Nothing in this argument selects one escape, and an extended past alone does not derive the spectrum.

The next useful derivation must do two things together. It must account for the accessible long-distance correlation and it must limit the independent freedom to tune the remote correlations. A condition that simply prohibits both candidate inputs would not solve either problem. This is why a preparation law matters to the larger Bounded Observer programme.

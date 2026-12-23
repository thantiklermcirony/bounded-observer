# Can separated clocks select a law of expansion?

**R56 · A conditional converse and a failure at third order**  
[Programme](../README.md) · [Two readings, one replacement](Pooling.md) · [Two-region demonstration](index.html) · [Exact checks](check.py) · [Results](results.txt) · [Lean](Selection.lean)

Imagine two regions that cannot exchange signals during a short test. Change the material energy in one region while a clock in the other compares two internal states. If the proposed instantaneous energy rule changes the remote comparison, it needs a compensating term, a physical communication channel, or a reason those preparations are unavailable.

There are two distinct results here.

1. **The law of the homogeneous clock can be reconstructed from an independent law for spatial variations.** One scaling assumption on that spatial response gives a square root. Removing it recovers a family of alternatives.
2. **Putting the exact square root on top of a second-order spatial calculation fails the same test at the next order.** For a specified class of instantaneous contacts we can solve for the unique compensation at every order.

Neither argument needs a spatial dimension, distance formula or flat metric. They need a way of comparing disjoint material regions, their normalized weights, independent preparations and the stated exclusions of instantaneous channels. The worked [quantum recorder](../Branch.md) additionally assumes a particular expanding flat geometry and a quantum Hamiltonian.

## 1. Calibrating the mean by a local experiment

Use a probability measure on regions and denote averages by brackets. Hold a background value of the log scale $y$ fixed. Let $E$ denote a change in homogeneous energy density in units with density measured as squared rate. Write $F(E)$ for the generator per reference volume in $y$ and define $F'(E)=1/h(E)>0$. The derivative is the time a small energy splitting measures per unit log expansion. Fix $F(0)=0$, $h(0)=h_0>0$ for convenience. Assume a twice continuously differentiable response on an interval containing zero.

At this background, add two independent material perturbations $uA,vB$ of disjoint support and nonzero means. Write $R=uA+vB$. Suppose that through second order the instantaneous terms include
$$
 F(E+\langle R\rangle) - \tfrac12 C(E)\langle(R-\langle R\rangle)^2\rangle.
$$
Other terms must have zero mixed derivative on these separated tests. For example, local gradient products vanish on smoothly separated supports. A retarded wave cannot contribute before arrival. An unobserved instantaneous constraint term would change this argument. One can operationally vary the first source and compare the phase between two settings of the second. Arbitrarily small changes avoid phase wrapping.

Since $\langle AB\rangle=0$, the mixed derivative is
$$
 \big(F''(E)+C(E)\big)\langle A\rangle\langle B\rangle.
$$
Its vanishing fixes $F''(E)=-C(E)$. With no scaling assumption, the result already determines a measurable function from another,

```math
 \frac1{h(E)}=\frac1{h_0}-\int_0^E C(s)\,ds .
```

This test requires comparable experiments on a family of backgrounds. One value of $C$ at today's background fixes one second derivative only.

## 2. Exactly which assumption selects the square root?

Suppose the same physical coefficient governs all these backgrounds and the only rate scale available to the spatial susceptibility is $h$. In these units $F$ has the dimensions of rate and $C$ has dimensions of inverse rate cubed. The substantive assumption is that $2h^3 C$ is constant, denoted $\kappa$. Units alone cannot imply this if other scales or dimensionless background parameters are available. In the [worked scalar model](../Base/Stress/README.md), the mean-free quadratic material contact in background proper time is $-\langle R_\perp^2\rangle/(4h^2)$ per volume. Conversion to $y$ divides by $h$, giving precisely $\kappa=1$. That example uses Einstein–fluid theory. Using its coefficient to recover the same homogeneous law is a consistency test, not independent evidence for gravity.

The derivative of $h$ is $-h^2F''$. Hence
$$
 (h^2)'=2h^3 C=\kappa,\qquad
 h(E)^2=h_0^2+\kappa E,\qquad
 \kappa F(E)=2(h(E)-h_0).
$$
For $\kappa=0$ one has the affine law $F(E)=E/h_0$. For other values use the positive root on its interval. The expanding sign, normalization and value of the coupling remain inputs. If $|2h^3C-\kappa|\le\delta$, the error in $h^2$ is at most $\delta |E|$. If the mixed residual has magnitude at most $\epsilon$ after division by the product of the means and $h\le H$, add $2H^3\epsilon |E|$ to that bound.

**Countermodel.** Choose $h^2=h_0^2+\kappa E+\beta E^2>0$ and $`F(E)=\int_0^E 1/h(s)\,ds`$. Then $C=(\kappa+2\beta E)/(2h^3)$ passes the same disjoint tests at every background with a different susceptibility. At zero it agrees with the square-root choice through second order. The [exact numerical example](results.txt) keeps the two models indistinguishable at launch and separates them at a second density. More generally a measured $C$ can select a different law by the integral above. No argument from boundedness alone has fixed $C$.

## 3. A mismatch hiding beyond the second derivative

Use the selected positive branch with $\kappa=1$. Write $x=R/h^2$, $m=\langle x\rangle$, $s_j=\langle x^j\rangle$ and normalize the generator to $g(x)=2(\sqrt{1+x}-1)$. For this part consider the instantaneous non-derivative material response alone. For commuting local values, require the mixed finite difference to vanish for **every** pair of independent disjoint changes at every allowed background. Also require uniform inputs to give $g(x)$ and equal response per unit material weight for congruent patches. More precisely, assume splitting a region into smaller pieces of equal value preserves the response, and a patch's response to a constant depends only on its weight and value. Use arbitrary divisible weights and continuity, or a fixed partition of interchangeable equal cells.

The finite difference condition gives additivity by setting disjoint regions to their desired values one at a time from zero. For a fixed patch value the contribution is additive and continuous in the patch weight. It must equal that weight times the response of the whole space. Thus the generator on simple profiles is **uniquely** $\langle g(x)\rangle$. The same holds on bounded profiles separated from $-1$ by uniform approximation and continuity of the functional. These assumptions exclude gradient energies, retarded effects and extra state variables from this one contact. They do not constrain all of those other contributions.

Suppose instead we feed the exact homogeneous root the linear mean plus just the quadratic compensation,
$$
 Z_2=m-\tfrac14(s_2-m^2).
$$
Expanding gives

```math
 g(Z_2)=m-\tfrac14s_2+\tfrac18 m s_2+O(\|x\|_\infty^4),
 \qquad \langle g(x)\rangle=m-\tfrac14s_2+\tfrac18s_3+O(\|x\|_\infty^4).
```

The mixed terms in $m s_2$ survive for disjoint changes. This failure is exact at finite amplitudes as the [two-cell test](results.txt) shows. The quadratic theory itself made no third-order claim.

In fact put weight $w$ on the first cell, $q=1-w$ on the second, with $`0<w<1`$ and settings $`0<a,b\le2`$. Put $X=Z_2(a,0)=wa(1-qa/4)$, $Y=Z_2(0,b)=qb(1-wb/4)$, $U=\sqrt{1+X}-1$, $V=\sqrt{1+Y}-1$. The two-cell mixed response for the quadratic input is exactly
$
 \frac{2(wqab/2-2UV)}{\sqrt{1+Z_2(a,b)}+1+U+V}>0 .
$
Rationalize the difference of the two roots using $Z_2(a,b)=X+Y+wqab/2$. The sign follows from $`0<U<wa/2`$ and $`0<V<qb/2`$. In particular a positive residual is forced across the whole illustrated positive range.

## 4. Solve for the missing term at every order

Since $g$ is injective, the unique scalar input satisfying $`g(Z_*)=\langle g(x)\rangle`$ is

```math
 \boxed{Z_*=\langle\sqrt{1+x}\rangle^2-1
 =\langle x\rangle-\mathrm{Var}\big(\sqrt{1+x}\big).}
```

The leading correction to $Z_2$ is $(s_3-ms_2)/8$. The exact variance compensates for using the root of one common number. It is nonnegative, so the required input never exceeds the mean. Averaging the original densities first would lose precisely this information. The formula uses the variance of the **local rate factor**, not the variance of the coordinate labels used to draw the regions.

For the operator formula let $Y(r)=\sqrt{I+x(r)}$ be bounded positive with spectra separated from zero. Then $\langle Y^2\rangle-\langle Y\rangle^2=\langle(Y-\langle Y\rangle)^2\rangle$ is positive. No commutation between different $r$ is needed for this identity. The positive square root of $\langle Y\rangle^2$ is $\langle Y\rangle$. Uniqueness from independent patch tests above concerned scalar inputs. The [recorder](../Branch.md) uses this operator prescription for the material contact before compression.

**Limit of the correction.** With another term $W$ inserted in the same square root, $\sqrt{\langle Y\rangle^2+W}$ need not be $\langle Y\rangle$ plus a source-independent term. Even scalar $W$ can change mixed derivatives. Mode and momentum cuts also affect support. We bound the remaining effect on one recording task. We have no all-order proof of locality for the field, guides, constraints and controllers together.

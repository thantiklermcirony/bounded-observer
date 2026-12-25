[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Law/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Six travel times distinguish two laws without mapping the added load

**Daniel John Murray · Bounded Observer R131 · 25 December 2026 · Conditional mathematical result**

[General exponent](Power.md) · [Six cell profiles](Cell.md) · [Internal measurement](../Echo/README.md) · [Numerical test](../../../../papers/signal-2026-12-25/Inside-R131/Law/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R131/Law/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R131/Law/Sign-log.txt)

A fast return can mean that a signal moved faster or that a different part of the route changed. Allow the shape of the added load to be completely unknown. Even so, three comparisons give a sign that separates two proposed local laws, provided a second control acts uniformly wherever that load is applied.

## The three comparisons

Measure a round trip with and without a nonnegative added profile $v(a)$. Apply a separate bias zero, once and twice. For the loaded runs apply the profile once, twice and three times respectively. Let the three **time savings**, each relative to its own unloaded run, be $A,B,C$. Require positive savings. No common time origin or absolute phase is needed. The clock unit must be common up to one overall positive factor. The test statistic is
$$
 R=B/A+B/C .
$$

For a local phase law $F$ consider a travel time density proportional to its derivative at positive background $u$. A square-root phase gives $u^{-1/2}$ and a logarithmic phase gives $u^{-1}$. Equivalently take these two travel laws directly. In the cell the first is derived from the assumed wave operator in the [echo proof](../Echo/README.md). The second is a competing response law. To apply this test both must describe the **same measured time functional** within the assigned errors.

On the support of $v$ take the starting background as one, or absorb a local base into the measure and normalize both perturbations by it. Let $d$ be the background after one bias step, $e=2d-1$ after two, with $d\ge1$ constant there. For $r>0$, set
$$
 H_r(x,y)=x^{-r}-(x+y)^{-r}.
$$
The table is the integral of
$$
 \big(H_r(1,v),\ H_r(d,2v),\ H_r(e,3v)\big)
$$
against a common positive measure. The profile and the measure can differ between the two proposed explanations. Unchanged parts of each route cancel. The two increments of the bias must add and each use of the profile must reproduce it, including its location.

## Opposite signs

At $r=1/2$ with a bias step equal to the reference, $d=2$ and $e=3$. By homogeneity the second and third savings are $A/\sqrt2$ and $A/\sqrt3$. Thus
$$
 R=\frac{1+\sqrt3}{\sqrt2}=1.93185165\ldots <2 .
$$
More generally matched steps give $R=2^{-r}+(3/2)^r<2$ for every $`0<r<1`$ by strict concavity. This sign alone cannot select the exponent one half.

At $r=1$ allow **any unknown nonnegative uniform bias gain**, including a different gain from the one used to generate the example. The following identity holds point by point.
$$
 2d^2 H_1(d,2v)-H_1(1,v)-e^2 H_1(e,3v)
 =\frac{2(d-2)^2v^2}{(1+v)(d+2v)(e+3v)}\ge0.
$$

Hence $J=2d^2B-A-e^2C\ge0$. A second identity removes the unknown gain.
$$
 e^2[2AC-B(A+C)]+(2A-B)J+2(A-dB)^2=0.
$$
If $B\le2A$ the bracket is nonpositive. Otherwise $B/A>2$ already. Thus **every logarithmic model in the contract gives $R\ge2$**. Equality is attained at $d=2$. The [formal calculation](../../../../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean) verifies the identities, the finite weighted sum, the sign, the matched square-root inequality and the ratio test. Integrating a nonnegative function against a positive measure gives the stated generalization.

No shape fitting enters this argument. The observers need not know the direction, scale coordinate or weighting that relates one position to another. The common bias over the affected region is the physical reference.

## How much nonuniformity can we allow?

Suppose the logarithmic rival's actual one-step bias $b(a)$ can vary between $(1-\eta)b$ and $(1+\eta)b$ for a common unknown $b\ge0$ and $0\le\eta<1$. Changes of the unloaded profile between different bias choices outside the affected region cancel within each pair. For each affected point the two denominators of
$$
 H_1(x,y)=\frac{y}{x(x+y)}
$$
each change by a factor in $[1-\eta,1+\eta]$ relative to the uniform reference. Hence $B,C$ each lie between the uniform values divided by $(1+\eta)^2$ and by $(1-\eta)^2$. The first difference $A$ is fixed. It follows that
$$
 R\ge2\left(\frac{1-\eta}{1+\eta}\right)^2.
$$
At half a percent the lower bound exceeds 1.96039. This is sufficient and may be loose. The error budget on measured times is additional. For positive difference intervals use $B_+/A_-+B_+/C_-$ as the observed upper bound. Any denominator interval touching zero requires a different analysis. The lower bound must exceed this upper bound to reject the entire stated family.

## An exact imitation when the reference is lost

The uniformity premise has real force. Give each position a hidden subcoordinate $t\in[0,\pi/2]$ with uniform weight. Multiply **every** added load there, bias included, by $\sin^2t$. If the total nominal increment at this position is $z\ge0$, the logarithmic travel law then gives
$$
 \frac{2}{\pi}\int_0^{\pi/2}\frac{dt}{1+z\sin^2t}=\frac{1}{\sqrt{1+z}}.
$$
Substitute $x=\tan t$ and integrate $1/[1+(1+z)x^2]$ on the half-line. The equality holds for every increment and for all combinations, before taking any time differences. A single uniform spatial layer admits this example by taking $t$ proportional to position. For general profiles the construction uses additional unresolved variation under the measure. It is an exact rival in the enlarged travel-time class, without a claim that the original wave equation implements both laws.

Thus even an unlimited sweep of the same controls need not decide the issue. The physical objective becomes establishing which material variations the apparatus can share, and obtaining independent information about them. This is one reason the mathematical result cannot establish Einstein dynamics by itself.

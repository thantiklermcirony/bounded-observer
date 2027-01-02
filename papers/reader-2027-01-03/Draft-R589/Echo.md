# Can an observer reconstruct an affine clock from arrival order?

**Bounded Observer R589 · A five-station construction**  
[Null flights and sampling](echo.py) · [Transcript](echo.txt) · [Algebra in Lean](Echo.lean) · [Axioms](Echo-log.txt) · [Conditional cone](Common.md)

The earlier [clock argument](../Draft-R581/Clock.md) changes labels along an orbit of quantum questions. Here the raw data are event order, local coincidences and the identity of reflected signals. Even the rate of a clock carried by the observer is initially unknown.

**Result.** In the common-cone model with at least two spatial directions, seven return coincidences among five stations can fix two incommensurate echo multipliers. Continuous access to those echo relations fixes a time coordinate up to one overall scale on a finite stretch of a single trajectory. A finite list of correctly paired returns gives brackets instead. This suggests an internal way to test a material clock. It assumes affine inertial rays, the common cone and ideal reflection. No claim is made that arbitrary causal order or a finite list of ties alone gives a unique clock.

## 1. The race design

Five inertial stations O, A, B, C, E separate from a common event. Each echo is sent after that event, reflected immediately on a second ray and received on the sender's own ray. Repeating an echo means immediate re-emission. Every comparison in a row begins at one local event and ends at that same station. Demand positive travel times and the following **ties**.

| Sender | One path | The other path |
|---|---|---|
| O | A once | B once |
| O | A once | C once |
| A | B once | O twice |
| A | C twice | O three times |
| B | C twice | O three times |
| O | E twice | A once |
| E | A once | B once |

For the calculation normalize the future rays to unit Lorentz vectors. In the affine time parameter on ray $i$, the return via $j$ multiplies time from the common origin by $\exp(2d_{ij})$, where $\cosh d_{ij}=\langle p_i,p_j\rangle$ as derived in [Common, section 7](Common.md). The observer does not need access to the normalization. Ties sum the distances on the two paths with the indicated repetition counts.

The first three give $d_{OA}=d_{OB}=d_{OC}=r>0$ and $d_{AB}=2r$. In O's rest coordinates the unit spatial directions of A and B must be opposite. Indeed the Lorentz product of their normalized rays is $\cosh^2 r-\sinh^2 r\cos\theta$, which equals $\cosh 2r$ only at $\cos\theta=-1$. The next two ties imply $d_{AC}=d_{BC}=3r/2$. Equality puts C perpendicular to the A–B axis in this derived rest metric. Thus

$$
 \cosh(3r/2)=\cosh^2 r.
$$

Let $y=\cosh(r/2)>1$. The equation becomes $(y-1)(4y^3-4y-1)=0$. The cubic is strictly increasing for $y>1$ and has a unique such root. The last two ties give $d_{OE}=r/2$ and equal distances from E to A and B, so $z=d_{AE}$ obeys

$$
 \cosh z=(2y^2-1)y=y+1/2 .
$$

The arrangement exists already in two spatial dimensions, with E along the same spatial direction as C. The [direct calculation](echo.py) constructs the five rays and solves each light intersection by bisection. It gives $r\simeq0.917818608$, $z\simeq1.052679474$. A has echo factors **6.26912766** via O and **8.21004947** via E.

A flat Euclidean distance on the set of velocities could not give the same nonzero crossed distances. The corresponding equal-radius right triangle would have side ratio $\sqrt2$ in place of $3/2$. This concerns velocities under the stated spacetime hypothesis. There is no conclusion about curvature of cosmological space. For small $r$, $\mathrm{arcosh}(\cosh^2 r)/r\to\sqrt2$ by expansion. This explains the accuracy of the Euclidean approximation locally.

## 2. Why one clock distortion cannot fool both returns

If $z/r$ were rational we could write $m z=n r/2$ for positive integers $m,n$. The multiples formula $`\sinh(k t)=\sinh t\,U_{k-1}(\cosh t)`$, obtained by the addition recurrence, has integer polynomial $U_{k-1}$. These factors are nonzero here. Hence $\sinh z/\sinh(r/2)$ would lie in the field $\mathbb Q(y)$. But

$$
 \frac{\sinh^2 z}{\sinh^2(r/2)}
 =\frac{((2y^2-1)y)^2-1}{y^2-1}
 =4y^2+y+1
$$

is not a square there. Indeed $2y$ solves $w^3-4w-2=0$ with no rational root (test $\pm1,\pm2$), so $1,y,y^2$ form a rational basis. Multiplication by the alleged square has matrix

```math
 \begin{pmatrix}
 1&1&1/4\\
 1&5&2\\
 4&1&5
 \end{pmatrix}
```

of determinant $85/4$. Multiplication by a square would have rational square determinant. This proves irrationality without guessing from decimal ratios. The [Lean file](Echo.lean) checks the anchor equation and uniqueness, the polynomial identity, the determinant-of-a-square computation in coordinates, the rational obstruction and the final monotonicity bound. The field interpretation, optical geometry and density argument are written steps.

## 3. A bounded window instead of an indefinitely long wait

Write $P=2r,Q=2z$. On ray A use a first event with positive affine time $t_0$ and end after applying both echoes once. Its affine time is $t_0\exp(P+Q)$, a factor of about **51.47**. This window is for reconstruction **after calibration**. The setup with three successive O echoes spans a time factor of about 246.39 at the sending station. For the proof write $x=\log(t/t_0)$ between these events. Let another proposed clock give a strictly increasing positive label with log reading $g(x)$. For both proposals to implement the inferred echo factors we need

$$
 g(x+P)=g(x)+P,\qquad g(x+Q)=g(x)+Q
$$

whenever the indicated echo is in the window. Set $L=P+Q$. Starting at $x=0$ apply the following operation on the **paired records**. If earlier than $Q$ move to the return via O. Otherwise move to the earlier emission whose return via E is the present event. This is addition of $P$ modulo $L$. On each visited point $g(x)-x=g(0)$.

Since $P/L$ is irrational, these points are dense. For example, partition the unit circle into $n$ equal arcs and compare the first $n+1$ multiples. A positive multiple has distance less than $1/n$ from zero on one side or the other. Its successive multiples visit the circle in steps of that small size, in one of the two directions, until a full lap. Monotonicity between the dense points forces $g(x)=g(0)+x$ on the whole interval. The endpoint follows by the two forward echoes. In the original time variable this is multiplication by a positive constant. Time zero is already fixed by the common event.

The inverse step uses a recorded emission–return pairing. It requires suitable previous launches, repeated preparation or access to a full ideal echo map. It cannot command a past launch or obtain an exactly dense set in finitely many trials. The construction concerns what a set of paired records determines.

With a finite grid, the largest adjacent log gap bounds the log uncertainty from the two surrounding events. One must know the needed pairings, record order and endpoint. Given those data, the [calculation](echo.txt) found these largest upper-to-lower ratios for one time relative to $t_0$.

| Intervals | Largest bracket ratio |
|---:|---:|
| 16 | 1.309600 |
| 64 | 1.119047 |
| 128 | 1.053813 |
| 512 | 1.014280 |
| 1024 | 1.006554 |

These are deterministic ideal grid widths. If each used log translation has known error at most $e$ and endpoints are linked to the start by at most $N$ such steps, widen each bracket by $Ne$ on either side, provided the event ordering and pair assignments are verified. Uncertain ties at the setup stage require separate bounds on $P,Q$. Arbitrarily small errors on a finite data set cannot establish irrationality.

For one return alone $t\mapsto t\exp(0.1\sin(2\pi\log(t/t_0)/P))$ is strictly increasing and preserves the first multiplier. It misses the second by about 8.30% at $t_0$. Thus the second direction matters.

This procedure fixes an affine **parameter on a ray under the common-cone hypothesis**. Absolute units and relative material clock rates on different rays are additional questions. Echo delays, moving media, acceleration or nonlinear reflection can invalidate the construction. For background on radar constructions and their limits see [Minguzzi](https://arxiv.org/abs/physics/0412024) and [Bini, Lusanna and Mashhoon](https://arxiv.org/abs/gr-qc/0409052).

# How many directions must we check?

**R254 · A shorter test when a candidate ruler is available**

[Guide](README.md) · [Main theorem](Triangle.md) · [Reversal bound](Finite.md) · [Calculation](cover.txt)

## 1 · Change the question once there is a candidate

The [reversal estimate](Finite.md) shows how a quadratic form can arise from comparing loops. Its uniform bounds can require billions of directions. A much shorter test is possible when the job is to validate a **proposed** form. This uses the actual durations in addition to comparing which signal arrives first.

Fix any positive quadratic candidate $Q$ using a pilot survey or a model. Choose translation coordinates in which $Q(x)=|x|^2$. The sphere, dot product and angles on this page serve to design a test of that candidate. **The true propagation law is still allowed to be any convex homogeneous travel gauge.** It need not even be symmetric. Assume stationary additive leg times, control of the specified displacements and a common rate on the return clock.

As in [the finite test](Finite.md), synchronise by the basis axes, so $F(e_i)=F(-e_i)=h_i$ for the true travel gauge. Obtain each $h_i$ from half a return. For a chosen unit direction $w$, take the direct route to $w$, then come back one coordinate at a time. The full duration on a single clock is

$$
 T(w)=F(w)+\sum_i h_i|w_i|.
$$

Thus one closed path per direction gives $F(w)$ in this convention. No remote timestamp is needed. Include clock, position, relay and basis-calibration errors in the uniform tolerance. A loop-time error $d$ and errors $d_i$ on the half-returns contribute at most $d+\sum_i |w_i|d_i$ if coordinates are exact.

## 2 · A bound on every untested direction

Let the tested directions cover the candidate sphere within angle $\theta<\pi/2$, with $c=\cos\theta$, $s=\sin\theta$. Suppose $1-\epsilon\le F(w)\le1+\epsilon$ on them, $0\le\epsilon<1$. Set $a=1-\epsilon$ and $U=(1+\epsilon)/c$. Then for every unit vector $x$,

$$
 \boxed{a c-s\sqrt{U^2-a^2}\ \le\ F(x)\ \le U.}
$$

**Proof.** A finite sublinear function is the support function of a compact convex set of covectors. Each supporting linear functional $p$ is dominated by $F$ everywhere, and for each direction $w$ one can choose one with $p(w)=F(w)$ by linear extension from that line. This remains valid after a linear change of time label.

For $p\ne0$, choose a sample within $\theta$ of its direction in the candidate metric. Then $|p|c\le1+\epsilon$, giving the upper bound. For a sample $w$ within $\theta$ of $x$, choose a supporting $p$ there. Its component along $w$ is at least $a$ and its transverse magnitude at most $\sqrt{U^2-a^2}$. Project onto $x$ to obtain the lower bound. The same enclosure holds for the half-return norm by averaging opposite directions. If the lower bound is negative the certificate is uninformative on that side.

## 3 · A concrete three-dimensional design

Use the surface of the cube $[-1,1]^3$, with $k$ equal divisions per side. Normalise every distinct grid vertex to candidate length one. This gives $6k^2+2$ directions. A ray intersects a cube face at a point of length at least one, within $\sqrt{2}/k$ of a vertex on that face. The perpendicular distance to the vertex line is at most this distance, and the dot product is positive for $k\ge2$. Thus take $s=\sqrt{2}/k$ and $c=\sqrt{1-2/k^2}$.

For $k=24$ there are **3,458 directed paths**, in addition to three axis returns. If every certified direct time agrees to 0.0001 in candidate units, the [bound](cover.txt) puts the entire unit sphere inside a travel-time tolerance of 0.57%. The error budget and complete survey are hypothetical. The script enumerates this design and checks artificial rivals. A laboratory must still implement the translation labels, stable measurements and the earliest-arrival protocol.

## 4 · Why the inverse dependence on sample count is unavoidable

Suppose an experiment sees $M$ distinct, nonzero leg velocity directions on the unit sphere in the quadratic world. Count each leg, including calibration, even when the survey is adaptive. Include their antipodes. A spherical cap of height $h$ on this two-dimensional sphere has area $2\pi h$, by integrating latitude strips. For $h<1/M$ the $2M$ caps cannot cover the sphere. By compactness there is a direction $x$ with $|w_j\cdot x|\le1-1/M$ for every recorded direction $w_j$.

For $M\ge2$, the rival norm

```math
 F_*(y)=\max\left(\tfrac14|y|,\ \max_j |w_j\cdot y|\right)
```

matches every measured leg time but is at most $1-1/M$ at $x$. The [finite-list argument](Finite.md) handles moving endpoints, so an adaptive observer follows the same branch of decisions. This is a worst-case lower bound in the arrival-time model. It does not include direction-resolved measurements of an entire wavefront in a single shot.

At zero error the upper bound for the cube survey has deviation $O(k^{-2})=O(1/M)$ including the fixed number of legs per loop. Thus the order matches the obstruction in three spatial dimensions. Constants, attainable resolution and practical sample design remain open.

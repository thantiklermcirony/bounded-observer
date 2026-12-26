# A ring as a directional speed test

**R223 · Conditional comparison with a published experimental scale**

[Guide](README.md) · [Product alternative](Product.md) · [Calculation](ring.py) · [Output](ring.txt)

A straight flight can miss the product geometry. Along any one coordinate axis of the tetrahedral example in Product the energy is exactly $\sqrt{1+p^2}$, since the product equation becomes $(E^2-p^2)^2=1$. A storage ring sweeps through many directions. Can one lap expose the difference even if the orientation of the competing geometry is unknown?

## 1 · What must be calibrated first

In a proposed product shell choose the momentum origin fixed by the comparison group and use an energy zero fixed by reactions. Let $m=E(0)>0$, $\alpha=\nabla E(0)$ and $A=E''(0)>0$. Write $S=(mA)^{1/2}$ in the laboratory's chosen dual coordinates. Compare physical velocities in units $w=S^{-1}(v-\alpha)$. The massive shell has $|w|<1$. In the product world the possible $w$ are the interior of a regular tetrahedron, up to rotation. Indeed normalize each positive factor to one at $p=0$. The energy axis is in the open cone, so all its coefficients are positive. After scaling each factor has form $(E+u_i\cdot p)/m$. Implicit differentiation gives $\alpha=-\bar u$ and $mA=\frac14\sum_i(u_i-\bar u)(u_i-\bar u)^T$. Thus the four standardized vertices $S^{-1}(-u_i-\alpha)$ sum to zero and their outer products sum to $4I$. Their Gram matrix is $4I-\mathbf 1\mathbf 1^T$ since the row space is the complement of the constant vector. This fixes their shape.

We assume the instantaneous orbital velocity lies in that free velocity domain, also under steering fields. The model has not derived this coupling to fields. For an explicit scale comparison assume the lab is calibrated with $S=sI$ and the orbit is observed in its ordinary distance and time chart. An alternative shape for $S$ requires applying the path calculation to the transformed coordinates. Rest energy and the low-momentum Hessian must be determined independently. Inferring either by fitting the high-speed law under test is circular.

## 2 · An orientation-independent lower bound

Write the allowed tetrahedron as $n_i\cdot w\le1$ for the four rows $n_i$ of the sign matrix in Product, up to an unknown orthogonal change. This is its half-space description since its vertices are $-n_i$. Define $h(e)=\max_i n_i\cdot e$. For any displacement $\Delta x$ taking time $\Delta t$,

$$
 (s+\sqrt3|\alpha|)\Delta t\ge h(\Delta x).
$$

Integrate the four linear inequalities first, then maximize. Variable speeds and variable momenta within the segment are allowed. In the special tetrahedron axes let $a\ge b\ge c\ge0$ be the three absolute components of a unit vector $e$ in descending order. The half width $(h(e)+h(-e))/2$ is $`w_*=a+b`$ by listing vertex differences. It is at most $\sqrt2$. Put $Q=a^2b^2+b^2c^2+c^2a^2$. Then

```math
 w_*^2-1-Q=(ab-c^2)(2-ab-c^2)\ge0,\qquad
 w_*\ge1+\frac{Q}{1+\sqrt2}.
```

Take the directions of a regular even-sided polygon in any plane with at least six sides. Opposite directions pair and moments through fourth order coincide with those of the uniform circle by summing roots of unity. For a plane of unit normal $z$, the average of $\sum_i e_i^4$ is $(3/8)\sum_i(1-z_i^2)^2\le3/4$. Thus $Q$ averages at least $1/8$ and the mean support is at least

$$
 F=1+\frac{1}{8(1+\sqrt2)}=1.05177669\ldots .
$$

This bound is conservative. No optimization over unknown rotations remains.

Suppose during one nominal turn the particle visits in order the $n+1$ ideal vertices of a regular polygon, including the repeated start, each within a spatial error $\epsilon$. Denote the design radius by $R$. The initial and final errors can differ. Choose a maximizing normal separately on each ideal chord. Projecting the four normals into the ring plane gives a polygon with at most four extreme vertices. As the directions turn around once, the maximizer can be chosen to change at most four times, using a consistent tie rule. Adjacent changes have norm $2\sqrt2$. In the sum of linear displacement bounds, interior position errors multiply **differences** of chosen normals while the two endpoints cost at most $2\sqrt3\epsilon$. Hence

$$
 \boxed{(s+\sqrt3|\alpha|)T
 \ \ge\ 2nR\sin(\pi/n) F-(8\sqrt2+2\sqrt3)\epsilon.}
$$

A continuous trajectory confined in a circular tube that completes one turn crosses the required azimuths. The proof does not require detecting an individual arrival at every nominal vertex when that confinement has been independently established.

## 3 · Published numbers and the missing observation

The Muon $g-2$ Collaboration describes a nominal radius of 7,112 mm, a revolution period about 149 ns and the use of 24 calorimeters. It also explains that conversion of measured frequency to an equilibrium radius uses an assumed speed. [Beam dynamics corrections, sections II–III](https://arxiv.org/pdf/2104.03240) A Fermilab thesis quotes a storage region radius of 4.5 cm, an orbit radius of 7.112 m and a 149.2 ns period. [Fermilab thesis 2023-12, chapter 3](https://lss.fnal.gov/archive/thesis/2000/fermilab-thesis-2023-12.pdf#page=52)

Take those nominal values as a **sensitivity example**, with $n=24$ chosen for the polygon and $c=299792458$ m/s as a unit. If the tube were certified for the relevant trajectories, the candidate would require

$$
 (s+\sqrt3|\alpha|)/c\ \ge\ 1.03290\ldots
$$

at 149.2 ns. With $s=c$ and zero drift the conservative lower bound is about **154.11 ns**. For comparison a circular path at 149.2 ns needs mean speed about $0.99904c$, kinematically possible in the massive model with $s=c$ and zero drift.

**This is not a data exclusion.** The published numbers alone do not supply a joint independent confidence bound on the calibrated matrix $S$, drift, offsets, free versus guided velocities, actual path containment and timing. A stored bunch period is not a certified record of an individual orbit. A nominal acceptance radius is not a measured worst-case bound. In particular the published conversion using a fixed speed cannot serve as an independent speed measurement. Nor has the muon sector been shown to meet the closed reaction hypotheses of the earlier papers. The radius and time set a promising scale for an independent analysis. No raw events were fitted here.

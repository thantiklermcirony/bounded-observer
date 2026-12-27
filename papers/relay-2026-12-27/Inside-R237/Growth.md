# Change the geometry, keep the wave

**Daniel John Murray · The Bounded Observer · R237 · Analytical comparison**

[Guide](README.md) · [Free-field test](Deadline.md) · [Checks](growth.py) · [Numbers](growth.txt)

## 1 · The common quantity

Keep the axial circle, coherent inputs, mass, initial access and unit signal speed of [the deadline experiment](Deadline.md). Change the transverse surface to a compact Riemannian surface, possibly with a reflecting Neumann boundary. Use the product metric and nonnegative transverse Laplacian. A constant transverse mode is still allowed. These are prescribed backgrounds.

Let $B(T)$ be the area within transverse geodesic distance $T$ of the reporting station. On either sign menu the best probability at one event obeys

```math
 P_N(T) \le F\!\left(\frac{2\pi A^2 B(T)}{\hbar\omega_N}\right).
```

The cylinder replacement proof is unchanged. The positive transverse Laplacian gives the same frequency floor after the cutoff. For success at least $p$ the accessible area must reach $\hbar\omega_N F^{-1}(p)/(2\pi A^2)$. This concerns one input at fixed energy per volume. Repeated preparation would supply extra inputs.

Conversely take $M$ normalized tests on disjoint transverse cells that can route a joint decision in time. Let their squared integrals be at least $a^2>0$ and their gradient costs at most $D$. The ideal cell interface and mergers of [the receiver](Deadline.md) give

```math
 P_N(T)\ge F\!\left(\frac{2\pi A^2 M a^2}{\hbar\omega_N}\right)
 -\frac{\sqrt{MD}}{2\omega_N}.
```

The spectral multiplier estimate uses only the quadratic form of the Laplacian. For different cells the product comparison uses the sum of their squared integrals. For any fixed $p<1$, a sufficiently large constant times $N$ usable cells suffice for large $N$. Counting distant cells with no path to the decision is invalid.

## 2 · Three outcomes

| Transverse space | Area law in the experiment | Deadline for a fixed accuracy between guessing and certainty |
|---|---|---|
| Flat expanding family of tori | $\pi T^2$ before wrapping | Order $\sqrt N$ with the coefficient in [Deadline](Deadline.md) |
| Curvature $-1$ disks of increasing radius | $2\pi(\cosh T-1)$ before the boundary | Order $\log N$ under the cell interface below |
| Unit sphere | At most $4\pi$ | No waiting time suffices for all large $N$ |

On the sphere the two global states themselves become indistinguishable. Waiting under the same physical law cannot restore their initial distinguishability. This is a fixed-total-area effect. A fixed flat torus also fails. Local curvature alone does not decide the outcome.

### Hyperbolic construction

Take disks of radius $R_N=10\log(N+2)$ centred at the station, with line element $`dr^2+\sinh^2 r\,d\theta^2`$ and reflecting outer wall. The area law follows by integrating $\sinh r$. The upper bound and $B(T)\le\pi e^T$ give the necessary $T\ge\log N+O(1)$ for fixed advantage. A wall inside the nominal disk only reduces the available area.

For sufficiency put $2^j$ stations at the midpoints of equal angular sectors on radius $j\log2$. Each station has one parent in the enclosing sector of twice the angle one radial step inward. The root is at the origin. At level $j\ge1$ the separation $d$ of neighbours satisfies

$$
 \sinh(d/2)=\sinh(j\log2)\sin(\pi/2^j)\ge1-4^{-j}\ge3/4
$$

by the hyperbolic distance formula and the chord bound for sine. Different levels are at least $\log2$ apart. Fixed disks of radius $1/4$ around the stations therefore fit. Use the same smooth normalized nonnegative bump in the last level's disks. Their integral and gradient cost are constant by isometry.

Choose the last level $j=\lceil\log_2(CN)\rceil$ with $C$ sufficiently large. Those disks lie well within the given surface for large $N$. Send packets inward by a radial segment of length $\log 2$ and an angular turn at the parent radius of length at most $\pi/4$. Each parent receives two packets and compresses them into one by the four-state construction. The sectors operate in parallel with a bounded cost per level. Total time is $O(\log N)$. This proves the order, leaving the sharp coefficient sensitive to the implementation.

The flat and hyperbolic experiments may have the same transverse area by setting the flat torus side to the square root of the disk area. Both then have the same total initial excitation energy. The comparison concerns how much of that energy can supply evidence by a deadline. A local observer cannot infer global spatial curvature from this scaling without independently fixing the source, the receiver, the topology, and the propagation law. A bounded specimen of either geometry has a limited range of this behaviour.

## 3 · Why a flat map can look right

For curvature $-1/R^2$ the area is $2\pi R^2(\cosh(T/R)-1)$. Dividing by $\pi T^2$ gives $1+T^2/(12R^2)+O((T/R)^4)$ near zero. A ruler calibrated at short range reports the flat leading term correctly. Extrapolating that approximation to the entire causal past can predict the wrong power of the observation time. The [expanding classical torus](Geometry.md) supplies another warning. Its area coordinate and the proper time of its carrier give different delay laws even in a single solution.

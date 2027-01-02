# Can a table of differences give back the geometry?

**R573 · Conditional inverse theorem for flat periodic meshes**  
[Forward and inverse calculation](inverse.py) · [Recorded results](inverse.txt)

Imagine receiving a table of how much pairs of readings fluctuate relative to one another. The sites and the copies of the room are labeled. No ruler readings, angles or cell volumes are supplied. Under the measurement and geometry assumptions below, this table determines every edge length, the shape and absolute size of one period, and the volume belonging to each site. There is a further check that can reject the proposed geometry even when the table describes a perfectly good Gaussian network.

## 1. What is supplied

Take a flat Euclidean periodic point set in dimension $d=3$ or $4$, with a strict Delaunay triangulation and finitely many sites per period. For each lifted edge $e$ let $\ell_e$ denote its length and $F_e$ the $(d-1)$-volume of the common Voronoi facet. The predicted conductance is $w_e=F_e/\ell_e$.

The [R572 scale experiment](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/scales-2027-01-02/Draft-R572/Contour.md) uses the real amplitude of the rotated scale coordinate. Assume the centered field on a finite periodic cover has density proportional to

```math
 \exp\!\left[-\frac{\kappa}{2}\sum_{ab}w_{ab}(u_b-u_a)^2\right],
 \qquad \sum_a u_a=0.
```

Each cover edge occurs once. The calibration $\kappa>0$ includes the scale factor of R572, equal to 2 in three dimensions and 6 in four for unit coupling. The data are exact population variances $R_{ab}=\mathrm{Var}(u_a-u_b)$, including all sites and copies on the cover. Translation symmetry lets one record the first endpoint in a distinguished copy. Access to this particular coordinate is an assumption. In the forward construction its projection uses geometric information. A physical detector would need an independent way to read the same amplitude.

The dimension, period marking and allowed integer edge shifts are given here. Choose one orientation per edge orbit, from type $i$ in copy zero to type $j$ in copy $h_e\in\mathbb Z^d$. Reversing an edge swaps its endpoints and negates its shift. Keep edges to translated copies of the same type. Assume a connected lift and a cover on which the allowed **directed** triples $(i,j,\pm h)$, with endpoints ordered according to the sign, give distinct neighbors and no self-identifications. For shifts bounded by $p$ in each coordinate, $q=2p+1$ copies along every axis suffice. A smaller quotient can merge distinct conductances or erase a translated loop.

## 2. From variances to weights

Let $n_c$ count cover vertices and $P=I-\mathbf1\mathbf1^\top/n_c$. Write $B$ for the centered covariance and $L$ for the cover Laplacian without the calibration factor. Then

$$
 \boxed{\displaystyle B=-\tfrac12 PRP,\qquad L=B^+/\kappa.}
$$

Indeed $R_{ab}=B_{aa}+B_{bb}-2B_{ab}$ and $B\mathbf1=0$. On the constant complement the Gaussian precision is $\kappa L$. The plus denotes the Moore–Penrose inverse. Thus a cover edge has conductance $-L_{ab}$. Under the no-alias assumption this recovers the separate orbit weights. The script uses the same calculation in translation Fourier blocks. Only the zero block has a constant to remove.

For a proposed table check symmetry, zero diagonal, positivity of $B$ on the constant complement, the allowed support and signs of $L$, and translation agreement of all copies. For any symmetric zero-diagonal table, taking differences of the double-centered matrix gives the original table back. These tests establish the network part of the inverse.

## 3. From weights to a ruler

Use a period basis with **columns** $M$, so $G=M^\top M$ and $V=|\det M|$. The script stores the basis as rows, the transpose of this convention. Let $Y$ have fractional site rows, $D$ have rows equal to head minus tail incidence, $h$ have rows $h_e^\top$ and $W=\mathrm{diag}(w_e)$. Define

$$
 U=DY+h,\qquad D^\top WU=0,\qquad H=U^\top WU .
$$

To compute $Y$, set the first site at zero and solve the middle equation for the remaining rows. The pinned Laplacian is positive definite by connectivity. A translated loop has zero incidence and keeps its shift in $U$. The harmonic placement of periodic graphs has substantial prior work, including [Kotani and Sunada, *Standard realizations of crystal lattices via harmonic maps*](https://doi.org/10.1090/S0002-9947-00-02632-5).

Why should this solve recover the actual coordinates? For the true fractional step $U_e$ the physical step is $p_e=M U_e^\top$. The outward unit normal of the facet at the tail is $p_e/\ell_e$. Integrating the outward normal over a closed Voronoi cell gives zero. Its area-weighted sum is exactly the physical balance of the incident $w_e p_e$, with signs chosen outward. Invertibility of $M$ gives the middle equation. Uniqueness of the pinned solve recovers all fractional offsets.

For the absolute metric, integrate $(x-x_i)n^\top$ on the boundary of the cell centered at physical site $x_i$. The divergence theorem gives its volume times $I$. Add over one period, translating the faces at seams to a common lift. The two terms at a shared facet combine to $F_e p_ep_e^\top/\ell_e$. Thus

$$
 M H M^\top=\sum_e w_e p_ep_e^\top=V I,\qquad
 H=VG^{-1},\qquad \det H=V^{d-2}.
$$

Here $H$ is positive definite since the cycle windings span all period directions. If $Ut=0$, summing around cycles gives zero pairing of $t$ with all these windings. Therefore

$$
 \boxed{\displaystyle V=(\det H)^{1/(d-2)},\qquad
 G=VH^{-1},\qquad \ell_e^2=U_e G U_e^\top .}
$$

The Voronoi volume belonging to site $i$ is also determined,

$$
 V_i=\frac1{2d}\sum_{e\ni i}w_e\ell_e^2 .
$$

A pyramid from the site to a facet has height $\ell_e/2$. The sum counts both ends of a loop. The identity $\sum_i V_i=V$ follows already from $\mathrm{tr}(GH)=dV$, so this total alone cannot check the model.

## 4. A necessary and sufficient geometric check

For data passing the network tests, factor $G=M^\top M$. Construct the lifted sites $M(Y_i^\top+z)$ for all integer $z$. Check that the sites are distinct modulo periods, the Delaunay structure is strict, the lifted edge support agrees with the supplied labels, and the recomputed facet ratios equal **every** recovered weight. Periodic Voronoi cells require only a finite neighbor search. Once a partial cell is bounded within radius $r$ about its site, points farther than $2r$ cannot cut or touch it. Strictness requires checking ties as well.

These tests are necessary by the derivation. They suffice because the constructed periodic geometry then has the required weights and reproduces the original variances by the Gaussian law. Any other realization has the same pinned fractional offsets and the same $G$. The remaining freedom is a common Euclidean motion, with changes of representatives and integer basis allowed if the labels are transformed too. This theorem assumes the flat Euclidean Voronoi model. It does not select that model from boundedness.

## 5. Positive and negative controls

Run `python inverse.py` with NumPy, SciPy, [conformal.py](conformal.py) and [tables572.py](tables572.py). The forward calculation assembles the angular Regge Hessian and restricts it to the scale field. The inverse receives the variances, edge labels and calibration. Original coordinates and dual measures are withheld for comparison.

| Dimension | Site types | Edge orbits | Translated loops | Cover | Maximum relative error threshold for weights |
|---|---:|---:|---:|---:|---:|
| 3 | 6 | 52 | 1 | $3^3$ | $10^{-7}$ |
| 4 | 7 | 134 | 11 | $5^4$ | $0.005$ |

In [both runs](inverse.txt), relative errors in the period Gram, every edge length and a response at an unused phase were below $10^{-8}$. The smallest four-dimensional conductance lay between $10^{-12}$ and $10^{-11}$, making its relative error more sensitive to rounding.

**Deliberate failure.** Raise one small conductance by 25 percent, generate fresh Gaussian variances and repeat the inverse. Both networks still invert with positive weights and the same reconstructed adjacency. The maximum relative discrepancy $|w_{\rm geometric}/w_{\rm recovered}-1|$ is between 19 and 20 percent in both cases. The geometry check rejects a table that passed the network tests. These are synthetic checks using floating point.

## 6. What else must be measured

If the calibration is unknown, multiplying lengths by $s$ and $\kappa$ by $s^{2-d}$ preserves the variance table. At $d=2$ ordinary scaling already preserves all weights. A practical test would fix detector gain and coupling on an independently surveyed reference, then freeze both before predicting a second mesh's period lengths and unused phase responses. [Stability](Stability.md) gives uncertainty bounds under a separate boundary experiment. Its random jumps require additional control.

[Topology](Topology.md) gives a test for recovering lost winding labels when all sites are visible. [Trace](Trace.md) identifies which directions survive the same support test when entire groups of sites are hidden. With labeled phase measurements, [Hidden](Hidden.md) recovers the period Gram from even one repeated site in the zero-wave limit, with explicit finite-resolution limitations.

The phase trial in [Record](Record.md) asks a different question. On a flat mesh the Regge action $I$ vanishes at every scale. A phase proportional to $I$ then has no scale contrast. The inverse above uses the Hessian at that flat point. Testing the phase exponent requires a separate preparation with nonzero response and independently checked volume calibration.

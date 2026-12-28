# Can a different derivative remove the oblique error?

**Daniel John Murray · The Bounded Observer · R321 · Mathematical argument for review**

[Guide](README.md) · [Three-axis test](Axes.md) · [Calculation](derivative.py) · [Results](derivative.txt)

**Every prescribed finite order is attainable with a finite range and no extra photon zeros.** The range must be allowed to grow with the order. One implementation keeps the original lattice gauge transformation, curl and Gauss constraint exactly. It changes the local energy. No fixed finite stencil can reproduce the continuum normal on an open set of wave vectors. These results separate a physical choice of field energy from a change of labels.

## 1. What accuracy is needed?

Use a periodic cubic lattice of unit spacing. Work in the noncompact free theory with the physical center phases of links and faces. Suppose the gradient, curl and divergence in those phases use the same real odd vector $w(q)$, with symbols $iw$, $iw\times$ and $iw^\top$. Take $w(tn)=tn+o(t)$ for every unit $n$, and assume no additional zeros. A nonzero scalar factor multiplying all three symbols has no effect on the static transverse projection.

As in [the flux test](Axes.md), sample the vertex lapse $1+P\sqrt2\cos(q\cdot z)$ with fixed positive matrix weights $Q_{c,x}$ at offsets $x$ from cell center $c$. Require $\sum_x Q_{c,x}=I$ and $\sum_x x_jQ_{c,x}=D_j$ independent of $c$. Use a fixed real unit channel $u$ and imposed real mean flux $b_i u$ in either the three electric or three magnetic components. For the corresponding types $c_i$ set

```math
 S_i=\sum_x e^{iq\cdot x}Q_{c_i,x}u,\qquad e_i=1-\|S_i\|^2.
```

The static probe allows the mean as an affine background. At a nonzero mode distinct from its negative, minimizing over zero-mean divergence-free fluctuations cancels the transverse projection of the first-order drive $`(b_i S_i)_i`$. Thus the excess in the coefficient of $P^2$ in twice the minimum energy per vertex over the continuum coefficient $-|b|^2+(b\cdot n)^2$ is

```math
 \mathcal E_n=\sum_i b_i^2 e_i+
 \left\|\sum_i\widehat w_i b_i S_i\right\|^2-(b\cdot n)^2,\qquad
 q=tn,\qquad \widehat w=w/|w|.
```

Suppose the target is $O(t^{2m})$ for all directions, both families and all unit probes transverse to $n$, or for all unit probes. In either case $e_i=O(t^{2m})$ is necessary. Indeed the transverse test leaves only nonnegative terms, and one can give each component a nonzero probe coefficient at a generic direction. Polynomial Taylor coefficients then give the same vanishing in the exceptional directions.

Under these sampling bounds the $S_i$ agree through order $m$. To see this, stack the square roots of the effects for one cell into an isometry $U$ and let $T$ multiply by $n\cdot x$. Then $`e_i=\|(I-UU^\dagger)e^{itT}Uu\|^2`$. All powers $T^jUu$ for $`j<m`$ lie in the image. Compressing one last multiplication gives $U^\dagger T^jUu=(n\cdot D)^j u$ through $j=m$. Since $`2-2\mathrm{Re}\,\langle S_i,S_j\rangle=e_i+e_j+\|S_i-S_j\|^2`$, we obtain

$$
 \mathcal E_n=b^\top(\widehat w\widehat w^\top-nn^\top)b+O(t^{2m})|b|^2.
$$

Write $\Pi_n=I-nn^\top$. On the plane of the two normals the difference of projectors has eigenvalues $\pm|\Pi_n\widehat w|$. Restricted to $b\perp n$ the maximum is $|\Pi_n\widehat w|^2$. Consequently the following conditions, together with the sampling bounds, are necessary and sufficient.

| Probe class | Required transverse component of the derivative |
| --- | --- |
| All $b$ | $\Pi_n w(tn)=O(t^{2m+1})$ |
| $b\perp n$ only | $\Pi_n w(tn)=O(t^{m+1})$ |

These statements concern the coefficient at zero source strength. They allow fixed stencils for each chosen $m$ and arbitrarily large boxes.

## 2. Why exact agreement is different

A finite translation-invariant stencil on half-grid offsets gives a trigonometric polynomial with period $4\pi$ in each coordinate on the lifted wave-vector space. If $w$ is parallel to $q$ on an open set, then $q_i w_j-q_j w_i=0$ there for all $i,j$. Real analyticity extends these equalities to all $q$. Shifting just $q_i$ by $4\pi$ gives $4\pi w_j=0$ for $i\ne j$. This contradicts the calibrated derivative. The same argument applies after clearing a common trigonometric denominator or for periodic real-analytic symbols.

There is also a finite support cost. Let the vector symbol have $K$ distinct Fourier offsets in its union of supports. Its coefficient vectors span three directions by first-order calibration. For a generic $n$ the offset frequencies along $tn$ are distinct. A nonzero transverse component is a sum of at most $K$ exponentials, so its vanishing order is at most $K-1$ by the Vandermonde determinant. The table therefore requires at least $2m+2$ offsets for all probes or $m+2$ for transverse probes. These lower bounds need not be tight.

Even a cancellation in the **complete static response** cannot generally bypass the periodicity test. Precisely, suppose the coefficient at each $q$ comes from a finite linear system of trigonometric-polynomial entries, as when eliminating a fixed number of local quadratic fields and constraints on a patch of constant rank. On some open subpatch each response entry is rational in the half-grid phases by solving an invertible minor. To agree for all $b$ would in particular require one such function $A(q)/B(q)$ to equal $q_1^2/|q|^2$, after adding the known identity term. Continue $|q|^2 A=q_1^2 B$ analytically, then shift $q_2$ by all multiples of $4\pi$. The quadratic coefficient forces $A=0$, which is impossible. This last obstruction concerns the full Hessian with fixed flux identification. It does not cover isolated directions, a single finite mesh, or arbitrary nonlocal reconstructions.

## 3. An arbitrarily accurate local complex

Write $p_i=2\sin(q_i/2)$ and $s_i=\sin^2(q_i/2)$. For any integer $r\ge0$ take

$$
 A_r(s)=\sum_{j=0}^{r} c_j s^j,\qquad
 c_j=\frac{\binom{2j}{j}}{4^j(2j+1)},\qquad
 A_i=A_r(s_i),\qquad w_i=p_i A_i .
$$

Integrating the binomial expansion of $(1-z^2)^{-1/2}$ gives the full series for $\arcsin(z)/z$. Hence $1\le A_i\le\pi/2$ on the whole zone and $w$ vanishes only at the original reciprocal origin. In particular the zone boundary does not carry an extra light mode. Near zero

$$
 w_i=q_i-\alpha_r q_i^{2r+3}+O(q_i^{2r+5}),\qquad
 \alpha_r=c_{r+1}/2^{2r+2}.
$$

The arbitrary-probe target follows for $r\ge m-1$ and the transverse target for $r\ge\lceil m/2\rceil-1$, assuming the stated sampling accuracy. More precisely the geometric part for $b\perp n$ is

$$
 (b\cdot\widehat w)^2=
 \alpha_r^2(b\cdot n^{\circ(2r+3)})^2 t^{4r+4}+O(t^{4r+6}),
$$

where the powers act componentwise. For a separable centered odd derivative with offsets $\pm(1/2),\dots,\pm(r+1/2)$ this order is optimal. The half-integer sines span $p_i$ times polynomials of degree at most $r$ in $s_i$, by the sine recurrence. Matching through the first $r$ corrections uniquely fixes $A_r$. Any first nonzero componentwise error beyond linear order has a transverse part for generic unequal nonzero components.

In real space take the unit translation $T_i$ and apply $A_r((2I-T_i-T_i^{-1})/4)$ to the forward difference $T_i-I$. Use these commuting derivatives in the usual alternating sum on oriented cells. The resulting exterior derivative $d_r$ obeys $d_r^2=0$ by pairwise cancellation. For an oriented cell in directions $I$, multiply its field by the filter $M_I=\prod_{i\in I} A_i$. Then $d_r M=M d_0$, where $d_0$ is the original incidence. Every $M_I$ is invertible on a finite torus. This proves that the gradient gauge redundancy, exactness at every nonzero momentum and harmonic sectors are preserved. The inverse generally has long range. The entries of $d_r$ themselves are weighted differences when $r>0$.

## 4. Keeping the original gauge law exactly

There is a second implementation if the literal cubical incidence is part of the apparatus. Keep the original link coordinate $a$, conjugate momentum $E$, face field $B=i p\times a$ and Gauss law $p^\top E=0$ at nonzero momentum. Define

$$
 \rho=A_1A_2A_3,\qquad F_i=C\prod_{j\ne i}A_j,\qquad
 F=\mathrm{diag}(F_i).
$$

Here $C$ is any positive even real trigonometric polynomial on integer shifts with $C(0)=1$. One may take $C=1$. Apply the same spatial filter to both flux families,

$$
 E'=F E,\qquad B'=F B.
$$

At each cell put the sampled lapse matrix between two copies of its **filtered** field in the energy half-square. The filters use only translations among cells of the same orientation. This Hamiltonian is finite range and positive at positive lapse. Its gauge transformation $a\mapsto a+i p\phi$, Gauss law and magnetic incidence are unchanged. The new terms couple neighboring fields, with signed spatial taps allowed. Positivity of the lapse weights is retained.

Filtering preserves the imposed means. Since $`w_i F_i=C\rho\,p_i`$, it maps each original transverse subspace bijectively onto the $w$-transverse subspace. Both static experiments are exactly those of §1. This works for any lapse profile at the level of the admissible static fields and the energy, although our error estimate uses only the weak sinusoidal probe.

For dynamics use the canonical coordinates $a'=F^{-1}a$, $E'=FE$, defined first on the full link space and then reduced by gauge equivalence. In these variables

```math
 B'=iF[p]_\times F a'=i[\ell]_\times a',\qquad
 \ell=\det(F)F^{-1}p=C^2\rho\,w.
```

Here $`[v]_\times z=v\times z`$. The identity follows immediately on each off-diagonal entry. The two flat physical oscillators at each nonzero momentum therefore have equal frequency $C^2\rho|w|$ and no extra zeros. The inverse filter is only used in the analysis. The Hamiltonian in the original variables needs no inverse. In particular this construction changes the magnetic and electric costs together.

With $C=1$ the radial speed can still have a second-order error. To improve it as well take an even $J\ge r$ and

$$
 C=\prod_{i=1}^3 \sum_{j=0}^{J}\binom{2j}{j}
              \left(\frac{1-A_i}{4}\right)^j.
$$

Since $0\le A_i-1\le\pi/2-1<1$, each alternating partial sum lies between $A_i^{-1/2}$ and one. Hence $C^2\rho=1+O(|q|^{2J+2})$ and the relative flat frequency error is $O(|q|^{2r+2})$. No limiting argument in the stencil range is needed for a specified finite order.

### Check on the bare vacuum

The common first moments still suppress the quadratic-gradient vacuum term of the free model. Here are details for a fixed nonzero mesh index $q=(2\pi/L)h$, with $h\in\mathbb Z^3$ fixed, and $t=|q|\to0$. Exclude harmonic modes and keep all filters fixed. In the primed representation write $v=\ell(k)$, $v'=\ell(q-k)$ on a common lift, $a_0=|v|$, $a_1=|v'|$, $s=\widehat v$, $s'=\widehat v'$. Let $U,W$ be the block diagonals of the electric and magnetic $G_c(q)=\sum_x e^{iq\cdot x}Q_{c,x}$. The pair contribution to minus the $P^2$ coefficient of vacuum energy per vertex, summed over $k$, is

```math
 \frac1{8L^3}\sum_k\frac{a_0a_1}{a_0+a_1}
 \left\|\Pi_s U\Pi_{s'}+[s]_\times^\top W[s']_\times\right\|_F^2 .
```

Zero-frequency pairs are omitted. This is the R319 vacuum calculation with the new curl. For each normalized transverse polarization the creation factors of momentum and curl are $i\sqrt{a_0/2}$ times the polarization and $-i\sqrt{a_0/2}$ times its cross with the unit normal in the order $s\times e$. The energy half-square, two equal pair contractions, unit source power and denominator $a_0+a_1$ give the displayed normalization.

Both $U,W$ equal the same spatial identity times $I+i q\cdot D$ up to $O(t^2)$. For the spatial identity the two transverse singular values are $1+s\cdot s'$, obtained by completing a common perpendicular by crossing with each normal. The odd smooth lifted symbol has $|v+v'|=O(t)$. For $M=\max(a_0,a_1)$ this gives $|s+s'|=O(t/M)$ by the triangle inequality. Hence the squared-norm summand including frequency weight is $O(t^4/M^3+t^4 M)$. The frequency is comparable to the distance from the reciprocal origin in the zone. Summing in three-dimensional shells gives $O(t^4\log L)=o(t^2)$ after volume normalization. This bound alone does not establish a gravitational field equation.

## 5. What would distinguish this from a relabeling?

At one nonzero $q$ one can rotate the chosen probe so that the continuum transverse plane is carried onto the lattice transverse plane. One can also call the sine momentum $p(q)$ the wave vector. Neither procedure preserves the same calibrated mean flux and the additive phase labels of every source. A constant orthogonal identification preserving the coordinate-axis projectors must be diagonal in those axes and cannot fix the generic oblique angle.

For example, the diagonal change $E_i\mapsto (p_i/q_i) E_i$, with ratio one at zero component, sends the original transverse fluctuations into a $q$-transverse plane. Its norm changes, its ratio has no analytic periodic continuation from the zone, and transforming the energy and readout consistently leaves the original measured minimum unchanged. Section 4 instead prescribes a physically different energy for the same input.

An operational comparison would fix the phase increments by counting vertex steps, impose independently calibrated mean fluxes, and use both source signs to measure the curvature of twice the minimized energy. Measuring the quadratic form on coordinate vectors and their sums determines all six entries in that same frame. A particularly sensitive transverse comparison uses

$$
 q=(2\pi/L)(1,2,0),\qquad b=(2,-1,0)/\sqrt5 .
$$

When the sampling error is of strictly higher order than the term displayed, the original incidence energy gives $t^4/10000$ to leading order. The $r=1$ filtered energy gives $81t^8/64000000$. The latter leading coefficient requires sampling of order ten or better. An independent flat-frequency measurement can also test the radial factor. If the experiment gives only unlabeled transverse probes and lets the normal be fitted separately at every wave vector, the angular distinction lacks this operational calibration.

The [calculation](derivative.py) checks exact Laurent moments, the filtered curl, its rank and the transverse coefficients on finite meshes. It isolates the projector term from the channel sampling loss. These constructions show why the original fourth-order limit depends on a choice of local dynamics. Selecting those dynamics from a physical principle remains open.

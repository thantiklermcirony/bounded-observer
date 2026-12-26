# What a passive recorder can learn about the waves that move it

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md)

An emitter has to spend energy. A recorder can take energy out of the very motion one wants to measure. Can the observer still recover the law the waves would have followed with both devices removed?

Here the emitter and receiver are the same local oscillators. They start with a finite amount of kinetic energy. The measured field pushes back, and writing to a mechanical memory damps the oscillators. At the end the readings are bounded spatial integrals of the stored displacements. The oscillator frequency, strength of attachment, damping and overall gain can all be unknown.

## 1 · What the count means

Take two coupled scalar waves in three spatial coordinates as the candidate medium. Allow a competitor to contain **any finite number** of waves in the family below. All start at rest. A bare response is the retarded map from a forcing on the first wave to that wave in the absence of the apparatus. Use bounded parameter ranges with a common positive lower mass bound. The candidate coupling and the connection to the recorder stay away from zero.

**Theorem.** There is a sufficiently short fixed trial in which the following counts suffice. All reported numbers are linear integrals of one final physical record.

| Knowledge of the launch profile | Learn the two-wave candidate and the identifiable instrument parameters | Also certify its bare response against larger competitors |
|---|---|---|
| Known spatial shape, unknown amplitude | 25 | 26 |
| Unknown spatial shape and amplitude | 59 including 34 shape moments | 60 including those moments |

For exact certification, a match to the candidate implies equality of every future bare response through the same wave coordinate from rest. The last column uses an existence argument for one weighted integral. Keeping the three terms of that integral separate gives **28 or 62** readings with simpler specified weights. With bounded measurement error, the later responses are controlled on each fixed finite time and frequency range. We do not infer a total field count.

For the first row, 25 and 26 are minimal among smooth scalar observations with the identification and checking tasks stated in §8, on candidate ranges with interior. In the second row the same minimality applies if recovery of those 34 moments is required. No minimality for unknown launch shape with unrestricted nuisance moments is asserted.

Only the product of launch amplitude and readout gain is identifiable. The resonators remain fixed in the lab. For unknown material timing see [a clock from the record](Clock.md). The trial here uses a calibrated coordinate chart, a bounded aperture, a known recorder design and a supplied preparation. These assumptions are consequential. Real-valued reports at perfect precision are an idealization. The theorem gives no claim about the number of raw sensors, bits or attainable accuracy.

## 2 · A receiver with a physical memory

Let $\phi=(\phi_1,\ldots,\phi_N)$ have diagonal principal operators

$$
 L_i=(\partial_t+\alpha_i\cdot\nabla)^2-G_i:D_x^2 ,
 \qquad G_i-\alpha_i\alpha_i^T>0 .
$$

The laboratory is inside all the wave velocity sets. They can have different shapes, tilts and orientations. The bare mass matrix $M$ is real symmetric. Use $e_1$ for the first wave coordinate. In a bounded region $D$ place a continuum of scalar resonators $q(t,x)$, each at rest in the lab. To each attach a string $z(t,x,s)$ with material coordinate $0\le s\le d$. There is no spring or data link joining resonators at different $x$. Set the string speed to one in the chosen material units. For $`t<d`$ the equations are

```math
 \begin{aligned}
 L_i\phi_i+(M\phi)_i &= k\,{\bf1}_D q\, (e_1)_i ,\\
 q_{tt}+\nu q-k\phi_1&=\gamma z_s(t,x,0),\\
 z_{tt}&=z_{ss},\quad z(t,x,0)=q(t,x),\quad z_s(t,x,d)=0 .
 \end{aligned}
```

In the first equation extend $q$ by zero. Here $\gamma>0$ is both the linear density and the tension in these units. The same $k$ in the two equations enforces reciprocity. Assume

```math
 \lambda I\le {\cal M}=\begin{pmatrix}\nu&-k e_1^T\\-k e_1&M\end{pmatrix}\le L I,
 \qquad \lambda>0,\qquad k>0 .
```

Changing the orientation of a field can absorb a coupling sign. All displacement and velocity data are zero except $q_t(0,x)=a f(x)$. Use $f\ge0$ smooth with integral one, fixed bounded support allowance and bounded $L^2$ norm. The unknown $a>0$ supplies the energy. The final readout is $b z(T,x,s)$ with unknown constant gain $b>0$. Only $\beta=ab$ is identifiable from displacement measurements. Parameters, including positive $a,b,\gamma,k$, lie in bounded ranges with positive lower bounds on these four quantities. There is a known upper bound $C$ on coordinate propagation speeds. The candidate two-wave parameters and instrument parameters lie in a compact allowed set, with coupling $g=|M_{12}|$ bounded below by $g_0>0$.

The source stops at preparation. For $`0<T<d`$ the zero initial string has the explicit solution

```math
 z(T,x,s)={\bf1}_{s\le T}q(T-s,x),\qquad
 z_s(t,x,0)=-q_t(t,x).
```

The formula holds in the energy sense across the leading edge. The resonator therefore experiences damping $\gamma q_t$. An outgoing displacement stored at position $s$ records the earlier state at $T-s$. No reflected signal has returned. This is a finite-time memory.

Let $\mathcal E$ be half the sum of

- $`\int (|\phi_t|^2+\sum_i|\nabla\phi_i|^2_{G_i-\alpha_i\alpha_i^T}+\phi^TM\phi)\,dx`$,
- $`\int_D(q_t^2+\nu q^2-2k q\phi_1)\,dx`$,
- $`\gamma\int_D\int_0^d(z_t^2+z_s^2)\,ds\,dx`$.

It is positive definite in the dynamical variables with the boundary constraint. Multiplication by the velocities gives conservation. The mixed drift terms integrate to zero by spatial divergence. The string flux cancels the force at the attachment point. In particular

```math
 \mathcal E(T)=\mathcal E(0)=\tfrac12 a^2\|f\|_2^2,\qquad
 \mathcal E_{\rm string}(T)=\gamma\int_D\int_0^T |q_t|^2\,dt\,dx .
```

These costs include the emitted field outside the device. They exclude assembly, reset and interpretation of the stored displacements.

Use a fixed $`T_0<d`$ and size $D$ to contain every allowed source support enlarged by $CT_0$ with margin. Each free wave propagates in its own translated ellipsoid by a linear change of coordinates. Resonators are spatially stationary. Iterating the local mass and oscillator couplings shows that this region suffices up to $T_0$. Indeed each term travels along concatenated segments with speeds bounded by $C$, and the time-integral series converges on that interval. The free sine propagators have spatial $L^2$ norm at most their time lag by spatial Fourier transformation, and the oscillator propagator is bounded on compact times. We may thus compute the moments up to $T$ using a uniform oscillator medium and no spatial boundary.

## 3 · A direct formula for removing the instrument

For a spatial covector $n$ and real argument $h$ near zero write

```math
 F(h)=\int e^{h n\cdot x} f(x)\,dx,\qquad
 Y(t,h)=b\int_D e^{h n\cdot x}q(t,x)\,dx.
```

All uses of these expressions below involve only spatial polynomial moments through degree four. For uniform oscillator equations continued with outgoing damping, the time Laplace transform at sufficiently large $p$ gives

$$
 \widehat Y(p,h)=\beta F(h) Q(p,h),\qquad
 Q=e_0^T\left(p^2 I+\gamma p E+{\cal M}-2ph A-h^2B\right)^{-1}e_0 .
$$

Here $e_0$ is the oscillator coordinate, $E=e_0e_0^T$, and $A,B$ are diagonal with zero oscillator entries. Their wave entries are $n\cdot\alpha_i$ and $n^T G_i n-(n\cdot\alpha_i)^2$, respectively. The signs follow from integrating the spatial derivatives by parts. This continuation only computes the pre-reflection solution. The observer needs no transform over an infinite observation time.

Let $R$ denote the bare wave resolvent in that formula, obtained by dropping the oscillator row and column before inversion. Eliminating the wave variables gives the exact identity

$$
 Q^{-1}=p^2+\gamma p+\nu-k^2 R_{11}. \tag{1}
$$

This treats both emission and the return force. Inferring $R_{11}$ requires the term $\gamma p$ even when the string has no initial excitation. Calibrating only a multiplicative gain would leave a spurious frequency dependence.

## 4 · Which coefficients carry the information?

We first analyze Taylor coefficients as a mathematical device. Section 7 replaces all such quantities by bounded integrals. A subscript $(j,r)$ means the coefficient of $h^j$ in the $`r`$th **right time derivative** at zero, or equivalently the coefficient of $h^j p^{-(r+1)}$ in the large-$`p`$ expansion. We use $Q_{j,r}$ for the impulse kernel of $Q$ and $Y_{j,r}$ for the measured displacement. Then

```math
 Y_{j,r}=\beta\sum_{m=0}^j F_m Q_{j-m,r},\qquad
 F_m=\int (n\cdot x)^m f(x)\,dx/m! .
```

In particular $Q_{0,1}=1$ and $Q_{j,1}=0$ for $j>0$. The unknown shape case adds the 34 moments $`\int x^\xi f(x)\,dx/\xi!`$ with $1\le|\xi|\le4$ in three spatial coordinates. Obtain them from the corresponding time-order-one spatial coefficients and $Y_{0,1}=\beta$. An arbitrary spatial gain pattern would invalidate this identity.

Use the following 25 entries of $Y$.

| Spatial order | Directions | Time orders | Number |
|---|---|---|---|
| 0 | independent | 1, 2, 3, 5, 7, 9, 11 | 7 |
| 1 | three coordinate axes | 6, 10 | 6 |
| 2 | axes and their three pairwise sums | 7, 11 | 12 |

The bare candidate has oriented wave mass block $`\left(\begin{smallmatrix}\mu&-g\\-g&\rho\end{smallmatrix}\right)`$. For an arbitrary competitor let $`g=\|\mu e_1-Me_1\|`$ where $\mu=e_1^TMe_1$. When $g>0$, set $w=(\mu e_1-Me_1)/g$ and use the field-space basis $e_0,e_1,w$ and its orthogonal complement. The full mass and two directional matrices take the form

```math
 {\cal M}=
 \begin{pmatrix}
 \nu&-k&0&0\\
 -k&\mu&-g&0\\
 0&-g&\rho&l^T\\
 0&0&l&H
 \end{pmatrix},\qquad
 A=\begin{pmatrix}
 0&0&0&0\\
 0&a_1&0&0\\
 0&0&a_2&v^T\\
 0&0&v&A_\perp
 \end{pmatrix}.
```

Use $b_1,b_2,z_n,B_\perp$ in the same positions for $B$. Here $z_n$ is a vector of spatial coefficients, distinct from the string displacement $z(t,x,s)$. Write $v=v_n$. The compression $\rho$ is $w^TMw$. A coupling to the complementary coordinates can hide in $l,v_n,z_n$.

### Coefficient calculation

For $x=1/p$ the expansion of $Q$ is the $(0,0)$ entry of

$$
 x^2\sum_{m\ge0}(-\gamma x E-x^2{\cal M}+2xh A+x^2h^2B)^m . \tag{2}
$$

In a matrix product returning to the oscillator, a mass factor uses two powers of $x$, damping one, a drift one and a spatial form two. A visit to $e_1$ takes at least one mass factor in each direction, and a visit to $w$ takes two in each direction. The leading new terms at zero spatial order in the seven time orders displayed above are

$$
 1,\quad -\gamma,\quad \gamma^2-\nu,\quad
 k^2,\quad -k^2\mu,\quad k^2 g^2,\quad -k^2g^2\rho .
$$

In the final four entries add the polynomial in previously recovered quantities from (2). Equivalently subtract the series for the shorter chain with the new coefficient absent. Each leading term comes from the shortest visit reaching the new entry and returning. Complementary mass coupling $l$ first enters at time order 13. If $g=0$ the expansion terminates in the two-coordinate block and already disagrees at order 9 with a matched coupled candidate.

At spatial order one the first appearances of $a_1,a_2$ are $2k^2a_1$ and $2k^2g^2a_2$. At order two the new terms are

```math
 k^2(b_1+4a_1^2),\qquad
 k^2g^2(b_2+4a_2^2+4\|v_n\|^2).
```

Indeed at the shortest visit to $w$ one can insert $B$ once or $2A$ twice, and $`w^TA^2w=a_2^2+\|v_n\|^2`$. Lower terms are fixed by the earlier measurements. Products with a source moment $F_m$ also use earlier coefficients. In particular $Q_{1,11}$ cannot contain $v_n$ since leaving $w$ via one drift needs a further mass step to return and hence time order at least 12. For a genuine two-wave law $v_n=0$. The six values $b_i+a_i^2$ determine $G_i$ by polarization and the three $a_i$ values determine the drifts.

Thus the 25 entries recover the 21 physical wave parameters and $\nu,k,\gamma,\beta$ within the candidate class. Against a larger competitor the same calculation initially recovers only the apparent coefficient $`b_2+4\|v_n\|^2`$. In particular matching the 25 entries need not establish the geometry.

## 5 · A check for all hidden coordinates

For the three coordinate axes $\mathcal A$ and six directions $\mathcal D$ used above, take

$$
 m=Y_{0,13},\qquad
 X=-\sum_{n\in\mathcal A}Y_{2,13}(n),\qquad
 Z=\sum_{n\in\mathcal D}Y_{4,13}(n).
$$

Use $\delta$ for competitor minus candidate, $\epsilon$ for the largest discrepancy of the first 25 entries and of the 34 additional entries if required. In the known shape case $f$ is fixed. Write

```math
 K=\|l\|,\qquad V=\max_{\mathcal D}\|v_n\|,\qquad
 W=\max_{\mathcal D}\|z_n\| .
```

For sufficiently small $\epsilon$, the competitor must have $g\ge g_0/2$ by §4. Let $D_0$ be the sum of absolute discrepancies of the projected coefficients, apparatus parameters including $\beta$, and launch moments through order four. Count the projected directional coefficients $a_i,b_i$ on the six directions. The triangular inversion with bounded denominators gives

$$
 D_0\le C(\epsilon+V^2).
$$

All these discrepancies except those of $b_2$ are $O(\epsilon)$, and $`\delta b_2=-4\|v_n\|^2+O(\epsilon)`$. The constants below are independent of the number of waves. The following inequalities are the crucial signs,

```math
 \begin{aligned}
 \delta m&\ge c K^2-C\epsilon,\\
 \delta X&\ge c V^2-C(\epsilon+K^2+K(V+W)),\\
 \delta Z&\ge c W^2-C(\epsilon+(K+V)^2+(K+V)W) .
 \end{aligned} \tag{3}
```

Here and below $c,C$ may change between inequalities.

**Mass.** At time order 13 the shortest visit to the complement using only the mass terms has contribution $`\beta k^2g^2\|l\|^2`$. It takes six mass factors and all other terms in the difference are $O(\epsilon)$.

**Drift.** Temporarily set $l=0$, match the projected mass, damping, gains, launch moments, drifts and $b_1$ exactly, and set the projected $b_2$ equal to its candidate value minus $`4\|v_n\|^2`$. Keep all other blocks. These intermediate coefficient calculations need no realization as physical fields. With $R_0=(p^2I+\gamma p E+{\cal M})^{-1}$ at these corrected values, write $d_0=w^TR_0 e_0=k g p^{-6}+O(p^{-7})$. At spatial order two the exact difference in $Q$ from the candidate is

```math
 d_0^2\left[-4\|v_n\|^2+4p^2 v_n^T(p^2 I+H)^{-1}v_n\right].
```

This follows from one insertion of $B$ or two insertions of $2pA$ in the inverse. The zero and first orders match identically in this comparison. The coefficient of $p^{-14}$ in the difference is $-4k^2g^2v_n^T H v_n$. Since $H\ge\lambda I$, the sign in the definition of $X$ makes this a positive test. The axial sum controls $V^2$ by linearity in $n$.

**Shape.** Temporarily correct all projected coefficients to the candidate, set $l=0$ and $v_n=0$, and keep the $z_n$ blocks. Through spatial order three every product agrees with the candidate. At order four the only additional paths leaving the plane use two $B$ insertions. Their contribution is

$$
 d_0^2 z_n^T(p^2 I+H)^{-1}z_n .
$$

Thus the time-order-13 coefficient in $Y$ has positive excess $`\beta k^2 g^2\|z_n\|^2`$.

**Errors from the temporary corrections.** Each Taylor coefficient is a finite sum of matrix products against unit vectors, with uniformly bounded operator norms since all speeds and mass coefficients have fixed bounds. A speed bound controls both $|n\cdot\alpha_i|$ and $\sqrt{n^TG_i n}$ by taking the two extreme velocity projections. All differences due to changes of the projected coefficients and shape moments are bounded by a constant times the sizes of those changes. For changes of cross blocks use reflection of the complement. Simultaneously negating $l,v_n,z_n$ leaves every measured coefficient unchanged. Every nonconstant term in the cross blocks thus has at least two such factors. Restoring $l$ in the drift comparison costs $O(K(K+V+W))$ and all its other corrections cost $O(\epsilon)$. Restoring the mass and drift cross blocks in the shape comparison costs $O((K+V)(K+V+W))$ and the projected corrections cost $O(\epsilon+V^2)$. This proves (3), including contributions from raw launch moments.

## 6 · One check in place of three

Choose weights $P,D_1>0$ for the prescribed range and form

$$
 U=P m+D_1 X+Z .
$$

There is a choice with

$$
 \delta U\ge c'(K^2+V^2+W^2)-C'\epsilon . \tag{4}
$$

To see this, first absorb the mixed term in the last line of (3) by $2ab\le\eta a^2+b^2/\eta$. This leaves at least $cW^2/2-C_1(\epsilon+K^2+V^2)$. Choose $D_1$ large enough to dominate the negative $V^2$ coefficient by half of $D_1 cV^2$. Absorb $D_1 C K(V+W)$ into half the remaining positive $V^2,W^2$ terms and a fixed multiple of $K^2$. Choose $P$ large enough to dominate all negative $K^2$ terms. These choices depend only on bounds for the class, before knowing the candidate.

Put $\Delta=D_0+K^2+V^2+W^2$. For small initial discrepancies this yields $\Delta\le C(\epsilon+|\delta U|)$. Separation of the three tests is equally sufficient. For exact matches all cross blocks vanish and the projected coefficients agree. The two-wave plane in the bare medium is invariant under the mass, the drift components and the spatial forms. For the last implication use $G(n)=B+A^2$ on the wave coordinates, then polarize. All forcing and readout on the first coordinate remain in this plane, so the entire bare response from rest coincides.

For finite errors, at any bounded spatial frequency and over any bounded future time interval the bare visible impulse multipliers differ by at most $C\Delta$. Indeed at spatial frequency $\xi$ the wave equation for the impulse solution has the form $Y''=-2iA_\xi Y'-(M+B_\xi)Y$ with $Y(0)=0$, $Y'(0)=e_1$, now on wave coordinates only. Its first-order matrix is bounded uniformly over the frequency band. The exponential and its first two parameter derivatives are bounded independently of dimension by expanding the power series and counting insertion positions. Reflecting the complement again gives zero first derivative in the cross blocks at zero. Removing them therefore costs $O(K^2+V^2+W^2)$ and correcting the projected block costs $O(D_0)$. This is a bounded-band, finite-horizon conclusion. Nothing forces it to remain accurate at unbounded frequencies or times.

## 7 · Finite readings, without differentiating noisy data

For each required time order $r\le13$, choose the unique polynomial $P_r$ of degree at most 13 satisfying

```math
 \int_0^1 P_r(y)y^j/j!\,dy={\bf1}_{j=r},\qquad 0\le j\le13 .
```

The polynomial Gram matrix is positive definite. For a scalar moment history $h$ replace its indicated derivative by

```math
 {\cal L}_{r,T}h=T^{-r-1}\int_0^T P_r(t/T) h(t)\,dt.
```

Use the same combinations as above, including the combined test if requested. These are fixed bounded linear integrals of $b z(T,x,s)$ with weights obtained by $t=T-s$. The spatial factors are $(n\cdot x)^j/j!$ or the listed multi-index weights. The apparatus does not need to preserve the field beyond the finite aperture. For fixed $T$ each weight can also be approximated in $L^2$ by finitely many cell averages. The resulting error is bounded by the weight approximation error times $`\|b z(T)\|_2`$, which is at most $bT\sqrt{2\mathcal E(0)}$ by integrating $q_t$ and using the energy bound.

Taylor's formula gives a replacement error bounded by $C T^{14-r}\sup_{[0,T]}|h^{(14)}|$. Merely controlling this error on individual trials would leave a bias even with perfect readings. For **differences** between systems the required bound is stronger,

```math
 \sup_{[0,T_0]} |(h-h_*)^{(14)}| \le C\Delta . \tag{5}
```

Here $`*`$ denotes the candidate, with the competitor plane defined as in §5. To prove (5), expand the uniform oscillator equation through order four in the spatial argument. The vector coefficients $y_j$ have zero initial positions and velocity $a F_j e_0$, and satisfy

$$
 y_j''=-\gamma E y_j'-{\cal M}y_j+2A y_{j-1}'+B y_{j-2}
$$

with negative indices zero. Equivalently multiply these states by $b$ and use initial velocities $\beta F_j e_0$. The first-order system has ten vector slots and bounded matrix norm independent of the field count. Its fourteenth time derivative multiplies the exponential by the fourteenth power of that same matrix. On the bounded interval the first two coefficient derivatives are again bounded independently of dimension. The reflection argument in §6 applies verbatim, including the measured component and the initial data. This proves (5).

Let $d_T$ be the maximum absolute discrepancy of the actual integral reports. The error for individual trials is uniformly $O(T)$ for $T\le1$. Thus for sufficiently small fixed $T$ and small $d_T$ the preliminary entries are close enough to place the competitor in the range where $g\ge g_0/2$ and (4) applies. Now (5) bounds each discrepancy of ideal coefficients by the corresponding measured discrepancy plus $C T\Delta$. The same applies to the chosen combination. Consequently

$$
 \Delta\le C_2 d_T+C_3 T\Delta .
$$

Choose $T$ once more with $C_3T<1/2$. Then $\Delta\le2C_2d_T$, and an exact match forces exact reduction. If both laws are genuinely two-wave, all cross blocks are absent and §4 alone yields the same estimate using just the first group of reports. This proves the sufficiency counts.

The $L^2$ norm of a time weight grows as $T^{-r-1/2}$. For the last check this is $T^{-27/2}$. If a record has $L^2$ error at most $\eta$, a report with full spatial and temporal weight $w$ can err by $`\eta\|w\|_2`$. A comparison must include that allowance and any fit discrepancy in $d_T$. This argument proves existence of a short enough duration, with no claim of practical sensitivity. The weights can be expensive even when preparing and moving the waves costs little.

## 8 · Lower counts and what is still supplied

On a candidate set with interior there are 21 bare parameters after sign choices. The apparatus adds four identifiable ones. Treating the spatial distribution as unknown and demanding its moments through order four adds 34 more. Those 34 moments vary on an open set. Around a smooth launch profile positive on a small open ball, add small smooth perturbations supported there with zero integral. Their moment map is onto because a polynomial of degree at most four constant against all such perturbations must be constant on the ball, hence everywhere. Choose a finite-dimensional smooth family realizing those independent variations and allow strict margins in the launch bounds.

Among smooth scalar reports of the accessible record, fewer outputs than these parameter counts cannot identify the required quantities on an open set. At a point of maximal differential rank use independent outputs together with unchanged coordinates as local coordinates. By maximality the remaining outputs cannot vary along the unused directions. This gives indistinguishable nearby points. With exactly the parameter count, identification forces full rank somewhere and hence a neighbourhood in the image by the inverse function theorem.

Now replace the hidden wave of that interior candidate by two copies with the same drift and form. In the equal combination keep its original mass and coupling to the visible wave. Give the orthogonal combination a separate allowed mass and no coupling. The entire accessible record is unchanged. Perturb their two spatial forms by opposite small symmetric matrices. This leaves the averaged hidden form fixed and creates a nonzero $z_n$ in at least one tested direction. Continuity puts the reports inside the neighbourhood just described. They match some true two-wave candidate.

The perturbed **bare** response cannot equal that of any two-wave law. In the bare resolvent its spatially constant part is

$$
 \left(p^2+\mu-\frac{g^2}{p^2+\rho}\right)^{-1}.
$$

This fixes the mass coefficients by expansion at infinity. Its first directional order fixes both drifts and the second fixes both spatial forms, because there is no drift leakage in this perturbation. Explicitly the first expansion has columns $2p r^2,2p d^2$ where $r,d$ are the two entries of the first column of the bare zero-spatial resolvent. Their ratio varies with $p$ since $d/r=g/(p^2+\rho)$. After subtracting the known drift term the second expansion has columns $r^2,d^2$. The fourth directional order then has the extra strictly positive term $d^2 z_n^T(p^2 I+H)^{-1}z_n$ for some $n$. Equality for all sources would imply equality of these expansions by finite propagation and transformation of the impulse kernel. This contradiction proves that one more scalar is necessary for checking under the stated continuity and identification requirements.

**Scope.** What is internal here is a finite-energy launch, reciprocal field interaction and a mechanical record with a calculable cost and reaction force. A spatial chart, calibrated string coordinate and speed, alignment of the recording time, a common gain across the record, an array with the specified architecture, preparation from rest and access to the final bounded integrals are still supplied. We have not derived their manufacture, a permanent archive, synchronization, reset or an autonomous decision maker. In particular a different unknown gain at every point of the string would amount to fitting an unknown function of time. The scalar calibration proved here does not remove that ambiguity.

## 9 · An integer check on the order-13 tests

In one selected spatial direction take $\gamma=3$, $k=g=1$, $\nu=5$, $\mu=8$, $\rho=7$, $a_1=1$, $a_2=2$, $b_1=11$, $b_2=8$. To the candidate add one complementary coordinate with $H=4$, $A_\perp=2$, $B_\perp=10$, initially with $l=v_n=z_n=0$. Compare three separate changes, each from this baseline.

1. Take $l=1$.
2. Take $v_n=1$ and change $b_2=B_\perp=4$ to retain the apparent shape while the hidden drift splits.
3. Take $z_n=1$.

These are admissible in the chosen direction. In case 2 the last two $B$ coordinates are scalar on their block. In case 3 the last two $A$ coordinates are scalar on their block. Thus one can diagonalize both spatial matrices together, transforming the symmetric mass by the same change. The spatial forms follow from $G(n)=B+A^2$ and can be completed with unit transverse speeds and zero transverse drift.

For exact integer arithmetic set $c_{0,j}=0$, $c_{1,0}=e_0$, $c_{1,j}=0$ for $j>0$ and negative-index terms zero. Iterate

$$
 c_{r+2,j}=-\gamma E c_{r+1,j}-{\cal M}c_{r,j}+2A c_{r+1,j-1}+B c_{r,j-2}.
$$

Then $Q_{j,r}=e_0^Tc_{r,j}$. Through the selected entries of §4 all four systems give the same values in this direction. The zeroth-order list is $(1,-3,4,-28,-62,666,1255)$, the first-order list is $(2,-268)$ and the second-order list is $(15,-1768)$. At order 13 the values are

| Case | $Q_{0,13}$ | $Q_{2,13}$ | $Q_{4,13}$ |
|---|---|---|---|
| Baseline | −20283 | 22455 | 2738 |
| Mass | −20282 | 22455 | 2738 |
| Drift | −20283 | 22439 | 3010 |
| Shape | −20283 | 22455 | 2739 |

The drift change affects the fourth-order test as well, one reason to weight the lower-order checks in (4). These are exact transfer coefficients before multiplying by the launch profile and gain. They are not measured values or finite-window accuracies.

# Charged dust that sources its own test geometry

**Daniel John Murray · The Bounded Observer · R231 · Conditional result for review**

[Overview](README.md) · [Reproduction script](dust.py) · [Checks](dust.txt)

## 1 · What the example settles

Can the contrast between a material average and a volume average occur on actual solutions of a matter theory, with the counted material contributing to gravity? **Yes within a classical model.** Use static, electrically supported dust in Einstein–Maxwell theory. The densities can be smooth, nonnegative and of compact support in an asymptotically flat spacetime. In the region sampled they are strictly positive. All source stresses remain bounded as the geometries converge through two derivatives. An alternative gravitational equation applied to the *same* geometries can nevertheless demand an unbounded negative average energy per tagged particle.

Here is the precise scope. Let $\mathcal E(F)$ be the inverse-metric bulk variation of the action with density $\sqrt{|g|} F(R,P,G,Q)$, where $F$ is smooth, $P$ is the Pontryagin scalar, $G$ the Euler scalar and $`Q=\mathrm{Ric}_{ab}\mathrm{Ric}^{ab}`$. Use signature $+---$, curvature $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$, $\varepsilon^{0123}=1/\sqrt{|g|}$, $P=\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}/2$ and $G=\mathrm{Riem}^2-4Q+R^2$. Consider the accessible interior

```math
 \mathcal D=\{P=0,\ R<0,\ Q>R^2,\ G>2R^2/3-2Q\}.
```

* Requiring just a **lower bound** along each of the tagged energy experiments below is equivalent on $\mathcal D$ to $F(R,0,G,Q)=aR+cG+d_0$ with constant coefficients.
* Requiring also bounded tagged momentum components in the dust frame forces $F_P(R,0,G,Q)=b$ constant. Together these conditions give the same bulk response as $aR+d_0$ there. The test leaves the freedom $P^2 H(R,P,G,Q)$ locally, for any smooth $H$.
* Requiring the actual Einstein source normalization and zero cosmological term further gives $a=1,d_0=0$ by matching the Einstein equations on the family.

The reference solutions use Einstein gravity. This is an inverse comparison with other laws for shared data. A competing theory can escape by predicting different equilibria, making them inaccessible or changing the matter model. The experiment allows different static preparations. It does not realize the identical initial slab and free geodesic motion of R230.

## 2 · Positive sources, including the counters

Use geometrized units and the [charged dust solutions of Gürses](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.58.044001), also derived in [Varela, section 2](https://arxiv.org/pdf/gr-qc/0201073). Write

```math
 g=N^2dt^2-h_{ij}dx^idx^j,\quad N=U^{-1},\quad h=U^2 I,\quad
 u=U\partial_t,\quad A=-N\,dt,\qquad
 4\pi\rho=-\Delta U/U^3 .
```

The Euclidean derivatives here are a choice in this explicit solution. Spatial geometry inside it has metric $h$. Assume $U>0$, $\Delta U\le0$. With $\mathcal F=dA$, Maxwell's equation $\nabla_a\mathcal F^{at}=4\pi\rho u^t$ follows directly from $\sqrt{|g|}=U^2$. The lower spatial acceleration is $-\partial_i\log N=\mathcal F_{it}u^t$. Charge per rest mass is one. Any split into stationary species of that same ratio obeys the force and number equations separately. The split leaves total stress and current unchanged.

In an orthonormal spatial frame for $h$, put

```math
 d=-\Delta U/U^3,\quad E_i=\partial_i U/U^2,\quad e=|E|^2,\quad
 C=N^{-1}\mathrm{Hess}_h N=-U_{,ij}/U^3+4EE^T-eI .
```

Thus $`L=\mathrm{tr}\, C=d+e`$. Static curvature gives $\mathrm{Ric}(u,u)=L$, $`\mathrm{Ric}_{0i}=0`$ and the spatial Ricci block of spacetime is $`B=\mathrm{Ric}_h-C=L I-2EE^T`$. The Einstein tensor has rest component $2d+e$ and spatial block $eI-2EE^T$, exactly $8\pi$ times the combined dust and electric stress. Define

```math
 J=\mathrm{Ric}_h-\tfrac12R_h I=C-dI-2EE^T,\qquad
 Z=C-EE^T-dI/3 .
```

Direct contraction gives

$$
 R=-2d,\quad Q=4(d^2+de+e^2),\quad P=0,\quad
 G=8J:C=8|Z|^2-2Q+2R^2/3 .
$$

For the Euler formula use $`\mathrm{Riem}^2=4|C|^2+4|\mathrm{Ric}_h|^2-R_h^2`$ in three spatial dimensions. All curvature components with an odd number of time indices vanish. At fixed interior invariants, $d,e,|Z|$ are determined. The direction of $E$ and shape and orientation of the traceless symmetric $Z$ are free. Indeed, at a point choose any $U>0$, prescribe the gradient from $E$ and the Hessian from $C$. Its trace has the required negative sign.

**A global realization of each such jet.** Take $`U=1+\int S(z)/|x-z|\,d^3z`$ and target $U(0)=2$. In a ball of radius $\ell$ put a smooth radial $S$ of compact support equal to $8d/(4\pi)$ near its centre. Its potential contributes $O(d\ell^2)$ to $U(0)$ and gives the required trace. In $2\ell<|z|<3\ell$ add a nonzero nonnegative smooth radial bump times a combination of angular harmonics of degrees 0, 1 and 2. For a radial factor $b(r)$, the coefficient multiplying the corresponding solid harmonic inside the shell is its angular coefficient times

$$
 \frac{4\pi}{2j+1}\int b(r)r^{1-j}dr,\qquad j=0,1,2 ,
$$

by the expansion of $1/|x-z|$ at $x=0$. Use a rescaled fixed bump. Fix the monopole to give the remaining constant. The coefficients needed to supply any fixed gradient and traceless Hessian are respectively $O(\ell)$ and $O(\ell^2)$ relative to the positive monopole. For small $\ell$ the shell is everywhere nonnegative. This realizes the required data with bounded smooth $S\ge0$ and $\rho=S/U^3$. The bound need only be uniform along the frequency sequence for one background.

## 3 · The tagged test

In a small box in the positive core take a coordinate $x$ along any fixed spatial direction. Replace $U$ by

$$
 U_n=U+n^{-5/2}\chi\cos(nx)
$$

with a smooth cutoff $\chi$ equal to one around the box, supported strictly in the core. For sufficiently large integers $n$ this preserves positive density there, leaves the exterior unchanged and converges in $C^2$. Even the dust density converges uniformly. The total rest mass per coordinate volume in units of $1/(8\pi)$ is $m_n=8\pi\rho_n U_n^3=-2\Delta U_n$. Take a fixed small $`m_*>0`$. For two alternative assignments use a tagged population of coordinate density

```math
 m_{\pm}=m_*(1\pm n^{-1/4} s(nx)),\qquad s=\cos\ \text{or}\ \sin .
```

Use smooth spatial cutoffs outside the box, leaving the complementary population $m_n-m_\pm\ge0$. Both contribute to gravity. They can also coexist as two tags plus a remainder if $`2m_*`$ is sufficiently small. Fix a nonzero smooth nonnegative spatial weight $W$ of compact support in the box and give each worldline the same proper-time gate of unit integral. As the geometry is static this leaves only the spatial integral. For a candidate energy $Y_n=\mathcal E(F)(u_n,u_n)$ take

```math
 M_\pm=\frac{\int Wm_\pm Y_n\,d^3x}{m_*\int W\,d^3x},\qquad
 \frac{M_+-M_-}{2}=n^{-1/4}\langle s(nx)Y_n\rangle_W .
```

Normalizing by each actual tagged count instead changes the prefactor by a ratio tending to one. The sum $M_++M_-$ stays bounded. Indeed its weight is fixed in coordinates. This integral is the first metric variation against the smooth test $W u_n^a u_n^b/\sqrt{|g_n|}$ times a fixed normalized time weight. Treat the test as fixed at each variation. The unintegrated variation uses only two derivatives of the metric and test, all uniformly bounded. The same observation applies to a mixed contraction with a smooth algebraic rest frame. Consequently a divergent contrast drives one tagged energy to negative infinity. These tests require spatially fine correlations even though both tagged densities converge uniformly to the same function.

## 4 · What the energy alone forces

Write $f(R,Q,G)=F(R,0,G,Q)$. In this section the order of the three variables is $R,Q,G$. Static lapse variation holds $h$ fixed, so $P$ remains zero. Put $T^{ij}=\partial f/\partial C_{ij}$ with $h$ and $`\mathrm{Ric}_h`$ fixed. Varying $N\sqrt{h} f$ and integrating the Hessian of $\delta N$ twice gives the exact static identity

$$
 \mathcal E(F)(u,u)=-\tfrac12\big[f-T:C+D_iD_j T^{ij}\big],
$$

where $D$ is the spatial covariant derivative. The factor follows from $\delta g^{00}=-2\delta N/N^3$. One may integrate over a periodic time coordinate solely for the static variation or use a compact time test, whose time derivatives integrate to zero. The lapse is varied independently of the spatial metric before evaluating the result on the dust family.

Let $p$ be the spatial *unit* direction dual to $dx$ in the $h$ frame, $v=(E\cdot p)^2$, $w=J_{pp}$. Vary $C$ by $`r\,pp^T`$ at fixed $h$. The derivative of $(R,Q,G)$ in $r$ is

$$
 l=(2,\ 4v,\ 8w).
$$

Indeed $R=2L-R_h$, $Q=L^2+|B|^2$, $G=8J:C$. Next vary the coordinate Hessian $U_{,ij}/U^3$ in direction $pp^T$ in the aligned axes, with $U$ and its gradient held fixed. Its first changes in $d,C,J$ are $-1,-pp^T,I-pp^T$, respectively. Thus $l$ does not change and the derivative of $(R,Q,G)$ is

$$
 k=(2,\ -4(2d+e),\ 8(e-2v-2w)).
$$

It follows that the fourth derivative coefficient in the dust energy is exactly the contraction $l^T f'' k$ times geometric factors. More explicitly, writing all smooth coefficients at the background,

```math
 Y_n=-\frac{n^{3/2}}{2U^5}\cos(nx)\,l^T f'' k+O(n).
```

Two spatial derivatives on $T$ supply $U^{-2}$ and the Hessian change supplies $U^{-3}$. Changes in their smooth coefficients through second order are $O(n^{-1/2})$. Products of third derivatives cost at most $O(n)$. All errors are uniform on compact subboxes. A nonzero coefficient anywhere gives order $n^{5/4}$ in the cosine contrast after shrinking the box to a single sign. Here and below a squared sine or cosine averages to $1/2$ with smooth coefficients by integration by parts.

At any fixed point of $\mathcal D$, the pair $(v,w)$ runs over a set with interior. Rotate $E$ relative to $p$, then vary the traceless symmetric $Z$ with its positive norm fixed. In fact $w=Z_{pp}-2d/3-v$. The polynomial $l^T f'' k$ must vanish in both parameters. Its coefficients of $w^2$, $v^2$ and then $w$ give successively

$$
 f_{GG}=0,\qquad f_{QG}=0,\qquad f_{RG}=0 .
$$

The remaining identity implies that the $R,Q$ Hessian kills $(2,-4(2d+e))$ for every $d,e>0$. In the coordinates $(d,e,|Z|)$ this vector is the negative of the $d$ derivative of $(R,Q)$. Hence $f_R=A(e)$ and $f_Q=B_0(e)$. Equality of the mixed derivatives of $f$ in $d,e$ gives

$$
 -2A'(e)+4(2d+e) B_0'(e)=0 .
$$

Since $d$ is free, both derivatives vanish. Together with the constant $f_G$ this leaves $f=aR+\beta Q+cG+d_0$. Connectedness follows directly from the three positive coordinates. This step alone cannot eliminate $\beta$.

### The missing squared Ricci response

For $Q$, $T=2(LI-B)=4EE^T$ on this family. With indices contracted using $h$,

$$
 \mathcal E(Q)(u,u)=-Q/2+2C(E,E)-2D_iD_j(E^i E^j).
$$

In the oscillating solutions the only divergent contribution is

```math
 -4\,n^{1/2}U^{-4}(E\cdot p)\sin(nx) .
```

It comes from the third derivative of $U$ in the last term. The remaining terms are bounded. Orient the wave so $E\cdot p$ has a strict sign locally. The sine contrast grows as $n^{1/4}$ and hence forces $\beta=0$. Conversely $aR+cG+d_0$ gives bounded energy because the constant Euler term has zero bulk variation and the other terms use at most two derivatives. Terms containing a factor of $P$ have zero lapse variation in a static metric.

## 5 · What momentum adds

Suppose the tagged mixed components $\mathcal E(F)(u,e_i)$ in a static orthonormal frame are also bounded for the two signs of the tag. They are zero for the reference source. Write $z=F_P(R,0,G,Q)$. The only remaining bulk term apart from the Einstein and constant metric terms is the weighted Pontryagin variation. The density $\sqrt{|g|}P$ is a curvature product whose variation is a divergence. For a weight $z$, integrating twice by parts and using the contracted curvature Bianchi identity gives the symmetric sum of

```math
 \varepsilon^{aicd}\left[(\nabla_a\nabla_f z)R^{fj}{}_{cd}
       + (\partial_a z)\nabla_f R^{fj}{}_{cd}\right]
```

and its $i,j$ transpose with both free indices subsequently lowered. Compare [Motohashi and Suyama, section II](https://arxiv.org/pdf/1107.3705) with the orientation and normalization above.

In the static frame the part of the $0i$ component containing spatial second derivatives of $z$ is

```math
 4\epsilon_{aid}\,(D_aD_f z) Z_{fd},\qquad \epsilon_{123}=1 .
```

To see this, use $`R^f{}_{00d}=-C_{fd}`$ and the three-dimensional identity $`R^f{}_{icd}=-\epsilon_{fis}\epsilon_{cdk}J_{sk}`$ for spatial indices. The contraction gives $`2\epsilon_{aid}(D_a D_f z)(J+C)_{fd}`$, with the trace dropping out. The term with one derivative on curvature uses $`\nabla_f R^f{}_{jcd}=\nabla_c S_{jd}-\nabla_d S_{jc}`$, where $S$ denotes spacetime Ricci. The large parts of $S_{00}$ and $S_{ij}$ after one differentiation come only from $d$ and $d I$, respectively. Thus the latter term is $4\epsilon_{aid}(D_a z)(D_d d)$ up to terms bounded by a constant times $|Dz|$. Here the final index $d$ in $\epsilon_{aid}$ denotes a spatial index.

The leading Hessian of $z$ is $`n^{3/2} U^{-5} \cos(nx)\,pp^T(\nabla_{R,Q,G} z\cdot k)`$ with an $O(n)$ remainder. The cosine test forces $\nabla_{R,Q,G} z\cdot k=0$ wherever $Zp$ is not parallel to $p$. At fixed invariants one can vary $w$ through an interval while preserving this nonparallel condition. Hence $z_G=0$ and $z$ is constant along the $d$ direction, giving $z=z(e)$.

Now choose $p$ orthogonal to $E$ at the central point and choose $Z$ with $E$ an eigenvector whose eigenvalue differs from $-d/3$. Then $De=-2(Z+dI/3)E$ is nonzero and perpendicular to $p$. In the term with the Hessian of $z(e)$, the $n^{1/2}\sin(nx)$ coefficient vanishes at that point because it is proportional to $E\cdot p$. But $D d$ has leading term $-n^{1/2} U^{-4}p\sin(nx)$. The combined sine coefficient is therefore nonzero in some component if $z'(e)\ne0$. The coefficient is smooth, so a small fixed box preserves its sign. The sine test forces $z'=0$ everywhere.

This proves the additional constant-slope assertion. Locally the invisible freedom follows by Taylor expansion in $P$ through first order with integral remainder. In particular a $P^2$ correction survives *every* experiment in this static family since $P$ is identically zero as a spacetime field. Even complete stress information here cannot exclude it.

## 6 · An explicit numerical witness

For a one-dimensional local example on $-1\le x\le1$ take

```math
 U_0=2+x/4-x^2/16,\qquad U=U_0+n^{-5/2}\cos(nx),\qquad
 W=(1-x^2)^4,\qquad m_*=1/8 .
```

The table uses this finite polynomial gate on the interval, with a zero extension of class $C^3$. The limit argument also works with a smooth compactly supported gate. Transverse coordinates factor out. Here $m_n=1/4+2n^{-1/2}\cos(nx)$. Either tagged assignment leaves positive complementary density for the displayed frequencies. The one-dimensional patch serves as a local example. The spherical construction in section 2 proves that a sufficiently small core with any specified such central jet is available in a finite source.

In this example $R=2U''/U^3$, $d=-U''/U^3$, $e=(U')^2/U^4$. The exact energies are

```math
 \begin{aligned}
 Y_{R^2}&=2R(d+e)-R^2/2-2U^{-2}(R''+U'R'/U),\\
 Y_Q&=-6d^2-12e^2-24de-4U'U'''/U^6 .
 \end{aligned}
```

Let $C_n$ be the tagged cosine half-difference for $R^2$, $S_n$ the tagged sine half-difference for $Q$, and $A_n=\langle m_n Y_{R^2}\rangle_W$ the unnormalized response of **all** dust without tag selection. The limits of $C_n/n^{5/4}$, $S_n/n^{1/4}$ and $A_n/n$ are respectively the weighted means of $-2/U_0^5$, $-2 U_0'/U_0^6$ and $-4/U_0^5$. In particular, for positive coefficient on $R^2$, the untagged energy alone already diverges negatively. The separate tags let the test choose the other sign too.

| $n$ | $C_n/n^{5/4}$ | $S_n/n^{1/4}$ | $A_n/n$ |
| ---: | ---: | ---: | ---: |
| 512 | −0.06483426 | −0.00849243 | −0.12966661 |
| 2,048 | −0.06483434 | −0.00849246 | −0.12966821 |
| 8,192 | −0.06483435 | −0.00849246 | −0.12966857 |
| 32,768 | −0.06483435 | −0.00849246 | −0.12966866 |
| Limit | −0.06483435 | −0.00849246 | −0.12966869 |

Run **python -B dust.py**. The script compares the one-dimensional expressions against a direct Euler variation of the reduced density in $N$ at 108 rational metric jets for both actions. It checks the two invariant derivative vectors and vanishing mixed derivative at 36 algebraic cases. It also compares midpoint integrations with at least 8 and 16 samples per wavelength. The general arguments, momentum classification and compact embedding are analytical.

## 7 · Physical limits

These backgrounds solve one specified matter and gravity theory. The counted particles have rest mass and charge. Their gravitational contribution is included even when the two populations are relabelled. Their equilibrium is maintained by the electric field, so they have nonzero proper acceleration in general. No stability of that equilibrium under arbitrary dynamics has been assumed or proved.

The quantity under comparison is the stress that a proposed equation would require. No apparatus for directly measuring it is asserted. The construction needs a continuum, increasingly fine preparations, exact charge matching, and access to separate tagged populations. A finite short-distance cutoff or a constitutive law forbidding density variations can end the limiting sequence. These restrictions matter when asking how the comparison could be implemented in nature.

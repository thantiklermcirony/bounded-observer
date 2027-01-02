# An exact hidden pair and three smaller controls

**R576 · Why two unobserved types can defeat the clock test**  
[Return theorem](Clock.md) · [Exact script](clock.py) · [Output](clock.txt)

In dimension $d\ge2$ there exist two periodic reversible walks on the same number of site types with the following properties.

* One is a strict periodic Delaunay walk with the facet weights and volume clock of R574. The other violates its necessary clock rule, even allowing a different choice of length units and gain.
* Mark every type except two. Every visible record has the same probability in both worlds, including the elapsed ticks, the sites, the windings and the times without a sighting. This remains true across arbitrary finite periodic covers with labels retained.

The second model is an alternative reversible walk. The claim is that visible records can fail to test the geometric premise against that class. We do not give two distinct strict Delaunay realizations of the same complete data.

## 1. How to hide a change of clock

Work in physical coordinates with period matrix $M$. A vertex of type $i$ in copy $z$ has position $Y_i+Mz$. Use positive site masses $m_i=V_i$, $D=\mathrm{diag}(m)$ and symmetric flows in the sense $C_{-z}=C_z^\top$, $P_z=D^{-1}C_z$. Here $C_z(i,j)$ is the one-tick flow to type $j$ in copy $z$ from type $i$ in copy zero. For nonholds use $\kappa F_e/\ell_e$, choosing $\kappa>0$ small enough to leave strictly positive true holds. Write $L=D-\sum_z C_z$ for the untwisted Laplacian.

Hide two neighboring types $a,b$. Choose the period large enough that the only hidden-to-hidden contacts are that pair in the same copy and their holds. Suppose every external neighbor of $b$ is an external neighbor of $a$ **with the same label**. In the ordered pair $a,b$ use the block

```math
 W=\begin{pmatrix}1-r&r\\-s&1+s\end{pmatrix},
 \qquad v=(m_a/m_b)u,\qquad
 r=\frac{u(1+v)}{1+uv},\quad s=\frac{v(1-u)}{1+uv},
```

with $`0<u<1`$ sufficiently small. Let $W$ be the identity on the other types and repeat it in each cell. Its rows sum to one, $m_a r(1-r)=m_b s(1+s)$ and $\det W=1-r+s>0$. Set

```math
 D'=W^\top D W,\qquad C'_z=W^\top C_z W,\qquad
 P'_z=(D')^{-1}C'_z=W^{-1}P_z W.
```

The mass matrix stays positive diagonal and its total mass is unchanged. The transformed rows sum to one and the reverse flow is again the transpose. Although $W$ has a negative entry, the **transformed flows** are nonnegative. On an external contact to the pair with original weights $x,y$, the new weights are $(1-r)x-sy$ and $rx+(1+s)y$. If $y>0$ then $x>0$ by hypothesis. All old positive contacts remain positive for sufficiently small $u$ by finiteness, and the second weight never becomes negative. Within the pair the two holds and connecting flows start strictly positive and there are no other labels. This proves positivity and retains connectivity.

### Equality for all visible records

Restrict to observations which identify visible types and collapse the pair to an undifferentiated hidden outcome. Every diagonal outcome projector commutes with $W$. An initial visible row is unchanged by right multiplication by $W$ or $W^{-1}$. The final column of ones is unchanged too. Therefore every product of marked transition matrices and these projectors gives the same scalar probability, by cancellation of the adjacent factors $W W^{-1}$. The stationary initial row also transforms correctly since $m'^\top=m^\top W$. Summing over any unreported steps, labels or outcomes preserves equality.

Even recording every translation while hidden would not separate these laws. Policies which stop, sample the visible record or relaunch at visible sites as a function of the record cannot help. A new operation which distinguishes $a$ from $b$, changes one of their clocks separately, or tests local geometry through a different coupling can help. This is an instance of hidden-state equivalence under a change of basis, related to [Weiss and Nadler's study of two aliased states](https://proceedings.mlr.press/v37/weiss15.html).

## 2. Why the local geometric clock changes

On the periodic lift the coordinate field $Y$ is harmonic. With $\mathcal L$ the lifted flow Laplacian, the vertex rule for the original geometry gives, pointwise,

$$
 -\mathcal L |Y|^2=2d\kappa D\mathbf1 .
$$

Indeed harmonicity cancels the linear term in the squared increment and the facet formula sums the squared increments. Finite range makes this calculation local even on the infinite lift.

The new harmonic field is $Y'=W^{-1}Y$, with the same periods because $W\mathbf1=\mathbf1$. Its form is forced by connectedness up to a common translation. The effective matrix $H$ in fractional coordinates stays fixed, either by the observed return moments or by similarity of the marked operators. In physical coordinates it is $\kappa I$. Define the periodic vector

$$
 f=|Y'|^2-W^{-1}|Y|^2 .
$$

It is zero on all visible types. On the two hidden types the inverse block has rows $(1,-u)/(1-u)$ and $(v,1)/(1+v)$. Consequently

$$
 f_a=\frac{u}{(1-u)^2}|Y_a-Y_b|^2,\qquad
 f_b=-\frac{v}{(1+v)^2}|Y_a-Y_b|^2 .
$$

These have opposite signs. The new weighted mean of $f$ is zero because $(Y')^\top D'Y'=Y^\top DY$ on one period and $m'^\top W^{-1}=m^\top$. Also $\mathcal L'=W^\top\mathcal L W$. Therefore

$$
 -\mathcal L' |Y'|^2 -2d\kappa D'\mathbf1=-L'f,\qquad
 L'=W^\top L W .
$$

The right side is nonzero since $f$ is nonconstant and the quotient stays connected. Dividing entrywise by $2\kappa m_i'$ gives the local defect $\mathrm{tr}(H^{-1}D_i^{\rm step})-d$ of [the clock condition](Clock.md), where $D_i^{\rm step}$ denotes the half covariance of the new harmonic steps. The centered potential identity in that note gives the **exact hidden signature**

```math
 \mathrm{tr}(H^{-1} A'_i)=f_i/\kappa .
```

This also proves that observing either missing port suffices to reveal the failure in this example. The test uses time in the given tick units. Renaming lengths or choosing another common gain cannot change its outcome.

## 3. Existence and explicit checks

To realize the neighbor hypothesis in any $d\ge2$, place $b$ at the center of a small regular simplex with its $d+1$ vertices among the sites. With no other nearby sites the Voronoi cell of $b$ is a bounded simplex. Keep other sites beyond twice its circumradius about $b$. Each pair of its facets meets in a face of codimension two, so each pair of its neighbors is Delaunay adjacent in general position. Choose one neighbor as $a$.

Take a large torus and add a sufficiently dense finite set outside the protected ball. Its covering radius together with the cluster is bounded independently of the torus size, for example using a fixed-spacing grid outside a fixed ball. Make the period larger than four times this bound with slack. Perturb the representatives generically by small amounts. This retains the simplex cell and prevents any empty sphere from containing two copies of a type on its surface. Only finitely many local sphere and affine-dependence conditions arise modulo periods. Each forbidden coincidence of distinct representatives is a proper algebraic condition, so the perturbation can make the triangulation strict. The cluster lies in one copy, and no translated contacts within the pair are possible. This includes dimensions three and four.

**Four-site rational control.** Take the square period $9I$ with representatives

$$
 (7,8),\ (7,6),\ (3,3),\ (8,5)
$$

in that order numbered zero through three. Use $a=3$, $b=1$, $\kappa=1/16$. The [script](clock.py) intersects the bisectors exactly. Self copies bound each local cell by a square of half-width $9/2$, where nearest images of every representative have shifts in $`\{-1,0,1\}^2`$. Each corner has exactly two active bisectors. For a side, dividing its length by the site separation is rational since its direction is a multiple of the rotated separation. Cell areas sum to 81.

At $u=1/16$ the mixed trace at port 3 is $512/225$ and the one at port 1 is negative. Both visible readings are zero. Yet the local clock defects at 0 and 2 are about $-0.010356$ and $0.000397$, respectively. The script verifies coefficientwise similarity and all four moment identities at five distinct rational changes of basis.

## 4. What can be lost by not pairing time and displacement?

These simpler stars illustrate information loss even when the clock rule holds. They are abstract reversible periodic networks, without a claim of Delaunay support.

Use a visible center of mass one and four leaf types, fast and slow on each of two axes. The center holds with probability $1/8$. Total launch probabilities are $1/2$ fast and $3/8$ slow. Send fractions $f$ of fast and $1-f$ of slow launches along the first axis, the rest along the second. At each leaf the probability to return at the next tick is $e=1$ fast and $e=3/4$ slow. It otherwise holds. A branch with launch probability $q$ has stationary mass $q/e$ in port units.

At entry choose label one along the axis with probability $r$, zero otherwise. At exit independently subtract a label with the same distribution. This enforces marked detailed balance. Use $r=1/4$ fast and $r=1/2$ slow. The leaf harmonic coordinate is $-r$ times its axis. Write $v=r(1-r)$. Both fast and slow have $ev=3/16$. For $`0<f<1`$ the lift is connected and

$$
 \mathbb E T=2,\quad \mathbb E T^2=13/3,\quad H=(3/64)I.
$$

The waiting law is independent of $f$, a mixture of the center hold and one plus geometric waiting times. The endpoint is zero with probability $5/8$ and each signed axis unit with probability $3/32$, also independent of $f$. The clock rule holds at every type, since each leaf has one-step mean squared displacement $ev=3/16$ and the center has the same value.

| Fast first-axis fraction | Separate laws of $T$ and $Z$ | First and second directional $B$ in units of $1/16384$ |
|---|---|---|
| $1/2$ | Common | 43 and 43 |
| $3/4$ | Common | 46 and 40 |

The difference comes from $\mathbb E[T ZZ^\top]$. The angular average is unchanged. Even knowledge of every individual marginal probability at this port cannot determine the directional correction.

Finally, keep $f=1/2$ and replace the two $r$ values by $13/28$ and $3/14$. The same separate laws survive, but $ev$ is no longer common. At the center $\mathrm{tr}(H^{-1}A_o)=-16/147$. This shows why the joint return test carries information beyond unpaired duration and endpoint measurements at a single site.

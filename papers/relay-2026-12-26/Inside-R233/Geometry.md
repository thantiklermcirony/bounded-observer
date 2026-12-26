# Five stations can measure how close space is to flat

**Daniel John Murray · The Bounded Observer · R233 · Mathematical research draft**

[Guide](README.md) · [Signal protocol](Clock.md) · [Transport](Light.md) · [Rational checks](geometry.py) · [Results](geometry.txt)

## 1 · Ten measured lengths, no prescribed angles

Four outer stations $A,B,C,D$ and one station $O$ move with an expanding homogeneous material. Each pair measures a signal travel time. The [protocol](Clock.md) converts the travel times into comoving distances using clocks in the material. This paper assumes the geometry of the spatial slice has constant sectional curvature $K$, and that the distances come from a common configuration in the simply connected space form. A local region with all ten distances realized by the same lifts also suffices. Spatial topology giving different shorter paths, or an inhomogeneous metric, requires further tests.

Choose a scale $r>0$ and a relative tolerance $0\le e\le 1/200000$. Look for this pattern in the data.

| Links | Target distance | Allowed absolute discrepancy |
|---|---:|---:|
| $OA,OB,OC,OD$ | $r$ | $er$ |
| $AB,BC,CD,DA$ | $\sqrt2 r$ | $er$ |
| $AC,BD$ | $2r$ | $er$ |

**Theorem.** If all ten distances fit the pattern, then

$$
 -18e\ \le\ K r^2\ \le\ 43e .
$$

No station has to certify collinearity, orthogonality, common plane, centre location or equal arms before the test. A rival may reposition **all five**. For $e=0$ the pattern forces flatness among the specified constant-curvature spaces. A perfectly flat region permits this arrangement in any dimension at least two. A failed pattern alone says little about curvature because stations in flat space can also be misplaced.

In the worked case $r=2/5$, $er=2\cdot10^{-6}$. A fit forces $-0.0005625\le K\le0.00134375$. Both $K=1/256$ and $K=-1/256$ fail, even if their expansion histories coincide with the flat one. The product $Kr^2$ is independent of a common choice of length units. Conversion to $K$ for the gravity comparison uses the same material frequency scale as the expansion meter.

Distance geometry already uses ordinary and Lorentzian Gram matrices to identify latent curvature. See [Lubold, Chandrasekhar and McCormick](https://arxiv.org/abs/2012.10559). Combining cosmological distances to test curvature also has precedent in [Räsänen, Bolejko and Finoguenov](https://arxiv.org/abs/1412.4976). Here we derive explicit finite-error inequalities for this five-station pattern.

## 2 · Positive curvature

Write $`q=\sqrt K\,r`$. Embed the spherical space form as a unit sphere after scaling distances by $\sqrt K$. The unit vector $X_i$ for station $i$ obeys $`X_i\cdot X_j=\cos(\sqrt K\,d_{ij})`$. The embedding supplies a calculation in intrinsic distances. It adds no physical dimension.

Put $c=\cos q$, $`s=\sqrt2\,q`$ and $V=X_A+X_B+X_C+X_D$. We have

```math
 0\le \|V-4cX_O\|^2 =
 4+2\sum_{\mathrm{outer\ pairs}}\cos(\sqrt K\,d_{ij})
 -8c\sum_{\mathrm{arms}}\cos(\sqrt K\,d_{Oi})+16c^2 .
```

On substitution of the exact targets the right side becomes $8(\cos s-c^2)$. For target angle $tq$ and error at most $eq$, the cosine changes by at most $(t+e/2)e q^2$. This follows by integrating $|\sin v|\le v$ between the nonnegative angles. Dividing the total possible change by eight gives a coefficient at most

$$
 (2+e/2)/2+(\sqrt2+e/2)+4(1+e/2)<7 .
$$

Hence $c^2-\cos s\le7eq^2$. The longest target also gives $(2-e)q\le\pi$, so $q^2\le5/2$. For $x\ge0$ one has

$$
 1-x^2/2+x^4/24-x^6/720\le\cos x\le1-x^2/2+x^4/24 .
$$

Integrate $\sin x\ge x-x^3/6$ to obtain the upper bound, then integrate twice more for the lower bound. Using $c^2=(1+\cos(2q))/2$ yields

$$
 q^4(1/6-2q^2/45)\le c^2-\cos s\le7eq^2 .
$$

First $1/6-2q^2/45\ge1/18$, so $q^2\le126e$. Substituting this bound back makes the factor at least $7/43$. Thus $Kr^2=q^2\le43e$. [Lean](Record.lean) checks the trigonometric estimates and the last two inequalities from the stated cosine constraint.

## 3 · Negative curvature

Write $`q=\sqrt{-K}\,r`$. In the unit hyperboloid model the future unit vectors $X_i$ obey $`\langle X_i,X_j\rangle=\cosh(\sqrt{-K}\,d_{ij})`$ in signature $+---$. Each pair sum is future timelike and has Lorentzian length $`2\cosh(\sqrt{-K}\,d_{ij}/2)`$. The inner product of two such sums is at least the product of their lengths, as one sees in the rest frame of the first.

Apply this to $X_A+X_C$ and $X_B+X_D$. Their inner product is the sum of the four side coshes. Therefore with $u=q(1-e/2)$ and $w=(\sqrt2+e)/(1-e/2)$,

$$
 \cosh(wu)\ \ge\ \cosh^2 u .
$$

But $w^2\le2+5e$, so

$$
 \cosh^2 u-\cosh(wu)
 =\sum_{j\ge1}\frac{(2^{2j-1}-w^{2j})u^{2j}}{(2j)!}
 \ge -\tfrac52 e u^2+\tfrac17 u^4 .
$$

Indeed $(8-w^4)/24>1/7$, and from $j=2$ onwards the powers on the left grow by four per step versus $w^2<4$. Thus $u^2\le(35/2)e$ and $q^2\le18e$. No prior upper bound on the magnitude of negative curvature was used. For this sign, the four outer stations suffice.

## 4 · Why add the fifth observer?

Take the **six exact outer distances** at a fixed small positive curvature, $q=1/40$. In cyclic order form the candidate spherical Gram matrix with diagonal ones, adjacent entries $`a=\cos(\sqrt2\,q)`$ and opposite entries $b=\cos(2q)$. Its four eigenvalues are

$$
 1+2a+b,\quad 1-b,\quad 1-b,\quad 1-2a+b .
$$

The first three are positive. The last equals $2(\cos^2 q-\cos(\sqrt2 q))>0$ by §2. The matrix therefore represents four unit vectors in four-dimensional Euclidean space, hence four actual points on a **three-dimensional sphere** with precisely the six desired distances. The four stations are free to leave the plane one might have pictured. Checking their distances alone can give a perfect flat answer in a curved universe.

For the unit vector in the direction of their sum, the common angular radius is $\arccos\sqrt{(1+2a+b)/4}$. With $K=1/256$ the corresponding distance is about 0.40001042. No other choice of the fifth station makes all ten readings fit within the stated tolerance, by §2. This is a failure of the four-vertex test for this particular pattern. It is not a universal lower bound on the number of observers needed by any conceivable experiment.

## 5 · Controls

For illustration, place outer points on opposite rays along two perpendicular geodesics at distance $r$ from $O$. Writing $S_K$ for $\sin(\sqrt K x)/\sqrt K$, $x$, or $\sinh(\sqrt{-K}x)/\sqrt{-K}$ according to the curvature sign, the side length satisfies $S_K(d/2)=S_K(r)/\sqrt2$ in the small patch. At $K=\pm1/256$ the side changes by about $0.00002946$ from the flat target. At $K=\pm0.0001$ the changes are below $0.00000076$, and these configurations pass the specified distance tolerance. The latter is a genuine limit on what that tolerance guarantees.

The symmetric layout is used only for these examples. [The calculator](index.html) lets the reader compare that layout with the nonplanar construction above.

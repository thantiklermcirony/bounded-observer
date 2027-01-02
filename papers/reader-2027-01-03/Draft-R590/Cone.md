# Can two extensions be priced in either order?

**R590 · A characterization by comparisons of reachability**

[Finite error bounds](Finite.md) · [Two-carrier algebra in Lean](Compare.lean) · [Test](compare.py) · [Results](compare.txt) · [Independent dimension test](Relativity.md)

A courier can start earlier and still make a deadline. Call the largest allowed advance its margin. Extend the deadline along the same route. Measure the multiplier by which its margin grew. Do this for a second courier as well. Does reversing the order give the same product?

In an ordinary quadratic light cone it must. Below, requiring this comparison for a suitably chosen basis forces that shape. Requiring it across different kinds of couriers then forces them to agree. This separates a physical hypothesis from a choice of coordinates. There is no reason every network has to price these two orders equally.

## What is assumed

Let differences of events live in a real vector space $V$ of finite dimension $n\ge2$. The reachable displacements form a closed convex pointed cone $K$ with nonempty interior $I$. This assumes additive translations, the ability to repeat and subdivide displacements, and a well-defined limiting order. There is no initial spatial inner product, boost group or smoothness assumption on the boundary. A finite system would need a separate argument to supply this idealization.

Choose a basis $p_1,\ldots,p_n$ of nonzero boundary directions with at least one pair $p,q$ whose sum is interior. Such a choice always exists. Take a plane through an interior vector, take its two bounding rays, then extend using other boundary vectors. The boundary spans since every interior vector is such a positive sum. A basis of extreme rays might fail this requirement. We allow arbitrary boundary directions.

For $x\in I$ define

```math
 s_i(x)=\max\{t\ge0:x-tp_i\in K\},\qquad
 R_i(x,h)=1+\frac{h}{s_i(x)},\qquad h>0 .
```

The maximum is positive, closed and finite by interiority, closedness and pointedness. The allowed interval starts at zero. Its endpoint can be bracketed by order tests. We have $s_i(x+hp_i)=s_i(x)+h$ and $s_i(\lambda x)=\lambda s_i(x)$ for positive $\lambda$. Thus $R_i$ compares margins measured in the same units. Rescaling the ray and reciprocally rescaling its parameter changes nothing.

## The square theorem

The cone is linearly isomorphic to the future cone of a nondegenerate form of signature $(1,n-1)$ if and only if for every interior $x$, every pair of basis directions and all positive $h,k$,
$$
 R_i(x,h)R_j(x+hp_i,k)=R_j(x,k)R_i(x+kp_j,h). \tag{1}
$$

**Proof.** In a quadratic future cone with form $Q(x)=B(x,x)$ a future null $p$ gives $s_p(x)=Q(x)/(2B(x,p))$. This is the first boundary hit. The multiplier is $Q(x+hp)/Q(x)$, and both products telescope.

Conversely, use forward paths composed of positive basis increments. Increments in one direction combine by the margin shift. Different directions interchange by (1). All intermediate points remain interior. Sorting and combining shows the product $P(x,z)$ depends only on the endpoints when $z-x$ has nonnegative basis coordinates. For an anchor $e$ choose a common future $z$ of $e,x$ in this coordinate order and set
$$
 G(x)=P(e,z)/P(x,z).
$$
Any two choices admit a further common future, so this is well-defined. It is positive and $G(x+hp_i)=G(x)(1+h/s_i(x))$. It follows that $G$ is separately affine in the basis coordinates on every small interior box. Repeated vertex interpolation makes it a multiaffine polynomial there. Overlapping open boxes have identical polynomials by polynomial uniqueness. Connectedness of $I$ gives a single polynomial.

The ratio $G(\lambda x)/G(x)$ is unchanged along every forward path by scaling of margins. A common future again makes it constant in $x$. On the plane with $x=up+vq$ for $u,v>0$, the two margins are precisely $u,v$. For example a supporting functional at $q$ vanishes on $q$ and is positive on $p$ since $p+q$ is interior. It forbids subtracting more than $u$ copies of $p$. Thus $G(up+vq)=Cuv$ by the multiplier law. Consequently $G(\lambda x)=\lambda^2G(x)$ everywhere. The polynomial is a quadratic form.

For every boundary point $y$, a nonzero supporting covector $\ell$ is nonnegative on $K$, zero at $y$ and positive on some $p_i$. As $x$ approaches $y$ from inside, $`0<s_i(x)\le\ell(x)/\ell(p_i)\to0`$. The polynomial $G(x+p_i)$ stays bounded. Dividing by the multiplier shows $G(y)=0$.

Let $B$ polarize $G$. If $w\ne0$ and $B(e,w)=0$, at least one of $e+tw,e-tw$ reaches the boundary at finite positive $t$. Otherwise closedness puts both $w,-w$ in $K$. At that boundary $G(e)+t^2G(w)=0$, so $G(w)<0$. The form has exactly one positive direction. The connected component of $`\{G>0\}`$ containing $e$ equals $I$, since one cannot leave $I$ there without crossing its boundary. Taking closures proves the claim. ∎

The octant on its three coordinate rays satisfies (1) with $G=xyz$. No two chosen rays sum to an interior point. Adding a face direction exposes the failure. The square velocity section $t\ge \max(|x|,|y|)$ fails by $-1/12$ for the explicit integer comparison in the test. These are controls against treating the conclusion as a definition.

## A finite test of agreement across species

Assume each of two cones is already quadratic, for example by the preceding theorem. Normalize their symmetric bilinear forms $A,B$ at a common interior $e$ so both give one there. Choose an $A$-null basis of future directions $p_i$ and a $B$-null one $q_j$. Shrink each step enough that $e\pm4p_i$, $e\pm4q_j$ and the tested endpoints stay interior for both carriers.

For each $p,q$ compare the products starting at $e$ for $tp$ then $tq$ and the reverse, using each carrier's own margins on its step. Let $\Delta(t)$ be the first product minus the second. Just **four scales** $t=1,2,3,4$ per pair suffice. If all $4n^2$ differences vanish, the cones coincide. In four event dimensions this is 64 comparisons of products, each requiring threshold measurements. These are ideal values, not 64 binary detections.

Write
$$
 a=2A(e,p),\quad b=2B(e,q),\quad c=2B(e,p),\quad
 d=B(p,p),\quad u=2B(p,q),
$$
$$
 f=2A(e,q),\quad g=A(q,q),\quad v=2A(p,q),
 \quad W_c=1+ct+dt^2,\quad W_f=1+ft+gt^2 .
$$
The first product is $(1+ta)(1+t(b+tu)/W_c)$, the other follows by interchanging $(a,b,c,d,u)$ with $(b,a,f,g,v)$. After removing $1+t(a+b)$, the first becomes

```math
 t^2\,[ab+u-bc+(au-bd)t]/W_c.
```

Consequently $\Delta(t)W_cW_f/t^2$ is a cubic or lower polynomial. Its constant term equals
$$
 (u-bc)-(v-af)=(H_B-H_A)(p,q),
 \qquad H_A(x,y)=2A(x,y)-4A(e,x)A(e,y).
$$
This is the difference of the two logarithmic Hessians. Extrapolate the constant with weights $(4,-6,4,-1)$. The two bases span, so zero entries force identical bilinear Hessians. Since $H_A(e,x)=-2A(e,x)$,
$$
 2A(x,y)=H_A(x,y)+H_A(e,x)H_A(e,y),
$$
and the forms must agree. The converse follows by telescoping.

If each true difference is bounded by $\epsilon$, then every mixed Hessian entry is at most $(811/36)\epsilon$ in absolute value. Indeed $e+tp$ precedes $(1+t/4)e$ for $B$ since $e-4p$ is future. The quadratic value is order increasing there, giving $W_c\le(1+t/4)^2$, and likewise for $W_f$. The sum of the four absolute weights times $(1+t/4)^4/t^2$ is $811/36$. This bound needs no knowledge of the two weights $W$ beyond the interior tests. Quantitative reconstruction in other coordinates also needs the conditioning of both bases. A measured discrepancy includes experimental error. For an upper bound add the measurement uncertainty before applying the estimate.

For speeds one and one half in one spatial dimension an exact comparison gives $65/44$ and $115/76$. The difference is $-15/418$. The script also bisects cone-membership thresholds in dimensions 2 through 6, checking 5,760 scaled comparisons against independent Hessians. Lean verifies the polynomial identities and recovery lemmas. The cone arguments and experimental premises remain on paper.

## What is at stake

The rule prices a change of margin by its **ratio**. Requiring path independence of these particular ratios has content. Path independence of some other quantity does not give this theorem. One can count distinguishable records, energy or number of available paths instead, with different answers. The next physical question is whether the actual exchange of a calibrated record realizes this ratio to within known errors. [The moving grid](Grid.md) shows a positive instance and a restriction. [Finite comparisons](Finite.md) explains why finitely many successful tests cannot establish exact roundness without a model class.

For background on the freedom of nonquadratic cones see [Minguzzi, Light cones in Finsler spacetime](https://arxiv.org/abs/1403.7060) and [Finsler spacetime geometry in Physics](https://arxiv.org/abs/1903.10185). The comparison criterion here is proved directly. No claim of priority is needed.

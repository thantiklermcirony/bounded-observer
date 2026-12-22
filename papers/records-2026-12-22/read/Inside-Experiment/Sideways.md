[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Sideways.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a sideways observer can infer

[Guide](README.md) · [Gravity family](Selection.md) · [Formal proof](../../collection/Inside-Experiment/Meeting.lean) · [Exact examples](../../collection/Inside-Experiment/law.txt) · [Interactive comparison](../../collection/Inside-Experiment/index.html)

**Question.** Two observers in different possible physical situations compare all components of spacetime curvature that lie in their own three spatial directions. The records agree after aligning their frames. Must they measure the same local energy density?

This is a substantive extra condition on what information suffices. Call it **spatial sufficiency** here. We allow *any* single-valued rule, including a nonlinear or discontinuous rule. We do not prescribe a sum of curvatures, an entropy law, a measured value of Newton's constant, or an equation for observers on arbitrary trial metrics.

**Conditional theorem.** On the connected regular branch in [Selection](Selection.md), spatial sufficiency for transverse observers on a small class of actual local solutions is equivalent to an affine mass law. Its equations in this sector are the Einstein equations with two undetermined constants. Even an arbitrarily small open interval of speeds starting at zero suffices. A single comoving observer does not give this conclusion.

The familiar forward relation between normal energy density and spatial curvature in general relativity is the [Hamiltonian constraint](https://ocw.mit.edu/courses/8-962-general-relativity-spring-2020/743631236d2866f6ba129f06110d8b1a_MIT8_962S20_guide.pdf#page=18). See also [Landsman's geometric account](https://www.cambridge.org/core/elements/foundations-of-general-relativity/00EFDFCE622638B5AEEF786C8D70DD33). The question here is whether any other function works in the reduced family. The argument below uses no general divergence identity on unphysical metrics. [Directions](Directions.md) explores that separate route. Priority for this argument has not been established.

## 1. Exactly what is in a record

For a unit timelike vector $w$ the record is the restriction of the spacetime Riemann tensor to $w^\perp$, with its positive metric. In three spatial dimensions its curvature operator on two-planes is symmetric. In the frames used below it is diagonal, so three sectional curvatures give the entire record. Signed timelike sectional curvatures use the Lorentzian denominator. All quantities are local, and the underlying geometry is Lorentzian from the start.

Equivalently take a spacelike hypersurface orthogonal to $w$ at the event with vanishing extrinsic curvature **at that point**. This is possible in normal coordinates. The Gauss equation identifies the intrinsic curvature there with this restriction. On a general slice the extrinsic curvature terms have to be included. A single photograph, an arbitrary choice of simultaneous points or an assumption of globally flat space would not give this tensor.

The target is $T(w,w)$ in that frame. Different observers at one event can measure different values. The condition is that equal spatial records anywhere in the comparison imply equal targets. It excludes using the observer's velocity relative to the dust, matter labels, momentum, time components of curvature, other fields and prior histories. Whether such an exclusion follows from deeper principles is open. Existence of a bounded observer is logically compatible with needing extra data.

## 2. Generate records on solutions

Use the notation of [Selection §§3–4](Selection.md). Fix a point in the material frame $e_0$ with equal counterpropagating beams, $J=0$, total radiation $Q>0$, rest matter $B>0$ and $\rho=B+Q$. Direction 1 is longitudinal and 2,3 are transverse. Let
$$
 x=X,\quad y=h(x)\rho-f(x),\quad
 A=-f(x)-h(x)Q,\quad G=\ddot a/a .
$$
The three spatial sectional curvatures in planes $23,12,13$ are $x,y,y$. Those in $01,02,03$ are $G,A,A$. There are no off-diagonal curvature entries since $J=0$. These expressions follow from the warped metric in [Evolution](Evolution.md), with $y=-(DV-HU)/r$.

The data are realizable locally. At the initial point take $a=r=1$ and choose $U,V$ with $U^2-V^2=x$. Choose smooth $H,B,P_\pm$ with the specified point values. On the initial line take $a=1$ and integrate
$$
 r'=V,\qquad U'=HV+rhJ,\qquad V'=HU+r[f-h(B+Q)]
$$
with primes in this display denoting spatial derivatives. This regular initial value problem enforces the three constraints. The local evolution of [Evolution §1](Evolution.md) preserves them. No matching to a global periodic universe is required.

Fix $y$ such that $d(x)=y+f(x)>0$ and write
$$
 c(x)=x+f(x),\qquad t=x-A=c(x)+h(x)Q,\qquad
 k(x)=1-2(h'/h)(y-x).
$$
Here $t$ is a curvature parameter, and primes on $f,h$ differentiate in $x$. Redistribute the same total density between matter and radiation. The allowed range is $`c<t<c+d`$. Equation (4) of Selection with $f'=1/2+(h'/h)(x+f)$ gives
$$
 y-G=2d-kt . \tag{1}
$$

Boost along direction 2 with rapidity $\beta$ and put $s=\sinh^2\beta$. Thus $`w=\cosh\beta\, e_0+\sinh\beta\, e_2`$ and $`e_{2'}=\sinh\beta\,e_0+\cosh\beta\,e_2`$. The new spatial bivectors use disjoint pairs of original bivectors, so the spatial matrix remains diagonal. Its entries and the measured density are

```math
 \begin{aligned}
 u=K_{2'3}&=(1+s)x-sA=x+st,\\
 v=K_{12'}&=(1+s)y-sG=y+s(2d-kt),\\
 K_{13}&=y,\qquad
 T(w,w)=(1+s)\rho .
 \end{aligned} \tag{2}
```

The last equality uses the absence of transverse stress and flux. In particular the boost is physical even though this matter model has no transverse flows. It can be defined by the tangent of a test worldline at the point. A finite massive laboratory moving transversely would disturb the plane solution and is outside this comparison.

## 3. Why one rule forces a constant coupling

Keep $y$ fixed and call the universal readout $R(u,v)$ on these records. Suppressing $y$ even lets it use a labelled third direction. From (2),
$$
 2h(x)R(u,v)=2d(x)+v-y+k(x)(u-x). \tag{3}
$$
For each fixed $x$ this is an affine function of $u,v$ on an open patch. Indeed if $n=v-y+k(x)(u-x)$ then
$$
 s=n/(2d),\qquad t=2d(u-x)/n .
$$
For any upper limit $L>0$ on $s$, the patch is defined exactly by

```math
 d>0,\qquad 0<n<2dL,\qquad cn<2d(u-x)<(c+d)n.
```

Choose $s=L/2$ and $t=c+d/2$ for an interior point. Hold $u$ fixed. These are strict inequalities continuous in $(x,v)$. They still hold for two nearby distinct $v$ values and for every $x'$ sufficiently close to $x$, using the same pair of values. **One input is insufficient. Two shared inputs fix the slope.** Subtract (3) at those values to get

```math
 2h(x)\,[R(u,v_1)-R(u,v_2)]=v_1-v_2
 =2h(x')\,[R(u,v_1)-R(u,v_2)].
```

The difference in brackets cannot vanish. Thus $h$ is locally constant. At each $x$ choose a suitable $y$ and use connectedness to obtain a single constant. The argument only needs an open range of allowable matter splits around an interior one. It never takes a numerical derivative of the measurement rule.

Since $m'=1/(2h)$, [Selection](Selection.md) gives $m=(X-\Lambda/3)/\kappa$, $h=\kappa/2>0$. Conversely for the Einstein equations in this sector the double normal projection gives
$$
 T(w,w)=(u+v+y-\Lambda)/\kappa
$$
for the three spatial sectional curvatures of any observer. The known linear combination is recovered. A nonlinear competitor can still conserve energy and transmit a message. Its failure concerns the specified information available for inference.

[Meeting.sideways](../../collection/Inside-Experiment/Meeting.lean) formalizes the local constancy implication for arbitrary readout on an abstract domain with the response of (2). Its continuous coefficient functions are defined on the real line. For a local branch one can restrict to a compact subinterval around an interior point and extend by constant endpoint values. The geometric calculation, realizability and passage to a connected branch are given in prose.

## 4. A sharp information limit

Take $m=x+\alpha x^2$, $\alpha=0$ or 50, and match the whole record
$$
 (u,v,y)=(19/4800,\ 79/24000,\ 1/400).
$$
Apply the inverse above as $x$ varies in $[1/500,1/400]$. For example with $\alpha=50$ the endpoints give

| $x$ | $s$ | $Q$ | $B$ | Measured density |
|---:|---:|---:|---:|---:|
| $1/500$ | $839/1872$ | $3261/839000$ | $2052/524375$ | $2711/240000$ |
| $1/400$ | $1/3$ | $1/400$ | $19/3200$ | $9/800$ |

All intermediate inputs are allowed for both laws. Indeed $f=x(1-\alpha x)/(2(1+2\alpha x))$. Throughout this interval
$$
 0.0027\le c\le0.00375,\quad 0.0032\le d\le0.00375,\quad 1\le k\le1.1,\quad
 0.40<(v-y)/(u-x)<0.55.
$$
Hence $s>0$ and $`0.00375<t=2d/[k+(v-y)/(u-x)]<0.0059\le c+d`$. Thus both matter components are strictly positive. In the quadratic example (3) yields, with $\delta=1/400-x$,
$$
 T(w,w)=9/800+\delta/15+50\delta^2.
$$
For $\alpha=0$ all densities are $39/4000$. The [independent arithmetic check](../../collection/Inside-Experiment/law.py) rebuilds both matter components and the full boosted record from the field equations at 101 rational values of $x$ in each family.

The quadratic target spans an interval of width $11/240000$ for identical spatial inputs. Any rule using just those inputs must incur **worst absolute error at least $11/480000$** on this interval, even with exact measurements. Outputting the midpoint attains equality on this set. Having the same distribution of noisy observations in the two endpoint cases gives the same lower bound on worst expected absolute error by the triangle inequality. More generally if two approximate outputs differ by at most $b$ and each has error at most $e$, the true densities differ by at most $b+2e$.

The limit is conditional on what was kept. In the displayed subclass, recording $x$ as well as the three labelled spatial entries lets (3) recover the density once the law is specified. This requires extra orientation and source information to identify the original transverse plane. Direct matter measurements also bypass the ambiguity. No experiment here establishes that nature gives observers a sufficient spatial record. The gravitational candidate is selected **if** that principle holds, under the earlier restrictions on geometry, matter and local response.

## 5. A control using two additional curvature components

One can dismantle the specific ambiguity without asking for a matter label. Keep the aligned axes of §2. Use the curvature bilinear form on bivectors with spatial entries positive for a positive sectional curvature and timelike entries equal to minus the signed sectional curvature. In the same observer frame measure
$$
 M=R(w,3,2',3),\qquad N=R(w,1,2',1).
$$
Here $R$ denotes spacetime curvature. The unboosted off-diagonal entries vanish. Expanding the two boosted arguments gives $M=\sinh\beta\cosh\beta(x-A)$ and $N=\sinh\beta\cosh\beta(y-G)$. Consequently when $v\ne y$,
$$
 \boxed{x=u-(v-y)M/N.}
$$
Thus one extra ratio of mixed curvature measurements restores the missing input throughout the matched example. There is no need to know the speed. Equation (3) now determines the target for each specified law. Small $N$ makes the reconstruction sensitive to error, and at $v=y$ this division cannot be used. This control is restricted to the labelled transverse boost with zero initial longitudinal flux. It shows exactly where a stronger record changes the inference. It leaves open a reconstruction from general moving frames without a given alignment.

# Three levels, three changes of momentum

**Daniel John Murray · The Bounded Observer · R158 · Research draft · 25 December 2026**

[Interactive example](index.html) · [Two bodies on seven sites](Pair.md) · [Lean](Ray.lean) · [Reproduce](Checks.md) · [R157, prior result](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/papers/relay-2026-12-25/Inside-R157/Motion.md)

Imagine a clock with three identifiable tones. Divide the gap between the outer tones by the gap between the two lower ones. Each laboratory can change its units of time and the ratio stays put.

At rest the ratio is 2. At one step of momentum it is 2.05. At twice that momentum it is 2.15. **Two positive mass assignments fit exactly**, with lowest masses 0.14813 and 1.53260 in units of the first rest gap, and different sizes of the momentum step. At three times the momentum one predicts 2.26186 and the other 2.24132. A reading of 2.25 would break both answers.

**The result is general within the model.** Given a rest ratio and three distinct positive multiples of one momentum, at most one positive mass scale and one momentum scale reproduce the three moving ratios under the common square-root law. Two nonzero settings can fail even with exact readings. This trades a fourth tracked level in R157 for known relative momentum changes. It tests consistency with a candidate physical law. Other laws can interpolate finitely many observations.

## 1. The inverse measurement

Assume the same three labelled, positive, ordered masses at every setting. Work in units of the first rest-energy gap and write

$$
m_0=(u-1)/2,\qquad m_1=m_0+1,\qquad m_2=m_0+z,\qquad u>1,\quad z>1 .
$$

Here $z$ is measured at rest. At multiplier $n>0$, let $E_i=\sqrt{m_i^2+n^2\rho}$, with unknown $\rho>0$. The three levels have a common momentum within a run. Independent additive offsets and positive rate factors common to the three energies in each run cancel in

$$
x=\frac{E_2-E_0}{E_1-E_0}=z+h .
$$

Assume the origin and relative settings are established independently. A change of velocity common to three rest masses is a different experiment. No particular spatial dot product is needed for this single ray. The quadratic scaling along the ray is a hypothesis we test.

Write $Q=z(z-1)$, $b=2z-1$, $X=(z+h)(z+h-1)$ and $d=E_1-E_0$. Subtract $x$ times the first squared gap equation from the second. One obtains

$$
d^2=\frac{Q-u h}{X},\qquad
R_u(h):=\frac{(1-d^2)(u^2-d^2)}{4d^2}=n^2\rho .
$$

The second formula follows from $2E_0d+d^2=u$ and $E_0^2=m_0^2+n^2\rho$. Conversely for $`0<h<Q/u`$ we have $`0<d^2<1`$. Take $d>0$, $E_0=(u-d^2)/(2d)$, $E_1=E_0+d$ and $E_2=E_0+xd$. They satisfy all three squared equations and are positive. For fixed $u$, $R_u$ increases continuously from zero to infinity since $d^2$ decreases from one to zero. For fixed $h$ it also increases strictly with $u$. This gives an exact inverse for every trial value of $u$.

## 2. Why the third comparison works

**Curvature lemma.** For $u>v>1$ let $f(h)=\log R_u(h)-\log R_v(h)$ on $`0<h<Q/u`$. Then

$$
f''(h)>\frac{u^2-v^2}{Q^2}>0 .
$$

To see this, factor the radius as

$$
R_u(h)=\frac{h(h+b+u)u^2 A(1/u)B(1/u)}{4X(Q-uh)},\qquad
A(t)=h+z(1+t),\quad B(t)=h+(z-1)(1-t).
$$

For $F(t)=A(t)^{-2}+B(t)^{-2}$, differentiation gives

$$
f''(h)=
\frac{1}{(h+b+v)^2}-\frac{1}{(h+b+u)^2}
+F(1/v)-F(1/u)
+\frac{u^2}{(Q-uh)^2}-\frac{v^2}{(Q-vh)^2}.
$$

The first difference is positive. Throughout $1/u\le t\le1/v$, $(z-1)A-zB=2Qt-h>0$. Thus $A/B>z/(z-1)>1$, so $F'(t)=2((z-1)/B^3-z/A^3)>0$. Finally the difference $u/(Q-uh)-v/(Q-vh)$ exceeds $(u-v)/Q$ by putting the fractions over their common denominator. The sum exceeds $(u+v)/Q$. Multiplying proves the claimed lower bound.

**Uniqueness.** If two solutions existed, the three observed shifts would be strictly ordered with the settings. The function $f$ would take the same value, the log ratio of the two momentum scales squared, at all three shifts. Strict convexity places the middle value strictly below the line joining the two endpoints. Contradiction. Having fixed $u$, the first nonzero setting gives $\rho$ uniquely.

## 3. Reconstruction and a way to fail

Let $`0<h_1<h_2<h_3<Q`$ be the observed shifts at $`0<n_1<n_2<n_3`$. Put $a=(h_3-h_2)/(h_3-h_1)$, $c=1-a$ and define the distance below the chord

$$
D(u)=a\log R_u(h_1)+c\log R_u(h_3)-\log R_u(h_2).
$$

Apply strict convexity to $f(h)-(u^2-v^2)h^2/(2Q^2)$ to obtain

$$
D(u)-D(v)>
\frac{(u^2-v^2)(h_2-h_1)(h_3-h_2)}{2Q^2}.
$$

Thus $D$ increases strictly on $`1<u<Q/h_3`$, from a finite limit at 1 to infinity at the upper end. The lower endpoint has zero lowest mass and is excluded. Seek

$$
D(u)=2(a\log n_1+c\log n_3-\log n_2).
$$

Reject a target at or below the lower limit. Otherwise bisection gives the only candidate. **Check the scale across all three settings.** Matching the chord by itself leaves one independent condition. Given chord agreement, equality of the scales at the first and second forces equality at the third because $c>0$. In the example with 2.25 as the last ratio the chord equation has a root, yet the complete fit fails.

At fixed shifts, a possible range of width $w$ in the chord target confines the spread in $u^2$ to at most $2Q^2w/((h_2-h_1)(h_3-h_2))$. The estimate worsens when shifts crowd together. Measurement errors in the shifts also change the weights and are handled separately below.

## 4. Two exact answers to the shorter experiment

Take $z=2$, $h_1=1/20$, $h_2=3/20$, $n_1=1$, $n_2=2$. The condition $R_u(h_2)=4R_u(h_1)$ reduces to

$$
153275220u^4-217195353u^3-1956520580u^2+627241600u+2514784000=0.
$$

The denominator cleared was $68122320(u-40)(3u-40)$, positive on the allowed interval $`1<u<40/3`$. Sign changes in $(-3,-2),(-2,-1),(1,2),(4,5)$ account for all four roots. Exactly two are physical. The [rational calculation](check.py) verifies the polynomial by five exact evaluations after clearing denominators, bisects each root and brackets the third prediction by monotonicity in both $u$ and $h$.

| Lowest rest mass | Squared momentum scale | Third moving ratio at $n=3$ |
|---:|---:|---|
| 0.1481314248 | 0.0219329164 | Between 2.26186 and 2.26187 |
| 1.5325953895 | 0.7767179037 | Between 2.24132 and 2.24133 |

When the first readings are exact, the two third predictions remain disjoint after adding 0.01 of absolute error to each. This is a worst-case counterexample to uniqueness from two nonzero settings. It does not assert that every shorter design is ambiguous.

## 5. Allowing errors on every reading

Now put independent conservative boxes of half-width 0.00001 around **every** reported ratio, including rest. We need no claim of statistically independent errors. The outer boxes must simultaneously cover the readings. The result below is conditional on that allowance.

| Reported rest and first two values | Third moving ratio | Necessary range of $u$ |
|---|---:|---:|
| 2, 2.05, 2.15 | 2.261865 | 1.2953–1.2973 |
| 2, 2.05, 2.15 | 2.241325 | 4.0613–4.0687 |
| 2, 2.05, 2.15 | 2.250000 | No fit |

[Exact interval computation](finite.py) · [Results](finite.txt)

To reproduce the exclusions write $d^2=(z(z-1)-u(x-z))/(x(x-1))$. Over separated boxes $x>z>1$, increasing $z$ increases this expression and decreasing $x$ increases it on the physical domain. The radius decreases with $z$ and increases with $x,u$. On a proposed interval of $u$, evaluate the lower radius at lowest $u,x$ and highest $z$. If even this corner has nonpositive $d^2$, discard the interval. At the opposite corner use an infinite upper radius if $d^2$ reaches zero or below. Divide each radius interval by $n^2$ and reject disjoint scales. Split remaining intervals until the chosen width is reached. The search starts at 1 and ends at the largest possible $Q/h_3$.

This is an outer enclosure with exact rational endpoints. Surviving intervals can include spurious parameters. The first two rows also have witnesses from section 4. The last row has no surviving intervals. The [finite apparatus](Pair.md) explains the physical premises for interpreting these labels and what evidence would be required to justify a ratio box.

## 6. What is fixed, what is left

In this class, one rest run and three moving runs on a single ray can recover the entire positive triple and the squared step in units of one rest gap. They leave an overall unit free. With these masses fixed one moving ratio on each other ray determines its corresponding $R$. In three dimensions one can then fit a candidate quadratic form from the original ray and five others forming the basis and pair sums, predict further rays and test different multiples. This statement presumes the same labelled masses, relative momentum calibration and a common rest gap. A fitted quadratic law along a few rays leaves other momenta, other species, interactions and dynamics outside the assumed class open.

The formal file verifies algebraic and convexity steps. The derivation of the differential identity and reconstruction, empirical interpretation and full assembly are written arguments. The examples are synthetic. See [verification details](Checks.md).

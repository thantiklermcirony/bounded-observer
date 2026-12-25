# R191 · Can a clock calibrate its own dial?

[Guide](README.md) · [Exact examples](dial.py)

Give a clock three settings. The middle one looks halfway between the others on the dial. How could someone inside the experiment tell?

**One answer uses the directions of the returning states.** A reference that bypasses the clock and six exchange probabilities give a signed fractional position. This works with an unknown, fixed, invertible distortion of all those directions. With two different launch directions and richer measurements, even the operator driving the scan can be recovered. Two launches can do this while having identical scalar spectra.

The price is real. R190 used scalar readings at known loads. Here the labels may be arbitrarily wrong, but the observer needs access to pure return states and a physical reference. A single indicator needle generally gives neither.

## What is measured

Let $X$ be Hermitian on an accessible space with $n\ge 2$ distinct levels and one direction per level. Take a launch $w$ with nonzero component at each level. At setting $i$ suppose the observer can prepare the ray

$$
y_i\sim L(X-s_i I)^{-1}w,\qquad y_\infty\sim Lw .
$$

Here $\sim$ means equality up to any nonzero complex scalar. The real loads $s_i$ are unknown and distinct, away from the levels. The linear map $L$ is fixed and injective on this space. Use its $n$-dimensional image as the output space. The bypass $\infty$ sends the same launch through the same output map, skipping the clock. It involves no infinite apparatus. A direct path through a different filter could defeat the experiment.

The [original exchange theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) gives a route to the required overlaps. In its trace representation $`W(g)=\mathrm{tr}\,Q(g)`$, suppose a self-adjoint idempotent preparation $e$ has $W(e)=1$. Its image is a rank-one projector onto a unit vector $o$. If the compared paths are $g_i$, then

```math
W(e g_i^*g_j e)=\langle Q(g_i)o,Q(g_j)o\rangle.
```

Normalizing each nonzero output gives the Gram matrix $G$ of the chosen rays. For $n$ independently prepared unit vectors the probability of projection onto the antisymmetric subspace is

$$
p(i_1,\ldots,i_n)=\det G/n!.
$$

Indeed the projector is the signed sum of slot permutations divided by $n!$. Each term contributes the corresponding product of overlaps. See [Chefles, Andersson and Jex, sections V and VI](https://arxiv.org/pdf/quant-ph/0402125#page=11). One can use the Gram formula directly if complex comparisons are available. For two states it reduces to half of one minus the squared overlap.

The representation theorem alone supplies neither these preparations and comparisons nor the response law above. The visible dimension must be established. It can be smaller than the trace dimension. A scalar readout with any fixed fractional-linear response can coexist with this measurement, but is never inverted in the calibration.

## One signed coordinate from six probabilities

Choose two settings $a,b$ as origin and unit, a query $x$, and the bypass. Hold $n-2$ additional distinct settings $D$ fixed throughout the six comparisons. Write $p_{ij}=p(D,i,j)$. All $n+2$ rays are distinct. Compute

$$
R=\frac{p_{xa}p_{b\infty}}{p_{x\infty}p_{ab}},
\qquad
S=\frac{p_{xb}p_{a\infty}}{p_{x\infty}p_{ab}}.
$$

**Theorem.** Every allowed choice of $D$ gives

$$
R=t^2,\qquad S=(1-t)^2,\qquad
\boxed{t=\frac{1+R-S}{2}=\frac{s_x-s_a}{s_b-s_a}} .
$$

Even a setting outside the interval has its sign determined. Physical units and the absolute origin remain free.

**Proof.** In an eigenbasis, multiply the resolvent vector by $\prod_j(\lambda_j-s)$. Its entries are the polynomials $w_j\prod_{k\ne j}(\lambda_k-s)$. Evaluating at the levels shows independence, so these polynomials form a basis up to degree $n-1$. With $m(s)=(1,s,\ldots,s^{n-1})^\top$ and $m(\infty)$ the last unit vector, the observed rays are $V m(s)$ for an invertible $V$. The leading coefficient is $(-1)^{n-1}Lw$, exactly the bypass direction.

Write $[i,j]=s_i-s_j$ for finite settings, $[i,\infty]=1$ and $[\infty,i]=-1$. The determinant of the $n$ monomial columns is the Vandermonde product up to sign, also for the bypass by expansion along its column. Taking the squared modulus multiplies this by $|\det V|^2$ for the observed vectors. After normalization all factors other than $[i,j]^2$ are common or attached to one ray at a time. Thus $p_{ij}=C_D r_i r_j [i,j]^2$ with positive factors. They cancel in both ratios. This proves the formula.

**Alternative reference.** If $z$ is a third setting at a certified second equal step, replace $\infty$ by $z$ in both ratios. The same formula $(1+R-S)/2$ now gives $q=t/(2-t)$, so $t=2q/(1+q)$. Two applications of a physically repeatable additive increment would suffice. Three equally spaced printed labels alone would beg the question.

**Sharp sample count for one port with unknown $L$.** Any $n+1$ rays with every $n$ independent can be matched to any $n+1$ distinct prescribed monomial rays. Use the first $n$ as a basis and choose its column scales from the last ray, whose coordinates are all nonzero. The resulting $V$ is unique up to one overall scalar. Every such $V$ can be implemented with arbitrary distinct levels avoiding the sample and an invertible output map, by undoing the polynomial basis in the proof. Thus a free coordinate cannot be distinguished from these rays alone with fewer than $n+2$ samples, including the reference. This counts distinct preparations, not individual trials.

## A reference made from two unknown loads

Suppose two independent switches can be applied separately and together. The four physical settings are assumed to be

$$
s_a=h,\qquad s_b=h+A,\qquad s_x=h+B,\qquad s_z=h+A+B.
$$

Assume all four are distinct. Neither increment is calibrated. Replace the bypass by $z$ in the six comparisons. The signed ratio is now

$$
q=\frac{1+R-S}{2}=\frac{(s_x-s_a)(s_b-s_z)}{(s_x-s_z)(s_b-s_a)}
=\left(\frac{B}{A}\right)^2.
$$

If the two switches increase the load, recover $r=B/A=\sqrt q$. For any further sample $u$ in place of $x$, keeping $z$ fixed, the ratio is $q_u=r t_u/(1+r-t_u)$. Hence

$$
t_u=\frac{(1+r)q_u}{q_u+r}=\frac{s_u-h}{A}.
$$

If $q_u=-r$ this chart would send that sample to infinity and must be rejected for a finite setting. A single rectangle together with the common sign is a physical input. A second rectangle away from the first is an independent prediction. More generally a finite grid of paired controls has additive contributions exactly when every mixed difference $t_{ij}-t_{i0}-t_{0j}+t_{00}$ vanishes, since the first row and column then give the two contributions explicitly.

**What if even the signs are hidden?** For one rectangle there are two possibilities $r=\pm\sqrt q$. On its four corners both work. For $q>0$ with $q\ne1$ the two charts are related by a fractional-linear transformation whose pole is the midpoint of the extreme corners. For the full list of samples any charts agreeing on their cross ratios must be related by one fractional-linear transformation. Indeed the ratio with three fixed reference points is itself an invertible fractional-linear function of the fourth.

Every non-affine such transformation has the form $T(s)=d+k/(s-c)$ with $k\ne0$. For the rectangle above its mixed difference is

$$
T(h+A+B)-T(h+A)-T(h+B)+T(h)
=\frac{kAB(2h+A+B-2c)}
{(h-c)(h+A-c)(h+B-c)(h+A+B-c)}.
$$

Thus it preserves the rectangle exactly when $c=h+(A+B)/2$. The transformation with this pole, normalized to send $h,h+A$ to $0,1$, sends $h+B$ to $-B/A$. **Two additive rectangles with distinct centers leave only the affine freedom**, even without a sign convention or a bypass. A repeat of the first rectangle at a nonzero offset suffices. If a proposed reference needs a pole at a finite measured point, discard it. Testing several further offsets helps expose switch interactions. None of this proves that physical switches must add.

## How to reject or reconstruct the curve

Assume actual pure rays spanning dimension $n$, with every $n$ independent. For any padding $D$ and four further distinct samples $u,v,y,z$, set

$$
R=\frac{p_{uy}p_{vz}}{p_{uz}p_{vy}},\qquad
S=\frac{p_{uv}p_{yz}}{p_{uz}p_{vy}}.
$$

On the proposed curve these are $q^2$ and $(1-q)^2$, where $q=[u,y][v,z]/([u,z][v,y])$. For arbitrary complex rays the determinants of the columns $(D,i,j)$ act like two-by-two determinants after quotienting out $D$. The same ratios are $|q_D|^2$ and $|1-q_D|^2$ for the corresponding complex determinant ratio $q_D$. This follows by expanding the two-by-two identity

$$
d_{uy}d_{vz}-d_{uz}d_{vy}=d_{uv}d_{yz}.
$$

It follows that $`R-((1+R-S)/2)^2=(\mathrm{Im}\,q_D)^2`$. A positive value rejects real loads on this curve. A negative value is inconsistent with exact data under the stated rank and purity assumptions. Conflicting coordinates from different pads, launches sharing the same settings, or repeated runs also reject their joint description. If the dial claims linearity, compare the inferred coordinate with the printed fraction.

**Finite converse.** Assign distinct real coordinates using two anchors and a bypass. Matching the two squared ratios for every pad and quartet is sufficient for a single $V$ to fit all the rays. To see this, fit a projective frame of $n$ basis rays and one more ray as above. For an extra ray let $\alpha$ be its coordinate vector in this output basis and $\beta$ that of the extra frame ray. Pad by the basis except positions $j,k$. Take $u,v$ to be the new ray and extra frame ray, and $y,z$ the basis rays at $k,j$. The determinant ratio is

$$
q_D=\frac{\alpha_j\beta_k}{\alpha_k\beta_j}.
$$

Matching both squared distances to 0 and 1 fixes $q_D$ to its real predicted value. This determines every coordinate ratio of the extra ray, placing it on the fitted curve. Repeat for every extra ray. These frame comparisons suffice in place of an exhaustive check.

The converse concerns exact finite ray data with a common output space. It does not show that arbitrary lists of six numbers are physical probabilities or determine unmeasured settings. A fit permits a resolvent behind some unknown linear output map. To test Hermiticity in the measured metric, more information is needed.

## Why a reference matters

Even perfect return rays without a reference can hide a nonlinear dial. For real $T(s)=(as+b)/(cs+d)$ with $\Delta=ad-bc\ne0$, avoid poles on all samples and levels. Set $X'=T(X)$ and $w'=(cX+dI)^{-1}w$. Direct multiplication gives

$$
(X'-T(s)I)^{-1}w'=\frac{cs+d}{\Delta}(X-sI)^{-1}w.
$$

This change works for every launch, preserving their linear mixing rule. For $F(s)=\langle w,(X-sI)^{-1}w\rangle$ the new scalar is

$$
F'(T(s))=\frac{F(s)-c\langle w,(cX+dI)^{-1}w\rangle}{\Delta}.
$$

A separate unknown fractional-linear fixture for each launch can absorb this change. Normalizing each launch also introduces only a fixed scale per launch. Independently known launch overlaps would impose further constraints. For $c\ne0$ a cyclic launch on at least two levels changes its bypass direction. That extra observation breaks this ambiguity. The coordinate formula proves that only an affine relabelling survives on the measured settings with a valid bypass.

## Can the same rays give the generator?

Now assume the complex Gram data identify all rays in a common metric space, including comparisons between launches. Work in the recovered coordinate $t$. The corresponding operator is measured in the same origin and unit. Write $S$ for the shift with ones immediately above its diagonal, $e$ for the last unit vector, and $V$ for the fitted monomial frame of one port in an orthonormal output basis.

A generator $B$ in these output coordinates must satisfy $(B-tI)V m(t)\in\mathrm{span}(Ve)$. For $n$ distinct finite settings the first $n-1$ rows of $(V^{-1}B V-tI)m(t)$ vanish as polynomials of degree at most $n-1$. Therefore all candidates have exactly the form

$$
B=V(S+e c^\dagger)V^{-1}.
$$

Conversely this form gives every ray wherever $B-tI$ is invertible. A fitted pole at a sampled finite setting must be excluded for ordinary finite resolvent measurements.

**One port with the native metric.** Put $H=(V^\dagger V)^{-1}$. A Hermitian completion exists exactly when $H$ is Hankel, meaning constant along antidiagonals. Indeed $B=B^\dagger$ says $(S+e c^\dagger)H$ is Hermitian. Its upper left block of size $n-1$ requires $H_{i+1,j}=H_{i,j+1}$. This is precisely the Hankel test. It suffices because the free last row $c^\dagger H$ can be chosen to complete the Hermitian matrix, leaving its last diagonal entry arbitrary real. The freedom in $B$ is one real multiple of $(Ve)(Ve)^\dagger$. The vector $Ve$ is cyclic by the shift form, so no eigenvector of a Hermitian completion is orthogonal to it. Every eigenvalue is simple. The rank-one determinant update at any fixed sampled level is affine and, if zero, has nonzero slope by this overlap. Finitely many excluded values of the free parameter therefore suffice to avoid all sampled poles.

For example $V=I_3$ passes the projective curve test but its inverse Gram matrix is not Hankel. This rejects a Hermitian generator in that metric while allowing an unknown nonunitary output filter.

**Two ports with different bypass directions.** Each port gives a matrix family $B=V S V^{-1}+(Ve)\ell^\dagger$ with a free row. Two solutions in their intersection would have a difference whose range lies in both bypass lines. Distinct lines intersect only at zero. Solve for the two row coefficients column by column and reject inconsistent columns. The result, if it exists, is unique, even when the two scalar spectral weight lists are identical. The script uses launches differing by one sign.

With an unknown common invertible filter this determines the similarity image of the generator. Test for a real diagonalizable spectrum and exclude sampled poles. A real diagonalization $B=P\Lambda P^{-1}$ supplies a positive metric $(P^{-1})^\dagger P^{-1}$ making $B$ self-adjoint. Conversely any such metric makes $B$ similar to a Hermitian matrix by its positive square root. The metric can still vary through positive weights in the eigenbasis. Separate unaligned output spaces do not give the two-line intersection. The six probabilities by themselves do not supply full complex cross-port comparisons.

## Finite precision and a concrete test

Take levels $-1,1$, equal launch components, identity filter, and true loads $-1/2,1/2,1/4$ for $a,b,x$. The six probabilities in order $xa,b\infty,xb,a\infty,x\infty,ab$ are

$$
18/85,\quad 2/5,\quad 2/85,\quad 2/5,\quad 8/17,\quad 8/25.
$$

They give $t=3/4$. For positive probability intervals bound each ratio below with lower numerators and upper denominators, and above by reversing endpoints. Then use $(1+R_{\min}-S_{\max})/2$ and $(1+R_{\max}-S_{\min})/2$. A denominator interval touching zero can make the result inconclusive.

| Simultaneous radius around the six values | Enclosing interval for $t$ |
|---|---|
| 0.005 | [0.7248, 0.7757] |
| 0.010 | [0.6999, 0.8018] |

For an illustrative fixed design, use 160,000 independent binary trials per probability. The chance that any estimate differs from its own true probability by more than 0.005 is at most $12\exp(-2\cdot160000\cdot0.005^2)<0.005$. For a Bernoulli variable the centered log moment generating function has zero value and slope at zero and second derivative at most $1/4$ everywhere, since the tilted distribution is Bernoulli. Integrating twice, multiplying independent factors, and optimizing the exponential tail at four times the tolerance gives the stated bound after summing both tails and all six groups. Thus estimates within 0.005 of the table inputs support the second interval at this simultaneous coverage, enough to exclude a printed midpoint. This calculation covers sampling fluctuations under the stated model. It gives no safeguard against reference drift or an incorrect state model. In higher dimension the event probability is at most $1/n!$ and can be much smaller.

[Run dial.py](dial.py) with standard Python and assertions enabled. It checks 80 signed coordinates for dimensions two through five, two-port recovery under two output maps per dimension, a fake relabelling that fits a frame and fails on further rays, a failed metric test, a nonlinear duplicate and the finite error calculations. These are synthetic tests. The physical question left open is whether accessible paths in a particular apparatus realize the same launch, common filter and additive resolvent used here.

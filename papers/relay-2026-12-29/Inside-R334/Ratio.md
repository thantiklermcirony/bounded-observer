# Three reports predict one another

**R334 · A test without fitting a length or an interaction parameter** · [Guide](README.md) · [Measurement protocol](Threshold.md) · [Proof certificate](Geometry.lean)

Run the same two-bit experiment on three settings. Use the first question throughout. Call the observed probabilities of answering one $u$ on 00, $v$ on 01 and $z$ on 11. Put

$$
X=\sin(\pi v/2),\qquad Y=\sin(\pi z/2).
$$

**One number to check.** Use 01 and 11 for calibration. Reserve 00 as a prediction. Every member of the reciprocal family obeys

$$
\boxed{\displaystyle \cos^2(\pi u/2)=X^2+XY+Y^2.}
$$

There is no fitted constant in this equality. If the right side exceeds one, the exact data already fail. Otherwise it determines $u$ uniquely in $[0,1]$. In particular $X^2+XY+Y^2>3/4$ predicts $u<1/3$, precisely the side on which a fourth site can be inserted with no change to the old shares. This test uses probabilities, so a single draw cannot check it.

There is a converse. Under the explicit assumptions below, the identity at every scale forces the whole quadratic family for all positive triples. This route needs **no derivative, continuity or assumed limit**. It uses the triangle inequality to connect scales that an experiment restricted to doubling would never compare.

## What is assumed

Each pair of inputs $a,b>0$ has a positive symmetric pair length $\ell(a,b)$, reused wherever that pair occurs. The input calibration makes it homogeneous of degree one. Normalize $\ell(1,1)=1$. Every triple gives a nondegenerate triangle, and the report at one input is the opposite angle divided by $\pi$. This is a Euclidean representation of three shares. It is a real premise and says nothing about a metric on physical space. The use of [sine ratios to test whether pairs are reusable](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Rigid.md) is a separate check.

A further, testable order requirement will restrict the parameter range. The share $z(t)$ of the small input in $(1/t,1,1)$ must stay level or rise as $t>1$ increases. We will use this only after deriving the quadratic.

## The scale calculation

Write $D(t)=\ell(t,1)^2$. At ratio $t>1$ the rows for $u,v,z$ correspond to the named radius first in $(t,t^2,1),(t,1,1),(1/t,1,1)$. The two equal-sided triangles give $X=1/(2\sqrt{D(t)})$ and $Y=tX$. The remaining triangle gives

$$
\cos(\pi u)=\frac{(1+t^2)D(t)-D(t^2)}{2tD(t)}.
$$

Let $K(t)=(D(t)-t)/(t-1)^2$. Direct substitution gives an exact residual,

$$
\cos^2(\pi u/2)-X^2-XY-Y^2
=\frac{(t^2-1)^2}{4tD(t)}\left(K(t)-K(t^2)\right).
$$

Thus the three-report test is exactly the recurrence

$$
D(t^2)=(t+1)^2 D(t)-t(1+t+t^2)
$$

or equivalently $K(t^2)=K(t)$. In isolation this only fixes $K$ along each repeated-squaring sequence. For example a function oscillating periodically in $\log_2(\log t)$ passes the invariance equation. Assuming it has a limit would eliminate such examples by assumption. A shared triangle gives another route.

## One shrinking edge connects every pair of scales

Choose **any** $`1<t<s`$. For $N=2^n$ put $A=t^{-N}$ and $B=s^{-N}$. By homogeneity, symmetry and repeated squaring the three edges of the triangle with inputs $(1,A,B)$ obey

```math
\begin{aligned}
\ell(1,A)^2&=A+K(t)(1-A)^2,\\
\ell(1,B)^2&=B+K(s)(1-B)^2,\\
\ell(A,B)^2&=AB+K(s/t)(A-B)^2.
\end{aligned}
```

The last squared length tends to zero since $K(s/t)$ is one fixed real number. By the reverse triangle inequality the first two lengths differ by at most the last. Their squared limits must agree. Thus $K(t)=K(s)$ even if the two sequences of scale ratios never intersect. Let their common value be $k$. Scaling back yields

$$
\boxed{\ell(a,b)^2=ab+k(a-b)^2}
$$

including equal radii by normalization. Any such positive quadratic representation conversely passes the identity. The [Lean proof](Geometry.lean) checks the algebra and this inference from the supplied geometric relations. The interpretation of observations as angles remains a written argument.

The isosceles triangle demands $D(t)>t^2/4$, giving $k\ge1/4$ at infinity. Since $Y=t/(2\sqrt{D(t)})$, nondecreasing $z$ requires $D(t)/t^2$ to be nonincreasing. This quantity is

$$
k+(1-2k)/t+k/t^2.
$$

For $k>1/2$ it eventually lies below its own limit and must rise, which is excluded. Thus $1/4\le k\le1/2$. Writing $I=1/(2k)-1$ recovers exactly $0\le I\le1$ and the family of [R333](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Rigid.md). Conversely all these choices give valid triangles and meet the order requirement. The pair length is proportional to $\sqrt{a^2+b^2+2Iab}$, which exceeds either input and is at most their sum in those units.

## From reports alone

Degree-one calibration can also be tested. Suppose reports are positive, sum to one, permute with their inputs and stay fixed under common rescaling. Impose the R333 **sine-ratio loop** for every anchor and every triple of partners. The algebraic part of that construction gives common symmetric pair lengths up to scale. It needs no smoothness. Rescaling both inputs by $t$ multiplies every length by the same factor $g(t)$ by uniqueness. This is a positive multiplicative function.

Now $Y/X=g(t)$ by using the two isosceles triples. Requiring $z(t)>v(t)$ for every $t>1$ implies $g(t)>1$ there, so $g$ is strictly increasing by multiplicativity. The additive monotone function $x\mapsto\log g(e^x)$ is linear by squeezing between rationals. Hence $g(t)=t^\sigma$ for some $\sigma>0$. Using calibrated inputs $a^\sigma,b^\sigma,c^\sigma$ restores the proof above and maps all positive scales onto all positive scales. The identity itself involves no $\sigma$. This replaces a calibration convention with observable consistency and order assumptions. It still uses the sine convention.

## Predictions and failure tests

In calibrated units, two exact reports identify

$$
t=\frac YX,\qquad k=\frac{1-4XY}{4(Y-X)^2},
\qquad I=\frac{2(X^2+Y^2)-1}{1-4XY}.
$$

Check $`0<X<Y<1`$ and $k\in[1/4,1/2]$ before using the inversion. In the model $1-4XY=(t-1)^2/(t^2+1+2It)>0$. A near tie makes inversion poorly conditioned. Use the original residual when precision is limited. The inferred parameters also predict the untouched fourth row $w=P(1/t,t^2,1)$, all non-named outcomes, and the response at another scale with the same calibration. A successful three-row test at a single scale need not predict any of those for a general device.

A falsification procedure can fix the scale, labels, exclusions and trial counts before collection, randomize independent preparations, and test the residual on blinded rows. With $n$ independent Bernoulli trials per row, Hoeffding and a union bound give simultaneous errors at most $\delta=\sqrt{\log(6/\eta)/(2n)}$ on $u,v,z$ with probability at least $1-\eta$. The residual changes by at most $7\pi\delta/2$ by the mean value theorem. A larger absolute observed residual rejects the specified exact relation at level $\eta$ under this design. The bound is conservative. A search over many scales or recording rules needs its own correction. For powers of a common multiplier the inferred ratios must also multiply under composition.

## Why the choice of controls matters

Even an unlimited run with just one scale multiplier can miss a failure. For $t\ge1$ define

```math
h(t)=\max(0,1-2|t-3/2|),\qquad D_*(t)=\frac{t^2+1}{2}-\frac{h(t)(t-1)^2}{100}.
```

Use $`\ell_*(a,b)^2=\min(a,b)^2D_*(\max(a,b)/\min(a,b))`$. This is symmetric and homogeneous. Each length exceeds $\max(a,b)/\sqrt2$ since on the perturbed interval the subtraction costs at most $1/100$. It is at most $(a+b)/\sqrt2$. Thus all triangles are strict. On each smooth piece of $`1<t<2`$ the perturbation changes $D'$ by at most $0.04$, so $`2D_*-tD_*'\ge0.90`$ and $`D_*'>0`$. Outside, the original formula applies. Continuity handles the joins, giving the required isosceles order.

Every triple produced by commands with multiplier two from equal inputs has all pair ratios in powers of two. On **all** of them this rival agrees with $I=0$, including any choice of continuation. At $t=3/2$ it fails the identity because $`K_*(3/2)\ne K_*(9/4)`$. A second scale can expose a failure invisible to every longer run on the first. The next useful trial changes which questions can be asked.

[Exact checks](ratios.py) · [Saved results](ratios.txt) · [Formal report](Geometry-log.txt) · [Memory classification](Classical.md)

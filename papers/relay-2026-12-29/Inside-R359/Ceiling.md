# Two ways to restrict a reader reverse the sign

**R359 · Exact joint limits, including hidden dependence**

[Starting model](Batch.md) · [Observable bound](Joint.md) · [Physical interaction](Contact.md) · [Lean](Ceiling.lean) · [Log](Ceiling-log.txt) · [Independent optimization](ceiling.py) · [Calculations](ceiling.txt)

The same two local tables can force excess agreement, permit independence, or force excess disagreement in the calibrated construction. Which occurs depends on *how* the supply is limited. A limit on the largest population relative to the mean is physically different from a limit relative to the smallest population.

At the least peak population that permits visible independence, two synchronized inversions can hide dependence perfectly. Every joint answer probability factors. [A separate argument](Contact.md) shows that with a finite ratio bound this very factorization can require the instruments to share a causal past during the operation.

## 1. Exact region

Use the two simultaneous squares, local hypotheses, visibility $5/6$, and observable $R_{\max}$ of [Joint](Joint.md). Keep $0\le\eta\le1/180$ as the largest allowed probability error on the local tables. Permit a joint coupling selected by the route pair, with fixed local reduced channels. Let $\tau$ have dimension $d$. Impose both bounds

```math
d\,\lambda_{\max}(\tau)\le D,\qquad
\lambda_{\max}(\tau)\le K\lambda_{\min}(\tau).
```

Here $D$ bounds the peak relative to uniform. $K\ge33$ bounds the ratio, with $K=\infty$ denoting no ratio constraint. Neither is an entropy production rate. Define

$$
H=D/16,\quad r=9/K,\quad
w=\tfrac34-3\sqrt3\eta,\quad h_0=\frac{2w-1}{1-r}.
$$

Use $r=0$ for an unrestricted ratio. **The local target tolerances are feasible exactly when $H\ge h_0$.** In that region the exact minimum of $27R_{\max}$ is

```math
\max\left\{0,\ h_0-w^2,\ w^2+2w-1-(2-r)H,\
w^2-H-\tfrac45(1+H-2w)\right\}.
```

The second entry gives a positive covariance of the theoretical scores on a forced route pair. The last two entries force negative covariance of those scores when positive. For unknown sources the measurable guarantee concerns the magnitude of the covariance table. A sign for every individual visible cell does not follow.

| Ratio cap $K$ | Peak cap $D$ | Signed match covariance on the forced pair in a minimizing example, exact tables |
|---:|---:|---:|
| 33 | 11 | $+1/216$ |
| 81 | 9 | 0 |
| 693 | $77/9$ | 0 |
| 297 | $33/4$ | $-1/576$ |
| No bound | 8 | $-1/432$ |

In particular the least possible peak for the exact tables is 8, and for independent visible answers it is $77/9$. For independent favourable flags the least peak is 9. The last claim follows from $h\ge(3/4)^2$ for independent favourable flags and is attained by independent two-block supplies.

## 2. Two upper bounds on the product

Use the negative route on each square singled out in Joint. In the mixed probe let $F,F'$ denote the favourable projectors, $h$ the probability of both, $n$ the probability of neither, and $s,t$ the individual probabilities. The ranks of both and neither are $1/16$ and $9/16$ of the total. The whole mixed-probe output, including any discarded registers, has the same normalized peak and ratio bounds as the supply. Consequently

$$
h\le H,\qquad n\ge rh,\qquad
s+t=1+h-n.
$$

For the [theoretical scores](Joint.md) put $x=\mathbb E X,y=\mathbb E Y,e=\mathbb E[XY]$. We have $w\le x\le s$ and $w\le y\le t$, proving $h\ge h_0$.

All four operators $X,F,Y,F'$ commute. On a joint eigenvector each local flag and score is one of $(1,1),(1,-1),(0,0),(0,-2)$. A [sixteen-case check](Ceiling.lean) gives, with $b=1+h-n-x-y$,

$$
e-h\le b,\qquad 2(e-h)\le b+4n .
$$

Use the first inequality with $n\ge rh$. Also take three copies of the first plus one copy of the second to eliminate $n$. Thus

$$
e\le (2-r)h+1-x-y,\qquad
e\le h+\tfrac45(1+h-x-y).
$$

The second bound is equivalently nonnegativity of the average of

$$
\Delta=9FF'+4I-4(X+Y)-5XY .
$$

Its zero eigenspace will matter in the [interaction argument](Contact.md).

## 3. Returning to the observed answers

Put $u=x-w,v=y-w$. For either of the last two entries $B$ in the maximum, the preceding bounds imply $xy-e\ge B+(w+4/5)(u+v)$. If $B>0$, feasibility implies $B\le(1-w)^2\le9/100$. Since $u,v\in[0,3/10]$, we have $2uv\le(3/10)(u+v)$. It follows that the right side is at least $B(1+5u/2)(1+5v/2)$. The change of coordinates in Joint bounds $|e-xy|$ by $27R_{\max}(1+5u/2)(1+5v/2)$ even without calibration of the sources. Thus $27R_{\max}\ge B$.

When $h_0>w^2$ the lower covariance argument of Joint supplies the other side, since its $G=h_0-w^2$. This case requires $K<81$ in the range considered.

## 4. A construction for every feasible point

Use four labels at each position. One is the minority, with the first axis read backwards. Use canonical tetrahedral preparations at all senders. On the two reversed routes the minority is favourable. Write $h,p,p,n$ for the probabilities of both, only the first, only the second and neither favourable. Within each class use uniform probabilities. The populations per label pair are $h,p/3,n/9$.

If $h_0\ge w^2$, take $h=h_0,n=1+h-2w,p=w-h$. This is the [Joint construction](Joint.md) at the allowed error. The ratio is $K$ and the peak is $16h$. In particular $p/3\ge n/9$ follows from $h_0\le(11/8)(2w-1)$ and $w\le3/4$. A designated label has visibility one, any other label $1/3$.

For $`h_0<w^2`$ set

```math
h_*=\max\left\{\frac{5w^2+8w-4}{9},\
\frac{w^2+2w-1}{2-r}\right\},\qquad h=\min(H,h_*).
```

Both terms giving the negative gap decrease with $H$. Their maximum at $H=h_0$ is $w^2-h_0$ and at $H=w^2$ it is nonpositive. Hence $h_0\le h\le w^2$. Put

```math
n=\max\{rh,(1+h-2w)/5\},\qquad
p=(1-h-n)/2,\qquad z=(1+h-2w-n)/4 .
```

Then $0\le z\le n$ and $h\ge p/3\ge n/9$. These inequalities and the following moment identities are checked in [Lean](Ceiling.lean).

* A favourable copy realizes the full desired answer pattern, with score 1.
* A bad copy normally uses the uniform mixture of three single-axis errors in target coordinates. These are proper rotations in the bad convention. This realizes visibility $1/3$ and score 0.
* In a subevent of **total** mass $z$ when both are bad, perform the full inversion on both signals, obtaining visibility $-1$ and score $-2$ on each. Use independent single-axis mixtures on the remainder of the double-bad class.

The score means are $h+p-2z=w$ and their product mean is $h+4z$. The visible matching probability conditional on each score equals $1/2+(1+2X)/(6\sqrt3)$. Conditional on the branches the measurements are independent after averaging the ordinary rotations. Thus the local tables have visibility $(1+2w)/3$ and each conditional match covariance is $(h+4z-w^2)/27$.

By substitution $h+4z$ is precisely the smaller of the two product upper bounds at $x=y=w$. The choice $`h=h_*`$ stops at zero covariance if possible.

**Implementing the mixture.** No hidden source of pure randomness is required. For $n>0$ put $a=z/n$. The two-qubit simultaneous inversion is a Pauli product $U$ in the chosen coordinates. Each pair of ordinary bad rotations gives another Pauli product $V$. The two unitaries $`\sqrt a\,U\pm c\sqrt{1-a}\,V`$ implement their desired mixture after uniform averaging, with $c=i$ for commuting products and $c=1$ for anticommuting products. Indeed the cross term in the unitarity check vanishes in each case. Use the nine ordinary pairs equally. The [matrix calculation](ceiling.py) verifies these operations. A single fixed phase for all pairs failed this check because not all pairs commute.

**All other route pairs.** An ordinary route can ignore the supply and use a fresh uniform copy label. Its favourable fraction is $3/4$, so isotropic attenuation suffices. Whenever only one route is reversed, implement exactly its marginal channel from the joint construction. Its bad copies are inverted with conditional probability $z/(p+n)$ and otherwise use the three single-axis errors. The uniform Pauli controls of [Supply](Supply.md) suffice. Outputs are uniform within each sector. This preserves the reduced channel on arbitrary inputs, including the copy label. The two outputs can be independent on those pairs. This construction uses the permission to select a joint operation by both routes.

## 5. The hidden inversion at independence

At $w=3/4,K=693,D=77/9$, the four class masses are $(h,p,p,n)=(77,33,33,1)/144$. Every double-bad event inverts both answer patterns in expectation. The rare simultaneous inversion cancels the correlation in *every* visible setting pair, including the full joint binary distribution. The favourable flags have probability $110/144$ each and probability $77/144$ together. They remain dependent, with covariance $-253/5184$.

[Exact arithmetic and synthetic matrix checks](ceiling.txt) include a separate linear optimization on the sixteen score pairs with means fixed at $w$. The proof above covers the unknown preparations and the whole range of larger score means. These claims concern finite devices with the stated access restrictions. They do not imply a universal cause for independent observations.

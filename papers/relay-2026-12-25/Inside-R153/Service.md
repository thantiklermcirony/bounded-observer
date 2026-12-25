# Three reflections and one fixed reduction

**R153 · Independent route to the R151 product law · Written mathematics**

A mirror recoils from state $i$ to $j$ when it turns a pulse of momentum $p$ into one of momentum $-q$. Keep both readings. Can the two ends use the same rule to reduce a pulse?

| Preparation | Incident momentum | Measured outgoing momentum |
|---|---:|---:|
| Reference from $i$ | $p$ | $-q$ |
| Fresh copy of $i$ | $\theta p$ | $-yq$ |
| Fresh copy of $j$ | $-\theta q$ | $zp$ |

**Bet.** Reducing the two inputs by the same fixed proportion gives equal output fractions $y=z$. The size of that common fraction can depend on the states. Three quarters is a useful setting. For a strictly convex body the outputs actually retain *more* than the input fraction.

This asks whether a calibration learned in one orientation transfers to the other without a new nonlinear correction. Each fraction compares pulses in one channel. A common unknown multiplicative calibration within each channel cancels if emission and detection share that calibration. The two channels can use different units. Each shot must change the pulse momentum itself. Throwing away a fraction of full pulses or reducing their occurrence rate does not do this. The experiment needs reproducible endpoint preparations, a known input fraction, elastic returns with identified momenta, and access to the opposite process. The reduced shots generally finish at **different** intermediate states. Reversibility of the full event alone says nothing about their agreement.

## The result

Assume additive conserved momentum and energy, fixed signal slopes $`L<0<R`$, and a strictly convex body energy $E(t)$ on an open interval of signed momenta with all secant slopes between $L$ and $R$. The body remains on this branch without hidden transfer. For each interior momentum suppose there is a neighborhood on which the three shots are available and $y=z$ for every reference pair, using **one** fixed $0<\theta<1$.

Then on the entire interval

$$
E(t)=\frac{A+B+(L+R)t}{2}
 +\sqrt{K+\left(\frac{(R-L)t+B-A}{2}\right)^2},
\qquad K>0.
$$

Conversely this energy predicts equality for every reduction wherever the shots occur. No score, memory limit or prior differentiability of $E$ is needed. A single reference pair cannot establish the interval hypothesis.

## What a finite experiment checks

Use $x=X(t)=E(t)-Lt$ and $f(x)=-Y(t)=Rt-E(t)$. Both increase. For a body secant velocity $w$, the corresponding secant of $f$ is $(R-w)/(w-L)$. Thus $f$ is strictly concave. Conservation fixes $(R-L)p=\Delta x$ and $(R-L)q=\Delta f$. Write the reference coordinates as $`a<b`$, $h=b-a$, $m=(f(b)-f(a))/h$, and

$$
F(u)=\frac{f(a+hu)-f(a)}{mh}.
$$

The reduced states are $c=a+\theta h$ and $d=b-zh$. The data obey

$$
y=F(\theta),\qquad F(1-z)=1-\theta.
$$

Strict concavity gives $y,z>\theta$. For $\theta\ge1/2$ the order is $`a<d<c<b`$. Write $S_{uv}$ for the secant of $f$ between $u,v$. The R151 comparison is exactly

$$
\mathcal C=\frac{S_{ac}S_{db}}{S_{ab}S_{dc}}
=\frac{y(z+\theta-1)}{z(y+\theta-1)},\qquad
\mathcal C-1=\frac{(1-\theta)(z-y)}{z(y+\theta-1)}.
$$

The fourth secant is inferred by conservation. The three shots do not establish that this fourth transition occurs. If the actual forward and opposite fractions differ, say $\alpha,\beta$ with $\alpha+\beta\ge1$, use the **measured** settings. The product test becomes

$$
\frac{y(1-\alpha)}{\alpha(1-y)}
=
\frac{z(1-\beta)}{\beta(1-z)} .
$$

This follows by substituting $c=a+\alpha h$, $F(1-z)=1-\beta$. With positive error intervals within $(0,1)$ each side increases in its output and decreases in its input. Evaluate opposite corners to get conservative bounds. Disjoint ranges exclude the product under the preparation and measurement model. Shared offsets, omitted returns and incorrectly reproduced states need their own error bounds.

## Why one reduction is enough

First take $f$ to be $C^3$ with $r=f'(c)>0$. The last section removes this assumption. Keep $c$ fixed and take $a=c-\theta h$, $b=c+(1-\theta)h$. Put $`d_*=b-hy`$. Agreement says $`d_*=d`$. Direct subtraction gives

```math
f(d_*)-f(d)=(d_*-c)(S_{c d_*}-m).
```

The secant at coincident points means the derivative. Taylor expansion at $c$ gives

```math
d_*-c=(1-2\theta)h+\theta(1-\theta)\frac{f''}{2r}h^2+o(h^2),
```

```math
S_{c d_*}-m=
\theta(1-\theta)h^2
\left(\frac{(f'')^2}{4r}-\frac{f'''}{6}\right)+o(h^2).
```

Indeed $m=r+(1-2\theta)hf''/2+(1-3\theta+3\theta^2)h^2 f'''/6+o(h^2)$. For $\theta\ne1/2$ the first expansion makes $`d_*\ne c`$ at small widths. At **half strength** strict concavity gives $y>1/2$ and hence $`d_*<c`$ even though the first-order term vanishes. Thus equality forces the Schwarzian derivative

$$
\mathcal S f=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2
$$

to vanish everywhere. Since $u=1/\sqrt{f'}$ satisfies $`u''=-u\,\mathcal S f/2`$, it is affine. Strict concavity makes its slope positive. Integration gives $f(x)=-B-K/(x-A)$ with $x>A$, $K>0$. This yields $(X-A)(Y-B)=K$, the energy above and $S_{ab}=K/[(a-A)(b-A)]$. Conversely the normalized response is $F(v)=kv/(1+(k-1)v)$ with $k=(b-A)/(a-A)$, so $F(1-F(v))=1-v$.

**Sensitivity.** For a general smooth branch the mean value theorem applied to $`f(d_*)-f(d)`$ gives, at fixed $c$,

```math
y-z=\frac{\theta(1-\theta)(1-2\theta)}{6}\,\mathcal S f\, h^2+o(h^2).
```

At half strength this improves in order to $`y-z=(f''/f')\mathcal S f\,h^3/192+o(h^3)`$. Half strength is less sensitive. The leading absolute coefficient is largest at $\theta=(3\pm\sqrt3)/6$ for fixed width and equal absolute reading uncertainty. This is a local calculation. No noise model for a real apparatus is supplied.

**A finite-width sign test.** If $\mathcal S f<0$ throughout the span and $\theta\ge1/2$, then $y>z$ at any width. If $\mathcal S f>0$, then $`y<z`$. To see this, choose the increasing fractional linear $M$ fixing 0 and 1 with $M(\theta)=y$. Then $H=F\circ M^{-1}$ fixes $0,y,1$. Differentiating gives $\mathcal S H=((\mathcal S F)\circ M^{-1})((M^{-1})')^2$. In the negative case $1/\sqrt{H'}$ is strictly convex. Rolle's theorem puts one point with $H'=1$ on either side of $y$. Strict convexity puts $H'<1$ before the first point and $H'>1$ between the points. Thus $`H(v)<v`$ on $(0,y)$. Apply this at $v=1-\theta=M(1-y)$ to obtain $F(1-y)<1-\theta$, hence $y>z$. Positive Schwarzian reverses the inequalities.

## Why smoothness follows

An increasing strictly concave $f$ has finite positive one-sided derivatives in the interior and at most countably many corners. Fix $c$ and vary $h$ over small positive widths. The identity

$$
d=b-hy,\qquad f(d)=\theta f(a)+(1-\theta)f(b)
$$

holds by hypothesis. The continuous function $d(h)$ tends to $c$ and cannot be constant on the whole range. Otherwise $d=c$ would force the ratio of the left and right secants $S_{ac}/S_{cb}$ to equal $((1-\theta)/\theta)^2$ for every small $h$. That ratio strictly increases with $h$ by strict concavity. The image of $d(h)$ therefore contains an interval of positive length. Exclude the countably many widths with corners at $a$ or $b$, then choose a remaining width with $d$ also regular. Vary $c$ with this width fixed. The expression $d=f^{-1}(\theta f(a)+(1-\theta)f(b))$ is differentiable at this choice, so $f(c)=f(a)+m(b-d)$ is differentiable there too. Hence $f$ is differentiable everywhere and its monotone derivative is continuous.

Let $P=f'(a)$, $Q=f'(b)$ and $r=f'(c)$. Differentiate both expressions for $d$ in $a,b$ separately and eliminate $f'(d)$. This gives

$$
[(1-\theta)^2Q-\theta^2 P]r
=m[(1-\theta)y Q-\theta(1-y)P]+PQ(1-\theta-y).
$$

For $\theta=1/2$ the bracket is strictly negative as $P>Q$. Otherwise it tends to $(1-2\theta)r\ne0$ as $h$ shrinks. Fix a small nonzero width where it is nonzero. With $b=(c-(1-\theta)a)/\theta$ average both sides in $a$ against a nonnegative smooth weight of integral one supported close enough to the selected $a$. For $c$ nearby the averaged bracket keeps its sign.

Here is the differentiability detail for the averaged quotient. Each term in its numerator or denominator is of the form

```math
I(c)=\int U(a)W(a,c)V(\lambda c-\mu a)\,da,
\qquad \lambda=1/\theta,\quad\mu=(1-\theta)/\theta.
```

$U$ is the weight times $1$ or $f'(a)$, $V$ is $1$ or $f'$, and $W$ uses only constants, $m$ and $y$. Thus $U$ is continuous with compact support, $V$ continuous of locally bounded variation and $W$ continuously differentiable on the relevant rectangle. Differentiating gives the term with $W_c$ in place of $W$ plus

```math
\frac{\lambda}{\mu}\int U((\lambda c-v)/\mu)
 W((\lambda c-v)/\mu,c)\,dV(v).
```

For the latter term write the difference of $V$ values as its signed Stieltjes measure over the intervening interval, interchange integrations and take the limit of the shrinking interval averages. Compact support and uniform continuity give the displayed continuous derivative. Therefore $r$ is $C^1$ and $f$ is $C^2$. Now $U$ is $C^1$ and $W$ is $C^2$. The same formula applies to the term with $W_c$, and the displayed integral differentiates directly under the finite measure. This gives $r$ of class $C^2$, as required.

## Exact checks and limits

[Run service.py](service.py) · [Transcript](service.txt)

For $L=-1$, $R=1$, any of these strictly increasing concave graphs defines a body through $t=(x+f(x))/2$, $E=(x-f(x))/2$. On $0\le x\le10/21$ take $f=x-x^2/2$. At three quarters the fractions are $207/256$ and $4/5$, so $\mathcal C=207/208$. Full reversal is consistent with conservation and reduced reciprocity fails. The script gives the opposite sign on a different graph, checks half strength and verifies 243 fractional linear cases including unequal settings.

Even perfect agreement at one span can mislead. On $[0,1]$ add $x(x-1)(x-3/4)(x-1/7)/100$ to $x/(1+x)$. The perturbation has first and second derivatives bounded by $4/100$ and $12/100$, preserving strict increase and strict concavity. The reference and both three-quarter shots are unchanged, but the half-strength test fails. Any finite collection of prescribed shots on a compact span can similarly be preserved by a small nonzero polynomial vanishing at their finitely many states. The new physical premise is transferable reduction across preparations. Actual scattering rates and its validity in nature remain to be measured.

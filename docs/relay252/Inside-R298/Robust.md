[Reading edition](../README.md) · [R298 overview](../R298.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R298/Robust.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

# A split test without resolving the phase lines

Daniel John Murray · Bounded Observer · R298 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R298/robust.py) · [Results](../../../papers/relay-2026-12-28/Inside-R298/robust.txt)

Suppose the product of two emission odds matches the direct odds at one and two contacts. Can measurement error conceal disagreement at the next few lengths? Here a three-length test gives a probability discrepancy of at least **2.92 percentage points** for one small example. The first two comparisons can pass exactly. Optimizing the three comparisons raises this to a sharp **3.25895 percentage points**. A more general test gives a finite bound for every pair of active split legs with phase gaps inside an arc of radius strictly below $2\pi/3$. Neither argument requires resolving individual spectral lines.

## 1. The measurable quantity

Use separate binary contacts with sector dimension ratios $q,r,s=qr$, each strictly between zero and one. For ratio $a$ the launch sector projector $P$ has rank $n$, the packet sector has rank $an$, and the state is $P/n$. Retain the same packet and use the power $U^j$ of the same unitary until the one final observation. No intermediate reset or record is made. The probabilities $p_a(j)$ are at most $a$ by the packet rank.

Define the direct probability predicted from the two split calibrations,

$$
 u_j=F(p_q(j),p_r(j)),\qquad
 F(b,c)=\frac{bc}{(1-b)(1-c)+bc}.
$$

This is the probability whose odds equal the product of the measured odds. Put $e_m=\max_{1\le j\le m}|p_s(j)-u_j|$. Every lower bound below also holds for the maximum absolute odds difference because the derivative of $p/(1-p)$ is at least one.

For each edge let $H=P-I/(1+a)$. The normalized autocorrelation of $H$ under conjugation by $U^j$ has the form

```math
 x_j=1-\frac{1+a}{a}p_a(j)=\int\cos(j\theta)\,dX(\theta).
```

Indeed $\mathrm{Tr}(H^2)=na/(1+a)$ and the numerator is $\mathrm{Tr}(H^2)-np_a(j)$. In a unitary eigenbasis, each ordered eigenphase difference carries weight $|H_{il}|^2/\mathrm{Tr}(H^2)$. The resulting probability measure is symmetric on the circle. Use $X,Y,Z$ for the split and direct measures and $x_j,y_j,z_j$ for their moments. All estimates still hold for mixtures of settings with the same ratios if the mixing law is fixed across lengths and probabilities are pooled before forming odds.

## 2. Three lengths and a sharp third prediction

For any one such contact write $p_j=p_a(j)$. For every real $b$,

$$
 p_3-2b(p_2-p_1)+b^2p_1\ge0 .
$$

The left side is $2a/(1+a)$ times the mean square of $\sin(3\theta/2)-b\sin(\theta/2)$. For $p_1>0$ this gives $p_3\ge(p_2-p_1)^2/p_1$. Equality holds when all nonzero phase gaps of positive weight have the same cosine, by $\sin(3\theta/2)=(1+2\cos\theta)\sin(\theta/2)$. A single occupied gap magnitude suffices.

Using $b=1$ on the direct edge gives the robust test

```math
 e_3\ge \frac{[2u_2-3u_1-u_3]_+}{6},\qquad [v]_+=\max(0,v).
```

The denominator is the sum of absolute coefficients. No angle or dimension estimate enters this test.

### A finite example

Choose dimensions $8,4,2$ and both split probabilities $0.36\sin^2(j\alpha/2)$ with $\cos\alpha=-1/4$. A sector of ratio $a$ realizes any curve $h\sin^2(j\alpha/2)$ for $0\le h\le a$ by pairing each packet level to a distinct launch level. On every pair use eigenphases $0,\alpha$ and rotate the eigenbasis by $v$ with $\sin^2(2v)=h/a$. Leave the remaining levels fixed.

| Contacts | Either split probability | Product prediction $u_j$ | Direct example |
| --- | --- | --- | --- |
| 1 | 0.225000 | 0.077735 | 0.077735 |
| 2 | 0.337500 | 0.206049 | 0.206049 |
| 3 | 0.056250 | 0.003540 | 0.211801 |

For the last column use $\cos\beta=u_2/(2u_1)-1$ and height $h=u_1/(1-u_2/(4u_1))\simeq0.23044<1/4$. It fits the first two entries exactly and reaches the smallest possible direct third probability under those equalities. Even allowing errors on all three, every direct contact obeys $e_3\ge0.0292253$. Splitting each nonzero gap magnitude into equal groups $\alpha\pm\delta$ leaves a positive bound through the tested offsets up to $\delta=0.2$ radians. The [replay](../../../papers/relay-2026-12-28/Inside-R298/robust.py) uses actual matrix powers.

### Optimizing all three discrepancies together

The $2.92$ percentage point estimate above uses $b=1$. We can find the exact best fit for these split data. Write

$$
 (u_1,u_2,u_3)=\left(\frac{81}{1042},\frac{729}{3538},\frac{81}{22882}\right).
$$

Let $`\epsilon_*`$ be the smaller root of

$$
 (u_2-u_1-2e)^2=(u_1+e)(u_3+e).
$$

It lies strictly between $0.032589503321$ and $0.032589503322$ by substitution. The residual polynomial (left minus right) decreases on that interval and from zero to it. For any putative fit with error $`e<\epsilon_*`$, the direct probabilities satisfy $p_2-p_1\ge u_2-u_1-2e>0$. But $(p_2-p_1)^2\le p_1p_3\le(u_1+e)(u_3+e)$, impossible. Equivalently the general linear witness for $b\ge0$ gives

$$
 e_3\ge \frac{2b(u_2-u_1)-b^2u_1-u_3}{1+4b+b^2}.
$$

Choosing $b=572261/1000000$ proves the displayed lower endpoint directly, checked in [Lean](../../../papers/relay-2026-12-28/Inside-R298/Record.lean) as `numerical_floor`.

Conversely set $`p_1=u_1+\epsilon_*`$ and $`p_2=u_2-\epsilon_*`$. The same one-gap construction with $\cos\beta=p_2/(2p_1)-1$ and $h=p_1/(1-p_2/(4p_1))$ is valid. The bracket above gives $`1.57<p_2/p_1<1.58`$ and $`0.181<h<0.183<1/4`$. It gives $`p_3=(p_2-p_1)^2/p_1=u_3+\epsilon_*`$. Thus **the least possible maximum error is about 3.25895 percentage points**. This is a minimax result for the specified split data. The direct model fitting the first two exactly is a different setting. [Check both fits](../../../papers/relay-2026-12-28/Inside-R298/cycle.py) or [move between them](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html).

### What finite counts can decide

Obtain simultaneous intervals for the six split probabilities. Since $F$ is increasing in both arguments, use both lower endpoints for $u_2$ and both upper endpoints for $u_1,u_3$. Clip to the known ranges. This gives a lower confidence bound on $e_3$ for any direct contact under the hypotheses.

For illustration, suppose each split edge gives counts $2160,3240,540$ out of $9600$ fresh independent starts **per length**. With the lengths and sample sizes fixed in advance, a simultaneous radius of $0.02$ fails with probability at most $12\exp(-2\cdot9600\cdot0.02^2)<0.00555$. To see the bound, the log moment generating function of a centered bit has second derivative equal to the exponentially tilted variance, at most $1/4$. Integrate twice and optimize the exponential tail on each side of each sample mean. Add the twelve tail bounds. The resulting discrepancy floor is above $0.01054$. This is a synthetic table of 57,600 starts. It tests compatibility with a hypothetical direct contact. It neither locates the bad length for an actual direct device nor covers calibration bias.

## 3. A filter for unresolved clusters

The following test uses only the split probabilities and the specified dimensions. Convolution $`*`$ adds independent phases modulo $2\pi$. Independence here encodes multiplication of separate calibration means. Put

```math
 L=(1+q)X+(1+r)Y,\qquad M=(1-s)X*Y,
```

```math
 N=(1+s)\delta_0+q(1-r)X+r(1-q)Y+2sX*Y,\qquad
 c=\frac{s}{(1+q)(1+r)(1+s)} .
```

Writing subscripts for cosine moments, expansion at length $j$ gives

$$
 c(L_j-M_j-N_j z_j)
 =p_s(j)(1-p_q(j))(1-p_r(j))-(1-p_s(j))p_q(j)p_r(j).
$$

The right side is $p_s(j)-u_j$ times a number in $[0,1]$, namely the denominator of $F$. At zero length the residual vanishes.

For any nonnegative filter $f(\theta)=\sum_{j=0}^m b_j\cos(j\theta)$ with $A_f=\sum_{j=1}^m|b_j|>0$, it follows that

```math
 e_m\ \ge\ \frac c{A_f}\left[\int f\,d(M-L)\right]_+ .
```

Multiply the moment residuals by $b_j$ and sum. The discarded term $`\int f\,d(N*Z)`$ is nonnegative. Thus a filter small on the two split spectra but large on their sums can expose a failure without estimating a single spectral weight. The integral is just $\sum_j b_j[(1-s)x_j y_j-(1+q)x_j-(1+r)y_j]$. For noisy split probabilities take the lower endpoint of each signed term over its two moment intervals. A bilinear function attains its extrema at the four corners. Simultaneous intervals justify choosing the filter after inspecting those moments.

For finitely many split phases a product of factors $|e^{i\theta}-e^{i\phi}|^2/4$ over the distinct phases annihilates both measures. Symmetry makes the product even. The inequality also permits a short approximate filter with no assumption about the number of phases. In the example use $f=\sin^2(\theta/2)(\cos\theta+1/4)^2$. Even with the two nearby gap magnitudes $\alpha\pm0.02$ the bound exceeds $0.00870$. For this example the simpler three-length inequality is stronger.

## 4. A finite bound throughout the open arc

Assume all split phase differences of positive weight have principal magnitude at most $\alpha<2\pi/3$. The direct spectrum is unrestricted. Suppose both first split probabilities are positive. Set

$$
 w(\theta)=\sin^2(\theta/2),\quad W=w(\alpha),\quad
 \gamma=3-4W>0,\quad
 \mu_X=\frac{1+q}{2q}p_q(1),\quad
 \mu_Y=\frac{1+r}{2r}p_r(1).
$$

The last two numbers are the means of $w$. Define $l=\min(\mu_X,\mu_Y)$ and $h=\max(\mu_X,\mu_Y)$. For each positive integer $m$,

```math
 e_m\ge
 \frac{c\,h^m}{1-\binom{2m}{m}/4^m}
 \left[\frac{1-s}{2}(1+\gamma l/W)^m-(2+q+r)\right]_+ .
```

This is strictly positive once $m>\log(2(2+q+r)/(1-s))/\log(1+\gamma l/W)$. Lower confidence limits for the two means suffice, given the arc promise. No bound on the number or separation of phase lines is used.

**Proof.** Choose $f=w^m$. Its cosine coefficients alternate in sign by the binomial expansion, with constant term $\binom{2m}{m}/4^m$. Evaluating at $\pi$ gives the stated sum of absolute nonconstant coefficients.

Draw independent phases from $X,Y$. Conditional on their magnitudes the signs can be taken independent and fair, also assigning a harmless random sign at zero. For magnitudes $a\ge b>0$ in the allowed arc,

$$
 \frac{w(a+b)-w(a)}{w(b)}
 =\sin(a)\cot(b/2)+\cos(a)
 \ge 1+2\cos a\ge\gamma .
$$

The corresponding inequality for $b=0$ holds directly. Thus when the signs agree, if $u,v$ are the two values of $w$ in either order, the new value is at least $\max(u,v)+\gamma\min(u,v)$. As $u,v\le W$, this is at least both $u(1+\gamma v/W)$ and $v(1+\gamma u/W)$. Ignoring opposite signs, taking powers, using independence and then convexity gives

```math
 \int w^m\,d(X*Y)
 \ge\tfrac12(1+\gamma l/W)^m
 \max\{\mathbb E u^m,\mathbb E v^m\}.
```

The integral against $L$ is at most $(2+q+r)$ times that maximum, which is at least $h^m$. Apply section 3 when the bracket is positive.

For the unsplit line in section 2 this conservative estimate first becomes positive at $m=9$ and gives about $1.38\times10^{-6}$. Its strength is applicability without phase resolution. The guaranteed signal can become extremely small near the arc boundary or with weak exchange. This argument does not cover the endpoint $2\pi/3$ or claim an optimal number of comparisons.

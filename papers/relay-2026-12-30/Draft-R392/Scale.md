# When every clock has a rate and none moves at a fixed delay

**Daniel John Murray · Bounded Observer · R392 · Written mathematics and synthetic checks**

[Network theorem](Network.md) · [Calculation](scale.py) · [Output](scale.txt) · [Single response](Selection.md)

Price the calibration of $n$ pairs of probes using the same temperature and the same positive target half-rate $g$ at every site. Put $G=\beta g$. Hold $G$ and $\beta$ fixed as $n$ increases. The calibration cost $C$ and energy width $W=\beta(E_{\max}-E_{\min})$ are both in thermal units.

**The cheapest calibration has a singular large-system limit.** The total excess free energy tends to $G$. One exceptional configuration accounts for almost the entire derivative. Its rotation rate grows exponentially and its weight falls exponentially. All local responses at fixed waits converge to those of a motionless system.

There are two stronger conclusions. Even approximate minimizers lose the finite-wait signal. And across all admissible devices a bounded initial price forces exponential energy width, with a sharp exponent. A separate construction retains perfect finite-time response for a bounded **additional** price. The [finite-range theorem](Range.md) treats the constrained problem at each size and uses the physical energy span. Here $W$ denotes that span multiplied by $\beta$.

## 1. The exceptional configuration

Use the [network theorem](Network.md). In its minimizer all coefficients equal $\lambda$, with $`0<n\lambda<1`$. Suppress the decoupled spectator. Let $\delta=1-n\lambda$, $K$ count plus signs among the other $n-1$ sites under the uniform distribution, and write

$$
z_k=\delta+2(1-\delta)k/n,\qquad
d_k=\log(z_{k+1}/z_k),\qquad
p=\Pr(K=0)=2^{1-n}.
$$

The visible energy of a configuration with $k$ plus signs is $-\beta^{-1}\log z_k$. Flipping one sign therefore gives the exact equations

$$
K_{Z_i Z_i}(t)+iA_i(t)=\mathbb E\exp(i t d_K/\beta),\qquad
G=\tfrac12\mathbb E d_K .
$$

Define $`R=\tfrac12\mathbb E[d_K\,\mathbf 1_{K\ge1}]`$. For $k\ge1$, $d_k\le\log(1+1/k)\le2/(k+1)$. Integrating the binomial generating function gives $\mathbb E[1/(K+1)]=2(1-2^{-n})/n$. Thus

$$
0\le R\le 2/n,\qquad d_0=2^n(G-R),\qquad
d_0\le W_{\rm visible}=d_0+\log(z_n/z_1)\le d_0+\log n .
$$

In particular $W_{\rm visible}/2^n\to G$. The coefficient itself approaches the positivity boundary extraordinarily closely, since $\delta=2/[2+n(\exp d_0-1)]$. The script solves for $d_0$ directly. Subtracting a rounded $n\lambda$ from one would destroy the result.

Let $m$ be the average of **all** $n$ independent uniform signs. Then

```math
G-C_*=\mathbb E(1+m)\log(1+n\lambda m).
```

It is nonnegative by concavity of log interpolating between coefficients zero and one, with $\mathbb E(1+m)\log(1+m)\ge0$. Its upper bound is $\log(1+1/n)$ by Jensen under the probability weight $1+m$. More precisely
$`C_*=G-1/(2n)+O(n^{-2})`$.
To see this, replace $n\lambda$ by one in the last expectation. The point $m=-1$ has zero weight and the error elsewhere is at most $n\delta$. On $|m|\le1/2$ expand $(1+m)\log(1+m)$ through the cubic term. Odd moments cancel, $\mathbb E m^2=1/n$ and $\mathbb E m^4\le 3/n^2$. The remaining tail is exponentially small by the independent sign bound proved in section 4.

The calibration and Gibbs populations have total variation distance $\mathbb E|n\lambda m|/2\le1/(2\sqrt n)$, even as their relative entropy tends to $G>0$. The highly asymmetric price of the exceptional configuration matters.

## 2. Three different time scales

For every fixed $t$, and even uniformly on bounded intervals,

$$
|A_i(t)|\le p+4|t|/(\beta n),\qquad
|K_{Z_i Z_i}(t)+iA_i(t)-1|\le 2p+4|t|/(\beta n).
$$

Separate the exceptional term and bound the others by $|t|d_K/\beta$. The initial derivative is still $2g$ for every $n$. The limit and differentiation at zero do not commute.

* At $t=\beta p u/2$ with fixed $u\ne0$, $`A_i(t)/t\to 2g\,\sin(Gu)/(Gu)`$. This follows from $p d_0/2=G-R$ and the bound on $R$. If $|t|/p\to\infty$ in fixed time units, the quotient tends to zero instead.
* At $t=\beta n u/2$, the complex response tends to $\exp(iu)$. In fact $K/n\to1/2$ in probability and $n d_K/2\to1$. The bounded exponential permits averaging.
* At $t=\beta n^{3/2}u/2$, multiply the complex response by $`\exp(-i\sqrt n\,u)`$. The result tends to $\exp(-u^2/2)$. On the typical binomial range, writing $Z_n=(2K-n+1)/\sqrt n$, expansion of the log gives $\sqrt n(n d_K/2-1)=-Z_n+o_{\Pr}(1)$. For example the remainder goes uniformly to zero on $|Z_n|\le n^{1/8}$ and the complement has vanishing probability by its second moment. The characteristic function of $Z_n$ is $\cos(u/\sqrt n)^{n-1}$. This limit describes loss of phase coherence in the averaged reading under reversible evolution.

An experimental difficulty persists even for long waits. Replace the energy of the all-minus state by that of the next level. Only the rare term changes. Its entire two-reading signal changes by at most $2p$ at **any** wait, while the half-rate becomes $R/\beta\to0$. The replacement has visible width at most $\log n$.

For a fixed schedule of $l$ waits from the calibrated state, with the same instruments in both models, total variation of the **entire** record is at most $`2l\,2^{-n/2}`$. Replace waits one at a time. The two unitaries differ only by a phase on the all-minus projection. On a conditional branch of weight one after normalization with probability $z$ on this projection, the trace distance after that wait is at most $2\sqrt z$ by purifying and taking the norm of the vector difference. The average of $z$ over past branches is $2^{-n}$ because the common calibration is preserved on average. Apply Jensen and contraction under the remaining experiment. This argument uses nonadaptive schedules. It gives no such bound if feedback is allowed to concentrate weight on the exceptional state.

## 3. Approximate minimizers also lose their motion

The following holds even when the carrier, axes, hidden apparatus and Hamiltonian are unknown. Use the full hypotheses of the network theorem. Let $`D=C-C_*\ge0`$ and $\tau$ be the actual Gibbs state. Write
$\omega=\rho(I+\lambda\sum_iY_i)$
as in the network proof. Then

```math
\|\sqrt\tau-\sqrt\rho\|_{\rm HS}\le\sqrt D+1/\sqrt n=:\epsilon .
```

Indeed $D(\omega\Vert\tau)\le D$. In the two eigenbases, Jensen applied to the overlap weights $w_{ij}=p_i|\langle i|j\rangle|^2$ with $p_i$ the eigenvalues of $\omega$ gives
$`D(\omega\Vert\tau)\ge-2\log\mathrm{Tr}\,\sqrt\omega\sqrt\tau\ge\|\sqrt\omega-\sqrt\tau\|_{\rm HS}^2`$.
For the other term, $\rho$ commutes with the tilt. Use $(\sqrt{1+x}-1)^2\le x^2$ and $`\mathrm{Tr}\,\rho Y_iY_j=0`$ at distinct sites. The remaining sum is at most $n\lambda^2\le1/n$.

Any sign $Q$ commuting with $\rho$ therefore has $`\|[Q,\sqrt\tau]\|_{\rm HS}\le2\epsilon`$. In an energy basis, for Gibbs eigenvalues $u_i,u_j$ and gap $d=E_i-E_j$,

$$
\frac{(u_i+u_j)(1-\cos(td))}
     {(\sqrt{u_i}-\sqrt{u_j})^2}
=\frac{1-\cos(td)}{1-\mathrm{sech}(\beta d/2)}
\le 2+4t^2/\beta^2
$$

for nonzero gaps. This uses $\cosh x\ge1+x^2/2$ and $1-\cos y\le\min(2,y^2/2)$. For zero gaps the unnormalized terms vanish. Sum with weights $|Q_{ij}|^2$, pairing both orders, to bound $`\|(Q(t)-Q)\sqrt\tau\|_{\rm HS}`$. Replacing $\sqrt\tau$ by $\sqrt\rho$ costs at most another $2\epsilon$. Thus for any two designated probes

$$
|K_{PQ}(t)-K_{PQ}(0)|\le
[2+2\sqrt{2+4t^2/\beta^2}]\epsilon .
$$

The same bound applies to $|A_i(t)|$ since $A_i(0)=0$. This result needs no stationarity of the calibration under the free waits. A finite signal bounded away from zero as $n$ grows forces a **strictly positive excess price** above the slope-only minimum.

## 4. The sharp exponent for *any* bounded price

Suppose $C_n$ has finite upper limit $\overline C$, with all target half-rates still $g$. Necessarily $\overline C\ge G$. Then every family meeting the network assumptions satisfies

$$
\boxed{\displaystyle
\liminf_{n\to\infty}\frac{\log W_n}{n}
 \ge I(G/\overline C),\qquad
I(u)=\frac{(1+u)\log(1+u)+(1-u)\log(1-u)}2 .}
$$

Use $0\log0=0$. The bound is attained for every $\overline C\ge G$. At asymptotic minimum price the exponent is $\log2$. Even a large but constant price allowance still forces an exponential width.

**Reduction.** It is enough to consider a classical energy function $f(m)$ with $0\le f\le W$, where $m$ is the uniform sign average. Specifically every device yields such a function satisfying

$$
-\mathbb E m f=G,\qquad
C\ge C_f:=\mathbb E f+\log\mathbb E e^{-f}.
$$

To prove this, choose a simultaneous eigenbasis for $\rho,Y_1,\ldots,Y_n$. Replace $\beta(H-E_{\min} I)$ by its diagonal there. This preserves the rates and mean energy. It cannot increase the partition sum by scalar Jensen applied to each diagonal element of the exponential. Group the basis vectors by eigenvalue of $\rho$. Within each group the calibration is uniform. The classical relative entropy chain rule bounds the cost below by the weighted average of conditional costs, dropping the cost of mismatched group probabilities.

In each group draw independent signs conditional on the basis index, with means equal to the corresponding eigenvalues of $Y_i$. As in [Network](Network.md), the marginal signs are uniform even within that group because every probe preserves its eigenspace of $\rho$ and flips its own $Y_i$. Replace the dimensionless energy by its conditional expectation given the signs. This preserves each mixed first moment and cannot increase the conditional cost by Jensen. Now average the functions over groups and permutations of the sites. The cost functional is convex by the log-sum-exp inequality. The averaged rates are the desired ones. This proves the reduction without assuming $[\rho,H]=0$. Conversely $H=f(\sum_i \sigma_{y,i}/n)/\beta$ on ordinary qubits with tracial calibration attains $C_f$ and the specified rates.

As a finite check the script also minimizes this reduced functional at $n=8$ for several caps. For the interior feasible rates tested, the box optimality conditions have the form
$q=e^{-f}/\mathbb E e^{-f}=\mathrm{clip}(1+\ell m,Ue^{-W},U)$.
Here clipping replaces values outside the interval by the nearer endpoint. Indeed the Lagrangian gradient per probability weight is $1+\ell m-q$, zero in the interior, nonnegative at $f=0$ and nonpositive at $f=W$. The script checks these sufficient convex optimality conditions at binding caps and uses the unconstrained answer when it fits.

**Bound.** Put $r=f+\log\mathbb E e^{-f}$, so $\mathbb E r=C_f$, $|r|\le W$, and $\mathbb E e^{-r}=1$. For $`0<u<1`$ put $`z=(1+m/u)_+`$. Then $\mathbb E z\ge1$, and nonnegativity of relative entropy of the density $z/\mathbb E z$ against $e^{-r}$ gives

$$
\mathbb E zr\ge-\mathbb E z\log z
\ge-1/(nu^2).
$$

The second bound follows from $z\log z\le z(z-1)\le(1+m/u)m/u$ and $\mathbb E m^2=1/n$. The sign tail satisfies $\Pr(m<-u)\le e^{-nI(u)}$ by applying Markov's inequality to $e^{-snm}$, whose mean is $\cosh(s)^n$, and choosing $`s=\mathrm{arctanh}\,u`$. Consequently

$$
G=u C_f-\mathbb E[(u+m)r]
\le u C+\frac1{nu}+W(1-u)e^{-nI(u)} .
$$

For fixed $`u<G/\overline C`$ the first two terms leave a positive gap for large $n$. Take logarithms of the resulting lower bound on $W$, then increase $u$ to $G/\overline C$.

**Attainment.** Choose $u=G/\overline C$ and take
$`f=W\mathbf 1_{\{m\le-u\}}`$ with $`W=G/\mathbb E[-m\mathbf1_{\{m\le-u\}}]`$.
The binomial tail has log probability $-nI(u)+o(n)$ by the exponential upper bound and the single binomial term nearest to $-u$ on the included side, using Stirling's formula. At $u=1$ this is simply $2^{-n}$. Conditional on the tail, $-m$ converges to $u$ since every strictly deeper tail has larger exponent. Hence $\log W/n\to I(u)$ and $C_f\to G/u=\overline C$.

## 5. Paying a bounded supplement can restore the signal

Losing all finite responses follows from approaching the minimum. Merely keeping the price bounded allows a different result. For the same $g$ choose $`t_*=\pi/(4g)`$ and $d=2G$. On the qubit model take dimensionless energy $f_k=-d(k\bmod4)$ when $k$ signs are plus. Adjacent downward differences $f_k-f_{k+1}$ are $d$ except at $k=3\bmod4$, where they are $-3d$. At $`t_*`$ all yield the same phase $i$.

To restore the initial slope exactly add to $f_0$ the quantity
$4d\sum_{k=3\bmod4}\binom{n-1}{k}$,
summing over $`0\le k<n`$. The exceptional term in the mean difference increases by exactly the missing amount. The correction is a multiple of $4d$, leaving all sampled phases intact. Thus $`A_i(t_*)=1`$ and $A_i'(0)=2g$ simultaneously at every size.

Modulo four the binomial law tends to uniform, by averaging the four powers of $i^k$ and using $\mathbb E i^k=((1+i)/2)^n$ for $n$ trials. The correction to the mean energy tends to $G$ and its effect on the partition average vanishes. Therefore the cost tends to

$$
G+\log\cosh(G)+\log\cosh(2G).
$$

This is one attainable supplement. The separate [joint theorem](Both.md) shows that this limit is optimal for that exact quarter tick together with those rates. The construction still requires exponential width.

## 6. A test of the physical premise

Fix $n=64$, $\beta=1$, $g=1/4$ and $t=1$ in calibrated units. The optimal network gives $|A_i(1)|<0.063$ by section 2. The ordinary independent rotation $H=-g\sum_i\sigma_{y,i}$ has the same slopes and gives $A_i(1)=\sin(1/2)>0.47$. On each fresh trial choose either probe order uniformly, taking the sign product for $X_i,Z_i$ and its negative for $Z_i,X_i$. This score has mean $A_i(1)$.

Flag disagreement with the minimum if the average exceeds $0.25$ in 512 independent trials. For scores in $[-1,1]$ the one-sided Hoeffding bounds are below $0.00013$ for a false flag and $0.0000042$ for missing the independent alternative. This comparison presupposes the temperature, site count, preparation, waits and **initial rates**. Inferring the last of these from ordinary finite-delay data is precisely the hard part. The two cases are theoretical predictions. No data from a physical device were used.

The [replay](scale.txt) reports the regular contribution separately from the rare term and bounds the latter by its probability at fixed times. This avoids treating a rounded phase at an exponentially large argument as a meaningful prediction. The finite-width numerical examples are checks for the specified sizes and caps. They are not a general numerical solver for extreme spectral ranges. None of these limits implies that real laboratories, a cosmological system or an observer in nature actually adopt the pricing premise.

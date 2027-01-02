# A uniform path can time a contact record

One marker moves on an open path of **68J sites**, with the same positive hopping strength $J$ on every link. Here $J$ is any integer at least 64, in units of the pair hopping. The central link also applies a reversible contact gate. All couplings are static. The time of the measurement is encoded in the phases and amplitudes of a specified initial marker state.

For one fresh pair the probability error of a final memory read is at most $94/J^2$ at any fixed time from 15 through 25. This includes back-action on the marker. At $J=64$ the path has 4,352 sites and 600 independent trials suffice for less than 3.1% error in identifying size 35 or 36. This construction trades the shaped couplings of the R557 clock for a shaped preparation. It requires a known rate, accurate coherent preparation and a terminal observation within the window.

The [certificate](focus.py) uses Python 3.10 or later and only the standard library. Its checks use rational and integer arithmetic, with decimal outputs rounded upwards. See the [transcript](focus.txt).

## 1. Path, gate and initial condition

Use the two-particle R556 operator $H$ with hopping 1, making in $[0.45,0.55]$, zero potential and zero size price, uncapped or at cap 60. For one pair let $P$ be adjacency and $G_1=(I-P)\otimes I+P\otimes X$ toggle a blank bit on contact. For $r$ pairs write $H_r=\sum_i H_i$ and $G=\prod_i G_i$. The path sites are half-integers $x$ with $|x|<34J$. The free marker $K$ has hopping $J$ both ways. The physical operator adds $H_r$ at every site and replaces the central hopping by $JG$ in both directions. For a shared clock this requires a simultaneous product gate.

Here is a complete prescription for the marker amplitudes. Introduce

```math
D_0=\binom{12}{6}2^{-12},\quad A=\pi D_0,\quad
h_x(y)=\frac{1}{\sqrt{2\pi A}}\int_{-\pi/2}^{\pi/2}
\cos^6\theta\,e^{i x\theta-iy\sin\theta}\,d\theta .
```

The line packet $f_s(x)=e^{-i\pi x/2}h_x(2J(s-10))$ has norm one by Parseval, since $`A=\int_{-\pi/2}^{\pi/2}\cos^{12}\theta\,d\theta`$. Its momentum $\theta-\pi/2$ gives dispersion $2J\sin\theta$ and velocity $2J\cos\theta>0$ in the interior. The numbers $h_x$ are real.

First truncate $f_{10}$ to $`|x|<J`$ and normalize to obtain $\phi$. Define $\chi_s=e^{-i(s-10)K}\phi$ on the finite path. **Prepare the normalized left half of $\chi_0$**, tensored with the adjacent pairs and blank bits. The expression $e^{10iK}\phi$ specifies the input vector. To calculate its entries directly, let $k_n=\pi n/(68J+1)$ and $v_n(x)=\sqrt{2/(68J+1)}\sin(k_n(x+34J+1/2))$. Diagonalizing the open chain gives

```math
\chi_0(x)=\sum_{n=1}^{68J}v_n(x)e^{20iJ\cos k_n}
\sum_{|u|<J}v_n(u)\phi(u).
```

No backwards evolution, intermediate intervention or switch in the physical generator occurs during the run. Preparing those amplitudes is an external resource. The occupied support needs at most $34J$ sites. The marker generator has norm at most $2J$, also for its gated version by unitary equivalence.

## 2. Wrong-side estimates on the line

For $y\ge0$ let $q(y)=\sum_{x<0}|h_x(y)|^2$. Reflection reverses time about the focus. The following two bounds are sufficient.

```math
\int_0^\infty\sqrt{q(y)}\,dy<1.833,\qquad
\frac12\int_0^\infty yq(y)\,dy<0.428 .
```

**Far from the focus.** We have $\sqrt{q(y)}\le51y^{-5/2}$ for $y>0$. To see this, take $x=-b<0$, $c=\cos\theta$, $u=\sin\theta$, $d=b+yc$ and $z=yc/d$. The phase derivative is $-d$. After $j$ integrations by parts the amplitude, up to a unit phase, is $c^{6-j}P_j(u,z)/d^j$. Starting with $P_0=1$,
$$
P_{j+1}=(1-u^2)\partial_u P_j-uz(1-z)\partial_z P_j
-u(6-j-(j+1)z)P_j .
$$
The boundary terms vanish. At order three,
$$
P_3=u[(96-61z+10z^2)-u^2(216-241z+100z^2-15z^3)].
$$
The bracket is affine in $u^2$, with endpoints between 0 and 96 and $-15(2-z)^3$ respectively. Hence $|P_3|\le120|u|$. Since $d\ge(b+y)c$, the bound is $|h_{-b}(y)|\le240/[\sqrt{2\pi A}(b+y)^3]$. Convexity bounds the midpoint sum over positive half-integers by $\int_0^\infty(y+b)^{-6}db=1/(5y^5)$. This proves the tail estimate. By itself, integrating $\min(1,51y^{-5/2})$ and its square gives the looser constants 8.1 and 10.3, without a numerical integration.

**Near the focus.** The certificate uses a single scalar current. The equation $`h'_x=(h_{x-1}-h_{x+1})/2`$ yields
$$
q(0)=1/2,\qquad q'(y)=-h_{1/2}(y)h_{1/2}(-y).
$$
Only the middle link contributes to the derivative of the left probability. This identity places no sign requirement on that current. Each derivative of $h_x$ has magnitude at most one by the spectral bound $|\sin\theta|\le1$. Thus the Taylor polynomial for $q'$ through degree 279, integrated from zero, gives uniform error at most $2^{280}40^{281}/281!<10^{-25}$ in $q$ on $[0,40]$.

For reproduction, let $c_{nj}$ be the coefficients of $e^{ij\theta}$ in $\cos^6\theta(-i\sin\theta)^n$. Set $b_n=\sum_j c_{nj}\sigma_j/(2j+1)$ with $\sigma_j=1$ for $j\bmod4=0,1$ and $-1$ otherwise. Integration of each exponential gives $`h_{1/2}^{(n)}(0)=2\sqrt2\,b_n/\sqrt{2\pi A}`$. Hence
$$
-q^{(n+1)}(0)=\frac{4}{\pi^2 D_0}\sum_{j=0}^n(-1)^j\binom nj b_j b_{n-j}.
$$
The program integrates the polynomial for $q$ exactly apart from outward rational bounds on $\pi$ via Machin's formula. On each interval $[a,b]$ it uses $\int_a^b\sqrt q\le\sqrt{(b-a)\int_a^b q}$. The mesh is $1/4$ through 10, then 1 through 40. For the second integral it integrates $yq$ directly. The respective additions beyond 40 are at most $34/40^{3/2}$ and $51^2/(6\cdot40^3)$.

## 3. Open endpoints and preparation

Embed the finite path by zero extension. For all $0\le s\le25$,

```math
\|\chi_s-f_s\|\le\epsilon=\frac{1}{4000J^3}.
```

For the discarded seed, $`I_n(x)=\int_{-\pi/2}^{\pi/2}\cos^n\theta\,e^{ix\theta}d\theta`$ obeys $(n^2-x^2)I_n=n(n-1)I_{n-2}$ for $n=2,4,6$ by two integrations by parts. As $I_0=2\sin(\pi x/2)/x$, this gives $|f_{10}(x)|\le800|x|^{-7}$ for $|x|\ge J$. The midpoint integral and normalization give $`\|\phi-f_{10}\|\le1600J^{-13/2}/\sqrt{13}`$.

For an endpoint use the weight $e^{\pm x/2}$. The Hermitian part of the conjugated evolution generator has norm at most $2J\sinh(1/2)$ by the two shifts. Over elapsed time at most 15 in either direction, an endpoint at distance $33J$ from the seed therefore has amplitude at most
$$
e^{-33J/2+30J\sinh(1/2)}\le e^{-3J/4}.
$$
The two missing links applied to the embedded finite solution have norm at most $\sqrt2 J e^{-3J/4}$. Duhamel adds at most $15\sqrt2 J e^{-3J/4}$ to the seed error. Their sum is at most $500J^{-13/2}\le\epsilon$ for $J\ge64$. Both bounds get better with increasing $J$.

Let $Q(s)$ be the free finite probability on the right before 10 and left afterwards. Reflection followed by complex conjugation fixes $\phi$ and reverses the evolution, so $Q(10-u)=Q(10+u)$. For $15\le t\le25$ we obtain

```math
I_t=\int_0^t\sqrt{Q(s)}\,ds\le1.84/J,\qquad
M=\int_0^{20}|s-10|Q(s)\,ds\le0.43/J^2.
```

Indeed, change variables to $y=2J|s-10|$ and add $25\epsilon$ and $200\epsilon$ respectively. The integral bound also holds at earlier times. On the read window $\sqrt{Q(t)}\le\rho=0.17J^{-5/2}$, and $\sqrt{Q(0)}\le\sigma=0.03J^{-5/2}$ by the line tail at $10J$ and $20J$ plus $\epsilon$. The actual left-only preparation differs from $\chi_0$ by trace distance at most $\sigma$ and vector norm at most $\sqrt2\sigma$.

## 4. Including the effect of the gate

Write $L,R$ for the marker half projections. Conjugate by $W=L\otimes I+R\otimes G$. It fixes the physical left-only start. The transformed operator is $K+H_r+R\otimes D$ with $D=GH_rG-H_r$. In this frame compare first from the full product start $\Omega$ with marker $\chi_0$. Its ideal evolution is free on the marker and has system propagator $S(s)$ generated by $`H_r+1_{\{s\ge10\}}D`$. Undoing the gauge on the right gives $GS(t)=e^{-i(t-10)H_r}Ge^{-10iH_r}$, the desired record at 10. The reference switch occurs only in the proof.

We recall the R557 constants. In a sector with $j$ memory bits of $X$ eigenvalue $-1$, $`\|D\|\le d j`$ and $`\|[H_r,D]\|\le10.2dj`$ for $d=6.06$. Indeed $`\|H\|\le4+2m\le5.1`$. One flip difference equals $(PH(I-P)+(I-P)HP)\otimes(X-I)$. For $B=PH(I-P)$ the separation-two columns have entries $(2\sqrt2,\sqrt2 m)$ at circumference 4 and $(2,m)$ thereafter, in rows $n,n-1$. The weighted row sums of $`B^*B`$ with weights $1,\sqrt2/4,\sqrt2/4^2,\ldots$ are at most $\max(8+2m^2+m,4+m^2+2m(4+1/4))<3.03^2$. This bounds its norm by weighted arithmetic–geometric mean. Commutators between distinct copies vanish. The sector weights of the blank bits are $Z\sim\mathrm{Bin}(r,1/2)$. These are orthogonal sectors for the evolution, even if the final effect mixes them.

In the interaction picture, the perturbation is

```math
V_s=e^{isK}(R-1_{\{s\ge10\}}I)e^{-isK}\otimes S(s)^*DS(s).
```

Its first factor applied to $\chi_0$ has norm $\sqrt{Q(s)}$ and expectation $+Q(s)$ before 10 and $-Q(s)$ afterwards. Let $U$ be the interaction propagator, $\delta=(U(t,0)-I)\Omega$ and $\Pi$ projection on the initial marker ray. Then

```math
\|\delta\|\le a=dI_t\sqrt{\mathbb E Z^2},\qquad
\|\Pi\delta\|\le b=d(10.2M+5\rho^2)\sqrt{\mathbb E Z^2}
+\tfrac12d^2I_t^2\sqrt{\mathbb E Z^4}.
```

The first bound is Duhamel. For the second, use the exact expansion

```math
\delta=-i\int_0^t V_s\Omega\,ds
-\int_{0<u<s<t}V_s U(s,u)V_u\Omega\,du\,ds .
```

In the projected first integral, the constant value of $`S(s)^*DS(s)`$ at 10 cancels on $[0,20]$ by reflection. Its derivative is bounded by $10.2dj$ on both sides of the switch. The missing or extra segment costs at most $5dj\rho^2$. The projected double integral uses one factor $\sqrt Q$ at each end and unitarity between. Taking sector norms in quadrature gives the bounds.

For a memory event on the right and any binary fallback on the left, the interaction-picture effect has form $F=I\otimes F_R+e^{itK}Le^{-itK}\otimes(F_L-F_R)$ with both $F_R,F_L$ effects. Center $F$ at $I/2$ when expanding in $\delta$. The cross term for $F_R-I/2$ is bounded by $b$, the left correction by $2\rho a$, and the quadratic term by $a^2/2$. The reference left probability costs $\rho^2$. Restoring the actual preparation gives
$$
|\Pr_{\rm physical}-\Pr_{\rm ideal}|\le\rho^2+b+2\rho a+a^2/2+\sigma,\qquad
\Pr_{\rm physical}(\text{left})\le(\rho+a+\sqrt2\sigma)^2 .
$$
This comparison uses the full coupled evolution. It does not model the gate time as a classical random variable.

## 5. Bounds and decisions

| Copies sharing a path | Readout error | Actual unreadiness |
|---:|---:|---:|
| 1 | $94/J^2$ | $63/J^2$ |
| 600 | $11240000/J^2$ | $11210000/J^2$ |

Use the R556 certificate $p_{35}<0.19435,\ p_{36}>0.30682$ for ideal contact at 10. For $J=132$, the physical single-bit probabilities are below 0.20 and above 0.30. On 600 fresh copies of the same unknown size, decide 36 if at least 150 bits say contact. The checks evaluate the binomial tails with exact integer sums.

| Clock assignment | $J$ | Sites per clock | Failure event | Either error below |
|---|---:|---:|---|---:|
| Independent | 64 | 4,352 | Wrong decision with a fallback bit on each unready trial | 3.1% |
| Independent | 132 | 8,976 | Same | 0.3% |
| Independent | 1,000 | 68,000 | Wrong decision or any unready trial | 3.9% |
| Shared | 16,000 | 1,088,000 | Wrong decision or clock unready | 4.5% |

For independent clocks use the two tails at $0.19435+94/J^2$ and $0.30682-94/J^2$. This also bounds independent nonidentical trials by monotonicity. The third row adds $600\cdot63/J^2$. For a shared clock evaluate the ideal tails and add $11240000/J^2$ once for the entire error event, taking $F_L=I$. No independence of the final shared-clock records is assumed.

**Preparation accuracy.** An extra trace-distance error in the initial state adds at most that amount to the corresponding event bound. In the first row allow 0.003 per independent fresh preparation and recompute the two tails. The larger error is then below 4.56%. In the last row allow 0.005 on the entire shared preparation, giving error below 4.99%. Either allowance may include imperfect preparation of the specified marker phases.

The constants are sufficient sizes. Independent uses require fresh preparations or a justified reset. The estimates concern one terminal inspection and give no first-passage guarantee or permanent latch. No practical preparation device is supplied.

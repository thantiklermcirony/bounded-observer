[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Transit/Speed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How far, how fast, and for how long?

[Device and reader](README.md) · [Moving bonds](Bonds.md) · [Checks](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.txt)

All distances in this note are measured in sites, with $\hbar=1$. The fixed chain has sites $1$ through $M$, walls at $0,M+1$, hopping strength $J$, and a final reader at $d$. By the exact change of basis in the device paper it suffices to solve $H_0=J(2I-S-S^\dagger)$ on position. The probabilities refer to the current position, which determines which gates remain applied. They are neither first-passage probabilities nor surveillance of past crossings.

## 1. A necessary energy for a deadline

Write $X$ for position, $a_n$ for the position amplitudes and $z=\sum_n\overline a_n a_{n+1}$. The same expressions apply to a mixed state by linearity. Cauchy–Schwarz gives $|z|\le1$. For the conserved kinetic energy $E$,
$$
 E=2J(1-\Re z),\qquad
 \frac{d}{dt}\langle X\rangle=2J\Im z,\qquad
 |\langle\dot X\rangle|^2\le E(4J-E).
$$
This identity uses the physical hopping current after conjugation by the gates. With the initial packet on $1,\ldots,w$, let $p$ be its probability on $d,\ldots,M$ at time $T$. Then
$$
 d p-w\le T\sqrt{E(4J-E)}.
$$
For a positive speed requirement $v=(dp-w)/T$, $v>2J$ is impossible and $E\ge2J-\sqrt{4J^2-v^2}$. A launch on $w$ sites alone also forces $E\ge 2J(1-\cos(\pi/(w+1)))$ by the lowest eigenvalue of the compressed operator. Residual head polarizations, an unknown arrival time and measurement imperfections cannot raise the local contrast past $hr_i$ times the corresponding arrival probability.

There is a sharper restriction on the small fast tail. For $\lambda>0$ differentiate $\sum_n e^{2\lambda n}|a_n|^2$ along the nearest-neighbor equation. Each current contributes $2J(e^{2\lambda}-1)e^{2\lambda n}\Im(\overline a_n a_{n+1})$. Bounding the product of weighted amplitudes by half the sum of their squares gives a derivative at most $4J\sinh\lambda$ times the original sum. Thus with $x=2JT$,
$$
 \Pr(X\ge d)\le \exp\big[-2\lambda(d-w)+2x\sinh\lambda\big].
$$
For $d-w>x$ optimize at $\cosh\lambda=(d-w)/x$. This is a tail inequality. A finite continuous-time hopping chain need not have a strictly empty exterior at positive time.

## 2. A finite compact launch

Choose an integer $w>4$, $`0<k<\pi`$, $v=2J\sin k$, and

```math
 f(u)=\sqrt{128/35}\,\sin^4(\pi u)\mathbf1_{[0,1]}(u),\qquad
 b_n(t)=\frac{e^{ikn-i2J(1-\cos k)t}}{\sqrt w}
             f\!\left(\frac{n-vt}{w}\right).
```

At $t=0$ this is the exact launch. The free comparison vector translates without changing shape. On the whole line its norm is exactly one for every real shift. The sampled squared envelope is a trigonometric polynomial of degree four on the unit interval. A full period sampled with $w>4$ equally spaced points has exactly its constant average. The endpoint samples vanish, so the same rule works when the compact support touches a site. The first three derivatives vanish at the edges as well. Applying the argument to their squares gives

```math
 D_2=\|f''\|_2=\pi^2\sqrt{512/35},\qquad
 D_3=\|f'''\|_2=\pi^3\sqrt{5120/35}.
```

These follow from $\sin^4(\pi u)=3/8-\cos(2\pi u)/2+\cos(4\pi u)/8$ in the interior. The factors $1/w^j$ for derivatives in site units must be included separately.

Taylor expand the two shifted envelopes in $H_0 b$ through the second derivative with the third derivative in integral remainder. The constant and first derivative terms cancel $i\dot b$. The second derivative carries the factor $J\cos k$. Each third-order remainder costs at most $D_3/(6w^3)$ in norm by the exact sampling property at every shift and the triangle inequality. This gives the whole-line residual bound

```math
 \|(i\partial_t-H_0)b\|\le
 R=J|\cos k|D_2/w^2+JD_3/(3w^3).
```

Before the packet reaches a wall the norm error is at most $Rt$, by integrating the residual against the exact unitary. The actual launch energy is

```math
 E=2J\left(1-\cos k\,\frac1w\sum_n f(n/w)f((n+1)/w)\right)
 \to 2J(1-\cos k).
```

At $k=\pi/2$ the kinetic mean is exactly $2J$ for every such width. The maximal speed requires no diverging kinetic energy. It requires control of the launch.

### Include a full turn at the far end

Let $`b_*=M+1`$. Restrict the antisymmetric image $`c_n=b_n-b_{2b_*-n}`$ to $1\le n\le M$. It vanishes at the right wall, and at the left wall while $`0\le vt\le 2b_*-w`$. It equals the launch initially for $w\le M$. Reflection commutes with whole-line hopping. Since the two sets of residual indices are disjoint, $(u-v)^2\le 2(u^2+v^2)$ for real entries and its modulus version give

```math
 \|a(t)-c(t)\|\le\sqrt2\,Rt .
```

No normalization of $c$ during overlap of the two images is required. When $`d\le vt\le 2b_*-d-w`$, both images vanish below $d$, so the incomplete delivery probability is at most $2R^2t^2$. At $`vt=2b_*-w`$ the comparison state lies entirely to the left of the source gate if $g>w$. The same probability bound then applies to the complement of the undone region. Phase and momentum of the returning wave need not match the launch. The reporters are restored, while the moving particle is a separate resource.

For the finite example use
$$
 M=32767,\quad w=2048,\quad J=1,\quad k=\pi/2,\quad
 g=4096,\quad d_i=4096+64i,\quad 1\le i\le64 .
$$
Hence $d=8192$. For every $4096\le t\le27648$ the missed last gate probability is below $3.3\times10^{-7}$. At $t=31744$ the probability that position still lies at or beyond the source gate is below $4.4\times10^{-7}$. Both bounds use $\pi<22/7$. The time of a query is chosen once. Repeated measurement of the token or a reporter can invalidate the return.

### Asymptotic energy and width

For any prescribed speed $`0<v<2J`$, take the smaller $k$ with $2J\sin k=v$. Take $w$ of order $T^\alpha$, $1/2<\alpha<1$, $d=\lfloor vT\rfloor$, and enough chain beyond. Then $RT\to0$, $w/T\to0$, and $E$ tends to the lower energy at speed $v$. At $v=2J$ the second derivative cancels and any $\alpha>1/3$ suffices. At fixed small tolerated error one can use $w$ a sufficiently large constant times $(JT)^{1/3}$. One may also let $k=(JT)^{-1/4}$ and $w$ grow as $(JT)^{5/8}$. Distance then grows as $(JT)^{3/4}$, error vanishes and kinetic energy tends to zero. This slow limit changes preparation size and time and leaves any rest cost intact.

## 3. Why a much narrower launch fails at the fastest front

Here is a converse for **all** input shapes supported on $1,\ldots,w$. Suppose $x=2JT\ge1$ and $M+1-w\ge2x$. The latter hypothesis leaves a long clear region beyond the front. For any $\lambda>0$,

```math
 \boxed{\ \sqrt{\Pr(X\ge d)}
 \le 2\sqrt{\frac{\pi w}{8x\sinh\lambda(1-e^{-2\lambda})}}\,
 e^{x\sinh\lambda-\lambda(d-w)}
 + JT e^{-(M+1-w)+x\sinh1}.\ }
```

**Proof.** On the infinite lattice the propagator for displacement $n$, up to a global phase, is

```math
 K_n=\frac1{2\pi}\int_{-\pi}^{\pi} e^{i n u+i x\cos u}\,du .
```

Shift the contour to $u+i\lambda$. The vertical pieces cancel by periodicity. Its magnitude is bounded by $e^{x\sinh\lambda-\lambda n}$ times the circular average of $\exp[-x\sinh\lambda(1-\cos u)]$, after translating the angle. Since $1-\cos u\ge 2u^2/\pi^2$ for $|u|\le\pi$, a Gaussian integral bounds this average by $\sqrt{\pi/(8x\sinh\lambda)}$.

On the positive half-line take the odd image $K_{n-m}-K_{n+m}$. For $m\le w$ the magnitude is bounded by twice the single bound with $n-w$ replacing displacement. Sum squares over input sites and $n\ge d$ to bound the squared norm of the transfer block by its squared Hilbert–Schmidt norm. This gives the first term. The same block norm applies to an entangled input by tensoring with the identity in the transformed frame.

For the far wall, project the half-line solution onto $1,\ldots,M$. The missing equation term has norm $J$ times the half-line amplitude norm at $M+1$. The weighted estimate of section 1 at $\lambda=1$ bounds that amplitude by $e^{-(M+1-w)+x\sinh1}$ up to time $T$. The half-line estimate follows with bounded weights truncated at a large site and then monotone convergence. Integrating the residual proves the second term.

Now let $d-w\ge x-Cx^{1/3}$ for fixed $C$. Put $\lambda=x^{-1/3}$. Then $x(\sinh\lambda-\lambda)\le \sinh1-1$, $\sinh\lambda\ge\lambda$ and $1-e^{-2\lambda}\ge(1-e^{-2})\lambda$. The first term is at most a constant depending on $C$ times $\sqrt{w/x^{1/3}}$. The second decays exponentially. Consequently $w=o(x^{1/3})$ forces delivery probability to zero. Section 2 reaches fixed high probability at $d=\lfloor x\rfloor$ with $w=O(x^{1/3})$, hence with precisely this order of front slack. The constants in that statement depend on the error target. The result does not optimize the front profile at fixed numerical slack.

## 4. A finite holding-time obstruction

For a window of length $T$ starting at an arbitrary time in the fixed chain, put

```math
 u_\ell(n)=\sqrt{2/(M+1)}\sin(\pi\ell n/(M+1)),\quad
 \eta_d=\min_{1\le\ell\le M}\sum_{n<d}|u_\ell(n)|^2.
```

For $d>1$ this minimum is positive. For $d>(M+1)/2$ reflection symmetry gives $\eta_d\ge1/2$. For every normalized input,

```math
 \frac1T\int_{t_0}^{t_0+T}\Pr(X\ge d)\,dt
 \le 1-\eta_d+\frac{2(M+1)^2}{JT}.
```

Indeed in the energy basis the averaged right projection has diagonal at most $1-\eta_d$. Its off-diagonal entries are bounded by $2/(T|e_\ell-e_m|)$. The cosine difference formula and the sine chord inequality on $[0,\pi/2]$ give
$$
 |e_\ell-e_m|\ge 4J|\ell-m|^2/(M+1)^2 ,
$$
because both $(\ell+m)$ and $2(M+1)-(\ell+m)$ are at least $|\ell-m|$. Summing over the two directions, using $\sum_{k\ge1}k^{-2}\le2$, bounds each absolute off-diagonal row sum by $2(M+1)^2/(JT)$. Symmetry and $2|ab|\le |a|^2+|b|^2$ give the operator bound.

Thus if the miss probability never exceeds $\epsilon<\eta_d$ during the window, its length is at most $2(M+1)^2/[J(\eta_d-\epsilon)]$. This is a conservative bound. It does not constrain the lifetime of a bit copied into a decoupled system by an additional device.

Even when $\epsilon\ge\eta_d$, an uninterrupted hold beginning at a specified $t_0>0$ must eventually fail for any target $`p_*>0`$ if initial weight is entirely below $d$. Choose an integer $Q$ with $`(2\pi/Q)^2<p_*`$. Partition the $M$-torus of phases into $Q^M$ equal boxes. Two of the vectors of phases at $0,t_0,\ldots,Q^Mt_0$ lie in one box. Their positive time difference is at least $t_0$ and at most $Q^Mt_0$. At that difference the unitary is within $2\pi/Q$ of identity, so the right probability is below the target. Permanent retention would require some change in this setup.

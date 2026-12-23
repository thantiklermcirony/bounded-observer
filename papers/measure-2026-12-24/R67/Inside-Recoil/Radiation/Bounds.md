# Radiation left by a pulse and the price of a frequency cutoff

**R67 · Companion to [the common interaction model](README.md)**  
[Checks](check.py) · [Output](results.txt) · [Algebra](Radiation.lean)

## 1. Exact radiation from the two alternatives of a meter

First take one speed $c=1$ and coupling $g=1$ in the units of the main paper. To fix all factors use two levels with sources $\pm J/2$, $J$ smooth real and supported on $|t|\le T$, $|x|\le R$. Set $L=T+R$ and define the arrival profile in direction $n$ by

```math
 g_n(u)=\int J(u+n\cdot x,x)\,d^3x,\qquad
 G_n(\omega)=\int e^{i\omega u}g_n(u)\,du.
```

Each profile vanishes outside $[-L,L]$. The two coherent displacements differ by $-iG_n(\omega)/\sqrt{2\omega(2\pi)^3}$ at $k=\omega n$. Calling the magnitude of their overlap $e^{-\Gamma}$, we obtain

```math
 \Gamma=\frac1{8\pi^2}\mathop{\rm avg}_n\int_0^\infty
                 \omega|G_n(\omega)|^2d\omega,\qquad
 E=\frac1{16\pi^2}\mathop{\rm avg}_n\int_0^\infty
                 \omega^2|G_n(\omega)|^2d\omega .
```

Here $E$ is the mean emitted energy **per branch**, after switch-off, above vacuum. Use half the displacement difference norm squared for $\Gamma$ and a quarter of its frequency-weighted norm squared for $E$. A zero expectation of the source over the labels does not null either value.

Assume $\int J=0$, as for a temporal second difference. Write $`B_n=\int u^2g_n(u)\,du`$. Angular averaging gives

```math
 B=\mathop{\rm avg}_n B_n=\int(t^2+|x|^2/3)J(t,x)\,dt\,d^3x.
```

Then
$$
 \boxed{\displaystyle \Gamma\ge\frac{12 B^2}{\pi^2 L^6},
       \qquad E\ge\frac{1575 B^2}{128\pi L^7}.}
$$
For a separable $J=j(t)b(x)$ with $\int b=1$, $\int j=0$, this is exactly $B=\int t^2j(t)dt$. For a distributed $J=(\partial_t^2-\Delta)q$, integration by parts gives $\int t^2 J=2\int q$ and $\int |x|^2J=-6\int q$, so $B=0$. The spatial term is what allows a meter to escape the bound without erasing its temporal second moment.

**Proof of the sharp one-dimensional inequalities.** First set $L=1$. For the energy, Plancherel reduces the integral to $\pi\int |g_n'|^2$. On the interval use $w=(1-u^2)(5u^2-1)$, zero outside. Its mean is zero, $-w''=60u^2-12$ inside, and $\int u^2 w=32/105$. By integration by parts and Cauchy–Schwarz,
$$
          \int |g_n'|^2 \ge \frac{(60 B_n)^2}{60(32/105)}
                                    =\frac{1575}{8} B_n^2 .
$$

For the overlap, let $|D|$ be the Fourier multiplier $|\omega|$. The integral is $\pi\langle g_n,|D| g_n\rangle$. Take $`v=(1-u^2)_+^{1/2}(4u^2-1)`$. On $(-1,1)$ one has $|D|v=3(4u^2-1)$. This is a degree-two case of [Dyda, Kuznetsov and Kwaśnicki, Theorem 3](https://arxiv.org/pdf/1509.08529#page=12). One can also evaluate it directly. The Cauchy transform $`\int_{-1}^1\sqrt{1-y^2}/(z-y)\,dy=\pi(z-\sqrt{z^2-1})`$ follows by $y=\cos\theta$ and a tangent half-angle substitution, choosing the square root asymptotic to $z$. Take its real boundary value, divide the polynomial $4y^2-1$ against $u-y$, then differentiate the resulting Hilbert transform $4u^3-3u$. This gives the multiplier above. The function $v$ has finite half-derivative energy by its square-root endpoint behavior. For example in the double-integral formula the endpoint quotient $|\sqrt x-\sqrt y|^2/(x-y)^2$ equals $1/(\sqrt x+\sqrt y)^2$, integrable near the corner. Across the exterior edge the integral reduces to a constant times $`\int_0^1 x/x\,dx`$.

Now $\int v=0$, $\int u^2v=\pi/8$, and $\langle v,|D|v\rangle=3\pi/2$. Thus Cauchy–Schwarz gives
$$
          \pi\langle g_n,|D|g_n\rangle
                    \ge \pi(12B_n)^2/(3\pi/2)=96 B_n^2 .
$$
The test against $v$ itself follows by shrinking its support slightly and then mollifying, with convergence in the half-derivative norm by dilation and translation continuity. This also approximates the extremum by smooth profiles with mean zero. The analogous $H^1$ approximation works for $w$. The two optimizers are different. Rescaling restores $L^{-6}$ and $L^{-7}$ respectively. Finally $\mathop{\rm avg} B_n^2\ge B^2$. The constants are sharp for the one-dimensional projections, also approached by taking a narrow spatial source and shrinking $R$ to zero at fixed $T$. No simultaneous equality at a given nonzero radius is claimed.

### Even a perfectly restored bath costs energy during the pulse

In the full-spectrum finite-speed problem, restrict to **two prescribed histories** of a meter whose difference of drives is $J$. They may be the two levels $\pm J/2$. Suppose the final overlap of their fields stays bounded below by a positive constant, and the magnitude of the phase integral $|\int J H|$ stays above a positive constant for $H=F_+-F_-$. Then at least one branch has peak intermediate free-field energy above vacuum $\Omega(\nu^{-2r})$. This sharpens the exposure lower bound for this type of pulse.

To prove it, take the free waves $u_j$ in the interpolation argument of [§2](README.md). On any fixed larger cylinder containing all retarded fields through time $T$, the remainder $W=H-\sum_jg_j u_j$ and its derivatives up to order two are uniformly $O(\nu^r)$. Enlarge the initial data cutoff accordingly. Derivatives obey this estimate because interpolation cancels entire polynomial terms before differentiation. The final difference of coherent displacements has bounded norm by the overlap assumption. Its pairing with the free incoming waves gives
$$
                    \left|\int J\sum_jg_j u_j\right|=O(\nu^2).
$$
Indeed the mode formula gives at most twice the product of the displacement difference norm and the incoming coherent norm, by Cauchy–Schwarz. Hence $|\int JW|$ must stay bounded below.

Let $v$ be the difference of the two retarded field means in any one coupled channel. Then $(\partial_t^2-c_j^2\Delta)v=-g_j J$ with zero initial data. Through time $T$ its support is inside the ball of radius $R+2c_jT$. Let $`E_*`$ be the supremum over this interval of $\int(|\dot v|^2+c_j^2|\nabla v|^2)/2$. The $L^2$ norms of $\dot v$ and $v$ are bounded by $`\sqrt{2E_*}`$ and $`2T\sqrt{2E_*}`$ respectively by integration in time. Moving the wave operator onto $W$ by parts gives

```math
 |g_j|\left|\int JW\right|
 \le \left|\int v(\partial_t^2-c_j^2\Delta)W\right|
    +\left|\int_{t=T}(\dot v W-v\dot W)\,d^3x\right|
 \le C\nu^r\sqrt{E_*}.
```

All integrals are on bounded support and the initial endpoint is zero. This proves the bound since the difference energy is at most twice the sum of the branch energies. Each branch is a linearly driven vacuum, so its excess free energy equals the energy of its field mean. The explicit source (4) reaches this power with exact final restoration. This argument uses prescribed source histories and fixed time and radius. It does not prove the same peak-energy bound for arbitrary quantum feedback.

## 2. Retaining only a frequency band

The complete wave equations matter to the coherent-state construction in the [main paper](README.md). Band-limited waves cannot use compact initial data. Consider the following precise alternatives with $T,R$ fixed.

1. **Finitely many distinct speeds.** If each retains any common nondegenerate frequency interval inside $(0,\infty)$, the same optimal unrestricted exposure exponent $r$ holds. Removing frequencies does not spoil the exact upper construction. The lower bound uses a different estimate below. This does not assert the exact fixed-profile obstruction for a truncated band.
2. **Finitely many speeds with at most as many fixed profiles, or a continuum of speeds with unrestricted spatial access.** Give each field only a fixed hard band $a\le\omega\le b$, $`0<a<b<\infty`$, and assume no other coupled modes. In the finite-speed case include at least one shape of nonzero integral and allow arbitrary weights on it. For fixed error target $`0<p<1/2`$ and $\ell=\log(1/\nu)$, the least exposure in this model has
$$
                           \log Q_{\min}=\Theta(\ell\log\ell).
$$
Here the profiles in the first case remain fixed as the scale changes. The new scaling contrasts with impossibility at any exposure for the complete spectrum in both of these cases. A sharp band defines a different model. It destroys exact spatial locality of the wave propagation kernel. We have not inferred this scaling for a band extending to zero or for a smooth weak spectral tail.

### Common lower estimate

Use $y=\omega^2$ in a fixed positive subinterval of the retained band, and $z=c^{-2}$. The angular average of the plane cosine is

```math
 \cos(\sqrt y\,t)\frac{\sin(\sqrt{yz}|x|)}{\sqrt{yz}|x|}.
```

For $N\ge1$ let $W_N(y)$ be the polynomial reproducing functional for evaluation at $-\nu^2$ **minus** evaluation at $\nu^2$ on polynomials through degree $N$, in the ordinary $dy$ measure. Explicitly use the difference of the two Legendre kernels of [§5](README.md) with these evaluation points. On fixed compact sets, the recurrence and its derivative give $`\|W_N\|_\infty\le\nu^2 C^{N+1}`$ for $0<\nu\le1$. For the speed continuum also integrate against the degree-$`N`$ reproducing kernel in $z$ at zero. For discrete speeds instead use the fixed Lagrange weights from the main paper. Use the product weights in this angular superposition, divided by each coupling.

These are genuine finite-norm incoming coherent waves. On the compact frequency and speed intervals, conversion from $dy$ and solid angle to $d^3k$, and all field-normalization factors and inverse couplings, are bounded. The one-particle norm is at most $\nu^2 C_1^{N+1}$. The expansion of the averaged cosine through degree $N$ in $y$ has terms

```math
       \frac{(-y)^j}{(2j)!}\mathop{\rm avg}_n
                    (t-\sqrt z\,n\cdot x)^{2j},\qquad 0\le j\le N.
```

The $y$ weights select exactly the target coefficients. The $z$ polynomials have degree at most $j$. In the continuum case all these terms are reproduced exactly. In the discrete case the terms $j\ge m$ at odd $j$ produce at most $C_2\nu^r$ total discrepancy by summing the factorial series. For either case the remaining tail on the bounded region, including the target tail and all weight norms, is bounded by $C_3^{N+1}/(2N)!$ for fixed constants. Take $N=\lfloor\kappa\ell\rfloor$ with $\kappa>0$ small enough that the incoming norm tends to zero. The tail is at most $\exp[-2\kappa\ell\log\ell+O(\ell)]$. Substituting in (2) of the main paper proves the finite-speed lower exponent and the continuum lower bound on $\log Q$.

### The stronger lower estimate for at most $m$ fixed profiles

In case 2 with finitely many speeds, use the analytic coefficients $a_j$ from (3) of the main paper. Let $R_N(y,y_0)$ reproduce evaluation at $y_0$ through degree $N$ on the fixed frequency-squared interval. Use the weights
$$
             a_j(\nu^2)R_N(y,-\nu^2)-a_j(-\nu^2)R_N(y,\nu^2)
$$
instead of the common $W_N$ times the Lagrange coefficients. Analyticity near zero gives the same $\nu^2 C^{N+1}$ upper bound on these weights. On the entire interaction region, these band waves approximate the exact untruncated waves of §3 to within $C^{N+1}/(2N)!$ by the same series estimate. The untruncated waves agree with the target against every allowed profile. Only the uniform truncation error survives in the interaction Hamiltonian difference. Applying (2) with the same choice of $N$ proves the stronger lower bound even for noncommuting time-dependent meter controls.

### A matching upper estimate on the isolated band

Use one fixed spatial profile normalized to have integral one. For a signed shape include its fixed $L^1$ norm in the displacement and exposure upper bounds. Choose a nonnegative temporal density $a_N$ of mass one inside the allowed interval, formed by convolving $2N+2$ boxes of width $w/(2N+2)$ and a fixed smooth probability density, then translating. Take $w$ and the smoothing support small enough to fit. Differentiating $k\le 2N+2$ **different** boxes once gives
$`\|a_N^{(k)}\|_1\le [2(2N+2)/w]^k`$ by the total variation of the two boundary masses. Use the temporal source
$$
       j=A\nu^{-2}\partial_t^2 (1+\partial_t^2/b^2)^N a_N,\qquad A=2\pi/3 .
$$
Its exposure has logarithm at most $2\ell+O(N\log(N+1))$. On the retained band the absolute Fourier transform is at most $A b^2\nu^{-2}(1-a^2/b^2)^N$. Taking $N=\lceil K\ell\rceil$ with $K$ large enough makes the displacement of every branch tend to zero, including in integrated one-particle norm. Meanwhile $\int jF_0=0$ and $\int j F_\pm=\pm A(1\pm\nu^2/b^2)^N\int a_N F_\pm\to\pm A$. The same three-level readout with a calibrated quadratic phase succeeds in the limit. Large higher derivatives put spectral power into the discarded modes. This solution would generally fail if those modes were restored.

These are written analytical results for an explicitly restricted interaction. [The replay](results.txt) checks selected constants, pulse cancellation and the finite-band estimates. It does not model an actual detector's missing frequencies.

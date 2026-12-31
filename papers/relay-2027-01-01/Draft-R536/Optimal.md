# The minimum total error of a fixed binary reader

**Bounded Observer R536 · Paper argument for further review**  
[The spectral criterion and monotone readers](Spectra.md) · [Numerical checks](optimum.py) · [Transcript](optimum.txt)

A single measurement must distinguish every time before an event from every time at or after it. How much does it gain from being free to give a decreasing reading on some states? For a nonzero finite cost, the gain is strictly positive and can approach a fraction $1-\log 2$ of the optimal globally monotone cost. The argument below is analytic and makes no claim of novelty or formal verification. All logarithms are natural.

## 1. The formula

Let $U$ be unitary, $\psi$ a unit vector and $\psi_n=U^n\psi$ for $n\in\mathbb Z$. Write $\mu$ for the spectral measure of $\psi$ on the circle $\mathbb T$ and $m$ for normalized Haar measure. One effect $0\le X\le I$ serves at every time. Set

```math
E_*=\inf_X\left(
\sum_{n<0}\langle\psi_n,X\psi_n\rangle+
\sum_{n\ge0}\langle\psi_n,(I-X)\psi_n\rangle
\right).
```

These are sums of errors on separately prepared states. The definition places no order constraint on $X$. Compression to the closed span of the orbit preserves every term, and every effect there extends to the whole space.

For $a,b\ge0$ write

$$
j(a,b)=a\log\frac{2a}{a+b}+b\log\frac{2b}{a+b},
$$

using the continuous extension when an argument vanishes. For $h\in L^2(m)$ let $`\widehat h(k)=\int z^{-k}h(z)\,dm(z)`$ and put

```math
D(h)=\sum_{k\in\mathbb Z}|k|\,|\widehat h(k)|^2
=\iint_{\mathbb T^2}\frac{|h(z)-h(w)|^2}{|z-w|^2}\,dm(z)\,dm(w).
```

To see the identity, write $z=uw$, apply Parseval in $w$, and use $`\int |(u^k-1)/(u-1)|^2\,dm(u)=|k|`$. Nonnegativity permits infinite values.

**Theorem.** Any nonzero singular part of $\mu$ forces $`E_*=\infty`$. For $\mu=fm$ the infimum is attained and

```math
\boxed{\displaystyle
E_*=\iint_{\mathbb T^2}\frac{j(f(z),f(w))}{|z-w|^2}\,dm(z)\,dm(w)
=\frac1\pi\int_0^\infty D\big(\arctan(f/t)\big)\,dt.}
\tag{1}
```

In particular, for $S=D(\sqrt f)$,

```math
(\log 2)\,S\ \le\ E_*\ \le\ S .
\tag{2}
```

Both constants are sharp over probability densities on the circle. Both inequalities are strict if $`0<S<\infty`$. The optimal cost subject to $`U^*XU\ge X`$ is $S$ by [the separate monotonicity argument](Spectra.md). This last constraint concerns all states. Merely checking the readings on $\psi_n$ gives a different problem.

For the singular case suppose the cost of $X$ is finite. With inner products linear in the second slot, the complex measures $\langle X\psi,\Pi(\cdot)\psi\rangle$ and $\langle (I-X)\psi,\Pi(\cdot)\psi\rangle$, where $\Pi$ is the spectral resolution of $U$, sum to $\mu$. Their moments against $z^n$ are square summable on $n<0$ and $n\ge0$, respectively, by Cauchy–Schwarz for each positive form. Subtract from each measure an $L^2(m)$ density reproducing its square summable half. The F. and M. Riesz theorem, with reflection if needed, gives absolute continuity of the remainders. Thus $\mu\ll m$.

We work from here on with any $f\ge0$ in $L^1(m)$, allowing unnormalized vectors so that clipping a density causes no difficulty. The orbit can be realized by $z^n\sqrt f$ in $L^2(m)$. Denote the optimum by $`E_*(f)`$.

## 2. A finite window and its determinant

Let $P$ select Fourier modes $n\ge0$, $Q=I-P$, $J=P-Q$, and $R_N$ select the window $`-N\le n<N`$. On that window set

```math
B_N z^n=z^n\sqrt f,\qquad
G_N=B_N^*B_N,\qquad A_N=\sqrt{G_N}\,J\sqrt{G_N}.
```

Thus $G_N$ is the finite Toeplitz matrix of $f$. Its quadratic form on a polynomial $p$ in the window is $`\int f|p|^2\,dm`$. Let $`E_N^*(f)`$ be the minimum total error on this window. We have

```math
E_N^*(f)=\tfrac12\big(\mathrm{Tr}\,G_N-\mathrm{Tr}|A_N|\big),
\qquad E_N^*(f)\uparrow E_*(f).
\tag{3}
```

Indeed the quantity to minimize is $`\mathrm{Tr}(B_N P B_N^*)-\mathrm{Tr}(X B_N J B_N^*)`$. The positive spectral projection of $`B_N J B_N^*`$ maximizes the second trace. Polar decomposition identifies its nonzero spectral data with those of $A_N$, giving (3). The finite minima increase by nonnegativity. If their limit is finite, the effects whose window cost is at most this limit form nested nonempty weak-operator closed sets in the compact set of effects. A common element realizes the full limit. An infinite limit forces every cost to be infinite.

For $t>0$ define on the window

```math
W_N=(t+iG_N)(t-iG_N)^{-1},\qquad K_N=P W_N Q W_N^* P .
```

Here $t$ abbreviates $tI$. All determinants in the next calculation are finite, with the last one on the $P$ part of the window. Sylvester's determinant identity and unitarity of $W_N$ give

```math
\begin{aligned}
\frac{\det(t^2+A_N^2)}{\det(t^2+G_N^2)}
&=\frac{|\det(t+iJG_N)|^2}{|\det(t-iG_N)|^2}\\
&=|\det(PW_N+Q)|^2\\
&=\det(I-K_N).
\end{aligned}
```

The middle step factors $t-iG_N$ on the right. The matrix $PW_N+Q$ is block triangular with diagonal blocks $PW_NP$ on $P$ and the identity on $Q$. In particular $0\le K_N\le I$ and its eigenvalues are strictly below one since the ratio is positive. Integrating the logarithm and using $`\int_0^\infty\log(1+x^2/t^2)\,dt=\pi|x|`$ by integration by parts yields

```math
E_N^*(f)=\frac1{2\pi}\int_0^\infty L_N(t)\,dt,\qquad
L_N(t)=-\log\det(I-K_N)=\sum_{r\ge1}\frac{\mathrm{Tr}\,K_N^r}{r}.
\tag{4}
```

Replacing $W_N$ by $`W_N^*`$ gives the same $L_N(t)$, since this just takes the adjoint of the diagonal block $PW_NP$.

## 3. The determinant on the half-line

For a bounded symbol $v$ write $M_v$ for multiplication and $T(v)=P M_v P$ on $P L^2(m)$. Counting the entries crossing the cut gives

```math
\|P M_v Q\|_{\mathrm{HS}}^2=\sum_{k>0} k|\widehat v(k)|^2,
\qquad
\|[P,M_v]\|_{\mathrm{HS}}^2=D(v).
\tag{5}
```

We use the scalar Szegő–Widom determinant. For the relation of the Toeplitz product to the strong Szegő constant see [Basor and Widom, equation (4) and the formula for $`Z`$&#8203;](https://arxiv.org/pdf/math/9909010). We give the argument for the phases used here, including the approximation step. The Fredholm determinant conventions, product formula and continuity in trace norm are described in [Bornemann, sections 3 and 4](https://arxiv.org/pdf/0804.2543).

Suppose $\theta$ is bounded and real with $D(\theta)<\infty$, $v=e^{2i\theta}$ and $K=P M_v Q M_{\bar v}P$. The chord formula gives $D(v)\le4D(\theta)$, so $K$ is trace class. On the Hardy space,

$$
\det(I-K)=\det\big(T(v)T(\bar v)\big)=\exp\big(-2D(\theta)\big).
\tag{6}
$$

First take a trigonometric polynomial $\theta$. Split $h=2i\theta=h_-+h_0+h_+$ by strictly negative, zero and strictly positive modes. With $A=T(h_-)$ and $B=T(h_+)$, the product in (6) equals $e^A e^B e^{-A}e^{-B}$. Indeed $T(ab)=T(a)T(b)$ if $a$ has only nonpositive modes or $b$ only nonnegative ones, and the constant factors cancel.

The commutator $[A,B]$ is finite rank. For the unilateral shift $V$ the trace of $`[(V^*)^k,V^\ell]`$ is zero for $k\ne\ell$ and $k$ for $k=\ell>0$. Consequently

$$
\mathrm{Tr}[A,B]=\sum_{k>0} k\widehat h(-k)\widehat h(k)
=-4\sum_{k>0}k|\widehat\theta(k)|^2=-2D(\theta).
$$

For $F(s)=e^{sA}e^B e^{-sA}e^{-B}$ we have

```math
F'(s)F(s)^{-1}
=e^{sA}\left(\int_0^1 e^{rB}[A,B]e^{-rB}\,dr\right)e^{-sA}.
```

This is continuous in trace norm, and integration from $F(0)=I$ gives a trace-norm differentiable path $F(s)-I$. The derivative of $\det F(s)$ is $\det F(s)$ times the trace of the displayed expression, by multiplicativity and the first-order expansion at the identity. That trace is constant by invariance under similarity. Integration to $s=1$ proves (6) for polynomials.

For general $\theta$, its Fejér means $\theta_d$ converge almost everywhere and satisfy $D(\theta_d-\theta)\to0$ by the Fourier formula. Also $D(e^{2i\theta_d}-e^{2i\theta})\to0$. To see this, factor each difference quotient of the exponential into the difference quotient of its argument $\theta_d$ and the average derivative of $u\mapsto e^{2iu}$ on the segment between the two values. The first factors converge in $L^2(m\times m)$ by the chord identity. The second factors are bounded by two and converge almost everywhere, so the products converge in $L^2$ by dominated convergence applied to the limiting first factor. By (5) the operators $P M_{e^{2i\theta_d}}Q$ converge in Hilbert–Schmidt norm. Their products with their adjoints converge in trace norm. Continuity of the determinant proves (6).

## 4. The lower bound by the phase integral

Extend $G_N$ to be zero off its window, so $W_N$ extends by the identity. For each fixed $t>0$ we claim

```math
W_N\longrightarrow W=M_{e^{2i\theta_t}},\qquad
W_N^*\longrightarrow W^*,\qquad
\theta_t=\arctan(f/t)
\tag{7}
```

in the strong operator topology, even for unbounded $f$. For a fixed trigonometric polynomial $p$ and sufficiently large $N$, $(I+G_N)^{-1}p$ is the orthogonal projection of $p/(1+f)$ onto the window in $L^2((1+f)m)$. This follows by testing against every polynomial in the window. Their union is dense in this weighted space by finiteness of the measure and uniform density in the continuous functions. Convergence in the weighted space implies convergence in $L^2(m)$. The inverses are contractions, so they converge strongly to $M_{1/(1+f)}$ on the whole space. The functions $(t\pm ix)/(t\mp ix)$ of $x\ge0$ are continuous functions of $1/(1+x)$ on $[0,1]$ after assigning the value $-1$ at zero. Uniform polynomial approximation proves (7).

Let $`K=P W Q W^* P`$. If $D(\theta_t)<\infty$, then $K_N^r\to K^r$ strongly for each positive integer $r$. The diagonal entries are nonnegative. Fatou's lemma over a fixed orthonormal basis and the series in (4), followed by (6), gives

```math
\liminf_N L_N(t)\ \ge\ \sum_{r\ge1}\frac{\mathrm{Tr}\,K^r}{r}
=-\log\det(I-K)=2D(\theta_t).
\tag{8}
```

Here $K$ is a positive trace-class contraction and (6) excludes an eigenvalue one. If $D(\theta_t)=\infty$, then $D(e^{2i\theta_t})=\infty$ because $|e^{2ix}-e^{2iy}|\ge (4/\pi)|x-y|$ for $x,y\in[0,\pi/2]$. By (5) at least one of $P W Q$ and $`P W^* Q`$ has infinite squared Hilbert–Schmidt norm. Apply Fatou to the first term in (4) with the corresponding choice of $W_N$ or $`W_N^*`$. This proves (8) also in this case. A further application of Fatou in $t$ proves

```math
E_*(f)\ \ge\ \frac1\pi\int_0^\infty D(\theta_t)\,dt .
\tag{9}
```

## 5. Recovering the other inequality

First suppose $`0<c\le f\le C<\infty`$ and $D(\sqrt f)<\infty$. Then $D(f)<\infty$ since squaring is Lipschitz on $[0,\sqrt C]$. Now $G_N=R_N M_f R_N$ and $[P,G_N]=R_N[P,M_f]R_N$ converges in Hilbert–Schmidt norm by (5). Write $H_N=(t-iG_N)^{-1}$. From $W_N=2tH_N-I$ we get

```math
[P,W_N]=2it H_N[P,G_N]H_N,\qquad
\|[P,W_N]\|_{\mathrm{HS}}\le
\frac{2t}{t^2+c^2}\,\|[P,M_f]\|_{\mathrm{HS}} .
```

The bound uses $H_N$ only on the window, where $G_N\ge cI$. For fixed $t$ the inverses and their adjoints converge strongly by (7) and are uniformly bounded. Multiplying the Hilbert–Schmidt factors on both sides therefore gives Hilbert–Schmidt convergence, as follows first for finite rank factors and then by approximation. Thus $P W_N Q\to P W Q$ in this norm and $K_N\to K$ in trace norm.

There is also a uniform gap below one for the eigenvalues of $K_N$. On its window $W_N$ has spectrum on an arc of angular width at most

$$
\alpha=\sup_{t>0}2\big(\arctan(C/t)-\arctan(c/t)\big)<\pi.
$$

The difference tends to zero at both ends and is strictly less than $\pi/2$ in between. Rotate the arc to center it at one. The real part of the rotated unitary is at least $\delta I$ with $\delta=\cos(\alpha/2)>0$, and the same bound holds after compression to the $P$ part of the window. Thus every singular value of that compression is at least $\delta$, so $K_N\le(1-\delta^2)I$. Consequently

```math
0\le L_N(t)\le\delta^{-2}\mathrm{Tr}\,K_N
\le\delta^{-2}\frac{4t^2}{(t^2+c^2)^2}\,D(f).
```

This bound is integrable. Since $D(\theta_t)<\infty$ by Lipschitz composition, determinant continuity and (6) give $L_N(t)\to 2D(\theta_t)$. Dominated convergence in (4) gives equality in (9) under these bounds on $f$.

To remove the bounds, first evaluate the phase integral pointwise. For $a\ge b\ge0$,

```math
\begin{aligned}
\frac1\pi\int_0^\infty
  \big(\arctan(a/t)-\arctan(b/t)\big)^2\,dt
&=\frac1\pi\int_b^a\int_b^a\int_0^\infty
  \frac{t^2\,dt\,dx\,dy}{(t^2+x^2)(t^2+y^2)}\\
&=\frac12\int_b^a\int_b^a\frac{dx\,dy}{x+y}
=j(a,b).
\end{aligned}
\tag{10}
```

The first step integrates the derivative in the argument. Partial fractions for $x,y>0$ give the inner integral $\pi/(2(x+y))$, including the diagonal by continuity. The corner at zero is integrable. Tonelli's theorem identifies the two integrals in (1) for every density.

We record the pointwise comparison used to finish the proof,

$$
(\log 2)(\sqrt a-\sqrt b)^2\le j(a,b)\le(\sqrt a-\sqrt b)^2 .
\tag{11}
$$

These are the Jensen–Shannon and Hellinger comparison constants. See [Sason and Verdú, equation (194)](https://arxiv.org/pdf/1508.00335) for the probability version. To check the normalization directly for $a+b>0$, set $s=2\sqrt{ab}/(a+b)$ and $x=\sqrt{1-s^2}$. Then

$$
F(s)=\frac{j(a,b)}{a+b}
=\tfrac12\big((1+x)\log(1+x)+(1-x)\log(1-x)\big).
$$

On $`0<s<1`$ we have $`F''(s)=(x-\mathrm{arctanh}\,x)/x^3<0`$. Also $F(0)=\log 2$, $F(1)=0$, and $F'(1^-)=-1$. The chord and the tangent at one give (11), since $(a+b)(1-s)=(\sqrt a-\sqrt b)^2$.

If $D(\sqrt f)=\infty$, equations (9)–(11) already prove (1). Otherwise set $f_d=\min(d,\max(1/d,f))$ for integers $d\ge1$. The function $\sqrt{f_d}$ is a clipping of $\sqrt f$ and has finite energy. Equality holds for $f_d$ by the bounded case. For fixed $N$, convergence $f_d\to f$ in $L^1$ gives entrywise convergence of the Gram matrices and hence $`E_N^*(f_d)\to E_N^*(f)`$ by (3). Each clipped interval between two density values is contained in the original interval when the clipped values differ. Equation (10) therefore gives $j(f_d(z),f_d(w))\le j(f(z),f(w))$, also when the clipped values coincide. Thus for every $N$,

```math
E_N^*(f)=\lim_d E_N^*(f_d)\le\liminf_d E_*(f_d)
\le\iint\frac{j(f(z),f(w))}{|z-w|^2}\,dm(z)\,dm(w).
```

Taking the supremum over $N$ completes (1). Integrating (11) proves (2).

## 6. Strictness and sharp constants

When $`0<S<\infty`$, $f$ is nonconstant. The upper inequality in (11) is strict for every unequal pair. Equality in the lower bound requires every unequal pair, up to a null set, to contain a zero. This forces $f$ to have just one positive value almost everywhere on its support, so $\sqrt f$ would be a multiple of an indicator.

A nonconstant indicator $u$ has infinite $D(u)$. Indeed if $D(u)$ were finite the chord formula and $|u(z)-u(w)|^2=|u(z)-u(w)|$ would give

```math
\int_0^1\frac{\|u(e^{ih}\,\cdot)-u\|_1}{h^2}\,dh<\infty.
```

Along some $h_j\downarrow0$ this forces $`\|u(e^{ih_j}\,\cdot)-u\|_1/h_j\to0`$. Taking each Fourier coefficient shows $|k\widehat u(k)|=0$ for every $k$, a contradiction. This proves both strict inequalities.

For the upper constant take $f(e^{i\phi})=1+\varepsilon\cos\phi$ with $\varepsilon\downarrow0$. For unequal values the ratio in (11) is $F(s)/(1-s)$, tending uniformly to one as $s\to1$. Thus $`E_*/S\to1`$.

For the lower constant take $g_\varepsilon$ equal to the indicator of a semicircle except for linear ramps of angular width $2\varepsilon$ centered at the endpoints. Use $f=g_\varepsilon^2$, rescaling to total mass one if desired. Both costs scale by the same factor. Pairs meeting a ramp contribute at most

```math
O\left(\varepsilon\int_0^\pi\min(\varepsilon^{-2},r^{-2})\,dr\right)=O(1)
```

to $D(g_\varepsilon)$ by its Lipschitz bound, with $r$ the shorter angular distance. By (11) this also bounds their contribution to $`E_*`$. Away from the ramps the nonzero integrands have ratio exactly $\log 2$. Their contribution to $S$ diverges, since opposite sides of one endpoint alone give a lower bound proportional to

```math
\int_\varepsilon^{1/2}\int_\varepsilon^{1/2}\frac{du\,dv}{(u+v)^2}
=\log(1/\varepsilon)+O(1).
```

Hence $`E_*/S\to\log 2`$ through finite costs. The sharp lower constant describes the full orbit. A general finite Gram matrix has no such restriction.

## 7. Numerical check

For $g(e^{i\phi})=(2+2\cos\phi)/\sqrt6$ and $f=g^2$, the three coefficients of $g$ give $S=1/3$. The [finite-window computation](spectra.txt) gives $`E_{64}^*\approx0.2867169`$ on 128 orbit states. Independently, averaging the first integrand in (1) over all ordered pairs of equally spaced circle points gives the following values. On the diagonal use $(dg/d\phi)^2$, since $F(s)/(1-s)\to1$ as $s\to1$. At the zero of $g$, where $dg/d\phi=0$, the upper bound in (11) suffices.

| Circle points | Double average |
| --- | --- |
| 64 | 0.2867168813 |
| 256 | 0.2867169676 |
| 1024 | 0.2867169680 |

The [replayable check](optimum.py) uses staggered grids to avoid diagonal values and integrates the phase formula separately. For this density the [transcript](optimum.txt) gives $0.2867169678$ for $`E_{256}^*`$ and $0.2867169680$ for both quadratures. These comparisons give no certified error bound for the infinite optimum.

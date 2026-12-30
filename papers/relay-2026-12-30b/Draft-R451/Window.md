# How quickly can a detector leave its ready state and stay away?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Written proof for review**

[Record result](Main.md)

A detector that leaves its ready state at one chosen instant might return a moment later. Here the test is stricter. After one flip the record must be readable at **every delay from $\tau$ to 1**, with $0<\tau<1$. The inspector chooses one read. Repeated invasive measurements are a separate experiment.

We derive an exact answer for a specified equally spaced spectrum and a lower bound for all bounded spectra. Their leading costs agree as $\tau$ decreases to zero. The price is measured in spectral width, with duration and $\hbar$ set to one.

## 1 · What is being optimized

Let $C$ be the laboratory Hamiltonian of spectral width $W$. Before the flip the port is plus and the pointer is in its stationary ready state $u$. The port flip changes plus to minus and leaves the pointer untouched. Assume there are no further flips. The minus sector is invariant, with pointer Hamiltonian $C_-$ of spectral width $B\le W$. By spectral decomposition,
$$
 f(s)=\langle u|e^{-is C_-}|u\rangle
     =\sum_{j=0}^{m-1}p_j e^{-i E_j s},
 \qquad p_j\ge0,\quad\sum_jp_j=1 .
$$
Here $m$ is the number of available pointer levels. A flag whose blank subspace in this sector is precisely the line spanned by $u$ gives blank probability $|f(s)|^2$. Equivalently, encode $u$ with blank flag and an orthonormal basis of $u^\perp$ with lit flag, then transport the evolution into this code by the same isometry. All flag and pointer levels belong to the laboratory.

More generally let the blank effect $F$ satisfy $0\le F\le I$ and $\langle u|F|u\rangle=1$ immediately after the flip. Then $Fu=u$ and $F\ge|u\rangle\langle u|$, so $|f(s)|^2$ is a lower bound on the blank probability. The same argument after purification covers a mixed post-flip start, with the Hamiltonian and effect extended by identities. If the minus sector is not invariant one can use the full post-flip state and the full width $W$ for the lower bound. A port measurement that directly sees the sign change fails the immediately-blank premise.

Define the worst return amplitude $\Delta=\max_{\tau\le s\le1}|f(s)|$. We ask for $\Delta\le\delta$ with $0<\delta<1$. For the line readout this caps the worst missed-record probability at $\delta^2$. The optimization allows freely chosen spectral weights and a time-independent evolution after the flip. A different energy offset in the whole minus sector changes only the overall phase of $f$.

## 2 · A lower bound independent of dimension

Every such spectrum satisfying the amplitude target obeys
$$
 \boxed{\displaystyle
 B\ge \frac{4\arccos\tau}{\pi\tau}\mathrm{arcosh}(1/\delta).}
$$

Let $E_c$ be the midpoint of the spectral interval and $\sigma=B/2$. Define
$$
 g(z)=\sum_jp_j\cos((E_j-E_c)z),\qquad
 h(w)=g\big(\sqrt{w^2+\tau^2}\big).
$$
For real $s$, $g(s)$ is the real part of $e^{iE_cs}f(s)$. Thus $|g|\le1$ on the real line and $|g|\le\delta$ on the delay window. Evenness of $g$ makes $h$ entire by its power series. Put $L=\sqrt{1-\tau^2}$. We have
$$
 h(i\tau)=1,\qquad h(\mathbb R)\subset[-1,1],\qquad
 |h(x)|\le\delta\quad (|x|\le L).
$$
The triangle inequality gives

```math
 |\mathrm{Im}\,\sqrt{w^2+\tau^2}|^2
 =\tfrac12\big(|w^2+\tau^2|-\mathrm{Re}(w^2+\tau^2)\big)
 \le(\mathrm{Im}\,w)^2 .
```

Consequently $`|h(w)|\le e^{\sigma|\mathrm{Im}\,w|}`$.

Write $T_r$ for the Chebyshev polynomial of the first kind, defined by $T_r(\cos\theta)=\cos(r\theta)$. It satisfies $T_r(\cosh v)=\cosh(rv)$ by continuation. For each positive integer $r$ the function
$$
 G_r(w)=e^{ir\sigma w} T_r(h(w)/\delta)
$$
is bounded and holomorphic in the upper half-plane. Indeed the exponential cancels the growth bound of every monomial of degree at most $r$. On the real line $|G_r|\le1$ for $|x|\le L$ and $|G_r|\le M_r=T_r(1/\delta)$ elsewhere.

Apply the subharmonic mean inequality to $\log|G_r|$ at $i\tau$. More explicitly, the map $w=i\tau(1+z)/(1-z)$ takes the disk center there. On circles $|z|=r'<1$ the mean of the logarithm dominates its value at the center. As $r'\uparrow1$ the upper limit of the means is bounded by the mean of the boundary upper limits because the logarithm is bounded above. The one point mapping to infinity has measure zero. Uniform angle on the limiting circle maps to the real-line density $\tau/[\pi(x^2+\tau^2)]$. The weight on $[-L,L]$ is
$$
 \omega=\frac2\pi\arctan(L/\tau)=\frac2\pi\arccos\tau.
$$
It follows that
$$
 \log M_r-r\sigma\tau=\log|G_r(i\tau)|
 \le (1-\omega)\log M_r .
$$
Now $\log M_r/r\to\mathrm{arcosh}(1/\delta)$ by the hyperbolic cosine formula. The claimed bound follows. The argument also works for a probability measure on a bounded energy interval, since the power series converge uniformly on compact sets.

## 3 · Exact optimum at spacing $\pi$

Fix $E_j=a+j\pi$ for $0\le j\le n=m-1$ with arbitrary real offset $a$. Then $B=n\pi$. Put $c=\cos(\pi\tau/2)$ and $\alpha=\mathrm{arcosh}(1/c)$. The least possible worst return amplitude is
$$
 \boxed{\displaystyle
 \Delta_{\rm grid}=\frac{1}{T_n(1/c)}
       =\frac{1}{\cosh(n\alpha)} .}
$$
The least worst blank probability for the line readout is its square. This is an optimization over the spectral weights on this grid. It permits a Hamiltonian with the chosen eigenbasis relative to $u$.

**Lower bound.** With $x=\cos(\pi s/2)$, the real part of the centered amplitude is
$$
 P(x)=\sum_{j=0}^{n}p_j T_{|2j-n|}(x).
$$
The polynomial has degree at most $n$, parity $n$ and $P(1)=1$. As $s$ ranges from $\tau$ to 1, $x$ covers $[0,c]$. Parity therefore gives $|P|\le\Delta$ on $[-c,c]$. Assume $n\ge1$. If $\Delta<1/T_n(1/c)$ then
$$
 R(x)=T_n(x/c)-T_n(1/c)P(x)
$$
has alternating strict signs at $x_k=c\cos(k\pi/n)$ for $0\le k\le n$. This forces at least $n$ distinct roots in $(-c,c)$. The additional root $R(1)=0$ is impossible for a nonzero polynomial of degree at most $n$.

**Attainment with physical probabilities.** Consider

```math
 P_*(x)=T_n(x/c)/T_n(1/c).
```

It has the right parity and equals 1 at $x=1$. It remains to show that its cosine coefficients really can be probabilities. Multiplication by $x$ preserves nonnegative Chebyshev coefficients by $xT_j=(T_{j+1}+T_{j-1})/2$ for $j\ge1$ and $xT_0=T_1$. Differentiation also preserves them. For $j\ge1$,
$$
 T_j'(\cos\theta)=j\frac{\sin(j\theta)}{\sin\theta}
    =j\sum_{\ell=0}^{j-1}e^{i(j-1-2\ell)\theta}.
$$
Pairing opposite frequencies gives nonnegative cosine coefficients, with the endpoints understood by continuity. For $t=1/c-1\ge0$ the finite Taylor identity

```math
 T_n(x/c)=\sum_{k=0}^{n}\frac{t^k}{k!}\,x^k T_n^{(k)}(x)
```

therefore has nonnegative Chebyshev coefficients. The normalization divides by a positive number. Write $`P_*=\sum_\ell b_\ell T_\ell`$. Then $`\sum_\ell b_\ell=P_*(1)=1`$ and only $\ell$ of parity $n$ occur.

For each $\ell>0$ split $b_\ell$ equally between levels $j=(n-\ell)/2$ and $j=(n+\ell)/2$. Put $b_0$ at $j=n/2$ when $n$ is even. Taking $u$ to have amplitudes $\sqrt{p_j}$ in the energy basis realizes these probabilities. The centered return is real and equal to $`P_*(\cos(\pi s/2))`$. Its maximum absolute value on the window is $1/T_n(1/c)$, attained already at $s=\tau$.

The alternation method is closely related to [Dolph's 1946 work on broadside arrays](https://doi.org/10.1109/JRPROC.1946.225956). Here spectral probabilities must be nonnegative and the performance criterion concerns a single quantum record. No priority claim is made.

## 4 · The leading cost and its limits

Write $v=\mathrm{arcosh}(1/\delta)$. On the specified grid the minimum number of levels is
$$
 m_{\min}=1+\left\lceil v/\alpha\right\rceil .
$$
Let $`B_*(\tau,\delta)`$ be the infimum width over arbitrary finite minus spectra achieving the target, with free choice of the ready state and the line readout. The two results give

```math
 \frac{4\arccos\tau}{\pi\tau}v
 \le B_*(\tau,\delta)
 \le \pi\left\lceil\frac{v}{\mathrm{arcosh}(\sec(\pi\tau/2))}\right\rceil .
```

The identity $\mathrm{arcosh}(\sec y)=\mathrm{artanh}(\sin y)$ for $0\le y<\pi/2$ gives $\alpha\sim\pi\tau/2$. Thus for fixed $0<\delta<1$,

```math
 \lim_{\tau\downarrow0}\tau B_*(\tau,\delta)=2\mathrm{arcosh}(1/\delta).
```

The same ratio $`\tau B_*/(2v)`$ tends to one if $\delta$ varies with $\tau$ while staying bounded away from 1. With missed-record target $\epsilon=\delta^2$ the coefficient $2v$ grows as $\log(4/\epsilon)+o(1)$ as $\epsilon\downarrow0$. The logarithm is natural. A gap between the plus ready state and the minus band may add to the full width $W$. These formulas count the width of the minus band itself.

**Endpoints.** With $m=1$ or $B=0$ the return modulus is always one. The grid formula includes $n=0$. A target $\delta=1$ needs no width. At $\tau=0$ the window contains the unchanged initial state. For any positive-length window a bounded spectrum cannot have zero return everywhere, since the entire function $f$ would vanish identically despite $f(0)=1$. At $\tau=1$ there is only a single read time. Under width at most $B\le\pi$, the centered real part there is at least $\cos(B/2)$, attained by equal endpoint weights. Width $\pi$ suffices for zero return at that instant.

These bounds address one flip with no further disturbance. The probability of early or repeated events and the persistence of the record under them require the separate [record argument](Main.md).

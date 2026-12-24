[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Inverse/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can the outgoing vacuum identify a history?

[R106](../README.md) · [Leak](../Leak/README.md) · [Shift](../Shift/README.md) · [Finite dynamics](../Finite/README.md) · [Detector access](../Reach/README.md) · [Arithmetic](../../../../papers/observation-2026-12-24/Inside-R106/Inverse/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R106/Inverse/results.txt)

**Yes for the ideal spectrum in one class of dynamics. Every finite selection can miss the difference completely.** Two histories in the example below agree on the full transfer of all 80 directed wave vectors in the first six shells of a unit cube with periodic boundaries. At the next occupied shell, the overlap of the two field states for just one travelling pair falls below $1/70$.

## Which histories and what information?

Take a shared calibrated time interval $[0,T]$, the same input and output quadrature axes, and an independent real standing mode at each positive wave number $k$. In arm $j$ suppose

```math
y=(\sqrt{k}A,\Pi/\sqrt{k})^\top,\qquad
y'=-kJH_j(t)y,\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

Each $H_j$ is real symmetric, positive definite, locally integrable, independent of $k$, equal to $I$ outside the interval and of determinant one almost everywhere. There are no drives, extra terms or mixing between modes. The determinant fixes the instantaneous oscillation scale since $(JH_j)^2=-I$. In [Leak](../Leak/README.md) take $H_j=\mathrm{diag}(1/b_j,b_j)$ and $`dt=c(s)\,ds`$ at fixed offset, with $\kappa$ playing the role of $k$. A fixed common rescaling of the spectrum is immaterial for the uniqueness argument.

Let $S_j(k)$ transfer the input to the exit. Assume the incoming oscillator vacuum and quadratic unitary evolution. The data are the outgoing pure Gaussian **rays**, including squeezing orientation. The covariance is $S_j S_j^\top/2$. A global phase of either field state is invisible here, although a relative branch phase can matter to the probe.

**Theorem.** If both histories give the same outgoing ray for each $k$ in any open interval, or for every nonzero mode of the unit cubic torus, then $H_0=H_1$ almost everywhere. The converse follows by uniqueness of the initial value problem.

### Pass from vacuum rays to an entire function

The generator has zero trace, so $\det S_j=1$. For real $k$ the covariances agree precisely when $M=S_1^{-1}S_0$ is a rotation. Writing its entries in row order as $a,b,c,d$ and putting $v=(1,-i)^\top$ gives

$$
D(k)=\det(S_0v,S_1v)=\det(Mv,v)=-(b+c)+i(d-a),\qquad
|D(k)|^2/4=N(M)=n_{01}.
$$

Thus agreement means equality of two complex lines. Absolute occupation $N(S_j)$ alone loses information. For example a layer of length $L$ starting at $\tau$ has

```math
Q_b(x)=\begin{pmatrix}\cos x&b\sin x\\-\sin x/b&\cos x\end{pmatrix},\quad
R(x)=Q_1(x),\qquad S_\tau=R(k(T-L-\tau))Q_b(kL)R(k\tau).
```

Its occupation $N=(b-1/b)^2\sin^2(kL)/4$ is independent of $\tau$. Multiplying the matrices for two starts separated by $\delta$ gives $n_{01}=4N(1+N)\sin^2(k\delta)$.

Replace $k$ by complex $z$ in the transfer equation. The degree $m$ term of its ordered integral series has norm at most $(|z|C_j)^m/m!$, with $`C_j=\int_0^T\|H_j\|\,dt`$. Hence $D$ is entire with $|D(z)|\le 2e^{(C_0+C_1)|z|}$. Zeros on an interval force identical vanishing.

The torus has no finite accumulation of frequencies. Nevertheless, if $D$ were nonzero it could have only $O(R)$ zeros in $|z|\le R$. Remove its zero at the origin by writing $D=z^r g$, $g(0)\ne0$. For each zero $a$ of $g$ in that disk, counting multiplicity, divide $g$ by $2R(z-a)/(4R^2-\bar a z)$. These factors have modulus one on $|z|=2R$ and at most $1/2$ at zero. The maximum modulus principle gives

$$
2^{n(R)}|g(0)|\le 2e^{2R(C_0+C_1)}/(2R)^r
$$

for the number $n(R)$ of these zeros. In contrast, take lattice vectors $(m,j,0)$ for $1\le m\le N$ and $1\le j\le\lfloor\sqrt m\rfloor$. Their squared lengths lie strictly between $m^2$ and $(m+1)^2$ and are distinct within each group. This gives order $N^{3/2}$ distinct frequencies below $2\pi(N+1)$. Thus torus agreement also forces $D\equiv0$.

### Recover the profile in the calibrated time

Reverse from the exit using $u=T-t$, $K_j(u)=H_j(T-u)$ and continue with $I$ for $u\ge T$. For $`\mathrm{Im}\,z>0`$ the solution of

$$
Jf'=-zK_j f,\qquad f(0)=S_j(z)v
$$

arrives at $f(T)=v$. Since $Jv=iv$, the tail is $e^{iz(u-T)}v$, the unique decaying line. The sign can be checked directly,

```math
\frac{d}{du}\frac{f^\dagger Jf}{2i}
=-(\mathrm{Im}\,z) f^\dagger K_j f.
```

Integrating to infinity shows $\mathrm{Im}(f_1\bar f_2)>0$ at each finite $u$. The ratio $f_1/f_2$ stays in the upper half-plane, so its initial value is the Weyl function $m_j(z)$ in the [convention of Eichinger, Lukić and Simanek, equations 1.20–1.25](https://arxiv.org/pdf/2108.01629#page=8). The free value is $i$. The identity tail ensures infinite integrated trace and the limit point condition. Now $D\equiv0$ gives $m_0=m_1$.

The external uniqueness input is [de Branges' theorem and trace reparametrization, Theorem 2.1 and Lemma 2.2 in the same paper](https://arxiv.org/pdf/2108.01629#page=13). It identifies the trace-normalized Hamiltonian almost everywhere. For each arm put

```math
\sigma(u)=\int_0^u\mathrm{tr}\,K_j(w)\,dw,\qquad
\widehat K_j(\sigma(u))=\frac{K_j(u)}{\mathrm{tr}\,K_j(u)}.
```

Both arms now have the same $\widehat K$. Since $`\mathrm{tr}\,K_j\ge 2`$ the inverse time function is Lipschitz. The determinant condition gives $du/d\sigma=\sqrt{\det\widehat K}$ almost everywhere. Integration from zero gives the same $u$ for both arms and $K_j(u)=\widehat K(\sigma(u))/\sqrt{\det\widehat K(\sigma(u))}$. Reversing time finishes the proof.

Two limits are sharp. Allow variable speed $H=\lambda(t)I$ with positive $\lambda$ and every history leaves the vacuum invariant. Keep determinant one but sample only axial harmonics $k=2\pi n$ and a layer with $b\ne1$ of duration $1/2$ gives $Q_b(k/2)=(-1)^n I$, identical to free propagation. The oblique mode $k=2\pi\sqrt2$ detects it.

## Every finite choice admits exact agreement

Choose any $M$ positive wave numbers and $p$ additional real observables continuous in the $L^1$ profile on $1\le b\le 1+B$ for a fixed $B>0$. Examples include prescribed time moments of the excess $b-1$. There exist **two smooth profiles with disjoint excursions** that have identical full transfer matrices at every sample and match all $p$ readings.

Take $d=4M+p$ and $x$ on the unit sphere $S^d$. Divide $[0,T]$ into consecutive intervals of widths $w_i=T x_i^2$ with left endpoints $\ell_i$. Choose a smooth nonnegative bump $f$ supported inside $(0,1)$ with maximum one. Start both arms at $b=1$. In interval $i$ add $B f((t-\ell_i)/w_i)$ to arm zero for $x_i>0$ and arm one for $x_i<0$. Skip vanishing intervals.

The profiles vary continuously in $L^1$, including when an interval vanishes since its area goes to zero. The transfers are continuous by variation of constants and the common bound on $H$. The differences of all $4M$ real matrix entries and $p$ readings form a continuous map $S^d\to\mathbb R^d$. Replacing $x$ by $-x$ swaps the arms, so the map is odd. The [Borsuk–Ulam theorem](https://doi.org/10.4064/fm-20-1-177-190) gives a zero. At every point of the sphere

```math
\int_0^T|b_0-b_1|\,dt=BT\int_0^1 f(w)\,dw>0.
```

Include total excess area among the readings and each arm gets half that amount. The separation stays fixed as more frequencies are requested. This construction places no common bound on switch rate or number of controls.

**Even a free reference can be matched if both signs of the excursion are allowed.** Use the same intervals on $S^{2M}$ and a single profile with $`\log b_x=B\,\mathrm{sgn}(x_i)f((t-\ell_i)/w_i)`$ in interval $i$. Then $b_{-x}=1/b_x$, so $S_{-x}=JS_xJ^{-1}$. For each sample take the two readings $S_{11}-S_{22}$ and $S_{12}+S_{21}$. Both change sign under this conjugation. At a common zero given by the same sphere theorem, every sampled transfer is a rotation and the outgoing rays are free. Yet $`\int|\log b_x|\,dt=BT\int_0^1 f(w)\,dw`$ is fixed and positive. Here the rotations may differ from free propagation on a nonvacuum input.

## A certified example with a large signal at the next shell

Use $T=1$. Divide the first half at the seven decimal cuts in [check.py](../../../../papers/observation-2026-12-24/Inside-R106/Inverse/check.py), then reflect that schedule into the second half. On intervals numbered from zero take $b_0=2$ for even indices and $1$ for odd indices, with $b_1=2/b_0$. The decimals are centers of certified boxes. The exactly matching cuts lie inside them.

Each arm's product has equal diagonal entries. Indeed $X\mapsto P X^\top P$ with $P$ swapping axes reverses products, fixes every $Q_b$ and therefore fixes the palindrome. Also $S_1=U S_0 U^{-1}$ for $`U=\begin{pmatrix}0&2\\-1&0\end{pmatrix}`$. Thus equality of the two transfers requires just $`(S_0)_{12}+2(S_0)_{21}=0`$ per shell. Form a seven-component residual $F$ with the alternating sum of the first-half widths and those six equations at $k=2\pi\sqrt j$ for $j=1,\ldots,6$. Vanishing alternating sum sets both integrals of $b$ to $3/2$.

For center $c$ and closed box $X$ of radius $10^{-10}$ about it, let $A$ be the exact inverse of the midpoint of the interval matrix enclosing $F'(c)$. The [certificate](../../../../papers/observation-2026-12-24/Inside-R106/Inverse/results.txt) gives

```math
\|A F(c)\|_\infty<10^{-15},\qquad
\sup_{x\in X}\|I-AF'(x)\|_\infty<10^{-3}.
```

Hence $x\mapsto x-AF(x)$ contracts $X$ into itself. Its unique fixed point is an exact root. At the printed center each of the six relative occupations is below $10^{-28}$. At the root the two arms agree even though both excite the field.

| Squared length | Directed vectors | Arm zero occupation | Arm one occupation | Relative occupation |
|---|---:|---:|---:|---:|
| 1 through 5 | 56 | Equal across arms per shell | Same | 0 |
| 6 | 24 | 0.1239–0.1241 | Same | 0 |
| 7 | 0 | — | — | — |
| 8 | 12 | 17.62–17.63 | 68.93–68.94 | 4997.39–4997.43 |

All nonzero intervals in the table hold throughout the box. The zeros require the exact root. By [Leak](../Leak/README.md), one opposite-momentum pair of one polarization in shell eight has overlap $(1+n_{01})^{-1/2}<1/70$. If ignored, that pair alone limits the balanced phase readout to success below $71/140$ in the independent mode comparison. The field distinguishes paths, while the phase is a different observable.

Run `python -B check.py` with standard Python 3.10 or newer. Endpoints are integers in units of $10^{-32}$ rounded outwards. The program bounds $\pi$ with Machin's identity and alternating remainders, square roots with integer square root, and sine and cosine by degree 55 Taylor polynomials with remainder at most $2^{56}/56!$ for the checked arguments. It propagates derivatives through both halves by the product rule, inverts the midpoint matrix with exact fractions and bounds the maximum absolute row sum. The arithmetic is separate from the analytic proofs and has no Lean verification.

## Why finite precision also matters on a continuous band

Alternate $b=a$ and $1/a$ for $a>1$ in $n$ repeated cells with layers of width $T/(2n)$. Then $`\int_0^T\|H-I\|\,dt=T(a-1)`$ in operator norm. Write $h=kT/(2n)$, $\lambda=(a+1/a)/2$ and $C=Q_{1/a}(h)Q_a(h)$. Direct multiplication gives $`\mathrm{tr}\,C/2=1-2\lambda^2\sin^2 h=\cos\theta`$ when $\lambda |h|<1$. Cayley–Hamilton gives $C^n$ as $(\sin(n\theta)/\sin\theta)C$ plus a scalar matrix, with endpoints by continuity. Thus for $0\le k\le K$ and $\lambda KT/(2n)<1$,

$$
\sqrt{N(C^n)}
=\frac{a^2-a^{-2}}{2}\sin^2 h\left|\frac{\sin(n\theta)}{\sin\theta}\right|
\le\frac{(a-1/a)KT}{4n\sqrt{1-(\lambda KT/(2n))^2}}.
$$

The bound uses $|\sin\theta|=2\lambda|\sin h|\sqrt{1-\lambda^2\sin^2 h}$. The vacuum rays converge uniformly to the free rays on every fixed band while the profiles stay separated from free in $L^1$. At $k=\pi n/T$ direct multiplication instead gives $\sqrt{N}=(a^{2n}-a^{-2n})/2$. Fast switches move the distinction outside the band. Exact interval uniqueness is compatible with failure of continuous inversion in this norm.

**Scope.** A distinct fixed-speed quadratic history in [Leak](../Leak/README.md) must leave some modal distinction. There is no universal lower bound on visibility loss in a given finite detector. In [Shift](../Shift/README.md) the uniform displacement changes the homogeneous sector and leaves $H=I$ for every nonzero mode, exactly consistent with the theorem. These are modewise results. Sharp switches, arbitrarily many controls, the energy of the controller, backreaction, local access and existence of a common infinite-mode Fock evolution require their own assumptions. The examples certify neither a cosmological signal nor a universal law of observation.

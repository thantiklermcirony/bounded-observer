# Can expansion keep a hidden field in its vacuum?

**Daniel John Murray · The Bounded Observer · R178 · Dynamic geometry**  
[Guide](README.md) · [Mode calculations](expansion.py) · [Replay output](expansion.txt)

A classical field can stay exactly constant while the universe changes around it. Its quantum oscillator widths can change even when its mean stays zero. Here the distinction leads to an exact criterion and a finite test.

**Result.** In one eigenchannel of the R177 model, write $b\ge0$ for its coupling, $a$ for the scale factor and $p$ for the normal speed of the clock. Under the preparation and readout conditions below, every positive wave number has zero final vacuum mixing **if and only if**

$$
                   a^4(1+b p^2)\ \text{is constant throughout the history}.
 \tag{1}
$$

Returning this expression to its initial value is insufficient. Geometry and clock motion can compensate exactly in a prescribed history. A freely running R177 clock on a genuinely expanding background rules out that compensation. In §6 an exact expanding classical background gives **less** excitation for a coupled field than for a free one, with disjoint analytic bounds throughout a finite band.

We first use a quadratic quantum field on a classical background. In §7 a separate finite semiclassical model gives a signal in the metric and clock with an independently calibrated clock charge. Its zero-point convention and finite mode set matter. The calculation gives no automatic access to the field for an observer restricted to the original clock and metric.

## 1. The mode that the clock changes

Take flat spatial sections in $d\ell^2=-dt^2+a(t)^2d\mathbf x^2$, with tensor speed and $\hbar$ set to one. Let $p=\dot T>0$. The R177 matter Lagrangian per invariant volume is

$$
 -1-\tfrac12 g^{-1}(dT,dT)-\tfrac12\sum_i g^{-1}(dU_i,dU_i)
      +\tfrac12 Z^T B Z,\qquad Z_i=g^{-1}(dT,dU_i).
$$

Expand around constant $U_i$. Metric and clock perturbations have no quadratic mixing with the hidden modes at this background. Diagonalize the fixed real positive semidefinite matrix $B$ by a constant orthogonal transformation. For one real eigenchannel with eigenvalue $b$, put $K=1+b p^2$. The quadratic action for a real Fourier oscillator of positive comoving wave number $k$ is

```math
 S_k=\tfrac12\int dt\,\left(a^3K\dot U_k^2-a k^2 U_k^2\right)
    =\tfrac12\int ds\, z^2\left((U_k')^2-k^2U_k^2\right),
 \qquad ds=\frac{dt}{a\sqrt K},\quad z=a K^{1/4}.
 \tag{2}
```

Each channel uses its own propagation time $s$. Primes refer to this time. The instantaneous proper frequency is $k/(a\sqrt K)$. The canonical momentum $\Pi=z^2 U_k'=a^3K\dot U_k$ is unchanged by the time substitution. With $v=zU_k$, $P=\Pi/z$ and $w=(\log z)'$, Hamilton's equations are

$$
 v'=P+wv,\qquad P'=-k^2v-wP,\qquad
 -v''+(w'+w^2)v=k^2v .
 \tag{3}
$$

The last equation can be interpreted through the first two if $w'$ is a distribution. At a fixed instant the oscillator energy in propagation time is $(P^2+k^2v^2)/2$. The extra term from a time-dependent canonical transformation belongs in the **evolution**. We specify the vacuum and readout with the original $U_k,\Pi$ Hamiltonian, hence with this instantaneous quadratic form.

For a complex solution define $`a_\pm=\sqrt{k/2}\,v\pm iP/\sqrt{2k}`$ and $\alpha=e^{iks} a_+$, $\beta=e^{-iks}a_-$. Then

```math
 \alpha'=w e^{2iks}\beta,\qquad
 \beta'=w e^{-2iks}\alpha,\qquad
 (\alpha,\beta)_{\rm in}=(1,0).
 \tag{4}
```

Real $w$ gives $|\alpha|^2-|\beta|^2=1$. Below $\alpha(k),\beta(k)$ denote the final values. With the input oscillator in its ground state the mean output occupation is $n(k)=|\beta(k)|^2$, by applying the linear transformation of annihilation and creation operators to that state. For a real spatial field the opposite momenta are paired. The same transfer coefficients follow from driving two independent classical quadratures.

**Two meanings of in and out.**

* For scattering, take $s$ on the real line with asymptotically stationary oscillator data. Assume real $w\in L^1\cap L^2$ and positive $z$ with $\log z$ locally absolutely continuous. The two finite positive limits of $z$ may agree. Fixed positive limits of $a,K$ additionally allow ordinary stationary proper-time frequencies at the ends.
* For a finite experiment, prepare the instantaneous $U_k,\Pi$ ground state at the first time and compare to the corresponding instantaneous basis at the last time. Extend $w$ by zero outside the interval to calculate (4). This just freezes $z$ at each endpoint for the comparison. No static extension of the actual spacetime or clock solution is required. This prescription is basis dependent and will be used with a finite regulator.

The homogeneous $k=0$ degree of freedom is a free coordinate without a normalizable oscillator ground state. All zero-frequency values below are limits from $k>0$.

## 2. A continuum identity and exact transparency

For the stated $L^1\cap L^2$ class one has

```math
 \boxed{\mathcal I_b:=\int_0^\infty \log(1+n(k))\,dk
   =\frac{\pi}{2}\int_{\mathbb R} w(s)^2\,ds.}
 \tag{5}
```

This is a scattering trace identity. For smooth decaying data with integrable potential $V=w'+w^2$, the Schrödinger operator in (3) factors as $`(\partial_s-w)^*(\partial_s-w)`$, excluding negative eigenvalues. The reflection probability is $|\beta/\alpha|^2=n/(1+n)$. The ordinary first trace formula then gives (5) when the endpoint term from $w'$ vanishes. See [Hryniv and Mykytyuk, equation (1.1) and Theorem 1.1](https://arxiv.org/pdf/2006.12206#page=2). The corresponding first-order scattering theory for potentials of this form is developed by [Frayer, Hryniv, Mykytyuk and Perry](https://arxiv.org/abs/0910.0636). A related treatment of regular cosmological scattering and the role of phase appears in [Schmidt and Floerchinger](https://arxiv.org/abs/2611.13871).

Here is a direct proof for (4), including abrupt **endpoints of the comparison** for which $w'$ can carry atoms.

1. Iterate the integral equation in (4) in time order $`s_1<\cdots<s_m`$. Terms of order $m$ on the real axis have absolute bound $M^m/m!$, where $M=\int|w|$. Even orders contribute to $\alpha$ and odd orders to $\beta$. In particular $|\beta|\le\sinh M$. The even terms contain $\exp(2ik t)$ with $t=(s_2-s_1)+\cdots+(s_{2j}-s_{2j-1})\ge0$. Integrating along this nonzero linear coordinate produces an $L^1$ density in $t$ for each term by Fubini. Their sum is still in $L^1$. Thus $\alpha-1$ is a Fourier–Laplace transform supported on $t\ge0$ in the integration variable. It extends continuously to the closed upper half-plane, analytically in the interior, tending uniformly to zero at infinity there. For the last assertion approximate the density in $L^1$ by smooth compactly supported functions and integrate by parts.
2. For smooth compactly supported $w$, a zero of $\alpha$ with $`\mathrm{Im}\,k>0`$ would give a nonzero solution decaying at both ends in (3), initially proportional to $e^{-iks}$ and finally to $e^{iks}$. Integration by parts gives $`k^2\|v\|_2^2=\|v'-wv\|_2^2`$. Such $k$ is impossible. For general $w$ take smooth compactly supported approximants converging in $L^1\cap L^2$. The even series converges uniformly on the upper half-plane under this approximation. Indeed varying one factor at a time bounds the difference by the $L^1$ error times an exponential of the two $L^1$ norms. Hurwitz's theorem preserves absence of zeros since the limit tends to one at infinity. On the real axis $|\alpha|\ge1$.
3. Consequently $\log|\alpha|$ is bounded and harmonic in the upper half-plane and continuous up to its boundary including infinity. The mean value formula on the disk mapped by $\zeta\mapsto i\lambda(1+\zeta)/(1-\zeta)$, $\lambda>0$, gives

```math
 \lambda\log|\alpha(i\lambda)|
 =\frac1\pi\int_{\mathbb R}\frac{\lambda^2}{\lambda^2+k^2}
           \log|\alpha(k)|\,dk .
```

4. The second-order term of $\alpha(i\lambda)-1$ is

```math
 \int_0^\infty e^{-2\lambda t}\left(\int w(s+t)w(s)\,ds\right)dt
 =\frac{\|w\|_2^2+o(1)}{2\lambda}
```

by translation continuity in $L^2$. The absolute contribution of order $2j$ is bounded by $`(\|w\|_2^2/(2\lambda))^j/j!`$. Drop the disjoint-pair restriction on the ordered pairs, symmetrize their ordering and use Cauchy–Schwarz for each pair. Thus orders four and above contribute $O(\lambda^{-2})$. The left side in step 3 tends to $`\|w\|_2^2/2`$. Monotone convergence on the right and the evenness of $\log|\alpha|=\frac12\log(1+n)$ prove (5).

The integrand and the right side are nonnegative. Vanishing of the entire mixing spectrum, or even almost everywhere, forces $w=0$ almost everywhere. Absolute continuity then gives constant $z$. Conversely constant $z$ makes (4) diagonal in the original rotating frame with $\beta=0$. This proves (1). For a compact interval, the odd series is entire in $k$ by the support argument of §4. Exact transparency on any open band then forces it at all wave numbers. Individual zeros are possible. Analytic continuation from noisy observations is not used as an experimental protocol.

**Consequences.** For $b=0$ this minimally coupled massless field already mixes on any nonconstant scale-factor history in the stated class. The effect alone cannot identify a clock coupling. For one $b>0$, prescribing $a=z_0(1+bp^2)^{-1/4}$ cancels it exactly. This construction may require external control. For two distinct eigenvalues, simultaneous transparency makes both $a^4$ and $a^4p^2$ constant by subtraction in (1). With $p>0$ both geometry and clock rate must be stationary. These are assertions about mixing. Even when there is none, propagation phases can differ.

## 3. What the free clock and the expanding universe permit

Writing $H=\dot a/a$, (5) reads

```math
 \mathcal I_b=\frac{\pi}{2}\int dt\,a\sqrt K
      \left(H+\frac{b p\dot p}{2K}\right)^2.
 \tag{6}
```

The two contributions interfere. Subtracting a free-field occupation mode by mode does not in general produce a positive excess. The same formula applies to a finite interval with its specified instantaneous comparison.

On the quiet R177 background, the unsourced clock equation gives $a^3p=P_T>0$. Hence $z^4=a^4+bP_T^2/a^2$. No continuous nonconstant $a$ keeps this expression fixed, since each positive level set in $a$ is finite. With $u=bp^2$ the trace becomes

```math
 \mathcal I_b=\frac{\pi}{2}\int dt\,a H^2 R(u),\qquad
 R(u)=\frac{(2-u)^2}{4(1+u)^{3/2}},\qquad
 R'(u)=\frac{(u-2)(u+10)}{8(1+u)^{5/2}} .
```

The free channel has $R(0)=1$. For a fixed nonstatic history in a range where $bp^2<2$ throughout, increasing $b$ strictly **reduces** this trace. It can increase it at larger couplings. The instantaneous zero of the integrand at $bp^2=2$ is compatible with nonzero total mixing.

With just the R177 constant term and clock, the positive Einstein branch has the flat Friedmann constraint $H^2=H_\Lambda^2(1+p^2/2)$ in units where the constant energy density is one and $H_\Lambda^2=8\pi G_{\rm N}/3$. There is no asymptotically static return for this isolated expanding solution. A prescribed pulse with equal static exteriors must be interpreted separately. The finite-time comparison below can be made on the actual classical solution.

A further diagnostic comes from (4) at zero frequency. The same matrix generates all steps there, giving

$$
 \beta(0)=\sinh\log\frac{z_f}{z_i},\qquad
 \frac{z_f^4}{z_i^4}
 =\frac{a_f^4+b P_T^2/a_f^2}{a_i^4+b P_T^2/a_i^2}.
 \tag{7}
$$

For $a_f>a_i$ this ratio is strictly decreasing in $b$. A calibrated **signed** soft transfer therefore determines $b$ if $P_T,a_i,a_f$ are known. Occupation alone loses the sign and can confuse two couplings. A phase convention and independent access to the oscillator normalization are required. The relation gives no independent way to measure a field that the apparatus cannot address.

## 4. From the continuum to finitely many modes

Assume now $w$ is supported in a propagation-time interval of length $L$ centered at zero. Translating the origin changes only a phase in $\beta$. The odd-order terms of (4) contain $e^{-2ik t}$ with

$$
 t=s_1-s_2+s_3-\cdots+s_{2j+1}\ \in [-L/2,L/2].
$$

Indeed $t$ is $s_1$ plus nonnegative gaps, and also $s_{2j+1}$ minus nonnegative gaps. The same Fubini argument as in §2 gives a real density $f$ supported on that interval with

```math
 \beta(k)=\int f(t)e^{-2ikt}dt,\quad \|f\|_1\le\sinh M,\quad
 |\beta(k)-\beta(0)|\le kL\sinh M\quad(k\ge0).
 \tag{8}
```

The real-part error is bounded by $(kL)^2\sinh M/2$. In particular an exactly matched pair of endpoints has $n(k)=O(k^2)$ in the infrared. The full trace can nevertheless be positive.

Equation (5) and $n\le\sinh^2 M$ imply $`\int n\,dk<\infty`$, since $\log(1+n)\ge n/(1+n)$. Thus $f$ is also square-integrable by Plancherel. For a spacing $`0<h\le\pi/L`$ extend $f$ by zero to an interval of length $\pi/h$. Fourier-series Parseval there and line Plancherel give the exact sample identity

```math
 \int_0^\infty n(k)\,dk
 =h\left(\tfrac12 n(0)+\sum_{j=1}^\infty n(jh)\right).
 \tag{9}
```

Here the zero-frequency term is a mathematical endpoint correction. A periodic comoving box of side $2\pi/h$ has this ladder on one axis. The left side is a one-dimensional spectral integral without a three-dimensional density-of-states weight.

**A finite witness with a known variation bound.** Suppose $w$ extended by zero has bounded variation. Set $A=\mathrm{Var}(w)+\int w^2ds$, including any endpoint jumps. At every $k>0$,

```math
 |\beta(k)|\le \sinh\!\left(\frac{A}{2k}\right).
 \tag{10}
```

For smooth compact $w$, resolve (3) into free waves using $v,v'$ instead of $v,P$. Their coefficients have the same initial and final values since $w$ vanishes outside. Variation of parameters gives diagonal entries of the generator purely imaginary and off-diagonal magnitudes $|V|/(2k)$, $V=w'+w^2$. Thus the upper derivative of the reflected magnitude is at most $|V|\sqrt{1+|\beta_{\rm free}|^2}/(2k)$ at each step, where $\beta_{\rm free}$ here denotes this evolving free-wave coefficient. Integrate the derivative of its inverse hyperbolic sine. Mollification proves (10) for compact bounded-variation $w$, since the total variation and squared norm cannot increase and (4) is continuous in $L^1$.

Let $N\ge1$, $x=A/(2(N+1)h)$ and $D_N=A^2(\sinh x/x)^2/(4Nh)$ with the continuous value at $x=0$. By (10), monotonicity of $\sinh x/x$ and $\sum_{j>N}j^{-2}\le1/N$, the omitted sample tail in (9) is at most $D_N$. Since $\log(1+n)\le n$,

$$
 \boxed{\max_{1\le j\le N} n(jh)\ge
    \frac{\mathcal I_b-\tfrac h2 n(0)-D_N}{Nh}.}
 \tag{11}
$$

For equal $z$ endpoints with nonconstant history the numerator is positive for sufficiently large finite $N$. For unequal endpoints one may first reduce $h$. A fixed instrument cutoff or a finite box may prevent this choice. Applying (11) requires the specified mode law or a defensible bound on its continuation. It does not warrant extrapolating measured low-frequency data to unknown ultraviolet dynamics.

**Example with a fixed scale factor.** Prescribe $a=1$, $b=1$ and $w(s)=\sin(2\pi s)$ on $`0<s<1`$, zero outside. Choose $z_i=2^{1/4}$, $z=z_i\exp((1-\cos(2\pi s))/(2\pi))$ inside, $p=\sqrt{z^4-1}$ and $dt=z^2ds$. The clock rate returns to its original value. This is a driven comparison, with no Einstein or clock source supplied for this history. The uncoupled channel has exactly zero mixing. The coupled channel has $L=1$, $\mathcal I_1=\pi/4$, $A=9/2$. With $h=\pi$ and $N=4$, (11) forces at least one of four occupations above $0.0302$. The [mode replay](expansion.txt) finds $n(\pi)\simeq0.27587$.

## 5. Regulator, energy and observable meaning

In a periodic comoving box omit the homogeneous mode and keep $`0<k\le k_{\max}`$. Equivalently use a specified detector band within that regulator. For an effective theory with a local spatial momentum cutoff $\Lambda$, require $k_{\max}/a(t)<\Lambda$ throughout and check any additional proper-frequency and background-variation limits separately. These truncations leave the retained decoupled equations unchanged at quadratic order. They need not do so in an interacting quantum theory.

In the large-box integral, the final oscillator number per physical volume and the excess of the specified quadratic Hamiltonian per physical volume are

```math
 \mathcal N=\frac{1}{2\pi^2a_f^3}\int_0^{k_{\max}}k^2 n(k)\,dk,\qquad
 \mathcal E=\frac{1}{2\pi^2a_f^4\sqrt{K_f}}\int_0^{k_{\max}}k^3 n(k)\,dk .
```

The excess is above the final oscillator ground energy in that prescription. Neither quantity equals the trace in (5). Computing the full gravitational source would require a state, renormalized stress, and treatment of the clock response. For example at fixed $p$, variation of the original action with respect to the lapse gives an extra temporal contribution $(1+3bp^2)\dot U^2/2$ in the matter energy density, while the fixed-background hidden oscillator gives $(1+bp^2)\dot U^2/2$. The clock momentum density per volume is $p(1+b\dot U^2)$ for this one homogeneous clock with one perturbed eigenfield. Holding that momentum fixed instead changes $p$ at quadratic order.

**Why the regulator matters.** Finite trace does not imply finite number or energy after removing the cutoff. In the finite-time prescription, if $w$ is smooth inside and has nonzero one-sided endpoint values $w_i,w_f$, the usual bounded-derivative case gives

$$
 \beta(k)=\frac{w_i e^{-2ik s_i}-w_f e^{-2ik s_f}}{2ik}+O(k^{-2}).
$$

For example, piecewise $C^2$ on the closed interval with no interior jumps of $w$ suffices. The first term comes from the two endpoint atoms of $V=dw+w^2 ds$ after zero extension. To see the remainder, let $m$ be the incoming solution of (3) divided by its incident wave $e^{-iks}$. Then

```math
 m(s)=1+\int_{-\infty}^s\frac{e^{2ik(s-t)}-1}{2ik}m(t)\,V(dt),\qquad
 \beta(k)=\frac1{2ik}\int e^{-2ikt}m(t)\,V(dt).
 \tag{12}
```

The first equation gives $m=1+O(1/k)$ uniformly for finite total variation of $V$. The regular part of $V$ here is piecewise smooth, so its Fourier integral is $O(1/k)$. The endpoint tail generically makes both three-dimensional integrals diverge as the cutoff is removed. The vacuum prescription is part of the experiment. Related issues with instantaneous Hamiltonian diagonalization in an expanding universe are discussed by [Handley, Lasenby and Hobson](https://arxiv.org/pdf/1607.04148#page=3).

For a smooth compact comparison with $V,V',V''$ integrable and no atoms, (12) gives $m'=O(1)$ first by direct differentiation. Integration by parts once in $`m'=\int_{-\infty}^s e^{2ik(s-t)}V(t)m(t)\,dt`$ then gives $m'=O(1/k)$. The equation $m''=2ikm'+Vm$ gives $m''=O(1)$. Two integrations by parts in the final integral of (12) now give $\beta=O(k^{-3})$. Both integrals converge for this preparation. This statement concerns excitations and leaves the vacuum stress problem intact.

An arbitrarily nonconstant history need not give a practically detectable minimum signal. Stretching a prescribed pulse by $w_\lambda(s)=w(s/\lambda)/\lambda$ gives $n_\lambda(k)=n(\lambda k)$ and $\mathcal I_\lambda=\mathcal I/\lambda$. Each fixed positive mode then tends to zero occupation as $\lambda$ grows by (8) and the Riemann–Lebesgue lemma.

## 6. A finite separation on an expanding Einstein background

Choose $H_\Lambda=1$, $P_T=1$ and the expanding interval $1\le a\le2$. Here $p=a^{-3}$, $H=\sqrt{1+1/(2a^6)}$, and

$$
 z_b^4=a^4+b/a^2,\qquad \frac{ds}{da}=\frac{1}{H z_b^2}.
$$

This is a solution of the classical visible equations without external forcing. Compare the eigenvalues $b=0$ and $b=20$ with the same visible geometry and clock. In the coupled case $z_i^4=z_f^4=21$, while $z^4$ has a strict interior minimum $3\cdot10^{2/3}$ at $a=10^{1/6}$. The soft occupation vanishes by (7). The two clocks at the endpoints have **different** rates. It is the oscillator width parameter $z$ that matches.

We prove a bound that uses just the finite interval. Center its propagation-time coordinate as in §4. Put $\lambda(s)=\log(z/z_i)$ and, for the coupled case, define

```math
 D=-\int_{s_i}^{s_f}\sinh(2\lambda(s))\,ds>0 .
```

First $\beta'(0)=-iD$ where this derivative is in wave number. Indeed the unrotated column $(a_+,a_-)^T$ evolves by the matrix $w X-ik Z$ with $X$ exchanging its two entries and $Z=\mathrm{diag}(1,-1)$. At $k=0$ its transfer up to $s$ is $\exp(\lambda X)$, and its final transfer is identity because $\lambda(s_f)=0$. Differentiating the transfer in $k$ inserts $-iZ$ conjugated by those exponentials. The lower left entry of $e^{-\lambda X}(-iZ)e^{\lambda X}$ is $i\sinh(2\lambda)$. The endpoint phases in (4) cancel in the lower left entry with the centered convention.

From the real supported density in (8), $|\sin x-x|\le|x|^3/6$ gives

```math
 |\beta(k)|\ge |\mathrm{Im}\,\beta(k)|\ge
             kD-(kL)^3\sinh M/6 .
 \tag{13}
```

Both channels have $L<1/2$, since $H>1$ and $z^2\ge a^2$. In the coupled case
$M=\frac12\log(21/(3\cdot10^{2/3}))$, so $\sinh M<1/4$ using $3\cdot10^{2/3}>27/2$. On $5/4\le a\le7/4$, $z^4<16$ by checking the endpoints on either side of its single minimum. There

```math
 -\sinh(2\lambda)=\frac{21-z^4}{2\sqrt{21}\,z^2}>\frac18,\qquad
 \frac{ds}{da}\ge\frac1{\sqrt{(3/2)21}}>\frac16 .
```

Thus $D>1/96$. In the free channel $M=\log2$ and $\beta(0)=3/4$. Applying (8) and (13) yields a strict comparison throughout $1/2\le k\le1$,

$$
 \boxed{
 0<\frac{k}{96}-\frac{k^3}{192}
 <|\beta_{20}(k)|<\frac18,\qquad
 |\beta_{0}(k)|>\frac38 .}
 \tag{14}
$$

At $k=1$ this proves $`1/36864<n_{20}<1/64`$ while $n_0>9/64$. The distinction survives any positive average over this band with the same normalized weights. A periodic box of comoving side $4\pi$ includes both axial endpoints. The proof needs no continuation of the physical law above the retained wave numbers.

| Comoving $k$ | Free $n_0$ | Coupled $n_{20}$ |
|---:|---:|---:|
| 0.50 | 0.552369 | 0.000278 |
| 0.75 | 0.539912 | 0.000622 |
| 1.00 | 0.522854 | 0.001101 |

These are [calculated values](expansion.txt), with no fit to observations. In each case we specify the input vacuum and the final oscillator observable **for that law**. This comparison could also use separately calibrated eigenchannels on the same background. It does not equate different ground states to a single unknown incident state. An actual test would need the state preparation, normalization, sensitivity and finite volume that (14) assumes. A physical effective theory would have to admit the chosen dimensionless coupling and band. We have supplied no microscopic cutoff.

## 7. A conditional signal in the metric and clock

We can take one more step by **adding** a finite homogeneous semiclassical model. Keep the periodic box of side $4\pi$ and exactly the nonzero comoving momenta $k\le1$. The four shells at $k=\sqrt{j}/2$, $j=1,2,3,4$, have multiplicities $6,12,8,6$. Take one eigenfield and one oscillator per real degree of freedom. Include its zero-point energy. Do not add unknown finite counterterms. Keep the bare constant term fixed in both models. These choices define the regulator and the comparison.

Evolve the classical background by the lapse and clock equations with the hidden quadratic observables replaced by their spatially averaged quantum expectations. Multiply the expectations by a small positive bookkeeping weight $\epsilon$ in the background equations, holding the mode equations fixed. Equivalently the hidden covariance has that common scale relative to the classical source. Write $D_t=\langle\dot U^2\rangle$, $D_x=\langle|\nabla U|^2/a^2\rangle$ before weighting. The clock momentum per physical volume $q$ satisfies $a^3q=1$ for unit conserved comoving charge. The two equations from the original action are

$$
 q=p(1+\epsilon bD_t),\qquad
 \rho:=\frac{3H^2}{8\pi G_{\rm N}}
 =1+\frac{p^2}{2}+\frac{\epsilon}{2}\left((1+3bp^2)D_t+D_x\right).
$$

The following combination cancels the additional velocity contribution to the stress using the clock charge itself, leaving the instantaneous oscillator energy. Let $V_c=(4\pi)^3$.

$$
 X=\rho-1+\frac{p^2}{2}-p q
  =\frac{\epsilon}{2}(K D_t+D_x)
  =\frac{\epsilon}{V_c a^4\sqrt K}\sum_{\mathbf k} k\left(n_{\mathbf k}+\tfrac12\right).
 \tag{15}
$$

The last equality follows by diagonalizing the instantaneous Hamiltonian of (2). It holds even with anomalous correlations in a squeezed state. Use the same clock charge, endpoint scale factors and initial ground-state rule in the two candidate laws. Define $\bar n_f=\sum k n_{\mathbf k,f}/\sum k$. Then the ratio read from metric, clock speed and calibrated charge obeys

$$
 \mathcal R=\frac{a_f^4 X_f}{a_i^4 X_i}
 =\sqrt{\frac{K_i}{K_f}}\left(1+2\bar n_f\right).
 \tag{16}
$$

The left side has no $b$ input. The right side separates the changing frequency scale, which affects the ground energy, from the additional occupation. The ratio is defined for $\epsilon>0$ only. Its small-weight limits are separated,

$$
 \lim_{\epsilon\downarrow0}\mathcal R_0\le17/8,\qquad
 4<\lim_{\epsilon\downarrow0}\mathcal R_{20}<33/8 .
$$

Indeed $\sinh(\log2)=3/4$ bounds the free amplitude from above, (14) bounds the coupled occupation and $\sqrt{21/(21/16)}=4$. The limits use smooth dependence on the weight. In canonical mode variables $D_t$ is the averaged momentum variance divided by $a^6K^2$. Thus the clock equation solves smoothly for $p$ near $\epsilon=0$ by its unit derivative there, including for the initial variance fixed by the ground-state rule. The positive Friedmann root stays regular. The finite mode system in scale-factor time then has smooth coefficients on a neighborhood of the compact unperturbed trajectory. Continuous dependence gives existence over $1\le a\le2$ and convergence of its modes for all sufficiently small positive weights. The strict separation therefore persists for small positive weights.

| Coupling | Limiting ratio | Ratio at $\epsilon=0.01$ |
|---:|---:|---:|
| 0 | 2.07203950 | 2.07204057 |
| 20 | 4.00585748 | 4.00585886 |

For sufficiently small positive weights a decision threshold of three still separates the two cases if **each measured product** $a^4X$ has at most ten percent relative error. The extreme limiting bounds are $(17/8)(11/9)<3$ and $4(9/11)>3$. A ten percent error on each raw input to the subtraction in (15) would not suffice.

The [numerical check](expansion.txt) evolves all four shells together with their background, checks (15)–(16) at positive weight, and compares two step sizes. The larger part of the difference in (16) comes from the ground frequency scale. This is **not** a particle-count-only signature. Moreover $X$ is of order $\epsilon$ and is formed by subtracting much larger quantities. A finite limiting ratio does not remove the need for precision. Access to the clock speed and the conserved charge with the required calibration, the assumed state and the absence of additional matter are real inputs. The homogeneous finite prescription omits fluctuations of stress, spatial back reaction and the ultraviolet limit. Its zero-point prescription cannot simply be carried into a renormalized continuum theory.

## 8. What the calculation can and cannot settle

A measurement at one wave number is enough to distinguish these two idealized preparations if the occupation uncertainty is small compared with the gap in (14). Two independent phase-sensitive classical input quadratures also determine the transfer of a mode, with the same linear dynamics. Analog systems have been used to test cosmological scattering experimentally. [Sparn and collaborators](https://arxiv.org/abs/2412.18889) study a condensate with a different physical realization. That experiment supplies no evidence for the extra fields postulated here.

The result removes an ambiguity about the mathematics of a vacuum comparison. An initially unexcited quantum oscillator can develop a signal even while its field expectation stays zero. The constant classical solution remains exact. The extra inference that this signal must reach an observer built only from the visible fields would require a calculation of a visible observable, including the quantum state, the renormalization prescription, back reaction, the clock and the detector. Nor does a measured power at one mode determine an arbitrary hidden field count, input state or history.

**Replay.** Run `python expansion.py` with standard Python 3 and assertions enabled. The expanding case integrates the first-order oscillator and independently the original field and momentum in scale-factor time. It checks the Wronskian, step doubling, soft derivative and band inequalities. The prescribed pulse uses exponentials of piecewise constant generators and compares a truncated frequency integral with the analytic trace and sample identities. The finite sums differ slightly because of propagation and quadrature error and the omitted tails. These numerical checks do not certify the written continuum proof.

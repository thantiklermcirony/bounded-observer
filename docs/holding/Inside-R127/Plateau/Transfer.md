[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Plateau/Transfer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# From the matter law to a standing wave

**Daniel John Murray · R127 · 25 December 2026**

[Residence theorem](README.md) · [Arithmetic](../../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.py) · [Numerical controls](../../../../papers/records-2026-12-25/Inside-R127/Plateau/gates.py) · [Clock cost](Cost.md)

## 1. What is put in

Use a single spatially flat homogeneous Einstein cell with gravitational coupling $\kappa=3/P$, a conserved density $\nu=a^{-3}$ and a radiation time standard. Its canonical pair is $T,q$, with proper energy $(P+q)/a$. The remaining material energy is $P(G-I)/a$. The proper lapse constraint is $-\kappa p_a^2/(12a)+(PG+q)/a=0$. Multiply by $a>0$ and quantize with measure $da$, $q=-i\partial_T$ and Dirichlet kinetic term. This gives $i\partial_T\psi=H\psi$ for the operator of the [main proof](README.md). The prescribed $G$ uses only the scale inferred from density. No time-dependent command is sent. The two walls, form of gravity, matter content, tunable controls, clock spectrum, quantum rules and initial preparation are inputs. In particular the wall at $L$ is a model boundary. No observation of a cosmic wall is implied.

The constitutive checks use $G=2(I+z)$, $g=1+z+q/(2P)$ on each eigenline, and derivatives denoted by dots with respect to $\log a$. At fixed internal coordinates
$$
 \rho=(PG+q)/a^4,\qquad p=(PG+q-aPG')/(3a^4),\qquad
 dp/d\rho=(4g-5\dot g+\ddot g)/(3(4g-\dot g)).
$$
The bounds below and $a\le121$ on the support yield $g>|\dot g|$, $4g>5|\dot g|+|\ddot g|$, $8g>2|\dot g|+|\ddot g|$. Beyond it the law is radiation. This proves decreasing density, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ on the prescribed lines. Spatial stability and a microscopic realization remain open.

## 2. The fixed schedule

The sixteen signs $Z_i$ take value $+1$ for a zero. The conserved source is $M=\sum Z_i/16=j/8$. The meter levels $\ell=-8,\dots,8$ are a cyclic basis modulo 17. Define $F_{\ell r}=e^{2\pi i\ell r/17}/\sqrt{17}$ and let $S$ transpose the memory blank with the value $m$ conditional on the meter being $m$. Other symbols are fixed. Put $D=I+(i-1)|e\rangle\langle e|$ for the initial joint meter and memory direction $e$. Neither the phase tag nor the memory transposition is supplied with the unknown source count.

| Scale | Intended action |
|---|---|
|2 to 2.5|Ready phase $D$ with generator $-\pi|e\rangle\langle e|/2$|
|2.5 to 3|Positive Fourier transform $F$ on the meter|
|4 to 34 and 34 to 64|Opposite source and meter loads, added in the same two intervals|
|64 to 66|Meter calibration $\exp(i\Phi(y))$|
|66 to 68|Separate inverse transform $F^\dagger$|
|$c-1$ to $c+1$|Write by $S$ with generator $\pi(I-S)/2$|
|Everywhere else|Free propagation|

Take $b(t)=64t^3(1-t)^3$ on the unit interval and zero elsewhere. Ordinary gates use $z=f K/(\sqrt2 P)$ with $f(a)=35 b((a-l)/w)/(16w)$ on width $w\ge1/2$ from $l$. This profile integrates to one. Use a **real symmetric** logarithm $K$ with $\exp(-iK)$ equal to the intended unitary and $`\|K\|\le\pi`$. For either Fourier transform its real and imaginary parts are commuting real symmetric matrices by symmetry and unitarity, hence admit a common real orthogonal eigenbasis. This is why the calibration and inverse transform are separate. The idle memory is an identity factor unless explicitly addressed.

On the two long intervals use $h$ equal to $b((a-4)/30)$ followed by $-b((a-34)/30)$, with
$$
 z=h(x+y),\quad x=\epsilon j/8,\quad y=\lambda\ell,\quad
 \epsilon=P^{-1/2},\quad J_2=\int h^2 da=20480/1001,\quad
 \lambda=\frac{16\pi\sqrt2}{17P\epsilon J_2}.
$$
Each is shorthand for the corresponding diagonal operator. No direct product of bank and meter observables appears in $G$. Define $\delta=\epsilon+8\lambda<2.52\times10^{-6}u$ and $`g_*=35\pi/(8\sqrt2P)`$ for the ordinary gate peak. The first two ordinary derivatives in $a$ of $z$ are bounded by $12\delta/30,120\delta/900$ for the echo and $`24g_*,480g_*`$ for the short gates by differentiating the bump.

## 3. Forward action

Write $m_0=1+q/(2P)$, $m=1-\delta-Q/(2P)$ and $k=2P\sqrt{2(m_0+z)}$. Its free value is $k_0$. Let $U_a$ solve $U'=-i(k-k_0 I)U$, starting at identity. At $q=0$ the linear ordinary action is $fK$. The integrated remainder per gate is at most $`\pi g_*/[4(1-g_*)^2]`$ by Taylor's theorem and $`\int\|z\|\le\pi/(\sqrt2P)`$. This also covers any fraction of the last gate.

Define $`\Phi(v)=2P\sqrt2\int_4^{64}(\sqrt{1+h v}-1)\,da`$. Its second derivative is $-P\int h^2(1+h v)^{-3/2}da/\sqrt2$. The mixed difference is $xy$ times the average of this derivative over $v=rx+ty$, with $r,t$ independently uniform on $[0,1]$. Opposite lobes cancel the linear correction in $hv$. Bounding the second derivative of $(1+x)^{-3/2}$ yields
$$
 |\Phi(x+y)-\Phi(x)-\Phi(y)+2\pi j\ell/17|
 \le (128\pi/17)(15/8)\delta^2/(1-\delta)^4 .
$$
After calibration the leading phase is $e^{-i\Phi(x)}e^{2\pi i j\ell/17}$. Conjugation by the two transforms shifts **every** meter input by $j$ modulo 17, by the finite geometric sum. Thus the final comparison is $e^{i\gamma}R_jD$ where $\gamma=-\Phi(x)$ and $R_j=S(A_j\otimes I)$ for the real cyclic addition $A_j$.

In the trigger interval put $B(a)=\int_{c-1}^a f(t)dt$. Replace $S$ by $\exp[-i\pi B(a)(I-S)/2]$. On $e$ the ideal result is supported only on blank and correct, with blank probability $\cos^2(\pi B/2)$. Since $B(2c-a)=1-B(a)$ the integral of blank probability over this two-unit interval is exactly one. This gives the centre $c$ in the theorem.

For the clock band use $\partial_q(k-k_0)=[(m_0+z)^{-1/2}-m_0^{-1/2}]/\sqrt2$. Integrate the first derivative bound in $z$ over each gate and the second derivative remainder over the **complete pair** of opposite lobes. This cancels their first-order delay. Use up to eight gate allowances. Telescoping ordered unitary factors bounds the additional error by
$$
 \frac{Q}{\sqrt2}\left[\frac{8\pi}{2\sqrt2 P m^2}
       +\frac{3J_2\delta^2}{8m^3}\right].
$$
All three errors together are below $5\times10^{-8}u^2$ by [rational bounds](../../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.txt). This claim holds during the write and after it. It need not hold halfway through the echo.

## 4. Both directions and the full second-order equation

At energy $-q$ the actual equation is $\phi''+k^2\phi=0$. In the fixed real basis of each slot use

```math
 F_\pm=\tfrac12(\sqrt{k/k_0}\,\phi\ \pm i\phi'/\sqrt{k k_0}).
```

Differentiation gives diagonal generators $\mp ik$ and off-diagonal coupling $k'/(2k)$. At the joins $k=k_0I$ so basis changes preserve the pair norm. After removing the two unitary propagators the integrated generator norm is at most

```math
 \eta=\frac{4\delta+16g_*}{4m}.
```

Indeed $|k'/(2k)|=|z'|/[4(m_0+z)]$ and the variation per lobe is twice its peak. Ordered integration bounds the propagator defect by $e^\eta-1\le\eta/(1-\eta)=r<2.6\times10^{-6}u$ on every prefix. This is an application of the two-direction transfer method, related to [Visser's scattering bounds](https://arxiv.org/abs/quant-ph/9901030).

Use the initial pair $(v,-v)$ of norm $\sqrt2$. The uncoupled directions give the wave $y$ in the main proof. Reconstructing their sum costs another factor $\sqrt2$, and $|\sqrt{k_0/k}-1|\le\delta/m$ by the mean value theorem. Thus the error in the physical wave is at most $2[r+(\delta/m)(1+r)]<12\times10^{-6}u$. At a free boundary the normalization factor is exactly one. Finally $`\|U'_a\|/k_0\le \delta/m<3\times10^{-6}u`$. No assumption of zero reflection was used.

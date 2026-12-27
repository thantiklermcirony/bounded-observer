# A fixed clock loses its bias but keeps its frequencies

[Guide](README.md) · [Calculation](fixed.py) · [Output](fixed.txt)

Run one free carrier from a single site, with an equal mixture of its two directions. At tick $t$ measure displacement $X_t$ and the single sign $Y_t=(-1)^{t+X_t}$. Keep every coefficient fixed as $t$ grows. A nonzero coherent return makes this sign asymptotically fair in every fixed velocity interval of positive limiting weight. Yet the exact sequence of mean signs at arbitrarily late ticks still determines all three individual calibration numbers of R267. The information is in oscillations of order $t^{-1/2}$.

## 1 · Joint limit

With forward transform $e^{ikx}$ use the two-direction step

```math
U(k)=\left[\sqrt{1-p}\begin{pmatrix}e^{ik}&0\\0&e^{-ik}\end{pmatrix}
+i\sqrt p\begin{pmatrix}0&e^{i\chi}\\e^{-i\chi}&0\end{pmatrix}\right]
\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad s=\sqrt{1-c^2}.
```

Here $p$ is the one-tick stay probability, $a=c\sqrt{1-p}$ and $d=s\sqrt p\cos\chi$ is the coherent return parameter. Choose its nonnegative sign. Assume $p>0$, $`0<a<1`$, $a+d<1$. The lattice is the integer line. There are no intermediate measurements. Define

$$
h_\pm=\arcsin(a\pm d),\qquad
B=(h_++h_-)/2,\qquad M=(h_+-h_-)/2,\qquad
b=\sin B,\quad z=\cos M.
$$

Thus $`0<b<z\le1`$, $a=bz$ and $d^2=(1-b^2)(1-z^2)$. Write $V_t=X_t/t$.

**Theorem.** The limiting velocity has density

```math
\rho_b(v)=\frac{\sqrt{1-b^2}}{\pi(1-v^2)\sqrt{b^2-v^2}},\qquad |v|<b,
```

zero elsewhere. The joint weak limit has the following conditional probabilities.

| Case | Probability of $Y=-1$ given $V=v$ | Limiting mean sign $\mu$ |
|---|---|---|
| $d>0$ | $1/2$ | $0$ |
| $d=0$ | $p(1-v^2)/(2(1-a^2))$ | $1-p/\sqrt{1-a^2}$ |

At zero return $b=a$. Among the wrong-parity observations alone the limiting velocity then has the arcsine density $1/(\pi\sqrt{a^2-v^2})$. These conditional statements concern the limiting measures. At an individually resolved lattice site parity is predetermined.

## 2 · Pairing the two momentum copies

Let $U_+=U(k)$ and $U_-=-U(k+\pi)$, so only the stay term changes sign. Their eigenvalues are $e^{i\omega_\pm}$ and $-e^{-i\omega_\pm}$, where

$$
\omega_\pm=\arcsin(a\sin k\pm d),\qquad D_\pm=\cos\omega_\pm>0.
$$

Use $\langle\cdot\rangle$ for integration against $dk/(2\pi)$. Put

$$
F=\omega_+-\omega_-,\quad G=\omega_++\omega_- -\pi,\quad
r=\frac{p-\sin^2(F/2)}{D_+D_-},\qquad v(k)=a\cos k/D_+.
$$

Multiplying the position amplitudes by $Y_t$ shifts the Fourier argument by $\pi$ and supplies $(-1)^t$. Consequently the exact mean is

$$
\mu_t=\mathbb E Y_t
=\tfrac12\left\langle\mathrm{Tr}[(U_-^t)^\dagger U_+^t]\right\rangle
=\langle(1-r)\cos(tF)+r\cos(tG)\rangle.
$$

Indeed the squared overlaps of the eigenvectors are $1-r$ for matching bands and $r$ for opposite bands by two-dimensional unitarity. To compute the latter, at tick one the real half-trace is $1-2p$ pointwise since $U_+-U_-$ is $2i\sqrt p$ times a unitary. Thus $p=(1-r)\sin^2(F/2)+r\sin^2(G/2)$, giving the displayed $r$.

For the signed characteristic function $\mathbb E[Y_t e^{i\xi V_t}]$, replace $U_+(k)$ by $U_+(k+\xi/t)$ in the trace. Smooth projectors and Taylor expansion of the phases give

$$
\frac12\sum_{\sigma=\pm1}\left\langle
e^{i\sigma\xi v(k)}\big[(1-r)e^{i\sigma t F}+r e^{i\sigma t G}\big]
\right\rangle +O_\xi(t^{-1}).
$$

For the ordinary characteristic function use $U_+$ in both factors before the shift. The leading term is the same with the bracket replaced by one. The gap gives uniform derivative bounds at these fixed parameters. Section 4 shows that all nonconstant phases here contribute $O_\xi(t^{-1/2})$. For $d>0$ both phases vary. For $d=0$ the first phase is identically zero and $r=p(1-v(k)^2)/(1-a^2)$. These formulas give the signed and unsigned weak limits since the velocities lie in $[-1,1]$ and finite linear combinations of exponentials uniformly approximate continuous tests there. Taking their half-sum and half-difference proves the conditional law.

## 3 · Why only one speed parameter survives

Under uniform momentum the positive and negative bands give the same velocity law by $k\mapsto\pi-k$. On $`-\pi/2<k<\pi/2`$ the velocity is positive. For $u>0$ the inequality $v(k)>u$ is equivalent, with $y=\sin k$, to

$$
a^2(1-u^2)y^2-2adu^2y+(1-d^2)u^2-a^2<0.
$$

For $`0<u<b`$ its roots $`y_-<y_+`$ lie inside $(-1,1)$. Indeed the discriminant is $4a^2(b^2-u^2)(z^2-u^2)$, the roots enter from $\pm1$ at zero and the polynomial is strictly positive at both endpoints for $u>0$. They meet at $b$, beyond which the superlevel sets are empty by nesting. Write $k_\pm=\arcsin y_\pm$. From the root product and the two endpoint values,

$$
y_+y_-=\frac{(1-d^2)u^2-a^2}{a^2(1-u^2)},\qquad
\sqrt{(1-y_+^2)(1-y_-^2)}=\frac{u^2(z^2-b^2)}{a^2(1-u^2)} .
$$

Adding gives $\cos(k_+-k_-)$, so

$$
\cos((k_+-k_-)/2)=\frac{u\sqrt{1-b^2}}{b\sqrt{1-u^2}} .
$$

Differentiating the positive tail probability $(k_+-k_-)/(2\pi)$ yields $\rho_b$. For $d=0$ multiplication by the wrong-parity weight in §1 and integration give the stated bias and conditional arcsine law.

## 4 · The surviving oscillations

For $d>0$ the mean satisfies

$$
\mu_t=\sqrt{\frac{2}{\pi t}}\sum_{j=0}^2 A_j\cos(t\nu_j+\phi_j)+O(t^{-3/2}).
$$

Define $`r_*=(p-1+z^2)/(z^2-b^2)`$ and $C_\pm=\cos h_\pm$. The three rows are

| $j$ | Frequency $\nu_j$ | Phase $\phi_j$ | Curvature magnitude $K_j$ | Amplitude $A_j$ |
|---|---|---|---|---|
| 0 | $2\arcsin d$ | $+\pi/4$ | $2a^2d/(1-d^2)^{3/2}$ | $(1-p)/((1-d^2)\sqrt{K_0})$ |
| 1 | $2M$ | $-\pi/4$ | $a(1/C_+-1/C_-)$ | $`(1-r_*)/\sqrt{K_1}`$ |
| 2 | $\pi-2B$ | $+\pi/4$ | $a(1/C_++1/C_-)$ | $`r_*/\sqrt{K_2}`$ |

For $d=0$ replace the sum by row 2 alone and add the constant $\mu$ from §1. Rows 0 and 1 would be degenerate there.

**Proof.** The derivatives of $F,G$ are $a\cos k(1/D_+\mp1/D_-)$ respectively. For $d>0$ the minima of $F$ at $0,\pi$ give row 0, while the maxima at $\pm\pi/2$ give row 1. The extrema of $G$ at $\pm\pi/2$ give row 2. Differentiating once more gives the curvatures in the table. At $\pi/2$ the value of $G$ is $-\nu_2$ with negative curvature, giving the positive phase shift after taking the cosine. At $-\pi/2$ it is $\nu_2$ modulo $2\pi$ with positive curvature. The overlap $r$ at either endpoint is $`r_*`$ since $C_+C_-=z^2-b^2$. For $d=0$ only $G$ needs this calculation.

For completeness, localize by smooth cutoffs. Where the phase derivative stays nonzero integrate by parts twice. At any listed stationary point $k_0$ use the smooth local coordinate given by the signed square root of twice the absolute phase difference from its value at $k_0$. Its derivative at $k_0$ is $\sqrt{K_j}$. The phase becomes a constant plus $\epsilon y^2/2$, with $\epsilon$ the curvature sign. For a smooth compactly supported amplitude $g$,

```math
\int e^{it\epsilon y^2/2}g(y)\,dy
=\sqrt{2\pi/t}\ e^{i\epsilon\pi/4}\big[g(0)+O(t^{-1})\big].
```

Indeed insert Fourier inversion and a Gaussian factor $e^{-\delta y^2/2}$. Evaluating the Gaussian and sending $\delta$ to zero gives the same prefactor times the inverse transform at zero of $\widehat g(\xi)e^{-i\epsilon\xi^2/(2t)}$. Rapid decay makes the replacement of this multiplier by one cost $O(t^{-1})$. Each row collects two equal contributions with the measure factor $1/(2\pi)$. This also applies to the smooth amplitudes in §2.

## 5 · Recovering the calibration from the late mean alone

For $d>0$ the frequencies satisfy $0<\nu_0<\nu_1<\nu_2<\pi$ by the strict extrema of $F$ and $`b<z`$. The lowest line is always present. Either of the upper lines can vanish, but their weights $`1-r_*,r_*`$ cannot vanish together. For $d=0$ the bias is strictly positive since $p\le1-a^2$ and $a>0$. Row 2 is then present since $p>0$.

Assume exact means at every sufficiently late integer tick with a known tick origin. Subtract their limit $\mu$ and multiply by $\sqrt{\pi t/2}$. The Cesàro average of this sequence times $e^{-it\nu}$ at $0<\nu<\pi$ is $A_j e^{i\phi_j}/2$ at each present frequency and zero elsewhere, by summing geometric series. The decay rate is sharp in mean square. The average of $t(\mu_t-\mu)^2$ tends to $\sum_j A_j^2/\pi>0$ over the present rows.

* For $d=0$, row 2 determines $a=b$. Then $p=(1-\mu)\sqrt{1-a^2}$.
* For $d>0$, row 0 determines $d$. Any remaining line of phase $-\pi/4$ determines $M$, and one of phase $+\pi/4$ determines $B$. Either suffices by $d=\cos B\sin M$. Now $a=\sin B\cos M$ and row 0's amplitude determines $p$.

Thus $c=a/\sqrt{1-p}$ and the individual parameters $(p,c,d)$ are recovered. The orientation needed for some joint experiments remains undetermined. This inversion assumes an infinite sequence of exact means. It gives no stability guarantee for noisy or truncated data, particularly near coalescing frequencies. All expansion constants here may depend on the fixed step.

**Example.** The two settings $(c,p,\chi)=(0.6,0.36,0)$ and $(0.8,0.64,0)$ have the same $a=d=0.48$ and the same $b=0.6$. Their limiting joint velocity and parity laws agree. One lacks row 2, the other lacks row 1. The [replay](fixed.py) compares site propagation, Fourier powers, parity integrals and the leading oscillations through tick 2048. It fits amplitudes at the predicted frequencies, including the missing lines, without attempting blind frequency estimation.

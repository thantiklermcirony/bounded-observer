[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Start.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Starting earlier changes which modes grow

[Chapter guide](README.md) · [The oscillator choice](../Selection/Vacuum.md) · [Exact transfer](../Selection/Attractor.md) · [Rational checks](../../collection/Origin/start.py) · [Output](../../collection/Origin/start.txt)

**Yes, the same ground-state prescription can give net growth.** The [previous failure](../Selection/Vacuum.md) was at a specified start. Move the preparation earlier and a small surviving component has more time to grow. At $1+z=10^7$ the initial rms phase contrast at $k_0\simeq10$ is amplified by a factor between 260 and 273 by today. Starting at $10600$ the same mode retains less than one percent of its initial rms.

**The shape is much harder to change.** For every common start from $10600$ through $50{,}000{,}000$, the power per real harmonic of today's density contrast is proportional to $k_0^4$ within 2.5% over $2\le k_0\le12$. The normalization can vary with the start. In particular, increasing the wavenumber from approximately 2 to 10 multiplies power by between 593 and 657 in the explicit pair below. This is a strongly blue spectrum, meaning that shorter waves carry much more power. These are theoretical tests of one finite-mode preparation.

## 1. Statement and numerical consequences

Retain [Repair](../Return-Field/Repair.md) with $A=0.00080594$, $C=0.00034124$, $m=10^{11}$, $a_0^{-2}=10^{-7}$. Use $y=a_0/a$, start at $y=Y$, and evolve to $y=1$ on the same expanding solution. At that start place each separated phase harmonic in the instantaneous $Q$ oscillator ground state of [Vacuum §§1–3](../Selection/Vacuum.md). Evolve it freely in linear theory. A different start defines a different preparation. The canonical convention, normalization by unit-sphere volume integral, cosmic time and all other inputs are unchanged.

Let $k_0^2=10^{-7} n(n+2)$, $2\le n\le94867$, so $k_0\le30$ in inverse ruler units. Use $\sigma_i,\sigma_o$ for the rms calibrated phase contrast per real harmonic initially and today. Put

```math
 \sigma_*^2=\frac{\hbar m}{\kappa a_0^3 e_o},\qquad
 F_0=\sqrt{\frac{A+C}{C}}Y^{-3/2},\qquad
 G_0=\frac{0.46647\,k_0^2Y^{3/2}}{3m\sqrt C},\qquad
 \mathcal R=\sqrt{F_0^2+G_0^2}.
```

For **every** start $10600\le Y\le10^7$,

```math
 \boxed{\left|\frac{\sigma_o}{\sigma_*\mathcal R}-1\right|<0.015,\qquad
 \left|\frac{\sigma_o}{\sigma_i\mathcal R}-1\right|<0.027.} \tag{1}
```

The first term in $\mathcal R$ comes from decay of the initial potential, the second from its nearly independent surviving quadrature. Dropping either term would lose a part of the band. At earlier starts through $5\cdot10^7$ the amplitude intervals widen as shown in [the output](../../collection/Origin/start.txt). The stronger **shape** test in §6 still applies throughout. For the following rows the first column of bounds guarantees $\sigma_o<\sigma_i$ up to the stated wavenumber. The second guarantees $\sigma_o>\sigma_i$ from that wavenumber through 30.

| Start $Y$ | Net decay through $k_0$ | Net growth from $k_0$ |
|---:|---:|---:|
| 10,600 | 30 | None in this band |
| 100,000 | 19.3 | 19.5 |
| 1,000,000 | 3.43 | 3.46 |
| 10,000,000 | 0.60 | 0.63 |
| 30,000,000 | 0.23 | 0.30 |
| 50,000,000 | 0.11 | 0.23 |

These are sufficient ranges from two-sided envelopes. No exact crossing or monotonicity of the exact discrete transfer is assumed. The inference concerns an rms ratio at two epochs. It does not require that individual realizations increase at every intervening time.

## 2. A background estimate that reaches farther

Let $v=\dot\alpha$, $s=m\sin\alpha$, $\omega=m\cos\alpha$, $J=v^2+s^2=2e$, $j=J/(3Cy^3)$ and $H^2=A+J/3$. Keep $s$ distinct from time. From $\dot H=-v^2$ and $\dot v=-3Hv-\omega s$, the following correction improves on a first-order energy drift estimate. Define

$$
 u=\frac{sv}{\omega},\qquad
 D=1+\frac{3Hsv}{\omega J},\qquad
 B=eD-\frac{3v^4}{8\omega^2}.
$$

Since $\dot u=v^2-s^2-3Hu+u^2$, direct differentiation gives

$$
 \boxed{\dot B+3HB=\frac{H}{\omega^2}
 \left[\left(\frac{27}8-\frac{3u}{4H}\right)v^4+
 \frac32s^2v^2\right].} \tag{2}
$$

The term $-3v^4/(8\omega^2)$ cancels the oscillatory $v^3 s/\omega$ term. The new relative drift per unit log expansion is of order $(H/m)^2$. This correction is valid only away from $\omega=0$.

Here and below each row in [the calculation](../../collection/Origin/start.py) covers a block $Y_l\le Y\le Y_h$. On the interval from today into the past, temporarily suppose $j_-\le j\le j_+$ and choose constants $x,w_-$ with $H/m\le x$, $\omega/m\ge w_->0$ from $A+Cj_+Y_h^3$ and $w_-^2<1-3x^2$. Write $`\eta_*=x/w_-`$, $`D_-=1-3\eta_*/2`$, $`b_-=D_- -9\eta_*^2/4`$. Then $`|u|/H\le3\eta_*/2`$, $`b_-\le B/e\le1+3\eta_*/2`$. The right side of (2) is nonnegative. The integrated log drift of $B/y^3$ is bounded above by

```math
 L_B=\frac{6(27/8+9\eta_*/8)}{b_-w_-^2}
 \frac{18A+C j_+Y_h^3/3}{m^2}.
```

Indeed $v^4+s^2v^2\le J^2$, $J\le3H^2$, and $\log Y<18$. Today $B/e=1-9C/(4m^2)>1-10^{-21}$. Hence

```math
 \frac{(1-10^{-21})(1-L_B)}{1+3\eta_*/2}\le j\le1/b_- .
```

These bounds strictly improve the temporary interval in each row. By continuation no first failure occurs, including a departure from the first well. The widest row gives $`0.85<j<1.15`$, $H/m<0.0701$, $\omega/m>0.9925$ through $5\cdot10^7$. The calculation gives no extension through the potential barrier. The phase angle still rotates since $\omega>3H/2$.

## 3. The direction populated by the state

Use [Vacuum (2)–(3)](../Selection/Vacuum.md). The two initial quadratures $X,Z$ have unit variance and zero symmetrized covariance. Rows acting on $(X,Z)$ therefore have rms equal to their ordinary two-component norm. Use the symbols

$$
 f=v^2/J,\quad g=vs/J,\quad R=J/H^2,\quad b=Rf,\quad
 B_v=\dot v+v^3/H,\quad
 \Omega^2=k^2+m^2-2s^2+2(3-b)v^2+4\omega vs/H,
$$

$$
 \zeta=\frac{v^2\Omega+B_v^2/\Omega}{mJ},\quad
 d_Q=\frac{H_i k_i^2}{mJ_i\zeta_i},\quad
 \Lambda_i=1+\frac A{CY^3 j_i},\qquad k=k_0 y .
$$

Here $\Lambda_i$ is just an expansion ratio. The initial state has

```math
 \frac{\sigma_i^2}{\sigma_*^2}=\frac{\zeta_i}{j_i},\qquad
 P_i/\sigma_{P_i}=X,\qquad
 T_i/\sigma_{P_i}=d_Q(c X+Z),\qquad T=P+W/D. \tag{3}
```

In this paper $c$ is the ratio of the parallel to the perpendicular coefficient. It equals the $c/d$ of Vacuum. Two exact identities control the phase dependence. Put $a=\Omega/m$ only in the following display and the associated bounds.

```math
 \begin{aligned}
 a(\zeta-1)
 &=2g\frac{H\omega}{m^2}(3+b-R)+\frac{(a-1)^2}{2}\\
 &\quad+\frac{(f-1/2)k^2-fs^2+(2f-1)(3-b)v^2+f(3-b)^2H^2}{m^2},\\
 c&=\left.\frac{fH[3(R-1)-2b]+g[k^2-s^2+(3-b)v^2]/\omega}{D\Omega}\right|_i .
 \end{aligned} \tag{4}
```

For the first, expand $B_v=-(3-b)Hv-\omega s$ and use $a=(1+a^2)/2-(a-1)^2/2$. For the second take the scalar product of the $P,T$ oscillator rows in Vacuum and divide by their oriented area. The formulas have no division by the phase speed.

Write $u_i=k_i^2/m^2$. Throughout the calculation choose $a_-,a_+$ by $|\Omega^2/m^2-1|\le u_i+6x+6x^2$. Even the widest row gives $a_->0.73$. At the initial epoch $`2.99<R_i\le3`$ and $1\le\Lambda_i<1+3\cdot10^{-12}$. Thus $2|g|(3+b-R)\le1.96$ using $2|g|f\le0.65$, and $|f[3(R-1)-2b]|\le1.51$ by maximizing the quadratic. The three terms involving $s^2,v^2,H^2$ in the numerator of (4) cost at most $(0.75+2.25+1.4)H^2$. In particular $f(3-Rf)^2\le4/R$. The script uses

```math
 |\zeta_i-1|\le\frac{1.96x+4.5x^2+u_i/2+\max(1-a_-,a_+-1)^2/2}{a_-},
 \qquad
 |c|\le c_*=\frac{1.51x+(u_i+5.25x^2)/(2w_-)}{D_-a_-}.
```

Call the resulting bounds on $\zeta_i$ by $\zeta_-,\zeta_+$. These are initial bounds. They do not use $R>2.99$ at late times.


## 4. A transfer bound that resolves the small component

Write $N=\log(Y/y)$, $N_f=\log Y$, and use primes for $d/dN$. In [Attractor §§2–3](../Selection/Attractor.md), change from $(P,W/D)$ to $(P,T)$. With $\eta=H/\omega$ the equations read

$$
 P'=-(1+b+d)P+bT,\qquad T'=dT+(e_1-e_2-2d)P,
$$

$$
 \lambda=\frac{k^2}{2\omega^2D^2},\qquad d=\frac{k^2g}{H\omega D}=-\lambda f',
 \qquad e_1=2\lambda(1-f)(1+3f),\qquad
 e_2=2\lambda(1-f)k^2/J.
$$

The last identity for $d$ uses $f'=-2gD/\eta$. For each row put $U_i=k_i^2/(3CY^3)$ and take

```math
 d_*\ge\frac{900\sqrt{Y_h}}{2m w_- D_-\sqrt{Cj_-}},
 \qquad l=\frac1{2w_-^2D_-^2},\qquad
 L=8+3\eta_*+\frac{3\eta_*(3+1.5\eta_*)}{D_-}.
```

Then

```math
 |d|\le d_* e^{-N/2},\qquad
 \lambda\le l u_i e^{-2N},\qquad |\lambda'|\le L\lambda,\qquad
 e_1+e_2\le 2l u_i\left(\tfrac43 e^{-2N}+\frac{U_i}{j_-}e^{-N}\right).
```

Use $D'=3(2f-1)D+3g\eta(-b+Rg\eta)$ and $(\log(k^2/\omega^2))'=-2+2Rg\eta$ for the derivative. For $S=\sup |T|$ the first equation gives $`|P|\le e^{-(1-d_*)N}|P_i|+S`$, since $b\ge0$ and $1+d>0$. To estimate $T$, integrate $-2dP=\lambda(2f-1)'P$ by parts. The endpoints cost at most $l u_i(2|P_i|+S)$ and the remaining integral at most $`\int\lambda[(L+4+d_*)|P|+3S]\,dN`$. Including $dT$ and the two $e$ terms gives

```math
 \sup|T-T_i|\le r_* S+(\beta+\gamma U_i)u_i |P_i|,\qquad
 B_1=L+4+d_*+8/3,
```

```math
 r_*=2d_*+l u_{\max}(5/2+B_1/2)+2l (u_iU_i)_{\max}/j_-,
 \quad \beta=l\left(2+\frac{B_1}{3-d_*}\right),\qquad
 \gamma=\frac{2l}{j_-(2-d_*)}. \tag{5}
```

Both maxima occur at $Y_h,k_0=30$, treated as a continuous upper bound, and $`r_*<0.1`$. Retaining the factor $u_i$ in the second term of (5) is essential as $k_0$ decreases.

For $0\le t\le N$, let

```math
 h(N,t)=\frac{y(N)H(N)}{y(t)H(t)},\qquad
 \mu(N,t)=h(N,t)\exp\left(-\int_t^N d\,dN'\right).
```

Write $h(N)=h(N,0)$ and $\mu_o=\mu(N_f,0)$. Since $b=-H'/H$, the following common coefficient is independent of the mode,

```math
 M_0=\int_0^{N_f}h(N_f,t)b(t)\,dt
 =1-h(N_f)-\int_1^Y\frac{H_o}{y^2H(y)}\,dy,\qquad
 0.46643<M_0<0.46650. \tag{6}
```

For the bounds, first replace $H$ by $\sqrt{A+Cy^3}$ and extend the integral to infinity. The substitution $x=y^{-1/2}$ gives
$`1-\int_0^1 2\sqrt{A+C}\,x^4/\sqrt{C+A x^6}\,dx`$.
Outward rectangles on $2^{18}$ equal cells for this increasing integrand enclose the result between 0.46646301 and 0.46647065. Through 10600 the [Repair estimate](../Return-Field/Repair.md) on $j$ gives a relative inverse expansion-rate error below $1.6\cdot10^{-5}$. Above that threshold, $H_o/(yH)<2y^{-5/2}$ for either expansion law. The endpoint and both tails together cost less than $10^{-9}$.

Write the exact response to the initial pair as $P_o=(\mu_o+E)P_i+M T_i$. For $(P_i,T_i)=(0,1)$, (5) gives $`|T-1|\le r_* /(1-r_*)`$. Integrate $bT$ with the positive kernel $\mu(N_f,t)$ and use $`|\int d\,dN|\le2d_*`$. For $(1,0)$ the integral has the same kernel and $`S\le(\beta+\gamma U_i)u_i/(1-r_*)`$. Dividing the bounds with this common kernel gives

```math
 M_-=\frac{0.46643(1-2d_*)(1-2r_*)}{1-r_*}
 \le M\le \frac{0.46650}{(1-2d_*)(1-r_*)}=M_+,\qquad
 \frac{|E|}{M}\le\frac{(\beta+\gamma U_i)u_i}{1-2r_*}. \tag{7}
```

## 5. Absolute amplitude

Substitute (3) into (7). Then $P_o/\sigma_{P_i}=\mu_o X+M d_Q(\theta X+Z)$ where

```math
 \theta=c+\frac{E}{M d_Q},\qquad
 |\theta|\le\theta_*=
 c_*+\frac{\zeta_+(3\beta x+2\gamma d_* w_-D_- j_+)}{1-2r_*}.
```

Here $u_i/d_Q=R_i(H_i/m)\zeta_i$ and $U_i u_i/d_Q=k_i^2 j_i\zeta_i/(mH_i)$. The contrast is $\Delta=-2k^2P/J$, so $`\sigma_o/\sigma_i=Yj_i\,\sigma(P_o)/\sigma(P_i)`$. All explicit factors of $j_i$ cancel except in $\Lambda_i$. This yields

```math
 \boxed{\frac{\sigma_o}{\sigma_*}=
 \sqrt{(\mathcal F+\theta\mathcal G)^2+\mathcal G^2}},
 \qquad
 \mathcal F=F_0\sqrt{\zeta_i/\Lambda_i}\exp\left(-\int_0^{N_f} d\,dN\right),
 \quad
 \mathcal G=G_0\frac{M}{0.46647}\sqrt{\Lambda_i/\zeta_i}. \tag{8}
```

Bound the two squared scale factors separately with (4) and (7), using $`1-2d_*\le\exp(-\int d\,dN)\le1/(1-2d_*)`$. The cross coefficient $2\mathcal F\mathcal G/(\mathcal F^2+\mathcal G^2)$ is at most one. In the third row $\mathcal F/\mathcal G<0.03$ and in the last two rows it is below $0.0001$, by $k_0^2\ge8\cdot10^{-7}$. In those rows use twice these bounds on the cross coefficient. Multiplying the lower and upper squared scale bounds by $`1-\mathrm{cross}_{\max}\theta_*`$ and $`1+\mathrm{cross}_{\max}\theta_*+\theta_*^2`$ proves (1) and the remaining intervals in [the output](../../collection/Origin/start.txt). Equation (3) converts absolute amplitudes to growth factors.


## 6. A shape test independent of a common start

**Theorem.** For each fixed $Y$ in the full interval there exist positive constants $C_T(Y)$ and $C_\Delta(Y)$ independent of $n$ with

```math
 \left|\frac{\sigma(T_o)}{C_T(Y)}-1\right|<0.012\quad (0<k_0\le12),
 \qquad
 \left|\frac{\sigma_o}{k_0^2 C_\Delta(Y)}-1\right|<0.012\quad (2\le k_0\le12).
 \tag{9}
```

The mode set is the same as in §1. The lower cutoff in the second relation controls the decaying term. The first relation shows directly that the surviving combination has almost equal variance per real harmonic, even where the net contrast decreases.

**Proof.** Compare the coefficient functions at different $k_0$ on one background. A subscript $\circ$ denotes the formal coefficient limit $k_0\to0$. This limit introduces no homogeneous oscillator. Let $q=(12/30)^2$, $\nu=q u_{\max}/(2a_-^2)$. The frequency ratio $\Omega_i/\Omega_{i,\circ}$ is in $[1,1+\nu]$. The two positive contributions to $\zeta_i$ then give

```math
 (1+\nu)^{-1}\le\zeta_i/\zeta_{i,\circ}\le1+\nu,\qquad
 |c-c_\circ|\le d_c=\nu c_*+\frac{q u_{\max}}{2w_-D_-a_-}.
```

Use row vectors in units $\sigma_{P_i}$ with $X=(1,0),Z=(0,1)$ in the rotated basis of each oscillator. Thus the initial row for $P$ is $X$. Write $U=T/d_Q$ in these units. From §4,

$$
 U'=dU+(L_k-e_2/d_Q)P,\quad U(0)=Z+cX,\quad
 L_k=(e_1-2d)/d_Q,\qquad L_k/\zeta_i=L_\circ/\zeta_{i,\circ}.
$$

The last cancellation holds since both terms in the numerator are proportional to $k_0^2$. Use the common reference

```math
 \bar U(N)=Z+\left(c_\circ+\int_0^N h(t)L_\circ(t)\,dt\right)X .
```

The displayed integral has absolute value at most
$B_0=3x\zeta_+l[2+(L+4+8/3)/3]$
by the integration by parts of §4 applied to $h(t)$, since $h(t)\le e^{-t}$ and $|h'|\le4h$. This estimate holds before and after the limit. Put $`\bar S=1+c_*+B_0`$. In particular $`1\le\|\bar U\|\le\bar S`$.

Here are the error bounds needed to compare $U$ with $\bar U$. On any forward subinterval,

```math
 \int|d|\,dN\le a_d=2d_*q,\quad
 \left|\int d\,dN\right|\le i_d=l q u_{\max}(1+L/4),\quad
 |\mu/h-1|\le p_\mu=\frac{i_d}{1-i_d},\quad
 d_Q\le d_{\max,Q}=\frac{a_d w_-D_-}{2.99\zeta_-}.
```

For the second bound integrate $-\lambda(f-1/2)'$ by parts. For the fourth use $R_i>2.99$. Also

```math
 \int|L_k|\,dN\le B_{\rm abs}
 =\frac{6\zeta_+}{w_-D_-}\sqrt{\frac{(1+3\cdot10^{-12})j_+}{j_-}}
 +4l x\zeta_+,\qquad
 \int e_2/d_Q\,dN\le E_2=\frac{2l\zeta_+ a_d w_-D_-j_+}{j_-}.
```

Indeed, $2|d|/d_Q\le3\zeta_+ e^{-2N}H_i/(w_-D_-H)$ and $H_i/H$ is bounded by $e^{3N/2}$ times the displayed square root. Integrate the $e_1,e_2$ bounds of §4 using the ratios of §5, with $k_0^2\le900q$.

Let $`\mathcal D=\sup\|U-\bar U\|`$. The first equation of §4 gives
$`\|P-hX\|\le p_\mu+d_{\max,Q}(\bar S+\mathcal D)`$
since $`\int_0^N\mu(N,t)b(t)\,dt\le1`$. Subtract the equations for $U,\bar U$, isolating the integral of $(L_k-L_\circ)h$ before taking norms. Its cost is at most $\nu B_0$. This gives

$$
 r=a_d+(B_{\rm abs}+E_2)d_{\max,Q}<1,\qquad
 (1-r)\mathcal D\le d_c+B_{\rm abs}p_\mu+\nu B_0+E_2(1+p_\mu)+r\bar S .
$$

The rms of $T_o$ is exactly
$`\sigma_*\sqrt{C}Y^{3/2}\sqrt{\Lambda_i/\zeta_i}\,\|U(N_f)\|/(2m)`$.
Define $C_T$ by replacing $\zeta_i,U$ with $\zeta_{i,\circ},\bar U$. The relative row error is at most $\mathcal D$.

For the contrast use
$`\bar P=\int_0^{N_f}h(N_f,t)b(t)\bar U(t)\,dt`$.
Its $Z$ coordinate is $M_0$, hence $`\|\bar P\|\ge0.46643`$. Define
$`C_\Delta=2 C_T\|\bar P\|/(3C\|\bar U(N_f)\|)`$.
The relative error of the row $P_o/d_Q$ compared with $\bar P$ is at most

$$
 \mathcal D+p_\mu(\bar S+\mathcal D)
 +\frac{3m(0.034)\zeta_+(1+p_\mu)}{4Y_l^3(0.46643)} .
$$

The last term bounds $\mu_o/(d_Q M_0)$ via $H_o<0.034$ and $k_0^2\ge4$. With the extra factor $\sqrt{\zeta_{i,\circ}/\zeta_i}$ for both rms ratios, the [rational bounds](../../collection/Origin/start.txt) give errors below 0.012 in all five blocks. This proves (9).

Squaring (9) gives the 2.5% power tolerance. For example,

$$
 593<\frac{\mathrm{Var}(\Delta_{o,31621})}
              {\mathrm{Var}(\Delta_{o,6324})}<657 .
$$

The prediction concerns variance **per real harmonic**. For an isotropic product, [the point variance per degree](../Population/Spectrum.md) includes $(n+1)^2/(2\pi^2)$. At large degree, conversion to power per unit $\log k_0$ brings in a further factor $dn/d\log k_0=n(n+2)/(n+1)$. Thus in the continuum approximation used in [Power](Power.md), the dimensionless growing power for $A_g=T_o$ rises roughly as $k_0^3$ and the dimensionless density power as $k_0^7$ within the respective bands. The two slopes describe different fields.

A survey comparison requires a model of the observable, including the tracer response and averaging. A change in preparation time common to the modes cannot remove this slope. Mode-dependent starts, a different Hamiltonian or quantum state, other fields and nonlinear evolution can evade the result. [Ceiling](Ceiling.md) treats a separate amplitude bound including earlier and mode-dependent starts. No mechanism selecting the start, absolute physical normalization, backreaction bound or observational fit follows from this calculation.

Run `python start.py` with the Python standard library. The script checks identities at exact sample points including turns and certifies the numerical inequalities with rational arithmetic and integer square roots. The uniform reach over time and degree comes from the estimates above.

# How much crosses one uncertain site?

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result for review**

[Guide](README.md) · [A tagged particle and a distant bit](Flow.md) · [Calculation](current.py) · [Output](current.txt)

A detuning at one site changes the rate at which excitations can cross a line. We need a uniform estimate over both signal bands, including a vanishing detuning where a bound state disappears. This note treats only the sum of single-particle transition probabilities. [Flow](Flow.md) supplies the physical counting argument and the local readout.

## 1. A finite-chain estimate

Measure time by $\tau=Jt/2$, write $U=JT/2$, and set $M=\lceil100U\rceil$. On the sites $-M,\ldots,M$ use the dimensionless generator

$$
 H_d=h\sum_{j=-M}^{M-1}(|j+1\rangle\langle j|+|j\rangle\langle j+1|)
      +d|0\rangle\langle0|,\qquad h=1/8 .
$$

The physical generator is $(J/2)H_d$. At a site the sum of incident strengths is at most $(J/2)(2h+9/8)=11J/16$. Count all launch columns from $-M$ through **zero**, and all arrivals from 1 through $M$. Set

$$
 Q_M(d,\tau)=\sum_{x=-M}^0\sum_{y=1}^M
 |\langle y|e^{-i\tau H_d}|x\rangle|^2 .
$$

For $U\ge 2\cdot10^7$ and **every** $3U/4\le\tau\le U$ we have

```math
 \boxed{\begin{aligned}
 Q_M(d,\tau)&\ge (2/3)\,hU/\pi &&(|d|\le1/8),\\
 Q_M(d,\tau)&\le (1/5)\,hU/\pi &&(|d-1|\le1/8).
 \end{aligned}}
```

The large cutoff is a conservative proof allowance. The central estimate, uniform for $|d|\le9/8$ and $10^4\le\tau\le U$, is

```math
 \left|Q_M(d,\tau)/\tau-\nu(d)\right|\le6/\sqrt\tau,\qquad
 \nu(d)=\int_0^\pi 2h\sin k\,
 \frac{4h^2\sin^2 k}{d^2+4h^2\sin^2 k}\,\frac{dk}{2\pi}.
```

At $d=0$ interpret the fraction as one. The result concerns accumulated transport divided by elapsed time. It places no pointwise lower bound on an instantaneous current.

## 2. Crossing amplitudes on the full line

Extend the line to the integers for the calculation. Put $\Delta=\sqrt{z^2-4h^2}$ with $\Delta\sim z$ at infinity and $w=(z-\Delta)/(2h)$. The free resolvent entries are $w^{|y-x|}/\Delta$ by the second-order recurrence and the unit source at $x$. A single substitution in the resolvent identity for the site potential gives, for $`x\le0<y`$ and $m=y-x$,

```math
 \langle y|(z-H_d)^{-1}|x\rangle
 =\frac{w^m}{\Delta}+\frac{d\, w^m}{\Delta(\Delta-d)}
 =\frac{w^m}{\Delta-d}.
```

For $z=2h\cos k+i0$, $`0<k<\pi`$, the upper values are $\Delta=2ih\sin k$ and $w=e^{-ik}$. The lower values are their conjugates. Taking the lower minus upper jump divided by $2\pi i$ and changing the energy variable to $k$ gives the crossing amplitude at time $\tau$ below.

$$
 K_m=a_m+b_m,\qquad
 a_m=\int_{-\pi}^{\pi} e^{imk-2ih\tau\cos k} A_d(k)\frac{dk}{2\pi},
 \qquad
 A_d(k)=\frac{2ih\sin k}{d+2ih\sin k}.
$$

Take $A_0=1$. For $d\ne0$ there is also one pole at $\lambda=\mathrm{sgn}(d)\sqrt{d^2+4h^2}$. Since $\Delta'=z/\Delta$, its residue contributes

$$
 b_m=e^{-i\tau\lambda}\frac{|d|}{|\lambda|}(\mathrm{sgn}(d)q)^m,
 \qquad q=\frac{2h}{|\lambda|+|d|}<1 .
$$

These contributions exhaust the spectral integral. The resolvent decays at infinity, and the endpoints of the cut give at most inverse square-root singularities, so their small contour arcs vanish. At $d=0$ set $b_m=0$. For $d\ne0$ use $|d|/|\lambda|=(1-q^2)/(1+q^2)$ to obtain

$$
 \sum_{m\ge1}m|b_m|^2=\frac{q^2}{(1+q^2)^2}\le1/4 .
$$

This bound stays finite even as the pole approaches an endpoint of the band.

## 3. Truncation in position

Use the triangle $g(v)$ equal to $v$ on $[0,8]$, $16-v$ on $[8,16]$, and zero elsewhere. For $1\le m\le 8\tau$ there are exactly $m$ crossing pairs in the finite chain at separation $m$. Their starting and ending sites lie within $8\tau$ of zero. For $N=\lfloor M/2\rfloor$ the first $N$ Taylor terms for each entry agree with the full line, since a shorter path cannot touch an end of the chain. Both generators have norm at most $11/8$. The Taylor remainder for a self-adjoint generator of norm $R$, after degrees zero through $n-1$, has norm at most $(eR\tau/n)^n$ by the integral remainder and unitarity.

Here $N\ge49\tau$. Each amplitude discrepancy is at most $2\cdot2^{-N}$ and the corresponding probability discrepancy at most $4\cdot2^{-N}$. For $m>8\tau$ the amplitudes on either line are at most $2^{-m}$ by the same Taylor bound with $n=m$, since $2e(11/8)<8$. There are at most $m$ finite crossing pairs at any separation. Consequently

```math
 \left|Q_M/\tau-\sum_{m\ge1}g(m/\tau)|K_m|^2\right|
 \le 144\tau\,2^{-N}+\frac2\tau\sum_{m>8\tau}m4^{-m}
 <0.01/\sqrt\tau\quad(\tau\ge10^4).
```

The tail bound also follows directly from $\sum_{m\ge1}m4^{-m}=4/9$. Parseval gives $\sum_{m\in\mathbb Z}|a_m|^2\le1$. Since $0\le g(m/\tau)\le m/\tau$ for $m\ge1$, replacing $K_m$ by $a_m$ in the weighted sum costs at most

$$
 1/(4\tau)+2\sqrt{8/(4\tau)}=1/(4\tau)+\sqrt{8/\tau}
$$

by Cauchy–Schwarz. This step includes possible interference with the pole.

## 4. Moving the spectral weight

Let $f(k)=e^{-2ih\tau\cos k}A_d(k)$. Fourier orthogonality gives the exact identity

```math
 C_\tau(u)=\sum_{m\in\mathbb Z}e^{ium/\tau}|a_m|^2
 =\int_{-\pi}^\pi\overline{f(k)}f(k-u/\tau)\,\frac{dk}{2\pi}.
```

The shift changes the slowly varying factor $A_d$ by at most $|u|/\tau$ in normalized integral mean. Indeed for $d\ne0$ the integral of its absolute derivative over a period is

```math
 \int_{-\pi}^{\pi}\frac{2h|d\cos k|}{d^2+4h^2\sin^2 k}\,dk
 =4\arctan(2h/|d|)\le2\pi ,
```

and $A_0$ is constant. The phase difference $2h\tau(\cos k-\cos(k-u/\tau))$ differs from $-2hu\sin k$ by at most $hu^2/\tau$. Thus

```math
 \left|C_\tau(u)-\int_{-\pi}^{\pi}|A_d(k)|^2 e^{-2ihu\sin k}\,\frac{dk}{2\pi}\right|
 \le\min\{2,(|u|+hu^2)/\tau\}.
```

The triangle $g$ is the convolution of the indicator of $[0,8]$ with itself. Its Fourier transform, defined with kernel $e^{-iuv}$, has magnitude at most $\min(64,4/u^2)$. Fourier inversion against the preceding bound compares the weighted sum of $|a_m|^2$ with the integral of $g(-2h\sin k)|A_d(k)|^2$. That integral with measure $dk/(2\pi)$ is exactly $\nu(d)$ by reflection, since the positive velocities are at most $2h$.

Splitting the positive $u$ integral at $1$ and $\sqrt\tau$, the resulting absolute error is at most

$$
 \frac1\pi\left[
 \frac{64(1/2+h/3)}{\tau}
 +\frac{2\log\tau+4h(\sqrt\tau-1)}{\tau}
 +\frac8{\sqrt\tau}\right]
 \le\frac1\pi\left[\frac{35+2\log\tau}{\tau}+\frac{8.5}{\sqrt\tau}\right].
$$

Adding the two errors in Section 3 gives less than $6/\sqrt\tau$ for $\tau\ge10^4$. After multiplying by $\sqrt\tau$ the displayed majorants decrease or stay constant there.

## 5. Separation and replay

For $|d|\le1/8$, restrict the current integral to $[\pi/4,3\pi/4]$. The transmission fraction is at least $2/3$, giving $\nu(d)\ge(2\sqrt2/3)h/\pi$. For $|d-1|\le1/8$ the fraction is at most $4/53$ everywhere, giving $\nu(d)\le(8/53)h/\pi$. At $`\tau\ge15\,000\,000`$ the error in units of $h/\pi$ is at most $`6\pi/(h\sqrt{15\,000\,000})`$. Using $\tau/U\in[3/4,1]$ proves the claimed margins.

[The NumPy replay](current.py) compares every crossing amplitude from a 201-site Taylor calculation with the cut and pole formula at two times and eight settings. The larger checks use the full-line formula through separation $8\tau$ and numerical Fourier sums. They illustrate convergence before the conservative proof cutoff. The [transcript](current.txt) reports synthetic calculations only. The inequalities above supply the uniform statement.

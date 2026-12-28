# Predict the next symbol without assuming a return

**R329 · Sharp finite-band bounds · Mathematical proof for review**

[Calculation](width.py) · [Results](width.txt) · [Exact clock](Spectral.md) · [Noisy readings](Stability.md)

Suppose a device reads **001** at its first three ticks, including launch. How much can we say about tick three or halfway between the two zeroes? For an occupied energy interval of width at most $1.34\pi\hbar/\tau$, the next symbol is 0 with probability at least **0.895661** to six decimal places. The half-tick interval for 1 has endpoints that round to **0.109441 and 0.112455**. These are sharp population bounds from the width and the three certain readings alone. No assumption of return, minimum variance or a bound on the hidden dimension is needed.

## 1. Width and an exact prediction bound

Use the finite autonomous system, launch support $S$, tick $\tau$ and same fixed readout as in [the exact argument](Spectral.md). Each probability refers to an unperturbed evolution from a fresh identical launch. For an exact word of least period $p\ge2$, the first $p$ translates of $S$ are mutually orthogonal. Write $J$ for inclusion of $S$.

Subtract the **midpoint** of a calibrated occupied energy interval from the dimensionless generator $H\tau/\hbar$. Denote the result by $X$ and its tick by $W=e^{-iX}$. The change of energy origin has no effect on symbol probabilities. Let $x$ be a spectral sample of $X$ with $|x|\le b\le\pi$. Only occupied energies require this bound. Every launch vector in $S$ sees this same interval. Write

```math
 b_0=\pi(1-1/p),\qquad \sigma=(-1)^{p-1}.
```

The readings require $b\ge b_0$. Put

```math
 \alpha=\pi-b,\qquad
 \lambda=-\frac{\cos((p+1)\alpha/2)}{\cos((p-1)\alpha/2)}.
```

Then

```math
 \mathrm{Re}\big(\sigma J^\dagger W^pJ\big)\ \succeq\ \lambda I_S,
 \qquad
 \Pr(w_0\text{ at tick }p)\ \ge\ [\max(0,\lambda)]^2 .
```

Here the real part of a matrix is its Hermitian part. In fact the probability of returning to $S$ itself obeys the same bound. At minimum width $\lambda=1$ and $W^p J=\sigma J$. At $b=\pi p/(p+1)$ the guarantee on the probability reaches zero. Both inequalities are sharp over systems constrained by the first $p$ orthogonal positions. Additional prescribed letters after those positions can impose further constraints.

### A short proof using a nonnegative polynomial

For any unit launch vector in $S$, orthogonality makes the moments $\mathbb E e^{ikx}$ zero for $`1\le k<p`$. For a real list $a_0,\ldots,a_{m-1}$ with $m\le p$ take

```math
 R_a(x)=(\cos x-\cos b)
       \left|\sum_{j=0}^{m-1}a_j e^{ijx}\right|^2.
```

This is nonnegative on the interval. Its constant coefficient is
```math
 C_1-\cos b\, C_0,\qquad C_j=\sum_{i=0}^{m-1-j} a_i a_{i+j},
```
with $C_j=0$ for $j\ge m$.

First take $m=p-1$ and $a_j=(-1)^j\sin((j+1)\pi/p)$. The recurrence $a_{j-1}+a_{j+1}=-2\cos(\pi/p)a_j$ holds with zeros immediately outside this list. It gives $`C_1=\cos b_0\, C_0`$. All nonconstant modes have order below $p$, so $0\le\mathbb E R_a=(\cos b_0-\cos b)C_0$ proves the necessary width.

Now take $m=p$ and

```math
 a_j=(-1)^j
      \frac{\cos((j-(p-1)/2)\alpha)}{\cos((p-1)\alpha/2)}.
```

The denominator is positive. The endpoints are $1,\sigma$, and $a_{p-1-j}=\sigma a_j$. At interior positions $`a_{j-1}+a_{j+1}=2\cos b\,a_j`$. Multiplying by $a_j/2$ and summing leaves only the endpoint contributions,

```math
 C_1-\cos b\,C_0=a_1-2\cos b
 =\frac{\cos((p+1)\alpha/2)}{\cos((p-1)\alpha/2)}=-\lambda .
```

For $p=2$ the interior is empty and the endpoint calculation still holds. The coefficient of $\cos(px)$ is $a_0a_{p-1}=\sigma$. Hence $0\le\mathbb E R_a=-\lambda+\sigma\mathbb E\cos(px)$, proving the operator inequality by testing every vector. For a unit vector $v\in S$, the norm of the projection of $W^p v$ back onto $S$ is at least $|\langle v,W^pv\rangle|$. The initial-letter effect acts as identity on $S$. Averaging gives the probability bound.

## 2. A finite model that attains the threshold

Write $t=\sqrt{1-\lambda^2}$. Take $p+1$ orthonormal positions $e_0,\ldots,e_p$. Launch at $e_0$. Move $e_j$ to $e_{j+1}$ for $`j<p-1`$ and set

```math
 W e_{p-1}=\sigma\lambda e_0+t e_p,\qquad
 W e_p=-\sigma t e_0+\lambda e_p .
```

The columns are orthonormal and the signed return amplitude is $\lambda$. The characteristic polynomial, by expansion along the shift, is

```math
 z^{p+1}-\lambda z^p-\sigma\lambda z+\sigma .
```

At $z=-e^{iu}$ this equals
```math
 2\sigma e^{i(p+1)u/2}
 \left(\cos((p+1)u/2)+\lambda\cos((p-1)u/2)\right).
```

The ratio $\cos((p+1)u/2)/\cos((p-1)u/2)$ decreases strictly for $`0<u\le\pi/p`$. Its derivative is
```math
 -\frac{\sin(pu)+p\sin u}{2\cos^2((p-1)u/2)}.
```

It runs from 1 to $-1$, so $|\lambda|\le1$. The bracket vanishes at $u=\pm\alpha$ with no root in $|u|<\alpha$. All eigenvalues therefore admit energies in $[-b,b]$. Using these energies in the unitary eigenbasis gives a fixed Hermitian generator. This includes both endpoint cases by continuity of the polynomial.

For $\lambda\ge0$, give only $e_0$ the initial symbol and all other positions a second symbol. The first $p$ readings have least period $p$, and the chance of the initial symbol at tick $p$ is exactly $\lambda^2$. For $\lambda<0$ the construction at $\alpha=\pi/(p+1)$ already fits the allowed interval and gives zero probability. To implement the word 001, label $e_0,e_1$ by 0 and $e_2,e_3$ by 1. The same bound is attained.

## 3. Two sharp endpoints for the half-tick in 001

Here $p=3$ and $2\pi/3\le b\le\pi$. For a mixed launch evolve a purification on the system factor only, writing $\psi_s$ for the purified vector at real time $s$ in ticks. The on effect $M$ acts as the identity on $\psi_2$ and vanishes on $\psi_0,\psi_1$. These three vectors are orthonormal. Projection bounds give

```math
 |\mathbb E e^{3ix/2}|^2
 \ \le\ P_{\rm on}(1/2)\ \le\
 1-2|\mathbb E e^{ix/2}|^2 .
```

To bound the two real parts simultaneously define

```math
 y=\cos^2(x/2),\quad
 a=\cos^2(b/2),\quad
 c=\frac{3-4a}{4-8a},\quad
 w=\frac{c-1/2}{c-a}.
```

Since $y=(1+\cos x)/2$, we know $a\le y\le1$, $\mathbb E y=1/2$ and $\mathbb E y^2=3/8$. The two-point distribution $\nu$ with weights $w,1-w$ at $a,c$ has these same moments. In this range $0\le a\le1/4$ and $3/4\le c\le1$.

Put $h(y)=\sqrt y$ and $f(y)=(4y-3)\sqrt y$. On the calibrated interval these are $\cos(x/2)$ and $\cos(3x/2)$. For each function use its quadratic interpolant matching values at $a,c$ and slope at $c$. The error has the sign of the third derivative times $(y-a)(y-c)^2$. The third derivative is positive for $h$ and negative for $f$. The interpolant bounds $h$ from below and $f$ from above. If $a=0$ use continuity from the right in the interpolation argument, or apply Rolle's theorem with 0 as a simple endpoint where only continuity is required.

Expectations of quadratics depend only on the known moments. Thus, with $H=\mathbb E_\nu h$ and $F=\mathbb E_\nu f$,

```math
 \mathbb E\cos(x/2)\ge H,\qquad
 \mathbb E\cos(3x/2)\le F\le0,\qquad
 \boxed{F^2\le P_{\rm on}(1/2)\le1-2H^2}.
```

The sign $F\le0$ follows because the largest allowed interval starts at $a=0$, where the upper interpolant gives zero expectation. Restricting that interval cannot increase the maximum.

**Both endpoints are attainable with the same four energies and launch.** Give $x$ the values $\pm 2\arccos\sqrt a$ and $\pm 2\arccos\sqrt c$, splitting each mass of $\nu$ equally between the two signs. Use a diagonal generator with these values and a pure launch of amplitudes equal to the square roots of their probabilities. Sine moments vanish by symmetry. The two specified moments of $y$ make the first two cosine moments vanish. The first three vectors are therefore orthogonal and both overlap bounds are real. Choose the on projector onto $\psi_2$ for the lower endpoint, or the complement of the span of $\psi_0,\psi_1$ for the upper. Each readout is fixed for the whole experiment. This sharpness compares devices with different assignments of any spare space. Knowing the full readout could narrow the range.

At the smallest allowed width both answers are $1/9$. With $b=\pi$ they are 0 and $1/3$.

| Half-width $b/\pi$ | Lower on probability at half a tick | Upper on probability at half a tick | Lower probability of 0 at tick 3 |
| ---: | ---: | ---: | ---: |
| $2/3$ | 0.111111 | 0.111111 | 1 |
| 0.67 | 0.109441 | 0.112455 | 0.895661 |
| 0.70 | 0.095127 | 0.124697 | 0.276393 |
| 0.75 | 0.073223 | 0.146447 | 0 |
| 1 | 0 | 0.333333 | 0 |

Values are rounded to six decimal places. The general next-symbol bound uses only the first three certain readings. The half-tick bounds add the knowledge that the first two readings correspond to the same output.

## 4. Imperfect readings and high-energy tails

The following guarantees need no assumption that the launch returns. They are conservative when the errors are nonzero. Use simultaneous upper bounds $e_j$ for the letter errors and $t$ for the launch probability of energies outside the claimed interval. The actual energy of this tail may be arbitrarily large. Let $\delta_k$ be the moment bounds in [Stability](Stability.md), the smallest $\sqrt{e_i}+\sqrt{e_{i+k}}$ over mismatched pairs at separation $k$, capped at one.

### All words

For either test list in Section 1, the coefficient at harmonic $k\ge1$ in $R_a$ is $`A_k=C_{k-1}+C_{k+1}-2\cos b\,C_k`$. On a tail event $R_a$ can be negative, but never below $-(1+\cos b)(\sum_j|a_j|)^2$. Define the penalty

```math
 T_a=\sum_{k=1}^{p-1}|A_k|\delta_k
       +t(1+\cos b)\left(\sum_j|a_j|\right)^2 .
```

For the first list a necessary condition is $`C_1-\cos b\, C_0+T_a\ge0`$. For the second test enlarge $b$ to $b_0$ if necessary and evaluate its list, coefficients and penalty at that enlarged half-width. Then $`L_*=\max(-1,\lambda-T_a)`$ is a lower bound on $\sigma\mathbb E\cos(px)$.

Put $`r=\max(0,L_*)`$. The probability of seeing the target initial symbol at tick $p$ is at least

```math
 \left[\max\left(0,r\sqrt{1-e_0}-\sqrt{1-r^2}\sqrt{e_0}\right)\right]^2 .
```

Indeed the purified overlap modulus is at least $r$. By splitting with the initial-symbol effect and its complement, Cauchy–Schwarz bounds this overlap above by the dot product of the two vectors of square roots of the binary probabilities. Their angle is therefore at most $\arccos r$ and the initial angle from certain success is at most $\arcsin\sqrt{e_0}$.

**Fractional times.** The entire interval in Section 3 of [Stability](Stability.md) remains valid if its first allowance term is replaced by

```math
 \sqrt{\left(\sum_j |c_j|\,|s-j|\right)^2
            \frac{\pi^2}{2p^2}(1-L_*)
       +t\left(1+\sum_j|c_j|\right)^2}.
```

Use the same interpolation coefficients $c_j$ and $x$ measured from the interval midpoint. In the band the distance $D$ to a nearest centered node is at most $\pi/p$. Thus $1-\sigma\cos(px)\ge 2p^2D^2/\pi^2$. Its global expectation is at most $`1-L_*`$. The interpolation residual vanishes on the nodes and its Lipschitz constant is the first sum in the display. Outside the band the residual is bounded by $1+\sum_j|c_j|$. Adding the squared norm bounds on the two spectral pieces proves the replacement. The terms for incorrectly read letters and nonorthogonal positions remain unchanged.

### Sharper noisy interval for 001

For either quadratic $Q(y)=q_0+q_1 y+q_2y^2$ from Section 3 use the error allowance

```math
 T(Q)=\frac{|q_1+q_2|}{2}\delta_1+\frac{|q_2|}{8}\delta_2
       +t(1+|q_0|+|q_1|+|q_2|).
```

Use $b\ge2\pi/3$, enlarging if needed. The formula comes from expanding $y,y^2$ into cosine harmonics. On the tail, $0\le y\le1$, and the actual half-frequency cosines are bounded in magnitude by one even when folded formulas fail. Write $Q_h,Q_f$ for the interpolants to $h,f$, respectively. Then set $H'=H-T(Q_h)$ and $F'=F+T(Q_f)$. A valid interval is

```math
 \left[\max(0,-F'-\sqrt{e_2})\right]^2
 \ \le\ P_{\rm on}(1/2)\ \le\
 1-\frac{\left[\max(0,2H'-\sqrt{e_0}-\sqrt{e_1})\right]^2}{2+2\delta_1}.
```

For the lower bound split the overlap with $\psi_2$ using the on effect and its complement. Its modulus is at most $\sqrt{P_{\rm on}}+\sqrt{e_2}$ and at least $-F'$. For the upper bound split the overlap with $\psi_0+\psi_1$. Its real part is at least $2H'$. Its on contribution has modulus at most $\sqrt{e_0}+\sqrt{e_1}$ and the remaining term is at most $\sqrt{2+2\delta_1}\sqrt{1-P_{\rm on}}$. The same proof allows extra output symbols because the on probability at either zero is bounded by the corresponding error.

## Checks and limits

Run **python -B width.py** with NumPy. The [saved checks](width.txt) cover 184 phase examples through $p=24$, 600 fractional comparisons including imperfect letters and high-energy tails, and both half-tick constructions at 201 widths. The checks include the smallest nontrivial period and both endpoints of the recurrence. They use synthetic inputs. The proofs are on paper.

A proposed application needs independent information about the energy interval or its tail. Choosing a narrow branch of a sampled unitary by convention does not establish such an interval. These bounds concern the specified apparatus and its launch. They do not infer the energy spectrum of a hidden environment from three symbols.

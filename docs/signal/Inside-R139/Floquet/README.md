[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Floquet/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# The quieter clock has a slow growing mode

**Daniel John Murray · Bounded Observer R139 · Numerical Floquet study**

[Reproduce](../../../../papers/signal-2026-12-25/Inside-R139/Floquet/check.py) · [Saved results](../../../../papers/signal-2026-12-25/Inside-R139/Floquet/check.txt)

At 24 periods the R138 transverse pulse looked almost gone for $\kappa=2$. Continue the identical initial condition. **The even-period centre readings cross zero between cycles 34 and 36. Their magnitude then grows. Odd-period samples reveal an earlier alternating component.** A separate calculation predicts a localized mode that gains about 2.97% per period. Starting with the computed mode reproduces its shape and gain. This changes the interpretation of the early decay.

## 1. Which clock and which perturbation?

Use the dimensionless rest breather $h_0=4\arctan[\cos(2t)/\cosh(2x)]$ of period $\pi$. This is the original width parameter 2 with the time origin moved to a turning point. Set $s=\sin h_0$, $b=1-\cos h_0$. For fields $u=(r,a)^T$ transverse to the clock, study the first variation

```math
u_{tt}-u_{xx}+
\begin{pmatrix}
2s+\kappa b&s\\
s&4
\end{pmatrix}u=0 .
```

This is the transverse equation obtained from
$V=2(a+r^2/8)^2+8[1-\cos(h+(r^2+ar)/8)]+\kappa r^2(1-\cos h)/2$
with unit wave speeds and canonical kinetic terms. The unperturbed solution has $r=a=0$ for all $\kappa$.

Seek a shape repeated after one period up to multiplication by a real number $\lambda$. A modulus greater than one means growth. Here a negative sign means the entire perturbation reverses every period. We search the spatially even sector. For related use of Floquet spectra and direct propagation on a different transverse system see [*Breather stripes and radial breathers of the two-dimensional sine-Gordon equation*](https://arxiv.org/abs/2007.13222).

| $\kappa$ | Sign-reversing multiplier | Sign-preserving multiplier |
|---:|---:|---:|
| 0 | −1.43965 | +1.22270 |
| 0.5 | −1.82428 | +1.10232 |
| 1 | −1.66581 | +1.06095 |
| 1.5 | −1.28756 | +1.04093 |
| 1.8 | −1.04873 | +1.03348 |
| 2 | unresolved | +1.02971 |

These are selected numerical roots at 32 cells per unit length, radius 8 and harmonic cutoff parameter 8. Brackets were selected after exploratory scans. No claim of completeness, branch uniqueness or absence of complex or odd modes is made.

## 2. Match to a decaying exterior

Write $u=e^{\sigma t}\sum_m U_m(x)e^{imt}$ with $\sigma>0$. Keep even $m$ through $|m|=2H$ for $\lambda=+e^{\pi\sigma}$ or odd $m$ through $|m|=2H-1$ for the negative sign. Compute the Fourier coefficients of the periodic potential by 128 equally spaced phase samples. The coupled spatial equation is $U''=D(x)U$, where the diagonal free entries are

$$
d_{r,m}=(\sigma+im)^2,\qquad d_{a,m}=(\sigma+im)^2+4.
$$

The rest of $D$ is convolution with the time harmonics of $2s+\kappa b$ and $s$. With $n$ cells per unit, march inward from $R$ using

$$
U_{j-1}=(2I+D_j/n^2)U_j-U_{j+1}.
$$

Beyond $R$ neglect the potential variations. They decay since $|s|\le 8e^{-2|x|}$ and $b\le32e^{-4|x|}$. For each free channel use the exact decaying root of the **discrete** recurrence,

```math
\rho=\exp[-2\,\mathrm{asinh}(\sqrt{d}/(2n))].
```

Start a basis at $U_{nR}=I$ and use these diagonal ratios for the next exterior point. At the origin evenness requires $U_{-1}=U_1$. The resulting mismatch matrix is $n[(I+D_0/(2n^2))U_0-U_1]$. Its determinant is real in exact arithmetic since complex conjugation exchanges opposite harmonics in both rows and columns. Normalize columns by positive norms and seek a sign change. Recheck signs $10^{-7}$ either side and recover the mode from the smallest singular vector. Those signs are floating-point checks.

### How much does a wall change the answer?

For $\kappa=2$ the free massless tail has a continuum decay length $1/\sigma$ of about **107**. A box of radius 90 can be too short for an eigenvalue calculation even when its first pulse has yet to return from a boundary. For a reflecting wall $D$ mesh steps beyond the matching point the ratio becomes $(\rho+\rho^{2D-1})/(1+\rho^{2D})$. At $n=24,R=7,H=6$ the selected positive growth exponent changes as follows.

| Wall radius | 48 | 96 | 192 | 384 | Decaying exterior |
|---|---:|---:|---:|---:|---:|
| $\sigma$ | 0.0078053 | 0.0099410 | 0.0092774 | 0.0093144 | 0.0093186 |

## 3. Propagate the candidate itself

Reconstruct real initial displacements and time derivatives, extend their tails by the decaying ratios and use a separate time integrator with no Fourier projection. Velocity Verlet takes $10n$ steps per period. The varying coefficients are retained through $x=14$. The one-period test uses a reflecting wall at 32. Compare on $0\le x\le12$ in the discrete norm combining both fields, both velocities and forward spatial derivatives. Divide the norm of the difference by that of the predicted final state.

| $n$ | $\sigma$ for $\kappa=0$, negative | Relative error | $\sigma$ for $\kappa=2$, positive | Relative error |
|---:|---:|---:|---:|---:|
| 32 | 0.11599254 | 0.000088 | 0.00931919 | 0.000097 |
| 64 | 0.11597435 | 0.000024 | 0.00931958 | 0.000024 |
| 128 | 0.11596980 | 0.000010 | 0.00931968 | 0.000006 |

Here $H=12,R=8$. Doubling $n$ reduces successive changes in each exponent by a factor close to four. At $n=64$, taking $H$ from 12 to 14 changes each by less than $10^{-8}$. Taking $R$ from 8 to 9 changes each by less than $5\times10^{-8}$. These are convergence checks, without certified continuum error bars.

After 24 periods at $n=24$ with the wall at 112, the predicted sign-preserving gain for $\kappa=2$ is 2.019. The directly propagated norm of the fields and velocities on $0\le x\le1$ gains 2.020. The relative shape error on the larger window is 0.00180. For $\kappa=0$ the sign-reversing mode gains about 6,299 over the same interval.

## 4. Return to the original pulse

Restore the R138 sine phase. Start with $r(x,0)=\exp[-(x/0.6)^2]$ and zero other data. Advance $12n$ steps per period with a wall at 620, outside the continuum propagation distance through 180 periods. The mode calculation supplies no initial data to this run.

| $n$ | 24 periods | 36 | 72 | 120 | 180 | Growth per time from 156 to 180 |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | +0.009375 | −0.000950 | −0.014119 | −0.060630 | −0.365727 | 0.0095256 |
| 16 | +0.009670 | −0.000502 | −0.012480 | −0.052390 | −0.307292 | 0.0093779 |
| 32 | +0.009742 | −0.000391 | −0.012077 | −0.050392 | −0.293395 | 0.0093388 |

The final column is the change in log absolute centre reading divided by $24\pi$. Its trend supports the independently found slow exponent near 0.00932. A short-lived cancellation can hide growth in this readout. See the [full sequence](../../../../papers/signal-2026-12-25/Inside-R139/Floquet/curve.txt) and [replay](../../../../papers/signal-2026-12-25/Inside-R139/Floquet/curve.py) at 32 cells per unit. The even samples at 34 and 36 are +0.000687 and −0.000391. The intervening odd sample is −0.007831. Looking only every few periods can disguise the alternating part of the response.

## 5. Motion and limits

For this continuum equation the substitution $x'=\gamma(x-vt),\ t'=\gamma(t-vx)$ preserves the wave operator and transforms the background with the mode, where $\gamma=(1-v^2)^{-1/2}$. Following fixed $x-vt$, one rest cycle takes $\gamma\pi$ in lab time. Thus **if the continuum mode exists**, its multiplier per carried cycle is unchanged and its exponent per lab time is $\sigma/\gamma$. At speed 0.6 the slow estimate becomes 0.00746 per lab time. This argument does not boost a finite reflecting box.

Run **python -B check.py** with NumPy. The results concern the linearized fields. Neither nonlinear clock destruction nor the response to every possible readout follows. A proof on the line would still need validated bounds on the harmonic and spatial truncations, the omitted exterior potential and the spectral root.

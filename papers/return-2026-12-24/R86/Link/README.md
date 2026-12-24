# A scattering reference made from two spin pairs

[R86 overview](../README.md) · [R84 pair rule](../../R84/Pair/README.md) · [R85 contact model](../../R85/Contact/README.md) · [R85 clock comparison](../../R85/Flight/README.md) · [Replay](check.py) · [Results](results.txt)

Prepare six individual spins. One pair is the signal. The other two pairs serve as reference paths within a single scattering event. In the model below their radial interaction leaves an energy-independent phase on each reference path. The outgoing spins reveal both components of a complex reflection without reading a clock.

With three prescribed incoming momentum distributions this gives a bounded test. For a nonnegative point contact the statistic has magnitude below **0.08**. Inserting the specified bare relativistic triplet amplitude in the same interferometer gives **less than −0.40**. The test uses complete spin collection and no arrival-time moment. The assumption that the second physical system admits the same coherent reference paths is substantial. The relativistic scattering matrix alone gives no such apparatus.

## 1 · The reference is a physical part of the encounter

Use the [R84 half-line convention](../../R84/Pair/README.md). Spins 12 carry the signal. For the two reference pairs choose the dimensionless angular operator

$$
M=2T_{34}+4T_{56},\qquad T_{ij}=(I+P_{ij})/2,\qquad
2H=-\partial_r^2+M/r^2.
$$

There are three copies of the elementary R84 potential term. The two pairs share **one** moving separation within this apparatus. No timed pulse is applied. Write $S$ for singlet and $T$ for triplet in the table.

| Flags 34, 56 | Eigenvalue of $M$ | Reflection multiplier |
|---|---:|---|
| $SS$ | 0 | Signal contact $s(k)$ |
| $TS$ | 2 | $1$ |
| $ST$ | 4 | $c=\exp[-i\pi(\sqrt{17}+1)/2]=a+ib$ |
| $TT$ | 6 | $-1$ |

Indeed the regular positive modes have reflection amplitude $\exp[-i\pi(\sqrt{M+1/4}+1/2)]$. Their endpoint values vanish, so the boundary form can act only on $SS$. Use a [finite nonnegative R85 contact](../../R85/Contact/README.md) there, diagonal in the two signal sectors. The boundary states can be attached by the quadratic form given in that study, in the units $E=k^2$. The zero-mode trace is arbitrary. Positive modes are limit point at zero and cannot mix with the boundary states in this construction. The reference phases therefore need no separate frequency-dependent calibration **within this Hamiltonian**. Inner boundary contact modifications change the signal response without directly shifting the other three arms.

For a scalar Robin endpoint this is already the R84 prescription. A signal-dependent boundary action or internal contact levels are extra ingredients from R85. With only the uniform scalar Robin law the instrument would read the same contact on either signal state. Trying to connect signal spins by another angular edge also changes the null space. In particular meeting angular edges leave no null space, as shown in [R84](../../R84/Pair/README.md). Their angular spectrum alone cannot implement an arbitrary frequency-dependent signal.

This is compatible with [R84 cluster independence](../../R84/Cluster/README.md) in one specific sense. The flags are deliberately coupled through a common radius, so subsystems 34 and 56 should not be treated as independent. Give independent copies their own coordinates and sum the Hamiltonians on distinct tensor factors. Their evolution and scattering then factor. This construction still supplies the split into devices.

## 2 · Read both components with one spin setting

Prepare 12 up-up so it sees only the triplet signal amplitude $s$. Prepare 34 and 56 each up-down. With $l,m=\pm1$ the final $Z_3,Z_5$ readings, the exact conditional distribution is

```math
\mathbb P(l,m\mid k)=\frac1{16}|lm\,s+m+lc-1|^2 .
```

The formula follows by expanding each up-down state as $(S+T_0)/\sqrt2$ and reversing that change of basis. If $s=x+iy$ the two means $u,v$ obey

$$
2u=x-a,\qquad 2v=ax+by-1.
$$

Consequently $x=2u+a$ and $y=(2v+1-ax)/b$, with $a\simeq-0.19217$, $b\simeq-0.98136$. The same inversion gives the packet averages for any incident momentum distribution. The asymptotic momentum modes are orthogonal, so the packet need not be monochromatic. These are ordinary bounded spin measurements. No launch-time phase appears.

The spin readout can instead be a sector bit. Bring an extra up spectator to the chosen output spin. Its singlet probability with spin 3 is $(1-u)/4$, and with spin 5 it is $(1-v)/4$, by the singlet projector. The trial needs only one of these bits. The [R84 writer](../../R84/Pair/README.md) accepts this pair as signal and a new blank singlet as memory. Linearity gives the correct label probabilities even for coherent input since both output sectors are orthogonal. This supplies a mathematical interface. Routing the output into a new encounter with a fresh blank remains an assumption. A joint unknown rotation of all prepared spins, including the spectator, leaves the sector probabilities unchanged.

## 3 · A bounded test on a finite momentum band

A finite passive contact with real coefficients has $s(-k)=\overline{s(k)}$ on the real axis and is holomorphic and bounded by one in the upper momentum half-plane. These properties follow from the [R85 contact formula](../../R85/Rival/README.md). They hold for the constant reference $s=1$ as well. Choose $h>0$ and put

$$
t=k/h=\tan(\phi/2),\qquad B(k)=\frac{k-ih}{k+ih}=-\cos\phi-i\sin\phi.
$$

The integral of $s(k)/(k+ih)^2$ over the real line is zero by closing the contour above. The arc term vanishes by boundedness. Since $B(k)/(k^2+h^2)=1/(k+ih)^2$, reflection symmetry and the substitution give

```math
\frac1\pi\int_0^\pi\mathrm{Re}[B(k)s(k)]\,d\phi=0.
```

Only the positive real momentum axis is sampled. The symmetry relating it to negative momentum is part of the rival hypothesis. Now keep $1/16\le t\le16$, equivalently $d\le\phi\le\pi-d$ where $d=2\arctan(1/16)$. Define

```math
W=\frac1\pi\int_d^{\pi-d}[-\cos\phi\,x(k)+\sin\phi\,y(k)]\,d\phi .
```

The two omitted ends together contribute at most $2d/\pi<0.08$. Thus every allowed passive contact satisfies $|W|<0.08$ regardless of the number of poles or their widths.

**Three packets suffice.** Choose intensity densities in $\phi$ proportional on this band to $\max(\cos\phi,0)$, $\max(-\cos\phi,0)$ and $\sin\phi$. Call these preparations L, R and I. When preparing in momentum use the Jacobian $d\phi/dk=2h/(h^2+k^2)$. With $\alpha=225/(257\pi)$ and $\eta=510/(257\pi)$ the measured average is

$$
W=\alpha(x_R-x_L)+\eta y_I
=\eta b + 2\alpha(u_R-u_L)+\frac{2\eta}b(v_I-a u_I).
$$

The preparation labels refer to spectra. The measurement does not require momentum-resolved output, coherent superpositions of two total energies, a gate sequence or a time-of-arrival estimator.

## 4 · The relativistic comparison and rational enclosure

Take $h=4\mu$ with the independently supplied scale $k=\mu\sinh(u_{\rm rap}/2)$. The incident band is $\mu/4\le k\le64\mu$. In the [R82 convention](../../R82/Cross/README.md) the [bare scalar of Nakayashiki and Takeyama, section 2.1](https://arxiv.org/pdf/math-ph/0105040#page=2), which is also the triplet amplitude, is

```math
s_*(k)=\frac{\Gamma(1/2+z)\Gamma(-z)}
{\Gamma(1/2-z)\Gamma(z)},\qquad z=-iY,\qquad
Y=\mathrm{arsinh}(4t)/\pi .
```

The [replay](check.py) gives the exact rational enclosure

```math
-0.436554784330\ \le W_*\le\ -0.412371488996 .
```

Direct numerical integration of the original gamma functions with the three packets gives approximately $-0.4244744$. The interval has a separate rational justification. By gamma recurrence and the Euler product, $`s_*=-e^{i\delta}`$ with

$$
\delta=2\sum_{n\ge0}
\left[\arctan\frac{Y}{n+1/2}-\arctan\frac{Y}{n+1}\right].
$$

Each summand is twice the integral of $Y/(r^2+Y^2)$ from $n+1/2$ to $n+1$. Therefore $|\partial_Y\delta|\le 2\int_{1/2}^\infty r^{-2}dr=4$. After the first $N=20$ terms the decreasing integrand bounds the remaining sum between $\arctan(Y/(N+1/2))$ and $\arctan(Y/N)$ by comparing with the neighboring half intervals. Approximating the tail by $2\arctan(Y/(2N))$ costs at most $Y/(2N^2)+Y^3/(3N^3)$ using $x-x^3/3\le\arctan x\le x$ for $x\ge0$.

Divide each octave of $t$ into 128 equal cells. At a cell midpoint the script brackets $Y$ to within $10^{-6}$ of a rational $Y_0$ by checking the equivalent inequalities for $\sinh(\pi(Y_0\pm10^{-6}))$. It uses a Machin bracket for $\pi$ and the first 20 positive hyperbolic-sine terms with twice the first omitted term as a tail bound for arguments below five. Floating estimates only propose rational candidates. Every resulting bracket is checked using fractions. Both the phase factors at $Y_0$ and $B$ at a rational midpoint are ratios of Gaussian integers by $e^{2i\arctan x}=(1+ix)/(1-ix)$.

Across one cell $|\Delta\log t|\le1/256$ from its midpoint, $|dY/d\log t|\le1/\pi$, and $|dB/d\log t|\le1$. Thus the integrand error, before the weight $2/[\pi(1+t^2)]$, is bounded by

$$
(1+4/\pi)/256+4\cdot10^{-6}
+\frac{1.6}{2N^2}+\frac{1.6^3}{3N^3}.
$$

The last two terms use $Y_0<1.6$. The code encloses the monotone weight at the cell ends, multiplies the intervals and sums with outward rounding. The gamma comparison is conditional on inserting this **full amplitude** in the reachable arm. It does not follow from the exchange probability alone.

## 5 · Trial budget and failure conditions

Let $c_i$ denote the four coefficients of $(u_R,u_L,v_I,u_I)$ above. Their absolute sum is $R=4\alpha+2\eta(1+|a|)/|b|\simeq2.64942<2.8$. This conservative bound also follows from $|a|<0.2$ and $|b|>0.97$ using $\sqrt{17}<4.124$ and $\sin x\le x$ for positive $x$. Choose one setting per independent trial with probability $|c_i|/R$. Return $\eta b+R\mathrm{sgn}(c_i)Z$ with $Z$ the chosen output sign. Its mean is $W$. Classify below $-0.24$ as the bare example. Either ideal one-sided error is at most $\exp[-n(0.16)^2/(2R^2)]$, below 1% at 3,000 trials by the [bounded-sum inequality](https://doi.org/10.1080/01621459.1963.10500830). For a singlet bit $J$ with value one on singlet, replace the score by $\eta b-\sum c_i+2R\mathrm{sgn}(c_i)(1-2J)$. Its width doubles. The same error guarantee uses 12,000 ideal trials.

The guarantee assumes exact spectra, coherent arms, complete output collection and stable independent trials. If each actual spectral distribution differs by at most $e$ in total variation from its prescription, each spin mean shifts by at most $2e$ and the score by at most $2Re$. Subtract all systematic allowances from the 0.16 margin before estimating a trial count. Replacing the continuous inputs by a finite list of sharply tuned momenta cannot inherit the guarantee. [R85 interpolation](../../R85/Interpolation/README.md) explains why.

The instrument avoids an unbounded mean time statistic. It still uses the asymptotic output and gives no uniform deadline for a trial to finish. Delayed events must not be discarded without a loss bound. The cutoff in the proof limits incoming momentum, not outgoing time.

**What the reference can identify.** A frequency-dependent phase added to the contact alone becomes observable here because the other three flag arms bypass that contact. A phase multiplying all four arms cancels from every spin probability. Moving the phase reference or adding unknown interactions selectively to the bypass arms can change the result. The central assumption to test is therefore the existence of those protected arms around the physical interaction in question. This study constructs them in the radial point-contact model. The bare relativistic example specifies asymptotic spin scattering, and does not supply a Hamiltonian coupling it to these flags. The comparison is a conditional device prediction and does not establish an internal absolute clock.

Run `python -B check.py` with mpmath installed and assertions enabled. The rational certificate itself uses the standard library. Flag amplitudes, packet averages and gamma functions receive additional numerical checks. No experimental data or complete Lean formalization is claimed.

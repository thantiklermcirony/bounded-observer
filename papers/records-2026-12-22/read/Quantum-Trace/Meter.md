[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Trace/Meter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reading the clock leaves a spatial disturbance

[Guide](README.md) · [Classical charge](../Autonomous-Reader/Price.md) · [Earlier precision cost](../Autonomous-Reader/Capacity.md) · [Calculator](../../collection/Quantum-Trace/meter.py) · [Output](../../collection/Quantum-Trace/meter.txt)

At time three measure the clock momentum summed over a ball and subtract the known background. A meter preserving that momentum forces a minimum **outgoing gradient energy**. An independent canonical pointer injects precisely that amount at minimum uncertainty. For a sharp ball the cost grows linearly with Fourier cutoff. A smooth edge keeps this contribution bounded. The positive square interaction can remain active.

## 1. Observable and obstruction

Use physical canonical fields with $\hbar=1$ on the periodic cube of side $D=48$. Project onto wave vectors $2\pi n/D$, $`\|n\|_\infty\le N`$, equivalently the orthonormal real modes. Write $T,\pi_T$ for the physical clock and momentum. Dividing both by $L$ gives effective constant $L^{-2}$. Use normalized slopes $t_s=b_s=1$. For $w_N=\Pi_N w$ put
$$
P=\int w_N\pi_T,\qquad Q=P/L-\int w,\qquad
C_N=\int|\nabla w_N|^2,\qquad Z=\int\nabla w_N\cdot\nabla T .
$$
The zero mode retains $\int w_N=\int w$. The prescribed test has $w=\mathbf1_{|y|\le4.25}$. Subtract the known initial **mean**, with no initial measurement. This is a laboratory-time observable. [The classical flux argument](../Autonomous-Reader/Price.md) identifies the intended signal under its assumptions. Quantum fluctuations of the incoming field remain.

Let a terminal apparatus have a unitary realization, record $Y$ in normalized units and error operator $A=Y-Q$, all pulled back to the input. Assume $\langle A^2\rangle^{1/2}\le\epsilon$, exact momentum preservation $P_{\rm out}=P$, and a separate apparatus record commuting with $Z_{\rm out}$. Use finite moments and commutators in quadratic form. Since $[P,Z]=-iC_N$, 

```math
[A,Z_{\rm out}]=i C_N/L,\qquad
\boxed{\left\langle \tfrac12\int|\nabla T_{\rm out}|^2\right\rangle
\ge\frac{\mathrm{Var}\,Z_{\rm out}}{2 C_N}
\ge\frac{C_N}{8L^2\epsilon^2}}. \tag{1}
```

Use spatial Cauchy–Schwarz and $C_N>0$. This concerns the full finite-mode quadratic energy with no vacuum subtraction. The field state can be entangled. If the total energy available at inspection including the controller is $E_{\rm avail}$ and all other terms are nonnegative there, then $8L^2\epsilon^2 E_{\rm avail}\ge C_N$. Use consistent energy origins. In energy divided by $L^2$ the floor is $C_N/(8L^4\epsilon^2)$. A destructive measurement can evade the preservation premise.

## 2. A pointer and the interaction energy

Prepare an independent centred pair $[q,p]=i$. Apply the instantaneous unitary $\exp(-i\kappa p P)$ with $\kappa\ne0$. Then

```math
q_{\rm out}=q+\kappa P,\qquad T_{\rm out}=T+\kappa p\,w_N,\qquad
Y=q_{\rm out}/(\kappa L)-\int w .
```

All field momenta and other field positions are unchanged. The added rms error is $\Delta q/(|\kappa|L)$. Define $d=\kappa^2\langle p^2\rangle$. Independence and centring eliminate the gradient cross term, hence
$$
d\ge\frac{1}{4L^2\epsilon^2},\qquad
\Delta E_{\nabla T}=\frac{d C_N}{2}\ge\frac{C_N}{8L^2\epsilon^2}. \tag{2}
$$
A Gaussian with $\Delta q=|\kappa|L\epsilon$ and $\Delta q\Delta p=1/2$ attains the **increment** in (2). Any pre-existing clock gradient energy adds to it. For $\epsilon=10^{-13}$ the rms translation coefficient of $T/L$ is at least $5\times10^{12}/L^2$.

The pulse can move the clock back into switching range. In physical fields take $V(s,z)=m^2|\chi-g(s,z)\psi/m^2|^2/2$, where $s=T/L$ and $z$ is the normalized material position. In the pulse $s$ changes to $s+\kappa p w_N/L$. All arguments commute at this instant. With $U_{\rm in},U_{\rm out}$ the means of the integrated positive square immediately before and after the kick, the exact field work is
$$
\Delta E_{\rm fields}=\tfrac12 d C_N+U_{\rm out}-U_{\rm in}
\ge \tfrac12 d C_N-U_{\rm in}. \tag{3}
$$
Positivity alone leaves the sign of the interaction change open. If the controller can supply at most $W$ net work, $W+U_{\rm in}\ge C_N/(8L^2\epsilon^2)$ is necessary for this pulse.

For the [switch bounds](../Autonomous-Reader/Bound.md), $m\ge1/2$, $`\|g\|\le0.14,\ \|g_s\|\le6.3,\ \|g_{ss}\|\le1590`$, use Taylor's formula in $s$. The linear term averages to zero. Since $4(6.3^2+0.14\cdot1590)<1050$,
$$
|U_{\rm out}-U_{\rm in}|\le
\frac{d}{2L^2}\int w_N^2
\left(1590\langle|\psi||\chi|\rangle+1050\langle\psi^2\rangle\right).
$$
For example, if both pointwise rms amplitudes divided by $L$ are at most $0.002$, this correction is at most $`(d/2)\,3.40`$ for the ball by $`\|w_N\|_2\le\|w\|_2`$. This is conditional. Classical means alone do not establish it.

## 3. The sharp edge

For $b=4.25$ put $\beta=2\pi b/D$ and $r=|n|$. The ball transform at nonzero $k$ is $4\pi[\sin(|k|b)-|k|b\cos(|k|b)]/|k|^3$. Parseval gives

```math
C_N=\frac{4b^2}{D}\sum_{0<\|n\|_\infty\le N}
\frac{1}{r^2}\left(\cos(\beta r)-\frac{\sin(\beta r)}{\beta r}\right)^2 .
```

For this **cubical** cutoff the coefficient and an explicit remainder are

```math
I=\int_{[-1,1]^3}\frac{du}{|u|^2}
=24\int_0^1\!\int_0^1\frac{ds\,dt}{1+s^2+t^2},\qquad
\left|C_N-\frac{2b^2}{D}I N\right|
\le\frac{4b^2}{D}\left(237 H_N+223\right), \tag{4}
```

where $H_N=\sum_{j=1}^N1/j$. Use the largest absolute coordinate as radial variable in six pyramids for the integral identity.

* The sum of $r^{-2}$ differs from $NI$ by at most $130H_N$. Integrate over unit cubes about lattice points excluding the central cube. By scaling their integral is $NI$. On shell $`j=\|n\|_\infty`$ each difference is bounded by $5/j^3$ using $\sqrt3/(j-1/2)^3$ for $j\ge2$ and direct bounds for $j=1$. There are $24j^2+2$ points.
* For $\sum e^{2i\beta r}/r^2$ split by the first coordinate achieving the maximum absolute value and its sign. Fix the other two coordinates on each line. Along increasing dominant magnitude the phase increments $\delta$ are nondecreasing in $[2\beta/\sqrt3,2\beta]\subset(0,\pi)$. Partial sums of exponentials have magnitude at most $1+\cot(\beta/\sqrt3)<5$. Write each exponential as its forward difference times $(e^{i\delta}-1)^{-1}=-1/2-(i/2)\cot(\delta/2)$ and telescope. The multiplier has constant real part and monotone imaginary part. Partial summation with $r^{-2}$ costs at most five times its initial value. Transverse square shells have $8j$ points, giving $30(1+8H_N)$ overall.
* In $\cos^2$ the previous two errors each receive a factor $1/2$. The mixed term is bounded by $26H_N/\beta\le52H_N$, and the last by $52/\beta^2\le208$. Adding gives (4).

The [calculator](../../collection/Quantum-Trace/meter.py) encloses $I$ with rational arithmetic by integrating powers of $(1-s^2-t^2)/2$, whose absolute value is at most $1/2$. It checks finite Fourier sums separately. Thus $C_N/N\to11.5511557307$ to displayed precision. The least gradient increment in (2) at the required error is asymptotically **$1.44389447\times10^{26}N/L^2$**. For $N=128$ the direct sum gives $C_N\simeq1484.14$. At fixed $L$ this excludes a cutoff-independent gradient budget for this sharp pulse. A simultaneous increase of $L$ changes the test.

## 4. Smooth collection and an outgoing shell

In the classical continuum experiment all label sources lie at $r\le1.01,\ 0\le t\le1.51$. At time three the massless retarded kernel has support on the cone surface. The perturbation and its velocity therefore vanish off **$0.48\le r\le4.01$**. The cube avoids returns from periodic copies. After baseline subtraction either of these profiles gives the same classical integral.

1. Keep unit weight through $4.10$ and decrease to zero by $4.25$.
2. Also set the weight to zero through $0.25$ and increase to one by $0.45$. This collects the outgoing shell while excluding the central probe ball in the continuum profile.

The least continuum gradient integral for a radial transition from $a$ to $b$ is $4\pi/(1/a-1/b)$ by radial Cauchy–Schwarz, with equality for an affine function of $1/r$. The two disjoint transition costs add. For these continuous piecewise smooth profiles $C_N$ increases to the continuum integral by Parseval. For genuinely smooth profiles narrow the transition intervals by $0.01$ at each end and convolve with a nonnegative smooth radial kernel of unit mass supported inside radius $0.01$. The prescribed plateaux survive and the gradient norm cannot increase.

| Profile | Continuum gradient integral | $L^2$ times minimum increment at $\epsilon=10^{-13}$ |
|---|---:|---:|
| Optimal outer transition | 1459.79 | $1.82474\times10^{28}$ |
| Optimal shell transitions | 1466.86 | $1.83358\times10^{28}$ |
| Smooth outer construction | below 1684.52 | below $2.10565\times10^{28}$ |
| Smooth shell construction | below 1692.50 | below $2.11563\times10^{28}$ |

Alternatively use the [original smooth step](../Autonomous-Reader/Bound.md) $S(u)=[1+\exp(1/u-1/(1-u))]^{-1}$ on $(0,1)$ with constant extensions. The outer profile $S((4.25-r)/0.15)$ gives
$$
C_\infty=\frac{4\pi}{0.15}\int_0^1(4.25-0.15u)^2 S'(u)^2du
\simeq2392.36749 .
$$
The [quadrature](../../collection/Quantum-Trace/meter.txt) gives a limiting minimum pointer increment of $2.99046\times10^{28}/L^2$. Independently $0\le S'\le2$ and $\int S'=1$ give $C_N\le C_\infty\le8\pi(4.25)^2/0.15<3026.41$.

These alternatives measure different fluctuation operators. The finite Fourier projection has spatial tails. Smearing a truncated momentum field with the shell profile gives the projected observable exactly, yet the induced translation is still $w_N$. Approximate agreement in the interacting truncated dynamics needs a separate propagation estimate.

For $0.0009\le |x|\le0.001$, the classical first reading satisfies $|M_1|\ge0.0009(1-0.000096)$. Holding this denominator fixed, the pointer's contribution to the standard deviation of $-Q/M_1^2$ is at most $1.235\times10^{-7}$. This excludes random denominator errors and intrinsic field spread.

The impulse assumes collective access and an independent pointer. No mechanism here transports a record from the shell, generates a bounded finite-duration pulse, pays for pointer preparation, or stores the result. Reversing the whole measurement before retaining another record erases the shift. Equations (1)–(3) apply at inspection even if some energy is recovered later.

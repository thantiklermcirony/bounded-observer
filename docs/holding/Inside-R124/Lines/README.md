[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Lines/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When does a finite clock give back the bit?

[Guide](../README.md) · [Irregular spectra](Window.md) · [Numerical replay](../../../../papers/records-2026-12-25/Inside-R124/Lines/check.py) · [Exact preparation checks](../../../../papers/records-2026-12-25/Inside-R124/Lines/load.py) · [Results](../../../../papers/records-2026-12-25/Inside-R124/Lines/check.txt)

**A 4,096-level memory can look completely dephased at scales 4, 14 and 25, yet recover the sign with probability above 99.996% in between.** In the evenly spaced family below it takes exactly **10,144 levels** to keep the best spin-only reading at or below 51% throughout that interval. Checking the end alone could miss almost everything.

This number counts levels in a physical subsystem. R123's 28,167 counted equal intervals used by a later reader of a *continuous* spectrum to reach 90% at a single scale. They answer different questions.

## 1. Use a finite system from the start

Take the flat, expanding unit-coordinate homogeneous cell with $\hbar=c=1$, one conserved material current of unit occupation, number density $\nu=a^{-3}$ and Einstein coupling $\kappa=3/P_0$. Let the current carry two spin factors and a finite register with $N$ orthogonal internal levels. The latter has a diagonal radiation coefficient $\widehat P$ with eigenvalues
$$
 P=P_0+\delta x,\qquad |x|\le1,\qquad P_0=2^{40},\qquad\delta=2^{20}.
$$
Use the internal density operator $\rho=\nu^{4/3}(\widehat P+P_0 M(a))$ and pressure $\nu\partial_\nu\rho-\rho$. One realization of this reduction uses a normalized column $z$ carried by a conserved vector density $J^\mu$ with internal action

```math
 \int d^4x\left[\tfrac i2 J^\mu z^\dagger\overleftrightarrow{\partial_\mu}z
 -\sqrt{-g}\, z^\dagger\rho z\right].
```

Here $\nu=\sqrt{-g(J,J)}/\sqrt{-g}$, internal normalization is constrained and homogeneous quantization uses one total oscillator occupation. With $u=3\log a$ the rescaled lapse constraint is $-3\kappa p_u^2/2+2a^6\rho=0$. Solve for negative $p_u$ and take the positive matrix root. Changing from $u$ to $a$ gives the exact internal model

```math
 i\partial_a\Psi=2P_0\sqrt{\widehat P/P_0+M(a)}\,\Psi .
```

Thus the register loads enter the same root even in a coherent superposition. This is a specified reduced quantization in a $4N$-dimensional internal space. The continuous expansion parameter is retained. There is no ideal operator canonically conjugate to a bounded momentum. This branch uses only the homogeneous witness sector and supplies no spatial gates. [Cycle](../Cycle/README.md) separately treats the material boundary problem.

## 2. Write the bit, then store it

Take $j=\pm1$ as equiprobable eigenvalues of a source spin $Z_0$, the second spin initially in the positive $X$ direction, and register amplitudes of squared magnitudes $p_i$ independent of $j$. The reader sees only spin 1. In the writing interval $1\le a\le2$ choose
$$
 M=I+q(a)(4Z_0+sZ_1),\qquad q=(a-1)^3(2-a)^3(2a-3),
 \qquad s=182012220447/10^{18}.
$$
Write $r=1+P/P_0$ and $`\phi(k,r)=2P_0\int_1^2\sqrt{r+kq(a)}\,da`$. Reflection makes this phase even in $k$. For $D(P)=\phi(4-s,r)-\phi(4+s,r)$ the conditional Bloch vector at 2 is $(\cos D,-j\sin D,0)$. The unequal phase comes from the nonlinear root of additive energies.

The [rational calculation](../../../../papers/records-2026-12-25/Inside-R124/Lines/load.py) rechecks $|D-\pi/2|<1.2\times10^{-6}$ on the whole band. In the expansion in $q/r$ all odd powers integrate to zero and the remaining difference has strictly positive terms decreasing with $r$. The script uses exact integrals through power 20, a geometric tail with ratio bounded by $1/25$, and integer root and alternating arctangent enclosures. Thus $`1-7.2\times10^{-13}<y(P)=\sin D(P)\le1`$. The script also tests the writing pressure and sound speed on the entire coefficient range by Bernstein subdivision. For an eigenvalue $M$, three times the pressure in units of $P_0a^{-4}$ is $M-aM'$, and $dp/d\rho=[J-aJ']/(3J)$ with $J=4M-aM'$. Adding positive radiation preserves the inequalities.

For $a\ge2$ use $M=I+b h(a) Z_1$, $b=1/256$. On $2\le a\le4$, put $t=(a-2)/2$, $h=10t^3-15t^4+6t^5$, and thereafter $h=1$. This ramp matches to second order. Its bounds $a|h'|\le4$ and $a^2|h''|\le24$ imply $|J-4|\le8b$ and $|J-aJ'-4|\le44b$, with $`0<M-aM'<3M`$. The branch pressures and barotropic slopes are positive and subluminal in these units. General stability of the full coupled field theory is unproved.

The conditional spin rotation through scale $A$ is

```math
 \omega_A(x)=2P_0\int_2^A(\sqrt{r+bh}-\sqrt{r-bh})\,da .
```

The best success for a reader told $A$, using just the spin, is
$$
 p(A)=\frac{1+C(A)}2,\qquad C(A)=\left|\sum_i p_i y(P_i)e^{i\omega_A(x_i)}\right| .
$$
This follows by tracing orthogonal register levels and projecting on the difference of the two spin states. The axis can depend on $A$. A phase-blind observer need not achieve this optimum. Keeping a splitting on $Y_1$ instead preserves the original sign by commutation. Its choice remains a material input.

## 3. The evenly spaced family

Let $x_i=(2i+1)/N-1$ for $`0\le i<N`$, with weights proportional to $w(x_i)=\cos^2(\pi x_i/2)$. For $N\ge2$ the sum of these weights before normalization is $N/2$. For $N=1$ the single line preserves the contrast. These are actual energy eigenvalues with a calibrated amplitude envelope, not an observer's postprocessing.

Write $G_A=-\omega_A'(0)$ with derivative in $x$. For $4\le A\le25$,
$$
 G_A=G_4+B(A-4),\qquad
 B=\delta[(2-b)^{-1/2}-(2+b)^{-1/2}] .
$$
The ramp gives the analogous integral from 2 to 4 with $b$ replaced by $bh$. [Integer and rational bounds](../../../../papers/records-2026-12-25/Inside-R124/Lines/check.py) give

```math
 1448<G_4<1449,\quad B\simeq1448.15814,\quad
 31859.47796<G_{25}<31859.47799.
```

To reproduce the enclosure, expand the inverse roots at 2. Only odd powers of $h/512$ remain with coefficients $\sqrt2\binom{2n}{n}/4^n$. Integrate powers 1, 3 and 5 exactly and use the absolute geometric tail starting at 7. The positive gap of inverse roots at $r\pm z$ is the integral of $(r+v)^{-3/2}/2$ between $-z$ and $z$. All arguments exceed 1.99. Thus if $`G(x)=-\omega'_A(x)`$,
$$
 |G'(x)|\le\alpha G(x),\qquad \alpha=\tfrac{3\delta}{2P_0(1.99)} .
$$
Consequently $\sup|G'|\le\alpha G_A/(1-\alpha)<0.025$. Taylor's theorem gives
$$
 |\omega_A(x)-\omega_A(0)+G_A x|\le 0.0125 x^2 . \tag{1}
$$

**Every $N\le10141$ has a return.** Choose the first multiple of $\pi N$ at or above $G_4$. It lies within the window since $`2G_4<G_{25}`$ and $`10141\pi<G_{25}`$. The linearized phases are then all equal modulo $2\pi$. Projection on the common direction and $\cos z\ge1-z^2/2$ bound the actual contrast below by $1-(0.0125)^2/2-7.2\times10^{-13}>0.99992$. Only the *relative* phases align. The storage apparatus need not reset to its initial physical state.

## 4. Certifying the first design with no large return

For $N\ge10142$ the weighted second moment of $x$ is at most $1/3-2/\pi^2+4/N<0.14$. Integrate $x^2 w(x)$ and use a Lipschitz constant of 4 for the midpoint rule. By (1) replacing the actual contrast by the linear-phase result costs less than 0.001751, including the tiny write error and the frequency tails bounded below.

Set $d=\mathrm{dist}(G_A,\pi N\mathbb Z)$. The linearized contrast is unchanged on reducing the argument to $d$, since shifting it by $\pi N$ multiplies every summand by the same sign. The continuous transform of the envelope is
$$
 W(z)=\int_{-1}^1 w(x)e^{-izx}dx=\frac{\pi^2\sin z}{z(\pi^2-z^2)}
$$
with removable values filled in. Expand $w(x)e^{-idx}$ in its period-two Fourier series and sample at all the midpoints. Absolute convergence follows from the displayed transform. Only multiples of $N$ remain, giving the complex amplitude
$$
 \sum_{k\in\mathbb Z}(-1)^{(N+1)k} W(d+\pi Nk).
$$
All terms except $k=0$ together cost at most $200/(\pi N)^3<10^{-10}$. Indeed $d\le\pi N/2$, $|W(z)|\le 11/|z|^3$ there for the omitted frequencies and $\sum_{k\ge1}(k-1/2)^{-3}<9$.

* At 25 the distances for 10,142 and 10,143 are approximately 2.555 and 5.696. Reflecting the sine into $[0,1]$ and using $\sin t\ge t-t^3/6$ gives success above 0.8187 and 0.5203 respectively after accounting for all errors.
* For every $N\ge10144$ and every $A$ in the window, $d\ge\min(G_4,10144\pi-G_{25})>8.83788$. Thus $|W(d)|\le\pi^2/[d(d^2-\pi^2)]$. Including the errors gives success below 0.50906.

This proves the threshold without assuming monotone performance in the number of levels or sampling a narrow peak by luck. The [transcript](../../../../papers/records-2026-12-25/Inside-R124/Lines/check.txt) also contains floating-point comparisons using the nonlinear phase with the common rotation removed and $y$ replaced by 1. Those numbers illustrate the calculation. They do not certify the uniform statement.

## 5. What the number cannot say

Nothing forces equal spacing or the chosen envelope. [The horizon analysis](Window.md) shows why holding this design fixed can give a misleading picture of the necessary memory. Finite dimension and a finite number of *readable times* are different physical restrictions. The gravitational expansion law and calibration are inputs. The calculation does not infer the dimension of a real observer or the spectrum of the universe.

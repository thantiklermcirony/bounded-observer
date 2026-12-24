[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Root/Echo.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A material clock that counts sixteen records through a shared constraint

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Ongoing research**

[Main result](../README.md) · [What was invisible](Correlations.md) · [Material action](Matter.md) · [Inverse question](Inverse.md) · [Check](../../../../papers/records-2026-12-25/Inside-R125/Root/echo.py) · [Output](../../../../papers/records-2026-12-25/Inside-R125/Root/echo.txt)

## 1. What changed?

Sixteen imperfect records can hide the difference between a guaranteed majority and an occasionally catastrophic error. In the [untrimmed writer](Correlations.md), even coherent gravitational probes together with any four named records cannot resolve the preparations. That protection uses a specific degeneracy. Here the reader turns on **additive** energy splittings after the write, one term proportional to the record count and a second proportional to its own level. There is no direct record–meter product in the material density. The reduced generator is the square root of that density times a known scale factor. Its curvature couples the two.

We construct an internal meter with 17 levels. Two pulses of opposite sign cancel the leading unwanted phases and give a nearly exact controlled Fourier reading of the count. A second experiment, using one coherent pointer, can distinguish this dynamics from a device that measures a classical count and sends it on. A direct engineered interaction could imitate both results. The inference requires independent control of the matter law, time variable and measurement access.

**Scope.** This is a conditional prediction in one homogeneous expanding cell with the specified reduction. The copies are internal degrees of freedom. It is neither a claim of spatially separated gravity-mediated entanglement nor experimental confirmation of the quantization. The calculation gives a way of seeing the term responsible for the record, even when mean energy is uninformative.

## 2. The same material system after the writer has stopped

Take the [density law and expansion branch](Matter.md), with one kinetic line $P=P_0=2^{40}$ and background $u=2$. The initial writer acts on $2\le a\le3$. Its collective form with no middle-sector shortcut leaves each completed signed word intact or complemented as specified. Keep the meter factor inert until $a=4$ and include any common rest contribution in the background from the start.

Let $H_0$ be the number of zeros in the final pointer word. It is an observable on the bank without access to the source. Define
$$
 j=H_0-8,\qquad M=\frac{1}{16}\sum_{i=1}^{16} Z_i=j/8,\qquad
 L|\ell\rangle=\ell|\ell\rangle,\quad \ell=-8,\ldots,8 .
$$
On a known positive sign, $H_0$ is the number correct. On a negative sign it is sixteen minus the number correct. Without the sign label the meter cannot convert raw answers into correctness.

Use a pulse function $f(z)=64z^3(1-z)^3$ on $[0,1]$, zero outside. On $[4,34]$ put $s(a)=f((a-4)/30)$ and on $[34,64]$ put $s(a)=-f((a-34)/30)$. It and two derivatives join continuously. After the writer interval the density and Hamiltonian per unit scale are
$$
 \rho=P_0 a^{-4}G,\quad
 G=2[I+s(a)(\epsilon M+\lambda L)],\quad
 H_a=2P_0\sqrt G .
$$
All observables in the new density commute. The switch is a function of the material number density $\nu=a^{-3}$, so no external timing command is required. The splitting vanishes at the end. The parameter choices are
$$
 J_2=\int_4^{64}s(a)^2 da=\frac{20480}{1001},\qquad
 \epsilon=2^{-20},\qquad
 \lambda=\frac{16\pi\sqrt2}{17P_0\epsilon J_2}.
$$
The reader starts in the equal positive superposition of its 17 levels, a specified pure preparation. The final measurement uses a known phase reference within the degenerate meter. These are resources.

### Stress and signs

For $x=\epsilon j/8$, $y=\lambda\ell$, put $\Delta=\epsilon+8\lambda<2.514\times10^{-6}$. Thus $G$ is positive throughout. Dots below denote derivatives in $\ln a$. We have $|s|\le1$, $|\dot s|\le V=12(64/30)$, $|\ddot s|\le A=V+120(64/30)^2$ by differentiating the pulse. On each simultaneous eigenline with $g=G/2$ the pressure is $2P_0 a^{-4}(g-\dot g)/3$. The ratio of derivatives along that material line is
$$
 \frac{dp}{d\rho}=\frac{4g-5\dot g+\ddot g}{3(4g-\dot g)} .
$$
The three bounds $\Delta(1+V)<1$, $\Delta(4+5V+A)<4$ and $\Delta(8+2V+A)<8$ imply positive pressure below density, decreasing density, and derivative strictly between zero and one. They are checks on this homogeneous constitutive law, not a perturbative stability theorem for inhomogeneous matter. The pressure work relation in [Matter](Matter.md) is unchanged. No assertion of zero work follows from the switch returning to zero.

## 3. A useful phase survives the cancellation

Define the accumulated phase integral

```math
 \Phi(v)=2\sqrt2P_0\int_4^{64}\sqrt{1+s(a)v}\,da,\qquad
 B(x,y)=\Phi(x+y)-\Phi(x)-\Phi(y)+\Phi(0).
```

The unitary uses the **negative** of the accumulated phase. Removing the meter-only phase by calibration and ignoring the word-only phase for a count reading leaves $\exp[-iB(x,y)]$. Any term that is a sum of an arbitrary function of $x$ and an arbitrary function of $y$ cancels exactly in $B$. This holds for the linearized generator, including the entire common time dependence.

The mixed difference equals $xy$ times the average of $\Phi''(ux+vy)$ over the unit square in $u,v$. Differentiating gives

```math
 \Phi''(z)=-\frac{P_0}{\sqrt2}\int s(a)^2 [1+s(a)z]^{-3/2}\,da.
```

Equal opposite pulses replace the last factor by its even part. The second derivative of $(1+w)^{-3/2}$ is $(15/4)(1+w)^{-7/2}$. Taylor's theorem therefore bounds the relative departure from 1 by
$$
 R=\frac{15}{8}\frac{\Delta^2}{(1-\Delta)^4}.
$$
We used a slightly larger denominator exponent for a rational upper bound. Since $P_0\epsilon\lambda J_2/\sqrt2=16\pi/17$,
$$
 \left| B(x,y)+\frac{2\pi j\ell}{17}\right|
 \le \frac{2\pi |j\ell|}{17}R
 \le E=\frac{128\pi}{17}R<2.803\times10^{-10}.
$$
The small energies are relative to the very large chosen background. The gain uses that background explicitly. This construction is not an energy-free amplifier.

## 4. What the reader sees

After subtracting the meter-only phase, measure the Fourier basis
$$
 |b_j\rangle=\frac1{\sqrt{17}}\sum_{\ell=-8}^8 e^{2\pi i j\ell/17}|\ell\rangle .
$$
Different $j$ give orthogonal states by summing a finite geometric progression. At the correct answer the amplitude is an average of unit phasors within angle $E$ of one. Its real part is at least $1-E^2/2$. Every count, and hence every mixture of counts, has failure probability at most
$$
 \boxed{E^2<7.86\times10^{-20}.}
$$
Every pointer value is unchanged. Its coherence with a different count can become inaccessible to the bank alone. States within the same count are acted upon identically.

For a fair source, the output count distributions of preparations A and C in [Correlations](Correlations.md) have total variation $37/160=0.23125$ by summing the absolute differences of the symmetrized count weights and dividing by two. The decoded distribution is within $E^2$ of the underlying one for each preparation. Thus a reader given only the 17-level meter can distinguish A and C with equal-prior success at least $0.615625-E^2$. The sign alone is still a different question. Under an additive generator $B=0$, the meter state is independent of the bank and the best corresponding guess of A versus C is 50%.

This does not contradict the earlier impossibility. The meter now has access to the total $M$ through the matter law. Previously the hidden bank appeared only through its global flip. The new splitting is precisely the change in access.

## 5. A coherent challenge for the same device

Use a separate calibration input. Hold fifteen bits fixed with eight zeros and seven ones. Prepare the remaining bit in a superposition of its two values, so the count labels $j=0,1$ have equal amplitudes. Use the same pulses. The record-only phase is now a one-bit phase, removable by a local setting. After the two separate phase corrections the ideal state is
$$
 (|j=0\rangle|b_0\rangle+|j=1\rangle|b_1\rangle)/\sqrt2 .
$$
The actual state vector differs in norm by at most $E$ since each component changes by at most $E$ times its modulus. Define $Z_B,X_B$ as the two real Pauli operators on the indicated meter subspace and zero on its complement. Define $Z_A,X_A$ on the single variable bit in count order. Test on separate preparations
$$
 W=\langle Z_A Z_B\rangle+\langle X_A X_B\rangle .
$$
Any separable state gives $W\le1$ by Cauchy–Schwarz for the two local Bloch vectors and convexity. The ideal value is 2. The observable has norm at most 2, so the phase bound gives $W\ge2-4E$. Reading the count classically and then preparing a meter while retaining only a classical correlation cannot pass. A direct entangling interaction, an unaccounted shared quantum resource or a different constraint with the same mixed phase could pass. This is a trusted-device entanglement witness. There is no spacelike Bell test here.

## 6. Sensitivity, checks and limits

The [exact arithmetic certificate](../../../../papers/records-2026-12-25/Inside-R125/Root/echo.py) bounds the specified coupling and mixed phase by rational inequalities. The numerical evaluation integrates a truncated even series at high precision and cross-checks sample phases by quadrature before an independent discrete Fourier calculation. The ideal error bound is analytic. The drift values are simulations. The drift affects only the pointer coefficient, holding the meter calibration fixed.

| Relative pointer drift | Worst calculated count error |
|---:|---:|
| 0 | $3.66\times10^{-22}$ |
| 0.01% | $2.10\times10^{-6}$ |
| 0.1% | $2.10\times10^{-4}$ |
| 1% | 0.02081 |
| 5% | 0.42617 |

The sensitivity is real. The displayed ideal accuracy presumes the exact reduced Hamiltonian, pulse shape, magnitude, initial state and read basis. Actual uncertainty in these need not be anywhere near the ideal remainder. The coherent drift calculation also corrects for the true local phases. Without that information its witness could be smaller.

The pulse schedule and the internal meter are specified, including their stress. There is no derived mechanism here for preparing all controls, retaining an external calibration across multiple trials or uniquely selecting the cosmological time and quantization. Distinguishing the square-root response from other nonlinearities is addressed in the [inverse problem](Inverse.md). [Lean](../../../../papers/records-2026-12-25/Inside-R125/Root/Echo.lean) checks selected steps. [Dependencies](../../../../papers/records-2026-12-25/Inside-R125/Root/Echo-log.txt) · [Numerical transcript](../../../../papers/records-2026-12-25/Inside-R125/Root/echo.txt)

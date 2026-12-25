[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Readout/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What must the source pay before a probe arrives?

[Finite source calculation](../../../../papers/signal-2026-12-25/Inside-R139/Readout/check.py) · [Numerical checks](../../../../papers/signal-2026-12-25/Inside-R139/Readout/check.txt) · [Lean algebra](../../../../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean) · [Dependency report](../../../../papers/signal-2026-12-25/Inside-R139/Readout/Cost-log.txt) · [Coherent recovery](../Clock/README.md)

This section assumes quantum dynamics and a specified preparation. The result applies to a **phase-conjugating response**. There is no general rule charging a quantum for every observation.

## 1. A test with two real quadratures

Use a normalized input wave packet of mode $a$, all other inputs in a fixed state independent of the probe, and a normalized orthogonal output packet annihilated by $b$. Start the input in a coherent state with small amplitude $z$. Include apparatus, references, external energy supplies and a purification of any mixed states in the description. Write $|\Psi_j\rangle$ for the total final state with $j=0,1$ quanta in that packet initially. Assume a common isometric evolution for the two preparations and finite moments for this derivative. Then

$$
\langle b\rangle_z=\langle b\rangle_0+
z\langle\Psi_0|b|\Psi_1\rangle+
\bar z\langle\Psi_1|b|\Psi_0\rangle+O(|z|^2).
$$

A finite input superposition of vacuum and one quantum with coefficients proportional to $1,z$ gives the same first derivative. This version only needs finite moments on the two inputs. Opposite real inputs and opposite imaginary inputs let one estimate the separate derivatives. For $z=x+iy$, $(\partial_x+i\partial_y)\langle b\rangle/2$ at zero is the conjugating coefficient $\beta$.

The two final vectors are orthogonal. Cauchy–Schwarz therefore gives

```math
\boxed{|\beta|^2\le\|(b-\langle b\rangle_0)\Psi_0\|^2
=n_0-|\langle b\rangle_0|^2\le n_0.}
```

Here $n_0$ is the mean number of **output** quanta for an empty selected input. A passive conversion proportional to $z$ can have no vacuum output at all. The bound for $\bar z$ holds even for nonlinear evolution with depletion. It does not require Gaussian statistics, a linear amplifier at high signal or negligible source changes. It does require independent preparation of the probe. Postselection and normalization of selected runs can break this inference.

The distinction between conjugation and passive transfer is familiar from [Cerf and Iblisdir](https://arxiv.org/abs/quant-ph/0012020) and [Caves on quantum amplifier noise](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.26.1817). Here we use only the local derivative. For several orthogonal one-quantum input possibilities, Bessel's inequality bounds the **sum** of squared conjugating derivatives into one output by the same centred occupation. Separate tests of the same output cannot each spend its entire noise budget independently.

## 2. A limit on a proposed quantum extension of the clock

The [field calculation](../Packets/README.md) determines the coefficient from a negative-frequency input to a positive-frequency output. In a regulated canonical quantization of this **quadratic time-dependent variation**, it is the coefficient of an input creation operator. For example, take finite oscillators with canonical commutators and a positive frequency convention at preparation and readout. Real and imaginary quadrature evolution is the same linear map as in the classical calculation. Choose free reference packets at both times. The frequency convention is important when a pump is present. No global unitary transformation between infinite-volume vacua of a massless continuum is assumed. Numerical periodic runs include a zero-mode drift. A finite canonical treatment can prepare this mode as a normalizable Gaussian with an arbitrary positive reference frequency. It is excluded from the hard packets. An outside-wall regulator is another option.

A different, stronger question is whether a **fully autonomous, energy-conserving quantum apparatus** can reproduce this gain using only the energy attributed to the classical clock. We can rule out the following conjunction.

1. At the empty-probe preparation, the entire available excitation energy above the chosen ground state is at most $16\alpha$ in the classical units. Other resources provide no net energy. This adopts the classical breather's budget as a hypothesis.
2. At readout the positive-frequency band represents free quanta with energy at least $`\hbar\omega_*>0`$ each and a nonnegative remainder of the energy. Scattering to a separated receiver is one way such a budget could be meaningful. An arbitrary instantaneous decomposition in an interacting region need not satisfy it.
3. For a fixed slow time $T\ge12$, the physical conjugate derivative approaches the classical mixed-packet value as $\alpha\to0$ at fixed nonzero $\hbar$. The receiver accesses the same normalized wave packet. The actual laboratory time is $T/\alpha$, and the size of the packet also diverges.

By item 2 and the previous result, $`16\alpha\ge\hbar\omega_*|\beta_{\rm phys}|^2`$. Items 1 and 2 force that response to zero. Yet item 3 and the [threshold theorem](../Gain/README.md) require

$$
\liminf_{\alpha\to0}|\beta_{\rm phys}|^2\ge (T/40)^2 .
$$

These limits are incompatible. The selected band is $|p-k|\le0.32$ with $k\to1/\sqrt2$, so $`\omega_*=0.35`$ works for sufficiently small $\alpha$ in the free spectrum. More generally, if the absolute complex response error relative to the limiting target is at most $\delta$, the required **total** energy budget is at least $`\hbar\omega_*\max(0,T/40-\delta)^2`$. This is a necessary condition. It gives no finite-$`\alpha`$ error constant.

This obstruction has familiar possible resolutions. A pumped calculation can draw energy from the prescribed time dependence. A physical clock may depart from the classical response, become entangled with the field or deplete. A receiver may use other energy. A well-resolved classical limit may require $\hbar$ to decrease too. The calculation establishes a conflict among the three conditions, without selecting the resolution, proving actual radiation from a quantum breather, or requiring energy loss on every nondestructive readout.

## 3. How much does a finite source's phase matter?

Take the resonant triple of modes pump $c$, partner $a$ and receiver $r$, with $\omega_c=\omega_a+\omega_r$. Assume the counts $n_c+n_a$ and $n_c+n_r$ are conserved. Use $b=r$ and independent pump $|\psi\rangle=\sum_{n=0}^N c_n|n\rangle$, $p_n=|c_n|^2$, with a phase convention shared with the probe. No extra active source participates. Pump number coherence is a physical resource.

Let $d_n$ be the receiver occupation for empty input conditional on pump level $n$. Then $0\le d_n\le n$. The emitted pair count in the empty-probe run is $D=\sum p_n d_n$. Acting with $r$ sends sector $(n,n)$ to $(n,n-1)$, exactly the sector for one seeded $a$ quantum and pump level $n-1$. Only neighbouring pump coherences enter. Thus

$$
|\beta|\le\sum_{n=1}^N\sqrt{p_{n-1}p_n d_n}
\le\sqrt{(1-p_N)D}.
$$

With a number-diagonal pump, the conjugating derivative vanishes identically by the sector rule, although $D$ can stay unchanged. This concerns the mean amplitude in the independent output. [Joint access to a preparation reference](../Reference/README.md) permits other measurements.

### The sharp boundary at fixed spend

Write $x_n=\sqrt{p_{n-1}}$, $u_n=\sqrt{np_n}$ and $y_n=\sqrt{p_n d_n}$. For a ceiling $D$, maximize $\sum x_n y_n$ with $0\le y_n\le u_n$ and $\sum y_n^2\le D$. The solution is

$$
y_n=\min(t x_n,u_n).
$$

Increase $t\ge0$ until the budget is used or every coordinate with positive $x_n$ saturates. For fixed $t>0$ this choice maximizes $2t x_n y_n-y_n^2$ independently in each interval. Summing proves optimality for equal or smaller spend. If the requested spend is exact and larger than useful saturation, distribute the excess over the zero-weight coordinates, up to the total available capacity. The zero-budget case is immediate.

The first inequality is simultaneously attainable by arbitrary sector-preserving unitaries. In sector $(n,n)$ map the empty input to a superposition of no conversion and full conversion with probability $d_n/n$ for full conversion. In sector $(n,n-1)$ map the one-seed input to the normalized result of applying $r$ to that converted output whenever it is nonzero. The sectors are distinct. Choose phases for constructive interference and extend the maps to unitaries on each sector. This is a kinematic boundary. A given local Hamiltonian need not implement the optimizing transformations.

### A dynamical check

The code also exponentiates $H_{\rm int}=\hbar\chi(ca^\dagger r^\dagger+c^\dagger ar)$ on its actual finite sectors. With $j$ seed quanta, the basis $|n-l,j+l,l\rangle$ has adjacent coupling $\sqrt{(n-l)(j+l+1)(l+1)}$ in units of $\hbar\chi$. This is the resonant three-mode approximation, distinct from quantizing the full field. See [pump depletion in a trilinear Hamiltonian](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.110.013712).

For a pure pump with binomial probabilities at cutoff 12 and zero relative phases, $\chi t=0.25$ gives $D=0.40815$ and $|\beta|=0.63286$, near the allowed 0.63879. At $\chi t=1.6$, $D=1.23476$ and $|\beta|=0.70681$ against a boundary of 1.11104. In both cases the dephased preparation has identical $D$ and zero $\beta$. The replay checks 6,561 allowed allocations for a smaller source. The Lean file checks the real-coordinate Cauchy bound after phase alignment, the constrained maximization inequality and separate [file identities](../Clock/README.md).

# What can be recorded between two ticks?

**Daniel John Murray · The Bounded Observer · R243 · Retarded response and quantum interpretation**

[Guide](README.md) · [Geometry](Geometry.md) · [Finite example](Tilt.md) · [Observer](Observer.md) · [Calculation](pulse.py)

We need a way to measure the scalar $I$ in the local signal equation. A timing test alone does not do this. A calibrated early source and a later amplitude measurement do. The same response also appears in an ordered pair of quantum operations under an explicit quantization assumption.

## 1 · A finite source and a finite receiver

Use the density $K$ of [Geometry](Geometry.md) on a smooth signal-free solution. Couple a compact source density $j$ to the field via $+\int j\psi$. Normalize $j$ and a second detector density $k$ to unit integral, with both nonnegative. We study the retarded derivative of $\int k\psi$ with respect to the amplitude of $j$, with no incoming disturbance. Under a change of coordinates use the transformed densities. Arbitrary rescaling of the source or field would change the numerical answer.

On a regular patch choose characteristic coordinates $u,v$ for the signal cone, increasing to the future. In two dimensions the two null direction fields can be integrated locally. Choose orientation so the only nonzero entries are $K^{uv}=K^{vu}=I=\sqrt{-\det K}$. Write $Z=\sqrt I$ and $\phi=Z\psi$. The equation is

$$
 \partial_u(I\partial_v\psi)+\partial_v(I\partial_u\psi)=j,\qquad
 \partial_u\partial_v\phi-V\phi=\frac{j}{2Z},\quad V=Z_{uv}/Z .
$$

Assume the rectangle from every source point $p$ to every detector point $q$ lies inside the patch and both coordinates strictly increase. Require that there is no additional causal path through a boundary or around a compact longitudinal direction. The retarded response kernel between those points is

```math
 G(q,p)=\frac{R(q,p)}{2Z(q)Z(p)},\qquad
 R(q,p)=1+\int_{[p,q]} V(y)R(y,p)\,du\,dv .
```

This follows by integrating the canonical equation from the two incoming sides and superposing the source elements. Each successive integral uses ordered coordinates in both directions. If $m$ bounds $\sup|V|\Delta u\Delta v$ on each rectangle, the $`n`$th term is at most $m^n/(n!)^2$. The resulting series converges uniformly, the same estimate on a difference proves uniqueness, and

$$
 |R-1|\le e^m-1,\qquad |R-1|\le m/(1-m)\quad (m<1).
$$

If $I_{\min}\le I\le I_{\max}$ on both supports and $\delta<1$ bounds $|R-1|$, then the integrated response $\Gamma=\int k(q)G(q,p)j(p)$ satisfies

$$
 \frac{1-\delta}{2 I_{\max}}\le\Gamma\le\frac{1+\delta}{2I_{\min}}.
$$

For a small interior timelike separation near a regular event the limit is $1/(2I)$. In an unweighted flat plane it is $1/2$, which also checks the source factor of two. A spacelike-separated pair has zero retarded response. This is a two-dimensional statement for the coherent transverse mode. Point sources in four spacetime dimensions need a different Green function.

On a homogeneous tilted cell, use acoustic time $d\tau/dt=\sqrt{C/B}$ for $K=\mathrm{diag}(B,-C)$. Then $I=\sqrt{BC}$, $u=\tau-z,v=\tau+z$, and $V=Z_{\tau\tau}/(4Z)$. [Tilt](Tilt.md) supplies a finite example with a nonzero gravitational clock.

## 2 · The independent quantum premise

Quantize only the linearized signal on this background with its canonical symplectic form, retaining the coherent transverse mode and taking $\hbar=1$. Use a real lift of the field in this experiment. Zero modes, if present, need a regular state on the smeared variables. For spacetime smearings write $\Phi_j,\Phi_k$ for the free Heisenberg fields. The advanced minus retarded commutator convention and the specified ordering give

```math
 [\Phi_j,\Phi_k]=i\Gamma\,{\bf1}.
```

One can fix the sign by taking $\pi=B\dot\psi$, $[\psi(z),\pi(z')]=i\delta(z-z')$ on an initial slice. The derivative in the later argument of the commutator starts at $+i/B$ times the delta, so its forward solution is $i$ times the retarded kernel. Equivalently impose the Weyl relations for smeared observables directly. For context see [Fewster and Verch on scalar field algebras](https://arxiv.org/abs/1109.6732) and [their account of local measurement](https://arxiv.org/abs/1810.06512). The reduction and inequalities above are derived for the stated probe action.

Take $U(t)=\exp(i t\Phi_j)$ and $V=\exp(i\Phi_k)$. The time parameter $t$ here is a **source strength**. For linear coupling the time ordered exponential differs from the ordinary exponential by a scalar phase, since every field commutator is central. It cancels in conjugation. Thus

```math
 U(t)^* V U(t)=e^{it\Gamma} V,\qquad
 \langle U(t)^* V U(t)\rangle=e^{it\Gamma}\langle V\rangle .
```

The second identity compares two chronological trials. The earlier source acts or does not act. A later controlled unitary and two quadratures of a reference qubit would read the real and imaginary parts of $\langle V\rangle$ in separate repetitions. This assumes that control and phase reference are available and calibrated. A common source-independent phase drops out of the ratio. If $\langle V\rangle=0$ the ratio is unavailable. To avoid phase wrapping restrict $|t\Gamma|<\pi$ or sample enough strengths to track the phase.

The operator identity is stronger than those two recorded numbers. It implies a scalar group commutator on every initial state. Inferring that identity from one visible rotation would be an error. [Observer](Observer.md) gives an exact finite counterexample and the resource cost of the visible response. These identities require canonical quantization. The classical experiment already measures $\Gamma$. A common measured phase by itself does not distinguish quantum theory from a classical wave and a phase-sensitive detector.

The pulse experiment uses a prescribed source on an exact background followed by linear response. It does not include the stress of a finite apparatus used to create an arbitrarily strong displacement. Claims about an entire scan apply to the mathematical linear theory or to separately verified preparations in its range.

## 3 · A reflected signal and a six-leg term

Work first at fixed flat geometry and constant area. Let small smooth incident material waves have amplitude $\epsilon$, with $p=\epsilon^2 P(u)/H+O(\epsilon^4)$, $q=\epsilon^2 Q(v)/H+O(\epsilon^4)$ as in [Geometry §4](Geometry.md). Here $P,Q$ are squared gradients of the unit-amplitude canonical profiles. Compare outgoing rays in signal characteristic coordinates, fixing the input labels. On the finite patch these differ from metric null coordinates by $O(\epsilon^2)$ with controlled derivatives. The determinant has no second-order term, so the relabeling changes its fourth-order term only at order six. After dividing $Z$ by its constant value $\sqrt{B_0}$,

$$
 Z/\sqrt{B_0}=1+\epsilon^4\frac{\beta(1-\beta)}{H^2}P(u)Q(v)+O(\epsilon^6).
$$

For an incident canonical signal $f(u)$ and no incident left signal, integrate the linearized canonical equation past the support of $P$. The left-moving term at order four is

```math
 \phi_4^{\rm left}(v)=
 -\frac{\beta(1-\beta)}{H^2} Q(v)\int P(u) f'(u)\,du .
```

The formula assumes compact incident supports and an outgoing interval beyond the incident right wave. The second-order shift of the transmitted right wave is not a left reflection. Pair the last expression with $-2g'(v)$ and integrate. The result is $4\beta(1-\beta)I_1/H^2$ with $`I_1=\tfrac12\int P Q f'g'\,du\,dv`$. This agrees with the independent retarded calculation in [Exchange](Exchange.md), which also evaluates the leading change from allowing gravity to respond. The same difference of contact and exchange coefficients appears in the regular flat six-leg tree. The calculation uses coherent pulses. Converting this response into a probability for a specified number of particles calls for additional matching.

[Calculations](pulse.txt) · [What happens to the physical twist](Dual.md)

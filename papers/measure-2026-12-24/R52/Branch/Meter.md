# Two actual output registers in the scale evolution

**R52 · Finite reader with the cost of the interaction inside the square root**  
[Constraint](README.md) · [Selected Lean bounds](Reader.lean) · [Occupation bounds](Local.md) · [Three pulses](Pulse.md) · [Arithmetic](meter.py) · [Output](meter.txt)

The preceding calculation tests an instantaneous ideal read. We can also leave two finite records without any intermediate projection. A single late inspection of the two registers finds the correct early sign with a blank second pointer in the first register, and both correct return signs in the second, with probability **above 99.98%**. This is conditional on the following design. Its requirements on density control, size, pulse strengths and isolation are severe.

## 1. Hardware and timing

Use the [quantized expanding branch](README.md), $\lambda\in[1/4,1]$, $J\ge10^{26}$ effective spins. Increasing the number of tracks and the initial volume proportionally keeps the load fixed. One local reader looks at two specified private tracks. Each of its two new output registers has a ready state and nine orthogonal outcomes, all degenerate when idle. The fixed baseline energy of the apparatus, if any, is part of the assumed background. At the early question the code reports blank, positive or negative on each pointer. At the late question it reports no completed return, positive return or negative return on each. This is a function of two stationary five-state pointers.

Put $y=\log b$ and $x=e^{-y}$. End the two reads at the scale values
$$
 x_e=\frac{\rho}{1-\epsilon^2-2\epsilon/\sqrt3},\qquad x_l=1/4 .
$$
Each read consists of three consecutive intervals of length $w=10^{-14}$ in $y$, ending at the specified scale. The time dependence is a prescribed function of scale in the matter Hamiltonian, for example through the ratio of conserved material density to its initial value $x^3$. There is no use of the measured sign or a precomputed proper-time trajectory in this schedule. A physical device resolving such a narrow window is not established.


On each interval add a positive term to the **matter** energy inside the square root,

```math
 V(y)=G(y)P_\phi,\qquad
 G(y)=\frac{2\pi h_*}{w}\sin^2\!\left(\frac{\pi(y-y_{\rm start})}{w}\right),
\qquad h_*=\begin{cases}1.149&\text{early}\\1.017&\text{late}.\end{cases}
```

Use phases $0,2\pi/3,0$. Conditional on pointer code $a$, the projector is $(I-X_\phi)/2$ in the plane of ready and $a$, zero on the other output states, where $X_\phi$ sends ready to $e^{i\phi}|a\rangle$ and conversely with conjugate phase. The whole controlled projector $P_\phi$ is diagonal in the pointer labels. It preserves the legal track subspaces. The two readout windows address different output registers. The code is stored after the pulse ends. A subsequent measurement can inspect both registers jointly. There is no irreversible operation in the evolution.

The peak extra energy in units of $H_0$ is bounded by $`2\pi h_*/w`$. The volume variation of this term gives additional pressure $-x^3\langle V'\rangle/(3\mathcal A)$ in the usual normalized units. It can have either sign. Since $\mathcal A=J\Omega/\lambda\ge10^{32}$ and $`\|V'\|\le2\pi^2 h_*/w^2`$, the **spatially averaged** absolute pressure addition is below $0.00011$ on both windows. This is the explicit term at fixed state before reduction. It does not bound the change in the rest of the state, a local pressure or the cost of building the switching mechanism. This estimate is why the large volume is specified. The scale clock, homogeneous reduction and choice of coupling are assumptions.


## 2. An estimate against the exact generator

Write $F_y(H)$ for the square-root generator in [the branch calculation](README.md). Use the full unqueried state $\psi(y)$ including the active tracks. Split its matter Hamiltonian into $H_0^{\rm rest}$ for all other tracks (denoted below by $H_r$) and $H_t$ for the two addressed tracks. They commute and

```math
 0\le H_t,\qquad \|H_t\|\le L=256\Omega(1+\epsilon^2+\rho)<3.85\cdot10^8
```

on the legal subspace. For positive operators $D,E$,

```math
 \|F_y(D)-F_y(E)\|\le \|D-E\|.
```

Indeed put $S,T$ equal to the two positive square roots before their common prefactor, each bounded below by one. The difference $Z=S-T$ solves $SZ+ZT=S^2-T^2$. Integrating $e^{-sS}(S^2-T^2)e^{-sT}$ from zero to infinity yields $Z$ and bounds its norm by $`\|S^2-T^2\|/2`$. This works without commutation.

Use the reference energy per effective spin in units of $\Omega$,
$$
 e_c(y)=(1-c)E_+(y)+c E_-(y),\quad c=0.0016,\qquad
 h_c(y)=\sqrt{(1+x^3)^2+\lambda x^3e_c(y)}.
$$
For a read ending at $Y$ take $W$ to be the ideal controlled pulse unitary driven by $G P_\phi/h_c(Y)$ from the start of that read, acting on pointers and an output register only. It preserves history configurations. In particular $W$ commutes with $H_r$. The reference state during that read is $W(y)\psi(y)$ with an initially ready output.


The norm of its Schrödinger residual for $F_y(H_r+H_t+V)$ is at most

```math
 2L + G\left\|\left(\bar h^{-1}-h_c(Y)^{-1}\right)\psi(y)\right\| ,
```

where $h(D)=\sqrt{(1+x^3)^2 I+x^3 D/\mathcal A}$ and
$\bar h=[h(H_r)+h(H_r+G I)]/2$.
Indeed, dropping $H_t$ from both generators costs at most $2L$. The difference $F_y(H_r+V)-F_y(H_r)$ then equals $G P_\phi/\bar h$ by scalar rationalization on each projector block. The residual uses $P_\phi W$ as a contraction commuting with all rest variables. No assumption that $P_\phi$ commutes with $H_t$ has entered.

Use the [collective state estimate](README.md) on the **unqueried** state. On that state the normalized full Hamiltonian differs from $e_c$ in norm of its action by at most $g\cdot0.00028$. All denominators are at least one, and $|h_c'|\le9$. Rationalizing the roots gives

```math
 \left\|(\bar h^{-1}-h_c(Y)^{-1})\psi(y)\right\|
 \le \frac{x^3}2\left(g\cdot0.00028+\frac{L+G}{\mathcal A}\right)+27w
 < 0.00000061 .
```

Here $h(H_r)$ and the full unqueried energy commute at each fixed scale. The last bound uses $x<0.513,\ g<0.025$ on the early window and $x<0.251,\ g<0.252$ on the late one. Integrating the residual gives an error at most

```math
 6w L+3\pi h_* (0.00000061) < 0.000030
```

in vector norm per read. This follows by pulling the reference state back with the actual unitary.


## 3. What is left in the registers

The two intervals of possible $h_c(Y)$ give $`|h_*/h_c(Y)-1|<0.016`$ for every load. The [three-pulse estimate](Pulse.md) gives a norm error below $0.000023$ for writing any requested code into a ready register up to a common phase independent of the code at fixed load. Coherent superpositions of different loads are outside this argument. Only the comparison uses $h_c(Y)$. The actual Hamiltonian uses the same two $`h_*`$ values for both loads.

If the desired pointer code at $Y$ would have failed with probability $a$ in the unqueried state, an ideal copy differs in vector norm by $\sqrt{2a}$ from leaving the unqueried state untouched and writing the desired code with certainty. The labels are orthogonal on every failing component. Apply this comparison twice. The old error propagates with unchanged norm under the actual unitary. Only the fresh comparison needs the unqueried state.

The [two-track bounds](Local.md) give early and late values of $a$ at most $0.00002494$ and $0.000007994$. The norm distance to the desired product of records and the unqueried final state, up to phase, is bounded by
$$
 2(0.000030+0.000023)+\sqrt{2(0.00002494)}+
 \sqrt{2(0.000007994)}<0.01118 .
$$
The probability outside the correct record subspace is below $0.000125$. The labels remain readable at all later scales since the generator no longer acts on the idle output registers. The result does not certify an ideal clock, environmental robustness, reuse or a physically acceptable local stress tensor.

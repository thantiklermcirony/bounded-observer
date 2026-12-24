[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R126/Scattering/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much of the expanding wave can come back?

**Daniel John Murray · R126 · 25 December 2026 · Research draft**

[Constraint](../Cell.md) · [Device](../Device/README.md) · [Time readout](../Time/README.md) · [Arithmetic](../../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.py) · [Scalar proof](../../../../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R126/Scattering/Scatter-log.txt)

The scale equation has two directions of motion. Choosing the expanding root and forgetting the second direction can change the result. The following comparison treats the full-line scattering preparation separately from the [positive-volume packet](../Packet/README.md). Attach free leads to the two reference planes $a=1,100$. The left lead is a boundary condition used for an incident wave, with no cosmological meaning assigned to negative scale.

## 1. Transfer across one pulse

For clock offset $|q|\le Q=1024$, one eigenchannel on a slot satisfies
$$
 \psi''+k^2\psi=0,\qquad k=2P\sqrt{G+q/P}>0 .
$$
Use $\theta' = k$ and set
$$
 F=\tfrac12 e^{i\theta}(\sqrt{k}\psi+i\psi'/\sqrt k),\qquad
 B=\tfrac12 e^{-i\theta}(\sqrt{k}\psi-i\psi'/\sqrt k).
$$
The forward wave has negative phase slope. Differentiation gives
$$
 F'=cB,\qquad B'=\bar c F,\qquad c=\frac{k'}{2k}e^{2i\theta}.
$$
The flux $|F|^2-|B|^2$ is constant. For unit forward, zero backward at the left, integrate both equations to bound $\sup|B|\le \eta\sup|F|$ and $\sup|F-1|\le\eta\sup|B|$, where $\eta=\int|c|$. Thus if $\eta<1$ then $\sup|B|\le\eta/\sqrt{1-\eta^2}$ and $\sup|F-1|\le\eta^2/\sqrt{1-\eta^2}$. The conjugate solution supplies the second column. Eliminating incidence from the right gives transmission $1/\bar F_{\rm end}$ and reflection $-B_{\rm end}/\bar F_{\rm end}$ in these frames. The [formal scalar result](../../../../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean) derives this estimate including the equations and endpoint conditions, assuming the fundamental solution. Scalar transfer estimates have established precedents, including [Visser](https://arxiv.org/abs/quant-ph/9901030) and [Boonserm and Visser](https://arxiv.org/abs/0901.0944).

## 2. Exact transfer when the pulse bases differ

At a slot boundary $G=2I$ so the normalization of every channel is the same and the basis change is unitary on both directions. Keep all forward and backward phases in block-diagonal propagation. In its interaction picture the remaining generator has only off-diagonal blocks, adjoints of each other with norm bounded by the largest $|k'/2k|$ at that point. This follows by conjugating the scalar coupling matrices by the two accumulated unitary propagators. It works for the different, generally noncommuting, gates because the eigenbasis is constant within each slot. A continuously turning eigenbasis within a slot would require a new bound.

Write $z=G/2-I$, $m=1+q/(2P)$, $g_{\min}=1-\delta-Q/(2P)$ using the echo bound $\delta$ which exceeds the ordinary gate shift $`g_*`$. Then $|k'/2k|=|z'|/[4(m+z)]$ on each line. The polynomial profiles have one maximum each, giving total variation twice the peak for each lobe. The integral of the maximum coupling therefore satisfies

```math
 \eta\le(4\delta+16 g_*)/(4g_{\min})<2.6\times10^{-6}.
```

The ordered exponential in the interaction picture has block form $`\begin{pmatrix}A&B\\ C&D\end{pmatrix}`$. Ordered $n$-fold integrals have norm at most $\eta^n/n!$. Odd products are off diagonal and even products diagonal. Hence $`\|A-I\|,\|D-I\|\le\eta^2/(1-\eta)`$ and $`\|B\|,\|C\|\le r=\eta/(1-\eta)`$. Conservation of forward minus backward norm gives $D^\dagger D=I+B^\dagger B$, so $`\|D^{-1}\|\le1`$. These are finite channels. Eliminating right incidence gives reflection bounded by $r$ and a forward map $A-BD^{-1}C$ within $\eta^2/(1-\eta)+r^2$ of identity. The bound is uniform in $q$. Reintroduce the unitary forward action in its original order.

## 3. Moving across the clock band

Put $k_0(q)=2P\sqrt{2+q/P}$. On one line,
$$
 \partial_q(k-k_0)=\frac1{\sqrt2}[(m+z)^{-1/2}-m^{-1/2}].
$$
The integral of this expression is a relative delay. Within a gate, integrate its absolute value by the first derivative bound and $\int|z|\le\pi/(\sqrt2 P)$. Within the two opposite pulses, combine the phases first so their linear shifts cancel, then use the second derivative bound. Summing the separate gate norms by telescoping gives

```math
 \|\partial_q U_{\rm relative}\|\le
 D_q=\frac1{\sqrt2}\left[\frac{8\pi}{2\sqrt2 P\,g_{\min}^2}
 +\frac{3J_2\delta^2}{8g_{\min}^3}\right].
```

Here $U_{\rm relative}$ denotes the ordered unitary forward approximation, excluding the free phase. This derivative bound is not a bound on derivatives of the exact scattering correction. No such derivative bound is required.

For the exact flux-normalized transmission $S(q)$ of the whole apparatus, and $U_{\rm ideal}$ as in the packet proof,

```math
 \|S(q)-e^{-99 i k_0(q)}U_{\rm ideal}\|
 \le \eta^2/(1-\eta)+r^2+QD_q+E_{\rm gates}+E_{\rm echo}
 <5\times10^{-8},\qquad \|R(q)\|<4\times10^{-6}.
```

The [$`q=0`$ phase bounds](../Device/README.md) control the last two terms. The [rational calculation](../../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.txt) verifies the budget. This supplies the inputs of the [positive timestamp comparison](../Time/README.md). A transmission-only normalization could otherwise hide a failed experiment. No assumption of unit transmission was needed.

## 4. A case where the forward approximation fails

A [separate numerical integration](../../../../papers/records-2026-12-25/Inside-R126/Scattering/test.py) evolves the two-component second-order equation in fixed coordinates. Use four unit slots with the same polynomial bump multiplying the successive Pauli operators Z, X, Y and minus Z. Vary the unperturbed wavenumber and the relative squared-wavenumber change. The [twelve cases](../../../../papers/records-2026-12-25/Inside-R126/Scattering/test.txt) conserve transmitted plus reflected flux within the test tolerance. At carrier 8 and modulation 0.8 the reflected amplitude norm exceeds 0.81 and the forward matrix discrepancy exceeds 0.45. In that regime the small-coupling premise is absent. This is an explicit warning against using a forward branch at arbitrary strength. The small numerical carriers test the method independently. The large physical calculation uses estimates.

[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Cell/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Put the apparatus back before it reaches the wall

**Daniel John Murray · Bounded Observer R128 · 25 December 2026 · Conditional calculation**

[Overview](../README.md) · [Propagation estimates](Propagation.md) · [Arithmetic](../../../../papers/signal-2026-12-25/Inside-R128/Cell/bounds.py) · [Lean](../../../../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R128/Cell/Stationary-log.txt) · [Readout test](../Test/README.md)

Imagine a meter that never tells you how far its pointer has turned. It just lights a lamp sometimes. We can still ask how rapidly that probability oscillates when we add identical loads. The hard part in a standing wave is that the wall at the far end can feed the unknown meter setting back into the very state that arrives.

**Construction.** Store the result over a long region. At its end reverse the operations, including the meter interaction, before the wave reaches the far wall. This lets the boundary select the input regardless of the angle accumulated in the middle. The cost is precise reversal and eventual erasure. There is no assumption that an irreversible archive survives.

## Result

For each background $1\le u\le3$, prepare nine separate experiments with source counts $n=0,\ldots,8$. Use the same controls within a row. Set $L\ge2^{20}$, $P=L^6$, and let $\xi\in[0,10^{-7}]$ bound the mismatch defined below. For a fixed **real** reporter effect $0\le B\le I$ the stationary probabilities satisfy

```math
 p_n=A+B_c\cos(2n\theta)+B_s\sin(2n\theta)+e_n,
 \qquad \theta=\frac{J\alpha\beta}{\sqrt2\,u^{3/2}},\qquad
 |e_n|\le32\xi+\frac{1700}{L},\qquad J=20480/1001.
```

The three real coefficients can all change between backgrounds. They may give zero contrast. The two fixed, signed load gains obey $|\alpha|\le1/4,\ |\beta|\le1$. No known zero of the oscillation, calibrated beam splitter, phase measurement or choice of clock reading is needed. Changing the gains with the background invalidates the comparison between rows. At $L=2^{28}$ the bound is below $10^{-5}$ even at maximum mismatch. This is a deliberately expensive existence construction. It gives a bound on **probabilities** before counting noise.

## Inputs and schedule

Use the [R127 cell](https://github.com/thantiklermcirony/bounded-observer/tree/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1), with the following new schedule. A flat homogeneous Einstein cell has scale $`0<a<L`$, coupling $3/P$ and radiation clock with energy $(P+q)/a$. Add material energy $P(2g-I)/a$. Multiplying the lapse constraint by $a$ and using the stated ordering and measure $da$ gives
$$
 C=q+H,\qquad H=\partial_a^2/(4P)+2P g(a).
$$
Impose Dirichlet walls. The source is a conserved count of identically weighted inputs. It is not the reporter. Use a two-state meter $Z=\mathrm{diag}(1,-1)$ and a two-state memory. Suppress identities on other factors. The real initial direction is $e=|0,0\rangle$. The law $g$ depends on scale, which can be read from a prescribed density $a^{-3}$. Neither the walls, matter, kinetic law, control accuracy, clock nor probability rule follow from boundedness.

Start with background 1. Between $4$ and $256$ use $u^{S(t)}$ with $t=\log(a/4)/\log64$ and $S(t)=10t^3-15t^4+6t^5$. Keep the background at $u$ thereafter. In each slot add the following perturbation to that background. Use $b(t)=64t^3(1-t)^3$ on $[0,1]$, zero elsewhere. An ordinary gate starting at $l$ has perturbation $35 b(a-l) K/(16\sqrt2 P)$ with real symmetric $`\|K\|\le\pi`$. At background $v$ its ideal action is $\exp(-i K/\sqrt v)$.

| Interval | Control |
|---|---|
| 2 to 3 | Tag $K=-\tau ee^T$ with $|\tau|\le\pi,\ |\sin\tau|\ge1/4$ |
| 256 to 258 | Two ordinary gates composing an unknown $W$ |
| 258 to 318 | Two opposite lobes with additive source and meter |
| 318 to 320 | Two ordinary gates composing an unknown $V$ |
| 320 to $L-64$ | Free region carrying the reading |
| $L-64$ to $L-62$ | Undo $V$ in reverse order with negated generators |
| $L-62$ to $L-2$ | Repeat the echo with the meter sign reversed |
| $L-2$ to $L$ | Undo $W$ in reverse order with negated generators |

The first echo adds $h(a)(n\alpha I+\beta Z)/\sqrt P$, where $h$ is $b$ stretched over 30 units followed by its negative over 30. The second uses $n\alpha I-\beta Z$ with the same shape. No product of source and meter is inserted. The analyzer can write into memory. The forward ideal echo up to one scalar is $D_n=\exp(i n\theta Z)$, the second is its inverse. In particular the entire ideal action at the wall is the tag up to a scalar. Allow a mismatch of operator norm at most $\xi$ up to scalar in the **combined ideal return** versus $(V D_n W)^\dagger$, uniformly in $n,u$. For example the returning ordinary gates may have errors whose generator norms sum to $\xi$. All slots must still meet the stated shape, norm and gain bounds. The outward operations remain fixed across a row. An arbitrary lack of repeatability is not covered.

## Preparation and selection

Take the unit launch $x_e=e^{-2iP\sqrt2 a}h_0(a-1)e$ where $h_0$ is proportional to $\cos^{20}(\pi t)$ on $|t|\le1/2$ and zero outside. Normalize its projection $\psi$ onto $|H|\le1024$. This projection retains at least 0.99 probability. On the launch interval the stripped operator is $-i\sqrt2\partial_a+\partial_a^2/(4P)$. The envelope and derivatives through order 19 vanish at both ends. The norm of $H^{10}x_e$ is bounded by the tenth power of $\sqrt2(20\pi)+(20\pi)^2/(4P)$ by the finite Fourier series there. The spectral theorem bounds the lost norm by this number divided by $1024^{10}$. The same argument works with any normalized launch envelope supported in the initial free region with the specified retention. The retained energies need not be uniformly distributed.

There are finitely many retained eigenvalues by compact resolvent. Form $\Omega=\sum_E|-E\rangle P_E\psi$ with orthogonal clock labels and whole eigenspace projections. This solves $C\Omega=0$. Read $I\otimes B$ in this state with no selection on $E$, direction, completion or $a$. This gives $\sum_E\langle P_E\psi,B P_E\psi\rangle$. The comparison assumes access to this state or its corresponding infinite time mean. It gives no time by which a finite experiment equilibrates.

Normalize the left incoming pair for any nonzero retained mode to $(v,-v)$ with $`\|v\|=1`$. Put $d=\xi+10/L^3$ and $p=|\langle e,v\rangle|^2$. The [propagation estimates](Propagation.md) show that after removal of the free scalar normalization the wall wave differs by at most $2d$ from
$$
 e^{-it}\exp(i\tau ee^T)v-e^{it}\exp(-i\tau ee^T)v
$$
for some $t$ depending on the device, count and energy alone. The common phase of the two echoes can be large. It is included in $t$. The exact wave vanishes there, so
$$
 p\sin^2(t-\tau)+(1-p)\sin^2 t\le d^2.
$$
If $|\sin t|\ge1/8$, then $\sqrt{1-p}\le8d$. After a phase adjustment $v$ is within $12d$ of $e$. Otherwise $|\sin(t-\tau)|\ge1/8$ by the sine difference identity, and $\sqrt p\le8d$. These alternatives also hold for degenerate eigenspaces.

For any unit bad eigenmode $\phi_i$, its restriction to the free launch region is a scalar function times $v_i$. Complete $e$ to a real basis $e_j$ and use identical launch envelopes $x_j$. Then $|\langle\phi_i,x_e\rangle|^2\le(8d)^2\sum_{j=1}^4|\langle\phi_i,x_j\rangle|^2$. Sum over bad orthonormal modes and use Bessel's inequality column by column. The total bad weight after filtering is at most $4(8d)^2/0.99$. The preparation must refer to the tagged input. A convenient unknown $W$ is different from an arbitrary misaligned launch.

## The stationary reading

For a good mode put $r=VD_n W e$, $`p_*=\langle r,Br\rangle`$. The other direction has the conjugate vector up to phase, so the ideal probability agrees since $B$ is real. On the free reading interval of length $D=L-384$ the two actual directional amplitudes, with the common normalization removed, are each within $13d$ of their ideal unit vectors. A global phase on each direction has no effect on its diagonal contribution.

Use integrated mass $`\tfrac12\int\|\phi\|^2`$. Let $w=k_0/k_u>0.55$ be the ratio of initial and plateau wavenumbers. For the contraction $`B-p_*I`$ the ideal diagonal expectation is zero. Changing either vector by $13d$ costs at most $26d+169d^2<27d$ in absolute diagonal expectation. The off-diagonal term has frequency $2k_u$ and contributes at most $2w/k_u$ after integration. The same error bound for $I$ around its ideal mass gives total mass at least $w D(1-27d-2/(D k_u))$. The 384 units outside the reading interval contribute at most $384\cdot2.1$ to the absolute centered numerator, by the uniform wave bound. Divide and then average over all energies, allowing unit error in the bad part. This gives

```math
 |p_n-p_*|\le\frac{27d+2/(D k_u)+384\cdot2.1/(w D)}{1-27d-2/(D k_u)}
       +\frac{256d^2}{0.99}
 \le32\xi+1700/L.
```

Finally $r=e^{in\theta}r_++e^{-in\theta}r_-$ where $r_\pm=V(I\pm Z)W e/2$. Expanding the quadratic form gives the three claimed real coefficients. The [ladder test](../Ladder/README.md) eliminates them, including any fixed bias or contrast loss that leaves a detectable oscillation. The [three-row test](../Scale/README.md) asks which law of the background could account for the recovered rates.

### What the apparatus has bought

Calibrating each phase rotation has been replaced by a common source increment, a separated input tag and reproducible inverse controls. A readout blind to the rotating component reveals no rate. A controller that knows the count and can set a different arbitrary transformation each time can synthesize any sequence. Finite precision of the recorded frequencies is a further cost. No ability to reset, repeat or perform inference for free is being claimed.

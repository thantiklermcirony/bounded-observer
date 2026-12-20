# Can a closed apparatus still see a local disagreement?

[Four directions](FourWays.md) · [Trace law](LawPaths.md) · [Autonomous clock](Onboard.md) · [Exact checks](InsideRig.py) · [Output](InsideRig.txt)

A pulse splits inside a finite ring. The pulses themselves trigger every switch. Two copies run together and one gives a blank reading. An observer at one site has the two records, the indication of which copy was the blank and a flag saying when the answer is ready.

**[P] A finite counterexample.** Reversibility, local conservation of the two transport labels, the matrix trace law and inclusion of the controls and detector permit a relative phase proportional to the size of the comparison. Even the source controlling the phase can be a quantum register affected by the experiment. In this example the signed difference between the readings has mean

$$
 \sin\Delta,\qquad \Delta=-8gd/9 .
$$

Here $g$ is a coupling and $d$ is a path parameter. The [four-direction theorem](FourWays.md) would require zero for a spatially constant quadratic response. The example isolates one missing physical assumption. It supplies no evidence that a real material has the competing phase law.

## 1. Gates triggered by arrivals

Use the forward labels $a=(E,P)$ below. A leg advances in the affine coordinates $(t,X)$ along $a$. For a tick of duration $\delta$ use site coordinate $s=(t+3X)/\delta$. This change of coordinates makes every mobile channel move. No inner product is used. Each site has four occupied-or-empty modes and one piece of hardware. The hardware has a fixed transport label across its internal states. All its internal freedom counts as a single device at that site.

| Channel | $(E,P)$ | Sites per tick $1+3P/E$ | Phase units per tick |
|---|---|---:|---:|
| $x$ | $(1,-1)$ | $-2$ | 27 |
| $y$ | $(1,1)$ | 4 | 27 |
| $p=x+y$ | $(2,0)$ | 1 | 0 |
| $r=p+y$ | $(3,1)$ | 2 | 1 |
| Hardware | $(3,-1)$ | 0 | 1 |

One unit of phase at site $s$ is $g\delta z_s/27$. The bit $z_s$ belongs to the hardware. The table applies the same law $f(E,P)=P^4/E^2$ to **every** entry, since a tick lasts $\delta/E$ in its leg parameter. The hardware phase is common to both routes. The postulated interaction is diagonal in the source bits. No switch has a separate response to the tested field in this example.

Choose a positive integer $n$, $d=n\delta$ and ring length $L=16n+1$. At every site use the same reversible update.

1. Scatter according to a stored instruction. Leave all unlisted patterns untouched.
2. Multiply by the phases in the table for the resulting occupations, including the hardware.
3. Translate each mobile channel by its signed number of sites around the ring. Each translation permutes modes, including the empty ones.

All instructions, source bits and two memory bits per site are internal. The instructions are fixed during the run. Before the first scattering put one $r$ at site 0 and one $x$ at site $6n$. Set the memory bits $h,m$ to zero. Write the four instructions at these positions.

| Position | Instruction |
|---|---|
| $0$ | Apply the two-state Hadamard in the order $(r,py)$, with $x$ a spectator. |
| $4n$ and $2n$ | Swap $p$ and $xy$, with $r$ a spectator. |
| $6n$ | In the same $(r,py)$ block multiply the first input by $-i$, then apply the Hadamard. Flip $h$ in that block and flip $m$ for the $py$ output only. |

A pattern means the indicated modes are occupied and all other participating modes empty. The two-state Hadamard maps input one to the normalized sum, input two to the normalized difference. The bit flips are reversible even on a used memory. All other instructions are identities. Each gate mixes only equal total labels. The two lanes together have conserved totals $(8+6L,-2L)$ including the stationary hardware. An extra internal charge can be set identically to zero on these neutral carriers.

Count the first scattering at tick 0. The direct $r$ reaches $6n$ at tick $3n$. In the other history $y$ meets the incoming $x$ at $4n$ at tick $n$ and becomes $p$ with it. The first $p$ reaches $2n$ at tick $2n$ and splits into $xy$. The new $p$ and $y$ meet at $6n$ at tick $3n$. In the direct history $x$ passes both sites alone. In either case it exits at site 0 at the read. Earlier crossings of a switch by a lone $y$ or an $r$ do nothing there. The initial $x$ at the detector does not trigger it. No mobile mode wraps before the read. The switches never retain a route bit.

Each history has the same incoming $x$ for the first $n$ ticks and the same outgoing $x$ for the last $n$. For uniform $z=1$ the remaining diagonal phase counts $3n$ units for $r$ and $27n$ for $x$. The sides count $54n$ for two flights of $y$. Thus the difference is $-24n$ units. For $z=0$ it is zero. The common occupied state at the read, outside the two modes being compared, allows interference. The initial phase shift at the detector gives

$$
 \Pr(m=0\mid z)=\tfrac14|-i e^{i z\Delta}+1|^2
             =\tfrac12(1+\sin(z\Delta)).
$$

The flag $h$ is one in either output. A comparison made at the end of the whole tick has the same probabilities. The memory remains undisturbed at least through tick $4n$ since no output has returned. Finite memory need not hold forever.

## 2. The selector also feels the experiment

Use two identical lanes. Prepare their source bits in the superposition of the patterns $(1^L,0^L)$ and $(0^L,1^L)$ with equal positive amplitudes. This costs $2L$ prepared bits and a correlation across the ring. The observer at $6n$ reads $`z^{(1)}_{6n}`$ and the two memories there. Set $Y_i=1-2m_i$. In either assignment the observable

```math
 (2z^{(1)}_{6n}-1)(Y_1-Y_2)
```

has mean $\sin\Delta$. No external choice of measurement mode or decision to keep a particular output enters. The result is a probability law for repeated preparations. At $gd=9\pi/16$ the loaded lane always writes $m=1$ and the other lane is fair. Its blank reading still fluctuates.

Immediately after the final scatter, before another phase layer, let $\psi_1,\psi_0$ be the normalized states of the rest of one lane conditional on uniform load and blank. The common read is unitary, so their overlap has magnitude $|(1+e^{i\Delta})/2|$. Tracing out both lanes except the selector multiplies its off-diagonal element by

$$
 |\langle\psi_1|\psi_0\rangle|^2=\cos^2(\Delta/2).
$$

This is a change to the source's coherence. Its populations are unchanged. A classical mixture gives the same detector statistics without this coherence test. The source model has no mechanical recoil degree of freedom. Degenerate internal states, exact input preparation and the ability to run both lanes are premises.

**A control for switch errors.** Allow an unknown constant relative phase $b_z$ for the whole set of active switches at each load. Require it to repeat at sizes $n$ and $2n$. A further pair of lanes can read cosine by omitting the calibrated $-i$. For each load and size combine the two sign means as $R_{z,n}=C_{z,n}+i S_{z,n}$, with

$$
 R_{z,n}=e^{i(b_z+z\Delta_n)},\qquad
 W=R_{1,2n}\overline{R_{0,2n}}\ \overline{R_{1,n}}R_{0,n}.
$$

The offsets cancel. A constant quadratic response gives $W=1$, while this example gives $W=e^{-8ig n\delta/9}$. For simultaneous discrete runs align the detector sites, use rings of length $32n+1$ and read both sets after scattering at tick $6n$. In the smaller run the outgoing pulses continue away from the detector without returning in the extra $3n$ ticks. With all four complex estimates in the unit disk and absolute error at most $\eta$ each, the product error is at most $4\eta$ by replacing one factor at a time. A distance from one larger than $4\eta$ excludes the joint quadratic and calibration assumptions. Unknown size-dependent switch phases, loss of visibility or a varying field would require separate controls. This extra comparison is a written proposal.

All these transformations are finite matrices. Taking as trips the full matrix monoid with adjoint reversal and unnormalized trace gives the all-traveller positivity of [the original law](../one-law-2026-12-17/formal/InsideKernel/Law.lean) by the identity representation. The detector probabilities additionally use the usual quantum preparation and read rule. The matrix statement by itself does not pick the table of rates.

## 3. A clock built into a time-independent Hamiltonian

The ring above has a repeated discrete update. To count an alternative clock explicitly, serialize that update with a moving cursor. This uses the [Feynman clock construction](https://arxiv.org/abs/1712.07395) and [engineered perfect transfer](https://arxiv.org/abs/quant-ph/0309131). The Hamiltonian realizes the **computation**. It does not turn the stepwise paths into continuous free-particle trajectories.

Advance the cursor one site per instruction, starting and ending each sweep at zero. Work on both lanes in parallel at the site. A full scatter sweep takes $L$ instructions and a phase sweep takes $L$. A shift to the right by one uses an idle hop from 0 to $L-1$ and consecutive swaps of like modes on the edges down to 0. A shift to the left uses the reverse sweep. The four velocities require nine unit shifts. After $3n$ complete ticks and one final scatter sweep there are

$$
 M=(33n+1)L
$$

instructions. Append $M$ idle hops around the ring. Let $N=2M$ and $U_j$ be instruction $j$ including the idles. The cursor has a different position register for each visit, with $N+1$ possible positions in total. A given data site may therefore host many cursor levels. Every transition couples only neighbouring sites or the data at one such site.

Use the one-cursor Hilbert space. Let $Q$ count the total $E$ labels in both lanes and let $\epsilon$ be their unit energy. For $\Omega>0$ choose

$$
 H=\epsilon Q+\frac{\hbar\Omega}{2}\left[
 N I+\sum_{j=0}^{N-1}\sqrt{(j+1)(N-j)}
 \left(|j+1\rangle\langle j|\otimes U_{j+1}+
 |j\rangle\langle j+1|\otimes U_{j+1}^{\dagger}\right)\right].
$$

Equivalently, put one cursor excitation across the position registers and permit hopping between the indicated pairs. Total $Q$, total $P$ and cursor number commute with every hopping term. The full energy is conserved and contains the hopping interaction. The two conserved transport labels alone give no mechanical interpretation of cursor momentum.

In the basis at position $j$ transformed by $U_j\cdots U_1$, the instructions drop out of $H$. The hopping matrix inside the brackets is the sum of $N$ Pauli $X$ operators restricted to permutation-symmetric states. Indeed flipping one of the $N-j$ zeros in a normalized equal sum of strings of weight $j$ gives the displayed upward coefficient. This proves nonnegativity for $\epsilon\ge0$ and puts the clock contribution in $[0,\hbar\Omega N]$. Starting at position zero its mean is $\hbar\Omega N/2$ and its standard deviation is $\hbar\Omega\sqrt N/2$. The data have fixed $Q$.

Independent two-state rotations in this representation give a binomial position law with $N$ trials and $p=\sin^2(\Omega t_{\rm lab}/2)$. At $t_{\rm lab}=\pi/\Omega$ transfer is exact. The two local flags already fire at instruction $33nL+6n+1$. For every position beyond that point the local probabilities are identical. At positions before it the flags report no result. Thus the conditional mean given readiness is exact throughout the read window. For $p\ge3/4$ the probability of missing the record is at most

```math
 \Pr(j<M)\le [2\sqrt{p(1-p)}]^N\le(3/4)^M.
```

For $p<1$, apply the exponential moment bound to $((1-p)/p)^{j-M}$. For $p=1$ the result is certain. At $n=1$ there are 1,157 cursor positions and the bound is below $10^{-72}$. A ready flag is a local record. The Hamiltonian ultimately runs the process backwards and gives no permanent archive.

## 4. What survives shrinking?

At fixed logical size the derivative of the contrast at $g=0$ is $-8d/9$. With the same gate rules and explicit tick factor $\delta$, the family $\delta\to0$ at fixed $n$ has a nonzero phase difference per unit $d$. A single finite ring has a minimum step. The limiting claim concerns a family. Forcing perfect transfer at physical time $3d$ by taking $\Omega=\pi/(3d)$ makes the clock's mean energy $\pi\hbar N/(6d)$. The logical time and energy units cannot be silently identified.

More generally, for a time-independent nonnegative Hamiltonian, moving a state to an orthogonal ready sector by time $T$ requires mean energy at least $\hbar/T$. For pure states apply $1-\cos u\le u$ for $u\ge0$ to the spectral measure. The real part of the overlap at the read is zero. Purification gives the same bound for initially mixed states. Thus a fixed mean energy cannot support perfect, ever faster flagging. This says nothing by itself about the leading local phase.

What fails is the inference from closed reversible control and these conservation laws alone to cancellation. A common material stress for data, clock and field, a mechanism fixing the allowed phase, and a continuum limit with physically justified resources are additional questions.

[InsideRig.py](InsideRig.py) tests local unitarity and both labels on every input. It propagates exact powers of the phase through the site rules, checks the blank and three independent quadratic controls, compares serial swaps with simultaneous transport, and verifies the source overlap for six ring sizes. The clock check computes an exact binomial tail at one window edge. The Hamiltonian reduction and the general size statements are written arguments. [Transcript](InsideRig.txt).

[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Finite/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much must the measuring device know about its clock?

**R120 · A finite quantum detector · Conditional analytic results**

[Lower bounds](Bound.md) · [Construction and return](Build.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R120/Finite/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R120/Finite/check.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R120/Finite/Finite-log.txt)

A source gives a reader a clock in a superposition of two adjacent energy levels. The reader knows their spacing and their relative phase. It must read a sign encoded in one signal. The source can put the clock anywhere in a specified range without telling the reader where.

Two energy-conserving readers can have radically different costs. One reads only the response of its pointer. The other can choose how to interpret that response according to total energy. At a fixed fraction $\eta$ of the maximum available advantage over guessing, the first needs roughly $N^{\eta/2}$ distinct coherent interaction areas. The second can work with order $\log N$. Both results count the same resource in the interaction. The extra mechanism for recognizing energy in the second apparatus is taken as available. An implementation must account for it separately.

## 1. The experiment

Use units with $\hbar=1$ and a unit signal gap. The initial state is

```math
 \frac{|0\rangle+s|1\rangle}{\sqrt2}\ \otimes\
 \frac{|n-1\rangle+|n\rangle}{\sqrt2},\qquad
 s\in\{-1,+1\},\qquad 1\le n\le N.
```

The sign is fair. The initial state of the apparatus is independent of both choices. The relative phase is fixed between signal and clock. Overall time twirling is allowed. Count every trial.

The apparatus is a degenerate finite register in a state $\rho$. During the interaction it controls an ordinary resonant oscillator exchange
$$
 J=|1\rangle\langle0|\otimes a+|0\rangle\langle1|\otimes a^\dagger,\qquad
 U=\exp(-iJ\otimes T),\qquad T=\sum_j t_j\Pi_j.
$$
The $t_j$ are integrated couplings, called areas here. There are $D$ distinct occupied values. The interaction commutes with $Q=|1\rangle\langle1|+a^\dagger a$. The free term $Q$ may be included. It also gives a lower energy bound since on sector $n$ the interaction scale grows only as $\sqrt n$ for bounded $T$. No readout comparing opposite signal parities inside a sector is supplied free.

* **Fixed pointer.** Read any binary effect on the register, identical for all sectors. The final answer must be committed before learning $n$. One may include extra degenerate memories, classical randomization with the choice label retained in the register, and arbitrary preparation and processing within it. Every accessible program is included in $\rho,T$. The cost counts the distinct areas across branches.
* **Energy-resolved pointer.** Also allow a different effect on the register in each total energy. The energy is available at the end of the interaction. The source need never send a separate label.

The comparison is for one controlled exchange. It includes commuting controls reducible to this form. Unrestricted interleaved rotations, new coherent clocks or unrelated nonlinear couplings are different instruments. A common additive shift of all $t_j$ has no effect on these sign probabilities.

Only total energy $n$ contains information about $s$. It has probability $1/2$ and contains the eigenvector of $J$ with eigenvalue $s\sqrt n$. The other sectors each have one input direction and identical sign statistics. In the informative sector the two register states are
$$
 \rho_{\pm x}=e^{\mp ixT}\rho e^{\pm ixT},\qquad x=\sqrt n .
$$
Let $M$ be the pointer's plus effect minus its minus effect, so $-I\le M\le I$. The success probability and normalized contrast are

```math
 P_n=\tfrac12+\tfrac14 v(x),\qquad
 v(x)=\tfrac12\mathrm{tr}\, M(\rho_x-\rho_{-x}).
```

One may also read the final signal energy if the processing is fixed across sectors. Its distribution in either informative eigenstate is uniform, so the two associated observables simply average. The maximum possible success is 75%.

## 2. Resource theorem

Fix $0<\eta<1$ and demand $v(\sqrt n)\ge\eta$ separately at every placement. Write $D_{\rm fix}$ and $D_{\rm res}$ for the smallest area counts. Write $C_{\rm fix}$ for the infimum, over fixed-pointer designs, of the entropy increase in nats when the register is dephased between distinct areas,
$$
 C_T=S\left(\sum_j\Pi_j\rho\Pi_j\right)-S(\rho).
$$
Then

```math
 \boxed{\begin{aligned}
 \log D_{\rm fix}&=\tfrac{\eta}{2}\log N+O_\eta(\log\log N),\\
 C_{\rm fix}&=\tfrac{\eta}{2}\log N+O_\eta(\log\log N),\\
 D_{\rm res}&=\Theta_\eta(\log N).
 \end{aligned}}
```

The first lower bound has only a bounded additive loss. The entropy lower bound applies even to mixed programs with large classical memory. Here coherence is relative to the controlled interaction in a degenerate register. It is a different resource from time-translation coherence across clock energies. See [Baumgratz, Cramer and Plenio](https://arxiv.org/abs/1311.0275) for the underlying entropy measure. The [lower-bound argument](Bound.md) uses a weighted population of square levels and a triangular determinant. The [matching construction](Build.md) covers logarithmic intervals of oscillator frequencies and turns the phase response back into a sign. All limits let the apparatus depend on $N$, fixed before the trial. They do not supply one finite reader covering all $N$.

### A finite check with two areas

When $N=K^2$ and $D=2$, **both** architectures have the same exact best worst-case score

```math
 P^*=\frac12+\frac14\sin\frac{\pi}{K+1}.
```

For area difference $\tau$ the largest possible contrast at $x$ is $|\sin(\tau x)|$. For a pure state with weights $p,1-p$ the trace distance is $2\sqrt{p(1-p)}|\sin(\tau x)|$. Purifying any mixed program without changing its two areas bounds the mixed case as well. Among the $K+1$ points $j\tau$ for $0\le j\le K$ on a circle of length $\pi$, some pair has circular separation at most $\pi/(K+1)$. Their index difference $k$ gives the bound at level $k^2$. Conversely use equal amplitudes and a quadrature measurement giving $\sin(\tau x)$ at $\tau=\pi/(K+1)$. Throughout $1\le x\le K$ it is at least the required value. This also solves the single fixed resonant rotation of the signal followed by an energy measurement, with $\tau$ twice its rotation area. At $N=4096$ the optimum is about 51.2078%.

### A finite test of the four-area class

Choose $K=64$, $n=k^2$ with $1\le k\le K$. Sample $k$ independently on each trial with probabilities proportional to
$$
 w_k=\frac{(1-k/(K+1))^2}{k}.
$$
A fixed pointer with at most four areas has mean success at most **66.999261%** by the [finite bound](Bound.md). In 1,000 independent trials with fresh preparations, the probability of 720 or more correct answers under this class is below 0.000374. This is a prespecified one-sided threshold. The mathematical test uses hidden labels and independent sign choices, including all attempts in the tally.

A 256-area fixed pointer with equally spaced areas $j\pi/128$, $j=0,\ldots,255$, and a phase measurement followed by retaining only the sign is a concrete higher-resource alternative. Its calculated mean is 73.8699301% on this prior. Its worst success across all 4,096 placements is 72.5703290%. The [transcript](../../../../papers/records-2026-12-25/Inside-R120/Finite/check.txt) also gives a 24-area energy-resolved example with 70.3673066% worst success. Actual measurement uncertainties and leakage of a sector label would need separate control. A rejection rules out the specified implementation class under the protocol. No observed counts or departure from ordinary quantum mechanics are claimed.

### Calibration and other controls

If every area has an absolute error at most $e$, with projectors, state and readout fixed, the change in $P_n$ is at most $`\sqrt n\,e/2`$. In the informative sector the two unitaries for either sign differ by at most $`\sqrt n\,e`$ in operator norm, hence the bound follows by trace distance and the half weight. Conversely an adversary allowed $e=\pi/(2\sqrt N)$ can round every area to a multiple of $\pi/\sqrt N$. At $n=N$ the two register outputs then coincide. For a fixed target contrast below one, robustness against arbitrary independent area errors has the scale $N^{-1/2}$ in both architectures. This statement does not cover a harmless common area offset.

There is also a finite obstruction beyond the single-exchange model. Allow $m$ successive bare exchanges with areas $\tau_j$ and any fixed equatorial signal axes, each optionally conditioned on a projector in degenerate memory. Between them allow any unitary within a sector commuting with signal parity, retaining coherent memories. Give the terminal measurement both sector and parity access while prohibiting effects coupling opposite parities. At $N\ge L^{2m}$ for integer $L\ge2$, some allowed square placement has
$$
 P_n\le\tfrac12+\frac{m\pi}{2L}.
$$
Partition the unit $m$-cube into $L^m$ equal boxes. Two multiples among $0,\ldots,L^m$ of the vector $`(\tau_j/\pi)_j`$ modulo one coincide in a box. Their difference $k$ gives each $k\tau_j$ within $\pi/L$ of an integer multiple of $\pi$. Each pulse at sector $n=k^2$ is then within $\pi/L$ of a parity-preserving unitary, including any controlled minus signs. The product is within $m\pi/L$ by telescoping. The parity-preserving circuit gives no sign information. Apply trace distance in the half-weight sector. This weaker obstruction accommodates noncommuting axes. The sharper program-size theorem uses the single controlled exchange.

## 3. What can be given back?

The [construction](Build.md) also works coherently. A finite register, an extra label bit and an inverse pulse implement a comparison whose correct-and-returned probability for a real nonnegative clock of adjacent amplitude overlap $B$ is at least $(1+\eta^2 B^2)/2$ after tuning for return. The formula includes the initial signal, clock and a reset of the temporary register. At every fixed finite band the normalized exchange assumed in the many-signal calculation of R119 can be approximated to any positive tolerance. Increasing that band costs control states and calibration accuracy. A separate physical realization must still account for the switch, pulse reversal, memory stabilization and spatial delivery.


## 4. Checks and scope

From this directory run **python -B check.py** with Python 3.12, NumPy 2.3.5 and assertions enabled. The code uses integer and rational comparisons for the four-area ceiling and binomial tail. The matrix and grid checks are floating-point tests of constructions. The 32-setting failure is retained in the transcript and explained in [the construction](Build.md). The seven Lean statements check midpoint averaging, the monotonicity step for two areas, the scalar entropy cutoff and the optimization of the return formula. They use Lean 4.37.0-rc2 with mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The class reduction, entropy argument, asymptotic laws and quantum implementations are written mathematical arguments. No actual experimental observations enter this work.

# When the laboratory is smaller than the record

**Daniel John Murray · Bounded Observer R445 · Written theorem for review**

[Study guide](README.md) · [Main result](Main.md) · [Entropy construction](Sampling.md) · [Finite Pauli estimate](../Draft-R439/Haar.md)

The unmarked part of a qubit experiment may erase only some of the coherence. A fixed phase rotation converts it to a biased choice between two Pauli operations. This lets a finite laboratory bound the cost of the simulation, even when the warning depends on a record of earlier visits.

## Statement

At horizon $N$ the examiner has working dimension at most $D_N$, including the port, its controls, clock and any records. A visible time flag of dimension $N+1$ starts at zero. The examiner applies its fixed unitary before each active visit and takes no further action after warning. It can use any initial working state and any final effect on the working space and flag at any tick through $N$. There are $J_N$ installed designs, with $\ln J_N$ polynomially bounded and $\limsup_N N^{-1}\log_2 D_N\le b$. The simulator has no access to the examiner's private workspace.

For any subset of the thresholds defined below, one can approximate their experiments simultaneously with vanishing worst trace distance. With a launch uniform on $r$ private coordinates and otherwise pure, write $v_N=N^{-1}\log_2 r$. The sufficient private dimension $m_N$ satisfies

```math
\frac{\log_2 m_N}{N}\le \max\{v_N,b-v_N\}+o(1).
```

Thus a rate $g=b$ can be divided between a launch of rate $v\le b/2$ and private dimension of rate $b-v$. The bound counts the marker plan, outcomes, clocks and all private warning storage. The error and overhead are uniform over the threshold subset. No claim is made that this is the cheapest construction at thresholds with a smaller entropy budget.

## Exact instrument identity

Write $p_i=2^{-d_i/N}$ for $i=0,1$. Let $c_N\to c<1$ be the nonnegative overlap after removing a known phase $\theta_N$. The target multiplies diagonal entries by $p_i$ and the $01$ entry by $e^{i\theta_N}c_N\sqrt{p_0p_1}$. A warning of effect $\mathrm{diag}(1-p_i)$ takes the port away, leaves a zero placeholder and records the first warning time.

Mark visits independently with probability $f=N^{-1/4}$. At a mark record the port basis outcome $i$ privately, with conditional survival $q_i$. On an unmarked visit use a trace-preserving dephaser $\Psi$ with $01$ coefficient $`e^{i\theta_N}c'_N`$, where

```math
q_i=1-\frac{1-p_i}{f},\qquad c'_N=\frac{c_N\sqrt{p_0p_1}}{1-f}.
```

For sufficiently large $N$, $`0<q_i\le1`$ and $`0\le c'_N<1`$. With $P_i=|i\rangle\langle i|$, the identity
$$
\mathcal T(X)=(1-f)\Psi(X)+f\sum_i q_i P_i X P_i
$$
follows entry by entry. The warning effect follows by subtracting from identity. This fixes the state of every remaining register on warning since the affected port is discarded.

Launch one uniform threshold $u$ on $(0,1]$. For a fixed plan of marks keep the product $Q(w)=\prod_{i\in w}q_i$ over the marker outcomes so far, with $Q(\varnothing)=1$. On recording the next outcome $i$, stay quiet if $u\le Q(wi)$. Otherwise stop. The set of thresholds giving any specified quiet record has length $Q(w)$, and the set giving its first warning on $i$ has length $Q(w)(1-q_i)$. The laboratory maps along that record before these weights are applied are common to all contributing thresholds. Distinct marker records remain in orthogonal private spaces. Integrating over $u$ therefore restores the conditional survival factors for every prefix. Averaging over independent mark positions gives the target instrument even for coherent examiner controls. This calculation applies the cutoff only to the actual recorded outcomes, leaving the unmarked input coherences intact.

There are at most $(N+1)(N+2)/2$ different products $q_0^a q_1^b$ with $a+b\le N$, including the empty product. Cut $(0,1]$ at the distinct positive products. All decisions are constant on each resulting interval open on the left and closed on the right. A measurable subset of thresholds uses just its intersection weights with these cells. For a single threshold the cell label suffices. The full uniform mixture is the original target. A restricted mixture is that part of the construction only.

## Finite records and a repeated gate

Keep plans with at most $M=\lceil 2Nf\rceil$ marks. The cost in trace distance of conditioning on this set is at most the omitted probability $\Pr[\mathrm{Bin}(N,f)>M]\le e^{-Nf/3}$ at every threshold, by the binomial tail bound. Indeed the unconditioned output is a convex combination of the two conditional outputs. The number of retained plans is
$$
P_N=\sum_{k=0}^{\min(M,N)}\binom Nk=2^{o(N)}.
$$
For example, for $M/N<1/2$ this follows by bounding each term by $2^{Nh_2(M/N)}$. Prepare their square-root probabilities in a pure superposition and preserve the plan label. Use $M$ slots of dimension three, each blank or one of the two outcomes. Earlier slots never change. A clock with $N+1$ positions locates the visit and the plan identifies the next slot. The products and the threshold decision can be read from this finite table without storing a new real number.

On an active mark at tick $t$ send each port basis vector $|i\rangle$ to the zero port and append $i$ in the next blank slot. Keep the visible and private time registers at zero if $Q(wi)\ge u$. Otherwise set both to $t$. Previous warning branches keep their values. This is isometric, since different bits occupy orthogonal slots and different old records have distinct descendants. The new warning time differs from earlier ones. After the Pauli step below, restore the marked bit on surviving branches by a flip controlled by the retained slot. The marker record itself stays intact. Thus all required columns extend to a unitary at each fixed clock position. Advancing the clock cyclically after its controlled table gives one repeated unitary. The unused position after tick $N$ can have an identity table. No record is reset.

## Passing through one Pauli port

With $U=\mathrm{diag}(1,e^{-i\theta_N})$ and $Z=\mathrm{diag}(1,-1)$,

```math
\Psi(X)=\mathcal P(UXU^\dagger),\qquad
\mathcal P(Y)=\frac{1+c'_N}{2}Y+
              \frac{1-c'_N}{2}ZYZ .
```

Place $U$ after the examiner control on active unmarked visits only. Apply the same Pauli step on **every** tick. On marks and after warning the input to this step is zero, by the preceding construction. Restore a marked bit only on a quiet branch, using the plan, clock, slot and flag.

For the ideal experiment the bypass acts as identity on its input branches. The approximating gate in the [finite Pauli estimate](../Draft-R439/Haar.md) also fixes a zero qubit exactly, even in the presence of correlations. Its gate at each noise clock position has the form $I\otimes\Pi_0+Z\otimes\Pi_1$ with $\Pi_0+\Pi_1=I$. Round just the two nonzero Pauli probabilities to ranks summing to the register dimension, allowing a zero rank at an endpoint. Hence warning persistence is exact. The noise clock can continue to advance. Cross terms between different marker plans or outcomes never enter the reported state because these labels are preserved privately.

## Dimension accounting and uniformity

For the estimate alone, regard the control table and the additional registers as part of an enlarged examiner. The physical examiner still supplies only its original working operation, gated off on warning. The simulator supplies the rest. A sufficient enlarged dimension is

```math
D'_N=D_N (N+1)^3 P_N 3^M C_N ,
```

where $C_N$ is the number of threshold cells included, at least one. The cubic factor covers the visible flag, private warning time and plan clock. The threshold label is preserved. Everything except the fixed Pauli step is a unitary control. To put all controls before the Pauli step, move each restoration flip to the beginning of the next control. At a terminal tick include that flip in the terminal readout before tracing private registers. Equivalently the actual device can perform it immediately. The estimate allows prescribed sequences of controls. The clock implementation realizes them autonomously.

Use $\delta=1/(N+1)$ and in the notation of that estimate take

```math
t=\delta/(8N),\qquad L=5N/t^2,\qquad
B=\ln(4J_N N^2)+2D'_N\ln(1+16/\delta).
```

Take the smallest integer $m'\ge\max(2,r)$ satisfying

```math
m'r\ge\max\{16D'_N/t^2,\ 196608 L^3 B\}.
```

The estimate supplies a fixed repeated interaction, private noise dimension $Nm'$ and a launch uniform on $r$ coordinates with a definite noise clock. For every listed design, every enlarged input and every terminal visit, the trace distance from the ideal enlarged state is at most $\delta$. The bound survives restoring the terminal bit and tracing the auxiliary registers. It therefore applies to each threshold cell and any mixture of them. Including the omitted plans gives error at most $\delta+e^{-Nf/3}$. The clock and all the auxiliary registers used in the bound are included in the actual joint evolution.

In particular $`D'_N/D_N=2^{o(N)}`$, $\ln J_N$ is polynomial and the physical private dimension satisfies

```math
m_N\le Nm'\,(N+1)^2 P_N 3^M C_N .
```

These bounds give the rate in the statement. The initial entropy is $\log_2 r$ for a common rank, using pure superpositions of retained plan and threshold labels. If ranks differ by cell, use a private direct sum of the separate devices with weights $w_I$. The entropy is then $H(w)+\sum_I w_I\log_2 r_I$ and the extra log dimension over the largest block is at most $\log_2 C_N$. Refining by a polynomial number of additional cuts has zero rate. All claims concern the stated terminal tests. Allowing the examiner to alter a marker record or resume work after a warning would change the problem.

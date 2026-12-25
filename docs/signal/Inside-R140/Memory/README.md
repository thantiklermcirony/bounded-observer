[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Memory/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the source write the answer into the same device?

[Pair dynamics](../Pair/README.md) · [Certificate and counter simulation](../../../../papers/signal-2026-12-25/Inside-R140/Memory/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R140/Memory/check.txt) · [Readout limits](../Window/README.md)

**A one-quantum source, two paths and a three-site ring have a time of perfect sign readout.** A two-valued coupling supplies the sign. A perfectly readable sign need not be a lasting memory.

## Build the records into the dynamics

Use the two-path generator and balanced path labels of [Pair](../Pair/README.md). Give each species a blank register with $2N+1$ degenerate slots. Add its signed difference $D$ of counts in the balanced paths to the corresponding register modulo $2N+1$. This reversible operation on joint basis states defines a unitary $W$. Define the static generator

```math
G^{\rm file}_s=W(G_s\otimes I)W^\dagger.
```

Free propagation leaves each difference unchanged. Each pair creation shifts both counters one step in the directions of its two path labels. Annihilation takes the opposite steps. This specifies the Hamiltonian once. No later copying pulse is in the dynamics. A degenerate control in the two sign states can supply the sign coherently.

The initially blank vacuum is fixed by $W$. Exponentiating gives the original amplitudes accompanied by the **current** two register entries. Their centered representatives are unambiguous because $|D|\le N$. Neither observer learns the sign from one entry alone. Together they read it with certainty if either is nonzero. At zero both abstain. For a superposed control the absolute overlap between the two complete apparatus states is at most the tie probability, by orthogonality outside the common zero register and Cauchy–Schwarz inside it. Tracing both registers can destroy coherence useful for other measurements. The calibration in Pair and optimal measurement in Window use separate runs without registers, or coherent access to undo the encoding.

This model pays for Hilbert space, initialization, the controlled coupling and a path convention. It assigns no carrier energy to the slots. Counting all positions at once and coupling to one trapped pump are strong spatial assumptions. No local self-assembly, free reset or separated readout electronics follow.

## A certified finite crossing

Use the three-site model in Pair and $N=1$. In either branch only the pump state $e$ and two groups of nine paired states can be reached. The 19 by 19 generator has the form

```math
G=\begin{pmatrix}0&-b^t\\ b&F\end{pmatrix},\qquad
F=I_2\otimes(R\otimes I_3+I_3\otimes A),\qquad
b=(\mathrm{vec}\,V,\mathrm{vec}\,V).
```

The ordering in each group is first the $r$ site, then the $a$ site. The real pump survival amplitude $h(T)=e^t\exp(TG)e$ gives the entire tie probability $h(T)^2$. [Exact rational bounds](../../../../papers/signal-2026-12-25/Inside-R140/Memory/check.py) certify

$$
h(7.27270022)>0,\qquad h(7.27270024)<0,\qquad h(10)<-0.29 .
$$

Continuity supplies a zero $`T_*`$ between the first two times. At this time the sign is perfectly readable in the files and the pump is empty. By time 10 at least 8.41% of undisturbed runs are unresolved.

**Certificate.** The script bounds $\pi$ by Machin's identity and alternating arctangent sums, $\sqrt3$ by integer square root and $\cosh 2$ by its positive series with a geometric tail. Replace each entry by a rational within $10^{-20}$. Both generators are skew, so the propagator difference has norm at most $`19T\,10^{-20}`$ by integration. The rational matrix has maximum absolute row and column sums below two. Taylor's integral remainder for the exponential on the real time axis uses unitarity and is bounded by $(2T)^{97}/97!$ after degree 96. All signs use rational comparisons including both errors. Decimal displays are rounded. Separately the script evolves 37 bare states and both three-slot counters, 333 states per sign, including both forbidden rail combinations.

## What can be read repeatedly?

Since $`|h'|\le\|Ge\|=\|b\|<0.44`$, any single read within 0.1 of the zero succeeds with probability at least $1-0.044^2=0.998064$. There is no requirement to hit an exact real time for useful contrast.

A **coarse** projective inspection asks only which sign, or unresolved. Fix a branch and let $P$ project onto its conclusive subspace. For times $T_i$ the norm of the difference between uninterrupted evolution and the unnormalized all-success branch is bounded by $\sum_i |h(T_i)|$. Induct at each step using contractivity of $P$ on the accumulated difference and the missed norm on the uninterrupted state. Consequently the probability of all successes is at least

```math
\left(\max\left\{0,1-\sum_i |h(T_i)|\right\}\right)^2.
```

For three inspections at 7.17270023, 7.27270023 and 7.37270023, the bound exceeds 0.83 using only the slope and bracket. Direct evolution gives 0.999790278. Through two more inspections at 10 and 20 it falls to 0.366115885. Separate projective reads of exact entries, imperfect detectors, an autonomous logger and a record retained after reabsorption require separate analyses.

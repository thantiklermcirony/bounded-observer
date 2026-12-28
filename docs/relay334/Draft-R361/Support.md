[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Support.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Who chooses to check?

**R361 · Physical resources for [the trial](Trial.md)**

A reader can use an internal physical process to generate the three modes. The word internal does not make them trustworthy. Here is a state-space requirement and two energy criteria. They tell us precisely which assumptions can replace a request for an independent random source in this experiment.

## 1. A sharp bound on room for a choice

Take an admissible input subspace $V$ of dimension $n$ inside one finite laboratory of dimension $d$. Before the path starts a fixed reversible operation $U$ writes a three-way mode into orthogonal record sectors $P_j$. Include any blank registers inside $d$. Suppose every admissible unit vector satisfies

```math
\|P_j U\psi\|^2\ge c_j>0\quad\text{for every }j.
```

Then each $`P_j U|_V`$ is injective, hence each sector has rank at least $n$ and $d\ge3n$. Conversely $3n$ suffices for an exact, state-independent selector. Choose three orthogonal copies of $V$ with isometries $V_j$ and send

```math
\psi\longmapsto\sum_j\sqrt{p_j}\,V_j\psi,
```

where $p=(3/8,5/16,5/16)$. Extend this isometry to a unitary by completing orthonormal bases. Under the specified identifications of each copy of $V$, the original input survives unchanged conditional on every mode, even with an entangled reference. The components of $p$ are squared amplitudes. No 16-level register or external random number is required. The lower bound by itself does not imply this undisturbed implementation.

If every vector of the entire finite laboratory is admissible, no such uniform lower bound is possible. Indeed, for any one output sector, reverse the unitary from a state in another sector. This is the physical route for a preset programme. For $N$ successive selections with a distinct orthogonal transcript retained for every string and positive probability for every admissible input on every string, the same argument gives $d\ge3^N n$. It is sharp with a bank of three-level controls. For 48,000 trials this means at least **76,079 extra bits of register capacity** if a fixed binary register is used. The bound concerns all histories kept distinguishable. Erasing history, retaining only a score, using nonorthogonal records or permitting a failure set changes the problem.

## 2. A calibrated energy gap

Give each laboratory one control with unique ready state $|0\rangle$ and excitation gap at least $g>0$. Let $\Pi$ project both controls onto ready. Assume the conditional mean of the sum of the two control energies above their ground energies is at most $e$ at commitment, in every prior history, with the energy operators defined before applying the mode split. Then $p=\mathrm{tr}(\Pi\rho)\ge1-e/g$. This follows from the operator inequality $H_{\rm controls}\ge g(I-\Pi)$. All other memory, including side information, can be arbitrarily correlated with the controls.

Under the separability null, projecting both controls onto ready preserves separability between the labs. Within that subensemble each control is pure and factors out. Fixed separate mode unitaries with first column $(\sqrt{3/8},\sqrt{5/16},\sqrt{5/16})^T$ therefore supply the ideal experiment in [Trial](Trial.md). This is an operation internal to the labs. The controls must not be read in another basis, recombined or routed back to change the preceding preparation.

**Incoherent faults.** If $\rho$ is block diagonal between $\Pi$ and $I-\Pi$, the actual law contains the good experiment with weight $p$. A total $e/g\le1/20$ suffices. One way to obtain this block structure is to perform separate local ready versus excited measurements, store the results without conditioning any actions on them and exclude those records from later coherent access. Keep all launches. A dephasing assumption about the reduced control alone would be insufficient because the rest of the apparatus can retain coherence.

**Coherent faults.** Without the block condition purify and project the vector, without physically selecting any trials. The overlap with the normalized good vector is $\sqrt p$. Their projective angle is at most $\arcsin\sqrt{e/g}$ for $e/g\le1$. Suppose also that deleting the unmodelled interaction after commitment changes the final joint state by projective angle at most $\beta$ on the purified experiment. A sufficient bound is the integral of the omitted operator norm divided by $\hbar$, including all systems that can mediate it. The triangle inequality adds these two angles. The score $X\in[0,1]$ defines a binary effect by taking its weighted sum of outcome effects. Cauchy–Schwarz on the two outcomes bounds the angle change of $\arcsin\sqrt{\mathbb E X}$ by the state angle. Thus

```math
\mathbb E X\ge
\sin^2\left(\max\{0,\arcsin\sqrt{9/320}-\arcsin\sqrt{e/g}-\beta\}\right) ,
```

where the positive part is taken **before** the sine. In particular the test still has its stated null guarantee if

$$
\arcsin\sqrt{e/g}+\beta\le
\arcsin\sqrt{9/320}-\arcsin\sqrt{171/6400}
\simeq 0.00430583.
$$

With no residual contact this allows $e/g$ about $1.8540\times10^{-5}$. This sufficient budget is conservative. It cannot be added to the full incoherent allowance. In particular the specific continuous-clock norm in [ContactClock](ContactClock.md) is too large to meet this small continuous budget. Its exact result concerns operations at the designated ticks.

## 3. Why this matters

There is a real boundary here. An observer who wishes to test the preparation of a question has to reserve some physical alternatives that the preparation cannot already have occupied. A restricted input subspace, a verified energy gap and a protected instrument provide concrete ways to state this requirement. They are not consequences of being finite. The cost of preparing, verifying and restoring these resources, and the legitimacy of the access restrictions, remain to be derived in an autonomous theory.

[Algebra and matrix checks](../../../papers/relay-2026-12-29/Draft-R361/support.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/support.txt)

[Lean bounds on readable sectors and energy](../../../papers/relay-2026-12-29/Draft-R361/Reserve.lean) · [Axiom report](../../../papers/relay-2026-12-29/Draft-R361/Reserve-log.txt)

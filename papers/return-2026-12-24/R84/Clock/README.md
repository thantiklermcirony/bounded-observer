# How often can an internal clock certify a useful reading?

[R84 guide](../README.md) · [Replay](check.py) · [Numbers](results.txt) · [Lean](Clock.lean) · [Compiler log](Lean-log.txt)

Launch the writer and extra copies together. The copies have known inputs and serve as clocks. Inspect everything once, at an unknown common phase. Can a signal from the clocks identify runs in which the writer probably finished?

**Fourteen clock blocks suffice for 99.039% conditional reliability on a triplet challenge. At this optimum one can keep at most 7.760% of runs.** With the same number of clocks, a different preparation and local tests can reach exactly the same reliability while keeping less than one run per million. Count the discarded runs.

| Clock protocol | Extra four-spin blocks | Triplet transfer on accepted runs | Fraction retained |
|---|---:|---:|---:|
| Keep every run | 0 | 50% | 100% |
| Require all clock blanks to show triplet | 14 | 96.667% | 14.945% |
| Require all clock blanks to show triplet | 49 | 99% | 8.039% |
| Staggered clock phases, one local pattern | 14 | 99.039% | 0.0000783% |
| Identical launches, collective clock test | 14 | 99.039% | 0.445% |
| Designed joint clock state and test | 14 | 99.039% | 7.760% |

These are ideal probabilities. Every row uses fresh clocks. No observation of nature is reported.

## A clock built from the same exchange

In units $\hbar=1$ take $H=P_{14}+P_{24}-P_{13}-P_{23}$ with swaps $P_{ij}$. Put $a=|T\rangle_{12}|S\rangle_{34}$ for any normalized triplet and define $b=Ha/\Omega$, $\Omega=2\sqrt2$. Direct multiplication gives $Hb=\Omega a$ and $b$ lies in triplet on both pairs. Adding the same coupling to all six swaps shifts both active states by the same energy. On these states the time evolution, up to common phase, is

$$
a(t)=\cos(\Omega t)a-i\sin(\Omega t)b.
$$

An input singlet on 12 with blank singlet on 34 stays in both singlet sectors. Read only the flag on 34. The probability of a correct triplet record is $F(\phi)=(1-\cos\phi)/2$, where $\phi=2\Omega t$. Pair 12 remains available in principle, so direct access to 12 would change the task.

Use $n$ independent **dynamical** blocks, uncoupled from one another and the writer during evolution. They may start entangled with one another. Restrict each to this active doublet with eigenstates $(a\pm b)/\sqrt2$. Block energies give $n+1$ clock levels separated by $2\Omega$. The clock preparation and a fixed acceptance effect $0\le E\le I$ are independent of the challenge. Assume a uniform common $\phi$ modulo $2\pi$, synchronized starts and no additional phase information. In particular a clock state is specified relative to the writer at launch. A fixed readout with a configured basis is supplied.

Let $a_E(\phi)$ be the clock's chance of acceptance. Write angle brackets for the uniform average. Count both

$$
A=\langle a_E\rangle,\qquad Q=\langle F a_E\rangle/A,\quad A>0.
$$

There is no deterministic improvement by relabelling outputs in this task. With equal prior labels, a triplet flag identifies triplet. A singlet flag always has at least as much conditional likelihood under singlet as under triplet, even given any clock outcome. Keeping every run thus gives best average label accuracy $3/4$. With acceptance it gives $(1+Q)/2$ on retained runs. The table lists $Q$ itself.

## A sharp bound and the cost of attaining it

Set $\theta=\pi/(n+2)$, $b_j=\sin((j+1)\theta)$ for $0\le j\le n$, $B=\sum b_j=\cot(\theta/2)$ and $C=\sum b_j^2=(n+2)/2$. Then

```math
Q\le Q_*=\frac{1+\cos\theta}{2}.
\qquad
Q=Q_* \ \Longrightarrow\ A\le A_*=\frac{C}{B^2}.
```

For a pure clock with amplitudes $\sqrt{p_j}$ in normalized level states $|j\rangle$, put $v_j=\sqrt{p_j} E^{1/2}|j\rangle$. For a mixed clock purify first and extend the effect by identity. The $\sqrt{p_j}|j\rangle$ are then its orthogonal energy components. Thus

```math
a_E(\phi)=\left\|\sum e^{-ij\phi}v_j\right\|^2,\quad
A=\sum\|v_j\|^2,\quad
2Q-1=-\frac{\mathrm{Re}\,\sum_{j=0}^{n-1}\langle v_j,v_{j+1}\rangle}{A}.
```

The numerator is at most $\sum r_j r_{j+1}$ for $`r_j=\|v_j\|`$. The gap between $\cos\theta\sum r_j^2$ and this last sum is exactly

$$
\frac12\sum_{j=0}^{n-1} b_jb_{j+1}
       \left(\frac{r_j}{b_j}-\frac{r_{j+1}}{b_{j+1}}\right)^2.
$$

Expand using $`b_{j-1}+b_{j+1}=2\cos\theta\,b_j`$ with zero boundary weights. Equality forces $v_j=(-1)^j \lambda b_j v$ for one unit vector $v$. Evaluate at $\phi=\pi$. The peak $\lambda^2 B^2$ cannot exceed one, while $A=\lambda^2 C$.

**Fixed level populations cost extra.** Since $E$ is a contraction, for any scalars $z_j$ one has $`\|\sum z_jv_j\|^2\le\sum |z_j|^2p_j`$. Substitute $z_j=(-1)^jb_j/p_j$. At optimal reliability this gives

$$
A\le\frac{C}{\sum b_j^2/p_j}.
$$

A missing level precludes equality in reliability. For every positive distribution, a pure clock attains the displayed acceptance by projecting onto the normalized vector with coefficients $(-1)^j b_j/\sqrt{p_j}$. Identical $a$ launches give the binomial $p_j=2^{-n}\binom nj$, with normalized symmetric level vectors. The designed state takes $p_j=b_j/B$, which attains $`A_*`$. It generally needs joint preparation. The sine envelope and cosine limit have precedents in [optimal quantum clocks](https://arxiv.org/abs/quant-ph/9808042), [metrology with abstention](https://arxiv.org/abs/1209.5736) and the [earlier bounded phase reference](../../R79/Witness/README.md). Here the score is the probability of reading a physical exchange record at an unscheduled inspection.

## Two implementations using local flags

**Identical starts.** Launch each clock in $a$. Accept when every clock blank shows triplet. The acceptance function is $F^n$. Uniform phase integration gives $A_n=\binom{2n}{n}/4^n$ and $Q=A_{n+1}/A_n=(2n+1)/(2n+2)$. It takes 49 copies to reach 99%. At fixed count the all-triplet pattern is best among classical patterns from these identical binary readings. With $k$ triplets, integrating $F^k(1-F)^{n-k}$ gives posterior mean $(2k+1)/(2n+2)$.

**Staggered starts.** For $j=1,\ldots,n$ set $\alpha_j=(2j+1)\theta$. Launch clock $j$ in $\cos(\alpha_j/2)a+i\sin(\alpha_j/2)b$. Test for singlet on all clock blanks. This needs calibrated initial superpositions but no joint clock measurement. Then

$$
a_E(\phi)=\prod_{j=1}^n\cos^2((\phi-\alpha_j)/2)
=\frac{|\sum_{k=0}^n b_k(-e^{-i\phi})^k|^2}{4^n\sin^2\theta}.
$$

Indeed $(1-2z\cos\theta+z^2)\sum b_k z^k=\sin\theta(1+z^{n+2})$. Removing the roots $e^{\pm i\theta}$ gives precisely the remaining phases above. Hence $`Q=Q_*`$, $A=C/(4^n\sin^2\theta)$. This acceptance is sharp for a single conjunction of independent binary tests on separately prepared active blocks at $`Q_*`$. Each factor is a nonnegative sinusoid of degree at most one. The optimal likelihood has $n$ distinct zeros. Every factor must supply a different zero, forcing the displayed cosine square up to scale, and each peak is at most one. Arbitrary unions of accepted patterns fall outside this last bound.

## Which timing resource remains?

One need never wait for a calibrated instant. The local test still assumes a physical joint inspection and a readout able to measure each pair's singlet sector. For a fully time-translation invariant **joint statistic**, average the products $E\otimes S_{34}$ and $E\otimes (I-S_{34})$ under common time evolution over a period on the supported sectors. Add rejection as the complement. The resulting effects are positive and commute with the summed Hamiltonian there. Equivalently retain only matrix entries within each total energy, including degeneracies. They give the same two joint rates at every common time shift. The accepted statistic then describes a relational measurement. It does not herald a permanent blank state on the original wires. Implementing this joint measurement is an extra physical operation.

If only a clock effect commuting with its own Hamiltonian is permitted, its acceptance is constant and $Q=1/2$. If the writer has independent phase offset $\delta$ from the clock, replace the optimal contrast $`2Q_*-1`$ by $|\mathbb E e^{i\delta}|\cos\theta$ after compensating a known mean phase. Uniform independent offsets remove all advantage. These promises differ from [R81's worst-case time window](../../R81/Window/README.md), where every allowed inspection must work. Neither scheme supplies free synchronization, permanent storage, a repeated inspection protocol or reset.

Run `python check.py` with SymPy 1.14.0 for the symbolic spin checks and numerical Fourier replay. Run `lean -j3 -DwarningAsError=true Clock.lean` with Lean 4.37.0-rc2 and matching Mathlib. Lean checks the scalar path identity, sine recurrence, cosine bound, equality example and peak-to-throughput implication. The quantum reductions and factorization are written arguments.

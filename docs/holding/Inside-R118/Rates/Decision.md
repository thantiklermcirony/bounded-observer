[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Decision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A finite test with nine clock energies

[General error law](Frontier.md) · [Lean certificate](../../../../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R118/Rates/Decision-log.txt) · [Rational calculation](../../../../papers/records-2026-12-25/Inside-R118/Rates/decision.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Rates/decision.txt)

Give the reader either two copies of $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ or two copies of $|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$, chosen with equal probabilities. Both gaps are one. The reader must decide the sign. It has one independently prepared clock whose occupied energies span at most eight gaps. The apparatus may consume the clock. Read the label in a degenerate register after an energy-preserving operation. There is no uncounted timing signal, sign-dependent side channel, rejection of difficult outcomes or early access to a verifier.

**The optimum probability of a wrong answer lies between**
$$
 \boxed{0.005402521174376\ \le\ P_{\rm wrong}^\star\ \le\ 0.005402521174377 .}
$$
Both decimal endpoints stand for exact rationals. The spectrum need not be assumed to have nine equally spaced levels. That reduction follows from the independent energy classes. The result concerns the decision alone. Returning the physical signals as well can cost extra at finite width.

## 1. Why nine levels suffice

Different residue classes of clock energy modulo one cannot share a total energy after combination with the signal. An invariant measurement sees their weighted average, so the best class does at least as well. Each fits into a translate of $0,\ldots,M$ with $M=\lfloor W\rfloor$. Work with a pure clock of probabilities $r_0,\ldots,r_M$ and zero outside. Allowing a purification with inert degeneracy proves the bound for mixed clocks too. Phases can be aligned in the attaining example.

For two signals the weights in total energy $n$ are $w_n=(r_n+2r_{n-1}+r_{n-2})/4$. The signed overlap is $z_n=(r_n-2r_{n-1}+r_{n-2})/4$. The [binary decision proof](Frontier.md) gives

```math
 P_{\rm wrong}(r)=\frac{1-\sum_n\sqrt{w_n^2-z_n^2}}2
 =\frac{1-J(r)}2,\qquad
 J(r)=\sum_{j=0}^M\sqrt{r_j(Ar)_j},\qquad
 (Ar)_j=(r_{j-1}+r_{j+1})/2 .
```

Thus the fully optimized readout has become a problem about a finite list of populations. In the single-signal experiment $J$ is instead $\sum_j\sqrt{r_j r_{j+1}}$. Its maximum is $\cos(\pi/(M+2))$, by the sine eigenvectors of the path matrix $A$ acting on square roots of probabilities. [Related qubit measurement work](https://arxiv.org/pdf/1211.2101#page=16).

## 2. How to check the optimum without trusting an optimizer

For any strictly positive proposed populations $r$, set $`y_j=\sqrt{r_j/(Ar)_j}`$ and $`g_j=(1/y_j+(Ay)_j)/2`$. The two-term arithmetic–geometric mean inequality gives, for **every** probability vector $s$,

```math
 J(s)\le\frac12\sum_j [s_j/y_j+y_j(As)_j]=\sum_j s_j g_j\le\max_j g_j,
 \qquad J(r)=\sum_j r_j g_j .
```

This supplies the two bounds. [The search](../../../../papers/records-2026-12-25/Inside-R118/Rates/decision.py) adjusts the log populations to make the $g_j$ nearly equal. It then rounds the populations to integers before normalization. Integer square roots and rational bounds on the individual $y_j$ give certificates for 14 choices of $M$. Floating-point convergence is unnecessary for the validity of an accepted bracket.

The [Lean proof](../../../../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean) at $M=8$ is independent of the numerical optimizer. It proves the lower endpoint for all nine nonnegative real populations summing to one, with nine explicit arithmetic–geometric mean inequalities. It then exhibits a feasible vector and verifies the upper endpoint using rational lower bounds on its square roots. The three statements formalize this finite real optimization. The quantum reduction and physical design remain written arguments.

## 3. An experiment that could rule out the resource model

| Clock width in gaps | One signal, least decision error | Two signals, least decision error | Two signals, upper bound on joint error for an explicit read and return |
|---:|---:|---:|---:|
| 2 | 14.644661% | 7.322330% | 8.225936% |
| 4 | 6.698730% | 2.459225% | 2.731640% |
| 8 | 2.447174% | 0.540252% | 0.584106% |
| 16 | 0.759612% | 0.080028% | 0.084128% |
| 64 | 0.056633% | 0.000735% | 0.000746% |

The last column asks for the correct label, restored signals and the specified clock state in one projection before reading the degenerate pointer. It uses the [half-angle construction](Frontier.md). Tracing out the clock can only improve that joint label-and-signal fidelity. The column gives an achievable bound at the decision-optimized clock. [Separate optimization of the return tasks](Joint.md) gives the finite minima for widths one to sixteen.

For $M=8$ use [the printed integer populations](../../../../papers/records-2026-12-25/Inside-R118/Rates/decision.txt), normalize and prepare coherent amplitudes equal to their square roots with a fixed phase convention. Randomize the hidden sign independently every run. In total energy $n$ diagonalize the difference of the two restricted density matrices and read its positive versus negative directions. Implement the retaining variant by the sector rotation. A separate phase-sensitive verifier can project the signals onto the source state after the answer has been logged. It must not supply coherence to the decision stage. The preparation uses two copies of a known choice made by the source. This does not copy an arbitrary unknown qubit.

For 554 fresh independent runs, the chance of **zero** wrong decisions under the floor is at most $(1-0.005402521174376)^{554}<0.05$. Use a preregistered run count and test, log every answer and include missing responses in the failure accounting. A lower observed rate than allowed, with adequate statistics, challenges the joint assumptions. First check the resource inventory including synchronization, cooling, timing electronics, source coupling and the accessible field. A poorer score can mean an imperfect device. These are conventional quantum predictions under a specified budget. They do not distinguish this framework from quantum mechanics with the same assumptions. No experiment has been performed.

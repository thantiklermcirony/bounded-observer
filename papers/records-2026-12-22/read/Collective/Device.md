[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Device.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A physical change of memory under a single Hamiltonian

[The intervention](Intervention.md) · [Clock construction](Clock.md) · [Complete enumeration](../../collection/Collective/register.py) · [Results](../../collection/Collective/register.txt)

A common objection to a thought experiment about observers is that someone outside the world has to arrange the crucial change. We can move the change inside a finite apparatus. A setting loaded at the beginning chooses a reversible operation. The apparatus records the result, with no measurement or control from outside during the computation. Preparation, the available interactions and the final readout time are still supplied.

**Result.** In the model below the same energy, same time, same error rate and same unitary evolution give either zero or **0.17643 bits** of information in the score about which input drives the sensor. The difference is which value was written into the memory. The total entropy of the closed apparatus is constant throughout.

## Eleven registers, five operations

Use the six-state degenerate register from [the physical reader](Clock.md#2-how-a-phase-becomes-a-record), taking a single determinant character $D=\det V$ on six identical labelled loops per register. A location label runs from 0 to 5. The model assigns one unit of comoving electric energy to each register in either [charge construction](Rival.md). Every operation below permutes a basis of equal-energy, gauge-invariant states. This postulates control on the register subspace. It does not derive these operations from the free electric Hamiltonian.

| Contents | Number of registers | Initial state |
|---|---:|---|
| Possible persistent sign $H$ and fresh fair sign $C$ | 2 | Independent fair bits |
| Two sensor noises $E_1,E_2$ and an independent draw $F$ | 3 | Independent uniform integers 0 through 4 |
| Write instruction $W$ and selector $D_{\rm in}$ | 2 | Keep, clear or opposite. Selector 0 means persistence, 1 means feedback. |
| Readings $Y,Z$, memory $M$, score $S$ | 4 | All zero |

Take $D_{\rm in}$ to be fair, independent of everything else, and inaccessible to the scorer. Registers $E_1,E_2,F$ each signal an error when their value is zero. They implement probability $1/5$ without any stochastic operation during evolution. The 500 possible initial noise and sign assignments at fixed instruction and selector are equally probable.

1. Flip the initially zero $Y$ by $H\oplus[E_1=0]$. Here $\oplus$ is addition modulo two.
2. Add $Y$ into $M$ modulo six. Labels 0 and 1 encode the ordinary posterior favouring the corresponding sign with probability $4/5$.
3. Apply the permutation selected by $W$ to $M$. Keep uses the identity. Clear swaps $(0,2)$ and $(1,5)$. Opposite swaps $(0,4)$ and $(1,3)$.
4. Compute the control bit for $Z$. With selector 0 it is always $H$. With selector 1 use $M\oplus[F=0]$ for labels 0 or 1, $C$ for labels 2 or 5, and the deterministic sign $M-3$ for labels 3 or 4. Toggle $Z$ by that bit XOR $[E_2=0]$.
5. Toggle $S$ when $Y=Z$. The independent scorer reads only $S$ at the end.

Binary toggles swap 0 and 1 and leave other target labels untouched. The second step is inverted by subtraction. Every other step is its own inverse. The controller only changes the memory in step 3. It cannot alter $H$, $Y$ or the sensor noises. The final gate consults the two records and has no connection to the hidden selector. The selector and instruction are physical inputs to the **same** controlled circuit.

Two labels encode the cleared state. They have identical effects on the feedback gate. This is a **functional reset**. The prior reading remains recoverable from the full configuration. No thermodynamic erasure is claimed. The feedback implementation simulates the two-reading experiment, with $H$ used for the initial draw and ignored by the second sensor in feedback mode. It does not implement unbounded history storage.

## Where did the information come from?

| Instruction | Matches in 500, fixed | Matches in 500, feedback | Best single choice | Information in $S$ about $D_{\rm in}$ |
|---|---:|---:|---:|---:|
| Keep | 340 | 340 | 50% | 0 bits |
| Clear | 340 | 250 | 59% | 0.024310 bits |
| Opposite | 340 | 100 | 74% | 0.176433 bits |

If $p,q$ are the two match probabilities, the last column is $h_2((p+q)/2)-[h_2(p)+h_2(q)]/2$, with $h_2$ binary entropy in bits. The entire pair law is invariant under simultaneously flipping both readings, so the match bit retains all information in the pair about the selector. The [program](../../collection/Collective/register.py) enumerates the full joint outputs and reverses all 3,000 prepared histories.

There is a useful trap here. With keep, the match bit has mean $0.68$ and entropy deficit $1-h_2(0.68)$. With opposite, the match bit has mean $0.44$ and **less** entropy deficit, $1-h_2(0.44)$. Yet it tells us much more about the selector. Local order and knowledge about an external fact can move in opposite directions. The distinguishing resource is the correlation available to the reader. The controlled dynamics makes it accessible.

## The cost of moving the writer inside

Let $G_0,\ldots,G_4$ be the five permutations, and include them in the [clock Hamiltonian](Clock.md) with $L=5$ and $\omega=4/(L+1)$. Within the prepared register subspace its time-independent conformal generator is

$$
K=(11+\omega L/2)I+
\tfrac\omega2\sum_{j=0}^{L-1}\sqrt{(j+1)(L-j)}
\big(|j+1\rangle\langle j|\otimes G_j+\text{adjoint}\big).
$$

The block diagonal change of basis formed from the successive gate products converts it to the scalar clock path times the register identity. This proves that the clock distribution and the energy spectrum do not depend on the choice of instruction or selector. The data sector contributes 11, the initial clock contributes $5/3$, and the peak hopping is one. At conformal time $\pi/\omega=4.712389$ the clock reaches its last site with probability one in this ideal model. With the same illustrative flat expansion inputs as in [the earlier calculation](Clock.md), the available conformal time from preparation is 52.456723. The script checks the clock spectrum, transfer and time integral.

The register ensemble evolves unitarily with the clock. Its global von Neumann entropy stays constant. At the transfer instant each path has written a readable correlation, even though global entropy and mean energy cannot distinguish the instructions. The result is a counterexample to selecting the observer's learning dynamics from those scalars alone.

A laboratory would also need a way to prepare the low-entropy registers, implement the controlled interactions locally, blind the scorer, detect the clock, protect its output from reversal and reset the apparatus for another trial. The model assumes a coherent five-link clock, degenerate encodings, arbitrary collective gates and the specified stress scaling. Their physical availability is a separate question. The apparatus is a finite existence demonstration under those assumptions.

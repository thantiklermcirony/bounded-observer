# A reversible writer that leaves the past in place

[Overview](../README.md) · [R88 lower bound](../../R88/Horizon/README.md) · [Local speed and storage](../Local/README.md) · [Lean](Tape.lean) · [Check](check.py) · [Results](results.txt)

## 1 · Write one bit and move on

Place data bits $x_0,\ldots,x_h$ on a tape. Supply the initial visible bit $x_0$ and leave the rest blank. Store the commands $c_1,\ldots,c_h$ on a separate physical register. Zero means clear and one means flip. At step $i$ use

$$
x_i\leftarrow x_i\oplus(c_i\land\neg x_{i-1}).
$$

The reader now points at $x_i$. On a blank cell this is the requested command. Applying the step again undoes it for fixed controls. A Toffoli with controls $c_i,x_{i-1}$ and target $x_i$, followed by a CNOT with control $c_i$, gives precisely the required negative control. The earlier bits never move. The visible bit may be erased while its old value remains inside the tape.

After $h$ steps the possible data strings are exactly the binary strings of length $h+1$ with no consecutive ones. A one must follow a zero. Conversely load each desired next bit as that step's command. The [Lean proof](Tape.lean) uses the R88 newest-first convention for lists. Physical addresses in the script increase in chronological order. The data space spanned by all completed records has dimension $F_{h+3}$.

## 2 · A failed shortcut and its repair

The update alone fails to preserve the full legal space if the future is already occupied. The legal substring $(0,0,1)$ changes to $(0,1,1)$ on a flip. For a reversible permutation of the legal space, also require the next neighbor to be clear,

$$
x_i\leftarrow x_i\oplus(c_i\land\neg x_{i-1}\land\neg x_{i+1}),
\qquad x_{h+1}=0.
$$

This changes nothing on the intended padded trajectory. If either neighbor is one, the center is unchanged. Otherwise either center is legal. The same move is its inverse. The [clock Hamiltonian](../Clock/README.md) can thus be defined directly on the legal sector. A constraint on neighboring excited sites is also familiar in spin-chain physics. [Example in Rydberg chains](https://arxiv.org/abs/1806.10933) This example does not establish that the present computer occurs in that system.

In a full spin realization compute the first two controls into a clear helper, use the helper and the next neighbor to toggle the target and repeat the first operation to restore the helper. The output legality claim is at the end of a full logical operation. Angular substeps can temporarily leave the logical code.

## 3 · Physical budget

The [gate construction](../Gates/README.md) costs 22 angular encounters per Toffoli and six per CNOT. Each logical bit uses four spin halves. The data and commands are both included. At the last cell the future test is omitted. The [box construction](../Box/README.md) supplies the motion, one coordinate per encounter, for any finite predetermined schedule.

| At horizon $h\ge1$ | Padded starts only | Full legal-sector action |
|---|---:|---:|
| Encounters | $28h$ | $84(h-1)+28$ |
| Spins | $4(2h+1)$ | $4(2h+1+\mathbf1_{h>1})$ |
| At $h=16$ | 448 encounters, 132 spins | 1,288 encounters, 136 spins |

The [replay](results.txt) exhausts the 131,072 combinations of a start and sixteen commands, checks every prefix, reverses each run and recovers exactly 4,181 different completed data strings. It also checks the full legal sector through $h=13$. No two different complete inputs are merged by the closed device because the program remains. Quantum superpositions of commands may become entangled with records even though each command label is unchanged.

The Fibonacci number counts possible records in the data register. It is neither the number of hardware configurations used by the entire machine nor a lower bound against protocols that read arbitrary past or future commands. R88's minimal controller had access only to the current command. This preloaded program instead spends $h$ additional bits, a choice of active locations, a feed of prepared motion and a supply of blanks. The actual physical error is controlled by the finite-room estimate. An endless autonomous supply, a reset for repeated cycles and a feedback-driven choice of commands remain separate physical questions.

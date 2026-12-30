# How much can two paths reveal in 17 visits?

**Daniel John Murray · Bounded Observer R439 · 30 December 2026 · Computational example**

[Computing](README.md) · [Experiment and assumptions](../../papers/relay-2026-12-30b/Draft-R439/Exact.md) · [Sign table](../../papers/relay-2026-12-30b/Draft-R439/offsets.py) · [Exact calculation](pair.py)

One source starts at a uniformly chosen position in a circular list of 1,742 signs. The other makes 17 independent fair choices. A minus sign applies a phase flip to a qubit. A plus sign leaves it alone. The two sources give very different answers depending on what the laboratory can remember.

| Largest difference in an event probability | Exact gap | Approximate gap |
|---|---:|---:|
| Two paths with prescribed Pauli controls | 7/134 | 5.22 percentage points |
| Store a separate Bell result for each visit | 16167/16384 | 98.68 percentage points |

These are exact probabilities for a synthetic example. The coherent circular device gives the same mixture over starts because different offsets remain orthogonal throughout.

## Two bits determine the best test

Write the sign history as bits $w_j$, with one for a minus. Choose a stopping tick $\ell$ and one Pauli control per path before each sign. The clock starts at zero and only schedules these controls. The input on path and port and the final binary measurement are arbitrary.

Starting the port at zero, let $x_j,y_j$ denote its bits after control $j$ on the two paths. Paulis permute basis states up to phases. For starting path bit $a$ and port bit $b$, sign $j$ sees the bit $b+x_j+a(x_j+y_j)$ modulo two. Undo the known controls in the final measurement. Dropping a common phase leaves

$$
 Z_{\rm path}^{c\cdot w}\otimes Z_{\rm port}^{L\cdot w},
 \qquad c_j=x_j+y_j,\qquad L_j=1
$$

through the prefix, with both masks zero afterwards. Every event depends only on the two parities $(L\cdot w,c\cdot w)$. Its probability gap is bounded by their total variation, the sum of the positive differences across the four cells.

Every mask $c$ is attainable. Leave path zero alone and flip the port on path one whenever $c_j$ changes, starting at zero. Prepare $|+\rangle|+\rangle$. After undoing the controls, measure both qubits in the $X$ basis. This reads both parities exactly. Accepting the cells with positive differences attains the bound.

## Check every mask

For each mask $u$, let $W(u)$ be the difference in mean sign products $(-1)^{u\cdot w}$ between the circular and fair sources. Multiplying the two parity indicators gives the signed probability difference for cell $(i,j)$,

$$
 \frac{(-1)^i W(L)+(-1)^j W(c)+(-1)^{i+j}W(L+c)}4 .
$$

The [replay](pair.py) takes integer history counts, subtracts the fair reference over a common denominator, and uses a Walsh transform to compute every $W$. Across all $\sum_{\ell=1}^{17}2^\ell=262142$ choices, the maximum occurs at both 16 and 17 visits.

At 17 visits, mask 56467 counts the first visit as the least significant bit. A direct circuit calculation gives cell counts $(391,507,389,455)$ in order $00,01,10,11$. Accept the path minus outcome. The gap is $(507+455)/1742-1/2=7/134$.

A larger laboratory can distinguish every sign using a fresh Bell pair per visit. Exactly 1,736 distinct histories occur on the list. Each is more likely there than under fair choices, so accepting list membership attains the full gap $1-1736/2^{17}=16167/16384$.

Run from the repository root with Python 3.11 and NumPy 2.3.3.

    python -B branches/computing/pair.py

[Reading edition](../README.md) · [R299 overview](../R299.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R299/Mixed.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

# How long can one mixed memory imitate fresh dephasing?

Daniel John Murray · Bounded Observer · R299 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R299/mixed.py) · [Output](../../../papers/relay-2026-12-28/Inside-R299/mixed.txt)

A reader can keep every output, bring back an earlier signal, entangle the next input with all previous results and decide what to measure later. How many uses of a fresh dephasing channel can one fixed reversible machine reproduce under such tests?

**For $N$ even, a private memory of dimension $d^{N/2}$ is necessary and sufficient for a $d$-level signal.** The same minimum holds for every $N$ when $d$ is a square. One fixed interaction suffices, with no reset or changing control table. If the purification of the mixed memory is counted too, the least joint dimension is $d^N$ for every $d,N$. Simply rounding the square root up can fail. Three qubit uses require four active levels even though the rounded bound is three.

## 1. The experiment and its exact criterion

Take $d\ge2$ and $N\ge1$. Each ideal call acts on the signal by

$$
 \Delta(\rho)=\sum_{j=0}^{d-1}|j\rangle\langle j|\rho|j\rangle\langle j| .
$$

There is no readable outcome from the channel. The simulator applies the same unitary $U$ on signal and private memory $E$ at every call. Initially $E$ has dimension $D$ and state $\sigma$ of rank $r$, independent of the laboratory. An inert reference $R$ of dimension $r$ purifies it to $\Omega$. Neither private register is available to the reader. No other system can retain information for the simulator.

The requirement is equality of all joint outcome laws through $N$ calls. Between calls allow arbitrary quantum operations, coherent workspace and feedback on the laboratory side. The number and order of calls are ordinary circuit slots. Coherent superpositions of calling and bypassing a device are extra interfaces.

For a basis history $w=j_1\ldots j_n$, put

$$
 B_j=\langle j|U|j\rangle,\qquad
 v_w=(B_{j_n}\cdots B_{j_1}\otimes I_R)\Omega .
$$

**Criterion.** At each length $1\le n\le N$ the history vectors must be orthonormal, and this suffices.

To see necessity, feed $n$ fresh equal superpositions and keep all outputs. On each definite input string the output string must be unchanged with certainty, so the private branch vector is exactly $v_w$ of norm one. The superposition experiment has output matrix entries $\langle v_{w'},v_w\rangle/d^n$. Its ideal output is $I/d^n$.

Conversely, the vectors of unit norm imply that each specified basis path preserves its label at every call. In fact each $B_j$ is a contraction and any probability lost to another label would strictly reduce that path norm. Resolve each signal input in the specified basis, retaining all laboratory operations coherently. The final vector is $\sum_w L_w\otimes v_w$, where the laboratory branch $L_w$ contains the intervening operations with that sequence of basis projections. Tracing the private registers gives $\sum_w |L_w\rangle\langle L_w|$, exactly what independent dephasing produces. Classical choices and measurements follow by retaining their records.

In particular

$$
 d^N\le Dr\le D^2,\qquad d^N\lambda_{\max}(\sigma)\le D.
$$

For the last inequality sum the orthogonal history projectors and trace out $E$. Each history leaves the same marginal on $R$ because the basis signal was returned unchanged. The sum is bounded above by $D I_R$. This is the deterministic dense-coding bound of [Wu, Cohen, Sun and Griffiths, equations 24–26](https://arxiv.org/abs/quant-ph/0512169) applied to the history states. Equality $d^N=Dr$ forces $\sigma$ uniform on its support.

## 2. One register, two visits per mixed cell

For any integer $0\le k\le\lfloor N/2\rfloor$, use $L=N-k$ cells of dimension $d$. At each call visit the rightmost cell, move it to the left end, and act on it by $X^j F$ controlled by the signal label $j$. Here $X|b\rangle=|b+1\bmod d\rangle$ and $F_{ab}=e^{2\pi i ab/d}/\sqrt d$. This permutation with its controlled gate is one fixed unitary. No pointer register tracks the visit number.

The first $k$ cells to be visited start in $I/d$ with separate purifications. Each remaining cell starts in $F^\dagger|0\rangle$. The latter cells are visited once and finish in $|j\rangle$. On a mixed cell with successive letters $i,j$ the operation is

$$
 X^j F X^i F=X^j Z^i F^2,\qquad Z|b\rangle=e^{2\pi i b/d}|b\rangle .
$$

These $d^2$ matrices are orthogonal for the normalized trace. Different shifts give zero diagonal in the relative product and different phases at identical shift sum to zero. Acting on one half of a maximally entangled pair turns that trace inner product into a vector inner product. A first visit alone also gives orthogonal vectors. All prefixes thus satisfy the criterion. The costs are

$$
 D=d^{N-k},\qquad r=d^k,\qquad Dr=d^N .
$$

In particular $k=0$ gives the pure minimum. At $k=N/2$ the active lower bound is attained. When $d=b^2$ write the signal label as two $b$-ary digits and use $N$ initially maximally mixed $b$-level cells. Rotate in the same way and apply $X^iZ^j$ on the visited cell using both digits at once. Each cell is visited once. This achieves $D=r=b^N$ also at odd lengths. For a single use in general, choose any $d$ distinct Weyl operators in dimension $\lceil\sqrt d\rceil$.

The first construction does not guarantee that the active memory returns to its initial state under feedback. For $d=N=2$ start with the signal in $|+\rangle$ and the cell mixed. Insert a Hadamard on the signal between calls. After the first contact the two equally weighted branches can be written $|+\rangle|+\rangle$ and $|-\rangle|-\rangle$. The second contact after the Hadamard leaves the cell in $|0\rangle$ in both. The laboratory still sees precisely the required dephasing.

### Why the ceiling alone is insufficient

Let $W$ be the span of the $d^{N-1}$ purified prefix vectors just before the last call, using the initial vector when $N=1$. For each input label $j$, $B_j$ acts isometrically on the span of the active components of these vectors. Indeed all undesired output blocks of $U$ vanish on each component by certainty of the basis output. Extend that isometry to a unitary $V_j$ on $E$.

Two different last labels require $W$ orthogonal to $(V_0^\dagger V_1\otimes I_R)W$. Some open semicircle contains at least $\lceil D/2\rceil$ eigenvalues of $V_0^\dagger V_1$, counting multiplicity. Use a diameter avoiding all eigenvalues and take the fuller half. After a phase rotation the real part is strictly positive on that subspace. Its tensor product with $R$ cannot intersect $W$ nontrivially. Thus

$$
 d^{N-1}\le r\lfloor D/2\rfloor .
$$

This is a unitary compression argument. Compare [Choi, Holbrook, Kribs and Życzkowski](https://arxiv.org/abs/quant-ph/0608244). For three qubit calls and $D=3$ the right side is at most three, but four prefixes are needed. The construction with $k=1$ achieves $D=4$. The general minimum for odd $N>1$ and nonsquare $d$ is not settled here.

## 3. What the next call reveals

Define distinguishability by the largest absolute difference in an event probability over all allowed laboratory strategies. At $n$ calls, fresh equal superpositions give an ideal output $I/d^n$. The simulator has output rank at most $Dr$, since the full state with the purification is pure. The projector onto the complement of its output support gives a difference at least $1-Dr/d^n$. This test can depend on the known simulator.

For the constructions with $Dr=d^N$, the exact distinguishability after $N+t$ calls is

$$
 1-d^{-t}\qquad(t\ge0\text{ integral}).
$$

To prove the matching upper bound, add an independent uniform phase $Z^a$ to the output signal at each of the last $t$ calls. Averaging dephases after each of those calls. A controlled private unitary followed by this dephasing gives precisely $\Delta$ on the laboratory after tracing the memory, even when the memory was correlated with earlier outputs. Each surviving diagonal block is merely conjugated on the traced system. Induction from the exact first $N$ calls gives the ideal final law. The branch with all phases identity has probability $d^{-t}$ and is the original simulator. Convexity gives the upper bound for every strategy.

Thus a single extra qubit call allows a probability gap of one half after the device has used the full joint rank budget. A larger horizon cannot be justified by checking each marginal separately.

## 4. A conservation test independent of the number of energies

Suppose $U$ conserves the sum of a signal energy diagonal in the dephasing basis and a private energy with multiplicities $g_\alpha$. Then every diagonal block $B_j$ preserves private energy. The span of all products lies in a matrix space of dimension $\sum_\alpha g_\alpha^2$, so $d^N\le\sum_\alpha g_\alpha^2$. At the square-root minimum $D^2=d^N$ the entire active space must be degenerate. With nondegenerate private energy the $B_j$ commute, and even the words $01,10$ coincide.

There is a stronger experiment when the largest multiplicity is $g$, regardless of the number of sectors. Let $l$ be the least positive integer with $d^l\ge2g$. Choose $2g$ distinct blocks of $l$ letters each. Concatenate them in all $(2g)!$ orders. The resulting strings are distinct and have identical total signal energy. The signed sum of their private products, with sign equal to permutation parity, vanishes in every sector by the Amitsur–Levitzki identity.

For completeness, on a sector of size at most $g$ call the block products $M_i$. Use anticommuting exterior generators $e_i$ and set $A=\sum_i e_iM_i$. Cyclically moving one odd entry in the trace of $A^{2j}$ across the other $2j-1$ entries changes the sign, so every such trace vanishes. The entries of $A^2$ are even and commute. Newton's identities and Cayley–Hamilton imply $(A^2)^g=0$. The coefficient of $e_1\cdots e_{2g}$ is the alternating sum. Reversing product order changes at most its overall sign. This is [Rosset's exterior-algebra proof](https://doi.org/10.1007/BF02756797).

Prepare a uniform coherent superposition of these strings with their permutation signs, keeping an orthogonal external label for each string. After all $2gl$ calls project the retained labels and outputs onto the same superposition with **all signs positive**. The labels ensure that a changed output word cannot contribute. The private amplitude is the vanishing alternating sum divided by $(2g)!$, even for a device which sometimes changes signal labels. Fresh dephasing instead gives probability $1/(2g)!$. Consequently exact simulation requires $N<2gl$. For binary signals and $g=2$ the forbidden event has ideal probability $1/24$ at eight calls. The test costs coherent preparation, storage and joint measurement of the specified words.

## 5. What is paid for

The fixed gate supplies autonomous memory updating at each contact. With a degenerate private energy the controlled gates above conserve a diagonal bare signal energy. A Hermitian logarithm gives a time-independent generator for a specified contact duration. This does not price a local realization of the cyclic permutation, prepare the initial mixed state for free, schedule incoming signals, or supply the laboratory's interventions. The purification dimension counts inaccessible correlations, whether or not that reference physically returns to the device.

[Boes and colleagues](https://arxiv.org/abs/1804.03027) give the single-use square-root construction and discuss correlations under reuse. [Rybár and Ziman](https://arxiv.org/abs/0808.3851) study repeatability for individual inputs. [Lie and Jeong](https://arxiv.org/abs/2104.00300) analyze the role of correlations and degeneracy. The present comparison requires the complete joint experiment under interventions. The earlier finite record bounds (R152) concern ranks of score tables, and the reversible clock (R293) explicitly retains outcome records. Here the only channel output is the dephased signal. No claim of priority or experimental realization is made.

[Douglas, Proposition 7.2](https://arxiv.org/pdf/2609.18267#page=12) also considers adaptive users and counts a scheduling clock in a repeated-channel construction. Here the gate itself shifts the cells and changes their basis. See [Record](Record.md) for the finite tradeoff with a separate decoder.

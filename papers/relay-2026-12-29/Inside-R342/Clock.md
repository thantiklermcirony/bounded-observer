# When a phase measurement has to tell its own time

**Daniel John Murray · Bounded Observer · R342 · 28 December 2026**

[Guide](README.md) · [Reuse](Return.md) · [Allowing early signals](Errors.md) · [Verification](Checks.md)

Imagine that a device answers a question with a light. If the light is dark, has it answered **no**, or is it still working? If a technician has been counting the steps, the answer can be obvious. A machine that must distinguish those cases for someone inside it has a different task.

## 1. Specify the whole operation

Let the device have complex dimension $D$, a fixed unit launch vector $x$, a fixed unitary $U$ and an orthogonal projection $Q$. A phase $z$ of modulus one is the same at every tick within a run. The entire operation at each tick is

$$
V(z)=U(I-Q+zQ)=A+zB.
$$

Write $v_j(z)=V(z)^j x$. The two maps $A$ and $B$ have orthogonal ranges. Their powers need not commute. The phase is an input. The time ordering of a sequence must be implemented inside this space. We supply the repeated tick, the launch and an eventual measurement. Their origin and energetic cost remain separate questions.

Fix an integer $N\ge1$. Demand a yes probability of the form $`p(z)=\|C v_N(z)\|^2`$ for a fixed contraction $C$. Suppose the complex Fourier coefficient at frequency $N$ is nonzero. The vector $v_j$ is a polynomial in $z$ of degree at most $j$. Its extreme coefficients are

$$
a_j=A^j x,\qquad b_j=B^j x.
$$

Consequently the top probability coefficient is $\langle C a_N,C b_N\rangle$, taking the inner product linear on the right. Both extreme vectors must survive. A fit to $N$ freely chosen points does not by itself prove this frequency is needed. Section 5 gives certificates from actual measurements.

## 2. Three deadlines

All conditions hold for every phase, on separate experiments with the same launch. In a phase polynomial a vector identity through degree $N$ already follows from $N+1$ distinct phases, by applying scalar linear functionals. Exact probabilities zero and one for a projection imply vector identities. Approximate measurements need other arguments.

| Task | Earliest permitted signal | Minimum dimension |
|---|---|---:|
| Only the yes port has to stay dark before $N$ | $C v_j=0$ for $`0\le j<N`$ | $2N$ |
| A distinguishable finish, for either answer | A projection $F$ has $Fv_j=0$ before $N$, $Fv_N=v_N$ and $C=CF$ | $2N+1$ |
| Same finish conditions for either of two orthogonal launches | One unitary and finish projection serve both inputs | $2N+2$ |

The exact minima apply to a target achievable by an $N$-gate qubit sequence as in section 4. In the last row the required curve is for the first launch. The other launch must finish on schedule and has no prescribed curve. No tensor decomposition or separate clock register is assumed. The dimensions are independent complex directions. They allow superpositions and do not amount to a count of readable classical bits.

### Proof for the yes port

Earlier silence gives $C a_j=C b_j=0$ for $`j<N`$ by coefficient extraction. The $N$ vectors $a_1,\ldots,a_N$ are linearly independent. In a nontrivial relation take the largest index $m$ with a nonzero coefficient. Apply $C A^{N-m}$. Only the coefficient at $m$ survives, multiplying the nonzero $C a_N$, which is impossible. The same argument works for $b_1,\ldots,b_N$. The two spans are orthogonal because the ranges of $A$ and $B$ are orthogonal. This accounts for $2N$ directions. Each list separately need only be independent.

### Proof for a complete answer

The extra direction is the launch itself. At each fixed phase, unitarity and the finish conditions give

$$
\langle x,V(z)^j x\rangle
=\langle V(z)^{N-j}x,V(z)^Nx\rangle=0
\quad (1\le j\le N).
$$

As a scalar polynomial it vanishes identically. In particular $x$ is orthogonal to both extreme lists. This proves $D\ge 2N+1$. It also shows why a port that stays dark for a negative answer need not pay the last dimension. [Size.lean](Size.lean) proves the dimension statement, including polynomial extraction, with the two extreme hits as inputs.

### Proof for two launches

At a fixed phase, states at different times from zero through $N$ are mutually orthogonal, even across the two launches. Advance both until the later one is in the finish space and the earlier one is still outside. At equal times orthogonality follows from the launch condition. Thus two banks of $N+1$ independent vectors are necessary. The argument gives $r(N+1)$ for $r$ mutually orthogonal launches and is checked by [Clock.lean](Clock.lean).

## 3. What an optimal machine has to look like

**At dimension $2N+1$, the two-dimensional stages are forced.** Let $L_j$ be the span of $a_j,b_j$ for $1\le j\le N$. At the finish the earlier vectors $x,a_1,b_1,\ldots,a_{N-1},b_{N-1}$ occupy $2N-1$ directions. The finish must contain $L_N$ and is orthogonal to all those earlier vectors. Hence its range is exactly $L_N$. The actual states $v_N(z)$ span it because their coefficients do.

Now suppose $v_j(z)$ spans $L_j$ and this space is orthogonal to all earlier states, with $j>1$. The preimage $U^\dagger L_j$ is a sum of one line in each sector of $Q$. Indeed $a_j$ is in the range of $U(I-Q)$ and $b_j$ in the range of $UQ$. Thus $V(z)^\dagger L_j=U^\dagger L_j$ is independent of $z$. Every $v_{j-1}(z)$ lies there. Its two independent extreme coefficients show the span fills that space. Every earlier state lies outside it orthogonally, since taking one more step puts that earlier state orthogonal to $L_j$. This proves the induction.

We have obtained an orthogonal decomposition into the launch line and $N$ two-dimensional spaces. Every tick maps $L_j$ unitarily to $L_{j+1}$ for $`j<N`$ and $j\ge1$. At the input, $U^\dagger L_1$ is a pair containing $x$ with one direction in each phase sector. It has one more direction $y$ orthogonal to $x$. Since it is orthogonal to all intermediate layers, $y$ belongs to $L_N$. The remaining line in $L_N$, spanned by $r$ orthogonal to $y$, is an eigenspace of $Q$ and is sent to the launch line by $U$.

This determines the arrangement of the stages while leaving their rotations free. If accessible, a sharp test of the stage immediately after tick $j$ gives the same answer for every input phase. Different phases do not need different clocks. In this ideal model, copying just that deterministic stage at a fixed tick leaves the answer unchanged. Measuring which of the two amplitudes within a stage is present can have a very different effect.

## 4. Matching devices

Take any fixed two-dimensional input and a sequence of phase actions $I-P_j+zP_j$ on rank-one axes $P_1,\ldots,P_N$, reading the first output coordinate. Known interleaved rotations can be included by choosing successive bases. Here are three implementations with no external selection of the next axis.

* **Yes port.** Use $N$ pairs in a ring. In the $`j`$th pair install $P_j$ as the corresponding block of $Q$. Advance by a pair at each tick. On the final crossing send the yes coordinate to the direction orthogonal to $x$ in the input pair and the no coordinate to $x$. Only the yes direction is tested. It is absent at launch and before the final tick.
* **Timed answer.** Add a single direction $r$. Send the last pair to $(y,r)$, where $y$ is the unused direction in the launch pair. Send $r$ back to $x$ and let $Q$ vanish on $r$. The images form an orthonormal basis. Detect the entire pair $(y,r)$ for completion. Both answers are outside the launch line.
* **Two launches.** Use $N+1$ full pairs in a ring, with the last pair dedicated to the answer. The first $N$ blocks of $Q$ contain the given axes and the last block is arbitrary. Every vector in the launch pair finishes correctly.

These are fixed matrices. Their entries store the calibrated instructions. The last construction can reveal the other launch, but it does not imply two arbitrary output curves can be specified independently.

## 5. Apply the test to measured curves

The [preceding study](../Inside-R341/Experiment.md) provides a qubit sequence for each of eight published phase scans and rules out any lower degree at an allowance of three printed uncertainty bars per point. This is a retrospective tolerance, without a confidence interpretation. The data are processed means. The hardware, timing and readout conditions in this paper are hypothetical alternatives.

To check the size of the top harmonic, retain the earlier real weights $w_i$, phases $z_i$, observations $m_i$ and bars $e_i$. Subtract the largest possible lower-mode contribution $B$ used in that study. If degree is at most $N$ then

$$
|c_N|\ge
\frac{\sum_i w_i m_i-3\sum_i |w_i|e_i-B}
 {2|\sum_i w_i z_i^N|}.
$$

This follows by isolating the two conjugate top terms. The [interval calculation](margin.py) uses an upper enclosure on the denominator. The positive numerators rule out a vanishing denominator for a feasible trace. Each row fixes $N$ to the previously certified minimum use count. Additional ticks or a different phase coupling can change the problem.

| Processed curve | $N$ | Lower bound on harmonic magnitude | Yes port | Timed answer | Two launches |
|---|---:|---:|---:|---:|---:|
| Diamond, spin 1 | 1 | 0.11748792 | 2 | 3 | 4 |
| Diamond, spin 2 | 1 | 0.11830477 | 2 | 3 | 4 |
| Diamond, spin 3 | 1 | 0.12711675 | 2 | 3 | 4 |
| Diamond, two parallel | 2 | 0.02740127 | 4 | 5 | 6 |
| Diamond, two sequential | 2 | 0.03885187 | 4 | 5 | 6 |
| Diamond, three parallel | 3 | 0.00690635 | 6 | 7 | 8 |
| Diamond, three sequential | 1 | 0.00733962 | 2 | 3 | 4 |
| Superconducting, sixty | 60 | 0.06541990 | 120 | 121 | 122 |

[All reported bounds](margin.txt) · [Timed machines](small.py) · [Other constructions](cycle.py) · [Source files, licenses and limitations](../Inside-R341/Sources.md).

Neither group reported the hypothetical early silence tests here. If in a follow-up the same sixty-tick model has a mean yes probability no greater than $10^{-4}$ at each earlier positive time and the same bound on $|c_{60}|$, then [the finite-error inequality](Errors.md) already implies $D\ge69$. That is a lower bound under weaker conditions. There is no matching upper construction at 69 here.

## 6. Relation to existing work

The underlying questions about memory and time have a history. [Vieira and Budroni](https://arxiv.org/abs/2104.02467) studied memory for deterministic measurement sequences. [Budroni, Vitagliano and Woods](https://arxiv.org/abs/2005.04241) studied temporal correlations and ticking clocks. [Generalized quantum signal processing](https://arxiv.org/abs/2308.01501) provides the background to the externally scheduled qubit devices. The question here combines an unknown repeated phase, a timed finish and the terminal harmonic. We make no priority claim. The scans are from [Minnella and colleagues](https://doi.org/10.1038/s41565-026-02254-6) and [Bao and colleagues](https://doi.org/10.1038/s41467-024-53140-5).

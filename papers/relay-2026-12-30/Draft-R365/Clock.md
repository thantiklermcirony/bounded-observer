# Counting the clock in a fresh challenge

**R365 · Exact finite construction and cost for one specified cut · Written proof**

[Reproduce](reader365.py) · [Output](reader365.txt) · [Earlier finite clock](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Draft-R362/Clock.md)

A trial asks whether a newly generated bit on the right predicts a change on the left. A clock can run all 32 trials without a mid-run reset, an external random generator or an externally timed gate sequence. The clock itself has a calculable cost across the boundary. One perfect score cannot identify the route by which the new bit got across.

## 1. The tested source and retained histories

Use bits $L,r,s$ and address $i=4L+2r+s$. The R364 word A, $00112233$, is the visible label $2L+r$. The hidden bit $s$ is never measured. Let $S$ increment $i$ modulo eight. The target identity is

$$
S^2|L,b,s\rangle=|L\oplus b,1-b,s\rangle.
$$

Take the physical cut to be the left source qubit versus everything else. In particular the right holds the clock, all records and the score. A read of $L$ into this reader crosses the cut. This placement makes the readout cost explicit. It does not describe two laboratories with separate isolated notebooks.

Start with an arbitrary source state uncorrelated with a ready apparatus. A read copies a bit in the computational basis by controlled XOR into an initially zero cell. It preserves superpositions of the joint system. A complete run uses the following ordered links.

| Part | Gates in chronological order | Links |
|---|---|---:|
| Initial boundary | Copy $r_0$ and then $L_0$ | 2 |
| Trial $k=1,\ldots,32$ | Hadamard on $r$, copy its new value into both $b_k,z_k$ in one controlled double flip, apply $S$, apply $S$, copy $r_k$, copy $L_k$ | 192 |
| Terminal scoring | For each $k$, add $L_{k-1}\oplus L_k\oplus z_k$ modulo 33 to a counter initially zero | 32 |

Subscripts on $L,r$ denote stored readings. Each pair of boundary reads commutes and gives the joint sharp $Z$ measurement. No gate intervenes between the two ticks. The display cell $b_k$ has no other gate. Its duplicate $z_k$ is used only for scoring after acquisition. The score counts all misses exactly, including a possible 32. Acceptance is any prescribed subset of counter values.

Condition on any past recorded branch. Both visible source bits are sharp, even for a rival source, since the right bit was recorded again at the boundary. The next Hadamard therefore makes the new outcome conditionally fair, independently of the hidden state. The second copy of this outcome adds no new dephasing. Different histories have orthogonal records, so terminal diagonal record probabilities equal the sequential measurement probabilities. The target has no misses on any branch. This works for mixed inputs by linearity. Without the new right boundary read, a rival could leave the next Hadamard acting on a superposition with biased output.

This description concerns the logical forward computation and its terminal records. An external measurement of the display during propagation could disturb the clock. The Hamiltonian below also contains reverse links.

## 2. What physical autonomy costs

Set $\hbar=1$. Write $G_j$ for the specified gates, $N=226$, and $w_j=\sqrt{j(N+1-j)}$. A single right-hand clock with positions $0,\ldots,N$ starts at zero. Use the time-independent Hamiltonian

$$
H=\omega\sum_{j=1}^{N} w_j
\left(|j\rangle\langle j-1|\otimes G_j+
|j-1\rangle\langle j|\otimes G_j^\dagger\right),
\qquad \omega>0.
$$

Conjugating the bare chain by the clock-diagonal prefixes $G_j\cdots G_1$ gives $H$. The bare chain is the restriction of $\omega\sum_{a=1}^N X_a$ to permutation-symmetric states, in the basis of Hamming weights. Counting flips between adjacent weights gives $w_j$. Thus $`\|H\|=N\omega`$, and the probability of arriving at the last position at time $t$ is $\sin^{2N}(\omega t)$. At

$$
T=\pi/(2\omega)
$$

the entire state is at the endpoint with the desired computation and a common phase $(-i)^N$. No random completion event is selected. At $2T$ the evolution has undone the computation up to phase. The initial alignment, observation window and final extraction of a durable record remain physical requirements. The ideal endpoint includes a readable score register, with no model of a subsequent laboratory display or environment.

For the cut above, define the instantaneous interaction strength by distance to local generators,

```math
\chi(H)=\inf_{A=A^\dagger,B=B^\dagger}
\|H-A\otimes I-I\otimes B\|_{\rm op}.
```

**For this particular machine the exact action is $T\chi(H)=\frac{\pi}{2}\sqrt{12882}\simeq178.284$.**

To prove this, let $u=2r+s$, let $R_4$ increment $u$ modulo four and write $P_3=|3\rangle\langle3|$. Each tick and each left read split as

$$
S=I_L\otimes R_4(I-P_3)+X_L\otimes |0\rangle\langle3|,
\qquad
C_{L\to a}=I_L\otimes\Pi_+^{a}+Z_L\otimes\Pi_-^{a},
\quad\Pi_\pm^a=(I\pm X_a)/2.
$$

Subtract the terms with $I_L$, together with all wholly right-hand links. The remaining weighted edges are left reads at $2+6k$ for $0\le k\le32$, and ticks at $5+6k,6+6k$ for $0\le k<32$. A left read is isolated from every other remaining link by at least one intervening right-hand gate. The two consecutive tick residuals use orthogonal subspaces at their common clock position, since the first arrives at $u=0$ and the second departs from $u=3$. All residuals therefore act on disjoint supports. Each Hermitian edge has norm $\omega w_j$, giving the maximum of these norms as an upper bound.

For the lower bound, compress the operator between clock positions $j-1$ and $j$ and normalized right states with $u=3$ at input and $u=0$ at output for a tick. For a left read use the same target state $|-\rangle$ on both sides. The compressed left matrix is $\omega w_j X_L$ or $\omega w_j Z_L$. Any local subtraction contributes only a scalar matrix, since the clock positions are orthogonal. The distance of either Pauli matrix to every complex scalar multiple of the identity is at least one. Compression cannot increase norm. This proves equality. The heaviest crossing links are 113 and 114.

For comparison, with independently supplied sequential timing, each tick is a controlled left flip followed by a right permutation. Each left read is another controlled flip. A controlled flip is generated by $\pi P\otimes(I-X)/2$, whose nonlocal part has norm $\pi/4$ after centering the control projection $P$. Thus an available sequential budget is $97\pi/4$, or $65\pi/4$ if each pair of ticks can be replaced by one controlled flip and a local right flip. The latter replacement preserves the target boundary map only. Neither budget accounts for building the autonomous clock. The exact autonomous value belongs to this Hamiltonian and cut. It is no lower bound for every possible implementation. The model assumes programmable weighted links and multi-register gates, with no spatial nearest-neighbour fabrication claim.

## 3. Memory, clean states and reversible compression

There are 66 boundary bits, 32 inert challenges and 32 work copies. Together with the counter and clock this requires an apparatus of dimension $2^{130}\cdot33\cdot227$. Its pure ready state has entropy deficit $130+\log_2(33\cdot227)$ bits relative to uniform on that space. This is an initial resource count. No heat production follows without a physical memory model and a reset cycle.

A less demanding terminal reader may use the challenge bits themselves as controls during scoring and omit the 32 work copies, leaving 98 record bits. Each challenge remains unchanged in the recorded basis. The 98 bits suffice for all transcripts. They are also necessary for perfectly distinguishable full transcripts in the unrestricted test. For example, a fixed rival can have

$$
U^2=V=H_2\otimes H_2\otimes I_s,\qquad U=(I+V)/2+i(I-V)/2,
$$

where $H_2$ is the Hadamard. Every pair of new visible values has conditional probability $1/4$ and every challenge has probability $1/2$. With four equally likely initial labels all $2^{98}$ strings occur uniformly. This rival passes all 32 challenges with probability $2^{-32}$. Counting distinguishable strings does not require treating the unmeasured pure superposition as a classical mixed state.

On the target, every subsequent boundary is fixed by the two initial bits and the 32 challenges. These $2^{34}$ transcript possibilities are all attained if all initial labels are allowed. A lossless reversible change of basis, applied in decreasing $k$, replaces the later records by

$$
L_k\gets L_k\oplus L_{k-1}\oplus z_k,\qquad
r_k\gets r_k\oplus1\oplus z_k.
$$

Each update is one right-hand controlled XOR link. The resulting 64 cells are clean on the target. They retain the residuals of incorrect histories on rivals. The strict display version keeps 66 record bits occupied in this encoding, including duplicate challenges. Allowing a final use of the display as a control clears $z_k$ by $z_k\gets z_k\oplus b_k$, leaving 34. Equivalently the smaller reader uses $b_k$ in the residual transform from the beginning. No failed records are discarded.

These are optional terminal transformations. Appending 64 or 96 links to the strict machine changes $N$ to 290 or 322. Reweighting the whole chain for perfect transfer changes its action to $(\pi/2)\sqrt{21170}$ or $(\pi/2)\sqrt{26082}$ respectively. Restoring clean cells on ideal histories does not refund the space needed for arbitrary histories during acquisition.

## 4. A counterfeit that passes every trial

Suppose a timing controller learns each freshly generated challenge and passes it to a left actuator. Replace both source ticks by a right flip of $r$ and a left flip conditional on the leaked bit. Leave $s$ alone. Every ideal recorded history is reproduced. The source can appear to use only local pulses if the challenge-dependent actuator is left outside the account. In a closed coherent implementation the controlled left flip is itself a crossing operation. Preprogrammed timing independent of the challenge does not supply this information. Certification of a designated source route requires an independent isolation argument.

[The check](reader365.py) counts branches by exact recursion, tests the leakage replica, the reversible coding, every counter value, the symmetric-chain weights and support separation, and recomputes all three actions. It does not simulate an exponentially large matrix or report experimental data.

The chain and history construction use standard techniques from [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131) and [Bausch and Crosson](https://arxiv.org/abs/1609.08571). The specific cut calculation uses the right-address sectors of the A shift and the order of the two boundary reads.

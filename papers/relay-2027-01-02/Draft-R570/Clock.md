# An internal clock that fits, and a limit on what the weight can tell us

**R570 · Conditional construction and countermodels**  
[Clean memory](Site.md) · [Band access](GateBands.md) · [Logical control](Control.md) · [Resource account](Table.md) · [Finite test](control.py) · [Output](control.txt)

## 1. Paying for a clock and two records

Start at the unmarked open midpoint on the baseline path. Use eight fixed disjoint bands as in GateBands, with $N_j\ge c_j q^2$ with high probability. By that note, the mean in each band has the required hand gap, small cross term and repeated diagonal entries. Each compression is still number-preserving Gaussian. The lower construction of [Site §3](Site.md) needs only these facts, without the lower fluctuation condition of the converse.

Use a fixed lower bound on $N_j$ in both the allowed sector condition and the dimension formula, with constants decreased if necessary. At $K=\lceil\log_2 q\rceil$ each band supplies $8\log_2 q-4\log_2 K-O(1)$ logical zero qubits or more. The eight zero projectors commute because they act on disjoint sets of modes and preserve number. The sum of the individual failure probabilities bounds joint failure regardless of correlations. Consequently **one input** contains at least

$$
 64\log_2 q-32\log_2\log_2 q-O(1)
$$

logical zero qubits in the band algebra, with vanishing error. The proof identifies the zero slices without a prior measurement of the sector labels. This is a lower bound under greater access than the single collective reader.

Use the compressed program in [Table](Table.md) in the high-probability, uniform-in-input version. Keep the program as a fixed classical choice of couplings. Count the old pair's transferred state, a fresh decoded label and all clean work qubits, at most $4\log_2 q+O(\log\log q)$. The program can be padded to $T=O(qD\log q)$ logical elementary steps with $D=q^{47.5}$, treating a reversible address bit operation and each controlled trip as in Table. A $T+1$ position clock takes at most $48.5\log_2 q+O(\log\log q)$ qubits. Thus the initial clean supply covers **both** accounts with a strict asymptotic margin. Another $2\log_2 q+O(1)$ logical bits could carry a classical input label if loaded separately. The argument does not require the eight samples to be prepared separately.

The allowed logical couplings, the program, the input label, and a target pair with physical one-sided and conjugate trips remain resources. The proof does not derive a microscopic target pair by relabeling abstract logical states. In particular the count excludes the stored classical description of the Hamiltonian. It is a bound on live clean space. Compiling the logical steps into underlying control pulses can lengthen the circuit and require a larger timing index. We give a direct time-independent logical construction to state exactly what is sufficient.

## 2. A fixed generator and a relational description

Let $G_t$ be the unitary step from $t$ to $t+1$, acting on the work and target registers. Delay all final measurements until the output. Define $V_0=I$, $V_{t+1}=G_tV_t$. On the clock and work space take

$$
 H_{\rm run}=\sum_{t=0}^{T-1}\frac{\sqrt{(t+1)(T-t)}}{T}
  (|t+1\rangle\langle t|\otimes G_t+\mathrm{adjoint}).
$$

Use the direct sum over all accepted sectors and identity evolution on unused sectors. The work gates are the same on each logical copy. In that sector conjugating the bare weighted path by $Z=\sum_t |t\rangle\langle t|\otimes V_t$ gives exactly $H_{\rm run}$. The bare path is the restriction of $T^{-1}\sum_{j=1}^T X_j$ to the symmetric subspace of $T$ abstract spins, in the basis of occupation counts. In particular its norm is one. Time $\pi T/2$ transfers the start to the finish up to phase $(-i)^T$, executing $V_T$. The spins in this proof are a way of evaluating the matrix. The clock only uses $T+1$ levels.

The counter and the work can thus begin in the existing site. Their single initial state error survives unitary evolution without amplification. Running a perturbed Hamiltonian for this long costs at most $`(\pi T/2)\|\delta H\|_{\rm op}`$ extra vector error by Duhamel's formula. The norm bound alone supplies no stability against fixed control errors.

There is also a stationary version. Conjugate the positive path Laplacian $\sum_t (|t+1\rangle-|t\rangle)(\langle t+1|-\langle t|)$ tensored with identity by $Z$. Its kernel consists exactly of the histories

$$
 (T+1)^{-1/2}\sum_{t=0}^T |t\rangle\otimes V_t|\psi\rangle.
$$

Successive conditional records obey the circuit without referring to the rate of an external clock. This version requires a history-state preparation. Conditioning on the last reading alone has probability $1/(T+1)$ unless idle padding or another readout is provided. A uniform stationary history and a timed transfer are different protocols. See the [circuit history construction](https://arxiv.org/abs/quant-ph/0405098) and [perfect transfer spin networks](https://arxiv.org/abs/quant-ph/0309131).

## 3. A precise ambiguity for the starting law

For any complex polynomial $f$,

$$
 \langle0| f(H_{\rm run})|0\rangle
   =\langle0| f(H_{\rm bare})|0\rangle I,\qquad
 \langle T| f(H_{\rm run})|0\rangle
   =\langle T| f(H_{\rm bare})|0\rangle V_T .
$$

This is a statement about blocks, valid also for exponentials by finite-dimensional approximation. All programs have the **same** full trace for every such function, and the same return moments. Even the entire sequence of returns from the initial clock position cannot distinguish a program that records a bit from one that does nothing. The transfer $e^{-H_{\rm run}}$ is positive. Both ordinary and once-shifted reflection matrices of return moments are Gram matrices. Positivity has not resolved the ambiguity. A coherent endpoint comparison with a fixed work basis does distinguish the two programs. Changes of basis at intermediate times cancel in the endpoint product when both end frames are held fixed.

**Inside the original representation.** An exact version of the obstruction uses the invariant modes in [Site](Site.md). Let $P$ project onto their original full-lower and empty-upper pattern on both sites. The original transfer $\mathcal F$ commutes with $P$ and the boundary $\xi$ lies in its range. For any bounded self-adjoint $K$ on its complement put

$$
 \mathcal F_K = P\mathcal F P \ \oplus\ e^{-K}
$$

in that decomposition. Then $\langle\xi|\mathcal F_K^L|\xi\rangle$ is the **same unmarked open determinant for every length and tuple**, including its normalization. Every operator preserving the original pattern between insertions gives the same correlations. Even imposing the total particle number causes no difficulty if $K$ preserves it.

A single local hand swap on an invariant-line spin at A can change the pattern without changing the total number. The resulting orthogonal sector carries exactly the same state on the orbitals in the bands. In that sector choose $K$ to perform a logical program on a clock and data in those bands, or choose zero. For the counterexample a single data bit flipped versus left fixed is sufficient. Neither choice needs a new target register. For the larger reference program the target and its specified couplings must also be present. The marked intervention can distinguish these dynamics although no original scalar open weight can. Other probes such as a full ring trace can detect an unrestricted change of the complementary spectrum. Conjugate program Hamiltonians on identical complementary sectors even preserve that spectrum.

These extensions do not generally preserve the original one-particle Gaussian form, its locality or a specified gate budget. Within the fixed free transfer the line is decoupled and cannot implement the conditional program. The counterexample concerns what follows from the scalar data and positivity, with no permission to infer an interaction in the original free transfer. It locates an explicit additional test. Change one invariant spin, wait or condition on an internal clock reading and compare a second record. A proposed derivation based only on the unmarked return must explain why competing responses are excluded.

## 4. What is still missing

The size bound pays for the logical timing index and writable records. The fixed generator includes the transitions and their coefficients as inputs. It is generally many-body and highly structured. A microscopic, local mechanism producing these couplings, stability for the required duration, a physical preparation of the midpoint, and restoration of the old and outgoing records without an external entropy sink have not been obtained. Enforcing a chosen clock equation or external reset as an axiom would change the problem. The decisive question is which marked operations and interactions the physical theory itself selects.

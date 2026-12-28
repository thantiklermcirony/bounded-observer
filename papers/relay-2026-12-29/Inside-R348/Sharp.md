# The last comparison an observer needs

**Daniel John Murray · Bounded Observer · R348 · Research draft · 28 December 2026**

## 1. A test that knows when it is finished

Suppose two machines pass every experiment you can perform for ten steps. At the eleventh step one answers yes with certainty. The other answers no with certainty. How could anyone know when enough steps were really enough?

For a particular class of experiments, the data themselves give a stopping rule. It concerns the complete coherent record of the responses. Some parts of this record require measuring interference between possible histories. A sequence of individual yes or no answers is insufficient.

**Theorem.** Consider a finite hidden memory and a signal. The same joint unitary acts at every call. The memory starts independently of the tester in a positive definite state. No other channel connects the calls. Write $r_n$ for the rank of the complete record after $n$ calls, starting with $r_0=1$. Let $m$ be the first index with $r_m=r_{m+1}$. Then

$$
\text{data through the first equality, at depth } m+1,\text{ determine all future records.}
$$

Every other machine obeying the same hypotheses and agreeing to this depth gives exactly the same probabilities in all later signal experiments, even with feedback. No upper bound on the hidden size is required as input. For every $m$ a pair exists for which one fewer call is insufficient.

The preliminary R347 proof used $2m+1$ calls. The improvement is to compare how an operation can be added at either end of a history. Only one extra signal index is needed in the reconstruction. The instrument itself supplies the information needed to relate the two ends.

**Limits.** A call count is a depth per experiment. Exact tomography can require many preparations. A tiny missed eigenvalue can spoil the forecast. The theorem concerns outcomes at this opening into the system. An observer can predict everything available there while still knowing only part of the machinery.

## 2. Read the two ends of a record

Let $s$ and $d$ be the signal and memory dimensions. The signal matrix entries of the joint unitary $U$ are memory matrices $A_{yx}$. Use a letter $a=(y,x)$ for one output and input pair. In chronological order write $K_{wa}=A_a K_w$, with $K_\emptyset=I$. Let $\rho$ be the initial memory state.

The available table of complex overlaps is

$$
G_n(v,w)=\mathrm{tr}(\rho K_v^\dagger K_w),\qquad |v|=|w|=n.
$$

It is the transpose of the density matrix of the stored outputs and untouched partners of $n$ fresh maximally entangled pairs, multiplied by $s^n$. Expanding each use of $U$ in signal matrix units shows that the outcome probabilities of any coherent or adaptive tester are contractions of these tables. Lower depths follow from the last one by summing over common final outputs for a fixed input.

Let $H_n$ be the span of all length-$`n`$ products with inner product $\langle X,Y\rangle_\rho=\mathrm{tr}(\rho X^\dagger Y)$. This is positive definite because the initial state has full support. Factor $G_n$ into vectors having the specified inner products. Their span gives coordinates on $H_n$ and $\dim H_n=r_n$.

Appending and prepending have different actions. The tables through depth $m+1$ specify both by their values on spanning vectors.

$$
L_a K_w=K_{wa}=A_a K_w,\qquad R_a K_w=K_{aw}=K_w A_a .
$$

Both maps take $H_m$ into $H_{m+1}$. Every dependency among the input vectors is an actual matrix identity. Multiplying that identity on either side preserves it. Hence both actions are determined by the data, regardless of which Gram factorization is used. Only exact overlaps within a common length are needed. No relative phase between vectors taken from different lengths is measured.

## 3. Keep one signal index

Assemble $L=[L_{yx}]$ from the appended letters. This linear map takes signal times $H_m$ to signal times $H_{m+1}$. It acts on a column of memory matrices by multiplication on the left by $U$. In the sum of the weighted inner products on its components, $L$ is an isometry because $U^\dagger U=I$.

This argument works at all lengths. Thus $r_{n+1}\ge r_n$. The ranks begin at one and cannot exceed $d^2$, so an equality occurs by $m\le d^2-1$. At an equality $L$ is onto. Its adjoint on the two record spaces is exactly multiplication on the left by $U^\dagger$.

**The construction.** Fix a signal basis vector $e_0$. Start with the column $z=U^m(e_0\otimes I)$. This can be computed from the record alone. Starting with the empty word, use the appended-letter blocks at lengths zero through $m-1$ successively. Each entry of $z$ belongs to $H_m$. For each possible earlier letter set

$$
T_a=L^\dagger (I_s\otimes R_a).
$$

Starting at $x_\emptyset=z$, read a requested word from last letter to first, defining $x_{aw}=T_a x_w$. The resulting column is

$$
x_w=U^{m-|w|}(e_0\otimes K_w).
$$

Indeed componentwise right multiplication by $A_a$ changes $K_w$ to $K_w A_a$ and commutes with all left multiplication. The application of $L^\dagger$ then removes one left power. The formula holds even for negative powers.

For two words of the same length, their common left power cancels in the inner product. Therefore $\langle x_v,x_w\rangle=G_{|w|}(v,w)$ for arbitrary lengths. This proves the sufficiency assertion in at most $s r_m$ coordinates. The recursion is a computational representation. Individual $T_a$ need not be physical gates.

Equality also persists. The whole space at the next length is $U$ applied to signal times $H_m$. Prepending every possible letter to its entries amounts to right multiplication, which commutes with $U$. Thus signal times $H_{m+2}$ is $U$ applied to signal times $H_{m+1}$. Iterate.

## 4. Why one fewer call can fail completely

Take $m$ hidden bits initially uniform on all $2^m$ configurations. At each step the leading hidden bit controls a phase flip on the incoming two-state signal. Move that bit to the end. In machine A keep it intact. In machine B invert it as it moves to the end. Both updates are permutations. Each machine applies one fixed unitary at every call and starts in a full-rank state.

**Through use $m$.** Both machines supply the same uniformly random list of independent signs. For every tester the whole process is identical up to this point. For fresh balanced probes the conditional states for distinct sign strings are orthogonal. The same is true of the maximally entangled probe records, since identity and the phase flip have orthogonal vectorizations. The rank at every $n\le m$ is $2^n$.

**At use $m+1$.** The last sign repeats the first in machine A and is its opposite in machine B. The first $m$ signs still identify the entire configuration. The rank stays at $2^m$ for both. This is the first equality. Retain the first and last balanced probes and read each in the phase basis. Their sign product has expectation $+1$ in one machine and $-1$ in the other. One ideal run separates the two.

The construction proves necessity in the worst case for every positive $m$. For $m=0$, a one-dimensional memory and two different signal unitaries, identity and a phase flip, suffice. No information is available before a first call.

**A subtle coincidence.** The first equality locates the depth where all future forecasts become fixed. The ranks alone never tell us which of the two answers to give. The actual complex entries at that depth do the work. An equality observed in a lossy summary or guessed by deleting small eigenvalues carries no such guarantee.

The exact integer and fractional check in last.py enumerates the two reversible transports for one through ten hidden bits. It also tests path coherences by their sign characters. The proof for all sizes rests on the uniform distribution argument.

## 5. What was tested and what remains

**Reconstruction.** We reused the nine generated devices of R347 and changed the information available to the learner. It could ask only for blocks of the equal-length Gram tables up to the first equality. No matrix of the hidden system, reference transition or dimension was supplied.

At each depth a basis of products suffices. Extend each current basis word by every possible last letter. Their Gram gives the next rank and the next basis. At equality take the overlaps with the same basis words extended by every possible first letter. This identifies the right actions in the very same coordinates. The two constructions in Section 3 then require no further measurements.

For the five-position example, the ranks were $1,2,3,4,5,5$. We used data through five calls, down from nine. The calculation reproduced the complete output state of a coherent tester after 45 calls. Across all examples it reproduced 3,888 selected entries at later lengths and 36 tester states within absolute tolerance $10^{-7}$. These are numerical checks of a proof with exact premises.

**What fails.** Without full support, right multiplication need not descend to the record coordinates. A hidden register initially concentrated at one position can apply the identity for as long as desired before the first phase flip. Early ranks can all equal one. The R347 near-singular example also shows that full support alone gives no finite-precision guarantee. A component of weight one in a million can be missed by a rank threshold and the resulting prediction can be almost maximally wrong.

**The wider question.** The proof above presumes a boundary between a signal and its memory. The companion paper Returns.md starts one step earlier, with a reversible tick and labelled actions on the whole system. A finite stopping statement for those returns follows directly from the programme's founding law in Return.lean. It concerns complex comparisons made at equal durations. The present signal theorem and the classification of what different durations can reveal are paper proofs. The two models have different access assumptions.

The calculations stand or fall with those assumptions. A physical explanation of where the signals, resources and reliable preparations come from still has to be supplied.

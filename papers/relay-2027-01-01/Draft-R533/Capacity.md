# What makes room for an independent question?

**Bounded Observer R533 · Finite quantum argument for review**  
[Deterministic checks](capacity.py)

A source may be entangled with the very memory whose response it is about to test. How many independent questions can it still send using a reversible machine and a finite supply of blank storage?

The answer depends on what crosses the interface. An exact classical bit available as a quantum register requires a second degree of freedom somewhere to carry its correlation. Resetting the source can move that cost into the environment. The timing also matters. **Even when the total space and every budget from the start look sufficient, a later interval can make independence impossible.** We give an exact test for every interval and a sharp error formula for a fixed output format.

## 1. Which independence?

Let $H$ be a source input of dimension $d$, with arbitrary prior state $\rho_{HB}$ jointly with the complete response memory $B$. The source acts on $H$ and initially pure, isolated blank slots. It receives no feedback. All its operations together are an isometry $V:H\to Q\otimes R$, where $Q$ holds the accessible question history and $R$ contains everything else on the source side, including any exported environment. Nothing is deleted from this description. Initially blank slots are a resource. If an extra register is allowed arbitrary prior correlations, include it in $H$ instead.

Take $M$ distinct histories with positive probabilities $\pi_x$. In a specified orthonormal question basis write $V=\sum_x|x\rangle A_x$.

* **Only basis answers accessible.** Requiring that reading $Q$ in this basis give the stated law independently of $B$ for every input is equivalent to $A_x^\dagger A_x=\pi_x I_d$. Necessity follows by testing every pure input. Sufficiency follows by partial trace. Each $A_x$ has rank $d$. The orthogonal outcome sectors therefore need at least $Md$ dimensions in total. Taking $A_x=\sqrt{\pi_x}I_d$ attains this, with a coherent superposition in the question register.
* **An emitted classical register.** Require the state of $QB$ itself to equal $\sum_x\pi_x |x\rangle\langle x|\otimes\rho_B$ before the response, for every prior. Now $A_y^\dagger A_x=\delta_{xy}\pi_x I_d$ by equating all matrix entries on every input. These isometries after rescaling have orthogonal ranges, so $\dim R\ge Md$ and $\dim(Q\otimes R)\ge M^2d$. Equality uses $\sum_x\sqrt{\pi_x}|x\rangle_Q|x\rangle_{R_1}$ and moves $H$ intact to $R_2$. For independent questions one can do this a digit at a time.

Thus exact production of even one nontrivial history law fails in a closed space already occupied by a completely unrestricted input of the same dimension, if orthogonal output sectors must be retained. The first cost applies to a prescribed basis interface. The second applies when every joint measurement on the output and prior memory must give the statistics of the specified classical mixture. This is stronger than requiring independence of ordinary answer probabilities. A product of coherent question states can supply independent basis answers with less space.

This distinction matters over time. The two-qubit state $\tfrac12\sum_{a,b=0}^1(-1)^{ab}|a,b\rangle$ gives independent bits in the prescribed basis. Reading the first qubit in the plus/minus basis predicts the second bit perfectly. An emitted product of independent classical registers rules out this route, including responses using earlier questions and $B$. Both contracts require protection of the remaining source from feedback and leaks.

**One simultaneous emission at finite tolerance.** If $\dim R=Kd$ with integer $1\le K\le M$, the smallest worst-case trace distance to the emitted classical target is the total probability outside its $K$ most likely histories. Indeed use a maximally entangled input with $B$. The actual $QB$ state has rank at most $Kd$, while the ideal state has each eigenvalue $\pi_x/d$ repeated $d$ times. In the ideal eigenbasis the diagonal entries of the actual support projection lie between zero and one and sum to at most $Kd$. Its ideal probability is therefore at most the sum of the $K$ largest $\pi_x$. Its actual probability is one. Retaining those histories alone with renormalized probabilities and the paired construction attains the error for every input. This version allows arbitrary full-support laws and imposes no intermediate timing constraint.

## 2. A reversible schedule with resets

Use the emitted classical register contract and count binary slots. The initial input has $a$ qubits, so $d=2^a$. In rounds $t=1,\ldots,L$ the source has the following fixed capacities.

| Symbol | Qubits at round $t$ |
| --- | --- |
| $q_t$ | Question register emitted and retained |
| $e_t$ | Exported permanently, inaccessible to the source and responders |
| $c_t$ | Internal memory carried forward, hidden at the final round |

Set $c_0=a$. A round takes its incoming $c_{t-1}$ wires plus $q_t+e_t+c_t-c_{t-1}$ reserved blank wires, a nonnegative integer, and applies a unitary with the specified outputs. A larger reversible operation on a known input subspace can equivalently be described by its isometry on that subspace. No access to future blanks is available before their assigned round. Blank wires reserved at launch can simply wait. A fully reset memory contributes no carried information across that cut. Its former contents must have gone somewhere in the model.

The target is a product of uniformly mixed question registers independent of $B$. It suffices to describe the emission before delivery. With no feedback the later source operations commute with any processing confined to $B$ and already emitted registers. A complete transcript here means the original question registers are available at that interface. No condition is placed on what responders do to their copies afterwards.

For the calculation add a node $0$ with $q_0=a,e_0=0$ representing a reference purifying the input. Put $c_{-1}=0$. These $q_0$ reference qubits are **not** extra questions.

**Exact interval test.** A reversible implementation exists if and only if for every $0\le s\le t\le L$,

$$
\boxed{\ \sum_{i=s}^t(q_i-e_i)\le c_{s-1}+c_t .\ }
$$

The same exact test holds for a product of independent biased bits with both probabilities positive. At the start one pays for keeping the old input distinct as well. For an internal interval, memory entering it can already carry halves of pairs created with earlier exports.

**Sharp error in a fixed format.** For uniform questions, let $D$ be the largest total excess on any collection of disjoint intervals separated by at least one unselected node. Sum the left minus right sides of the displayed test, allowing the empty collection. Write $Q$ for all emitted registers, $\Phi$ for their channel, and $\omega_Q=I_Q/\dim Q$. Then

```math
\boxed{\ \min_{\rm schedules\ of\ gates}\ \sup_{\rho_{HB}}
\frac12\|(\Phi\otimes{\rm id}_B)(\rho_{HB})-\omega_Q\otimes\rho_B\|_1
=1-2^{-D}.\ }
```

The supremum includes a purifying reference of size $a$. The wire counts and initial blank states are fixed during minimization. This error concerns a joint measurement that can access the whole interface. It need not be detectable from classical answer frequencies. A single missing qubit gives at least $1/2$ error in this sense.

## 3. Why the cut bound is necessary

Use a maximally entangled input on $H$ and $B$ and retain every export. The entire state is pure. Select any set of time nodes $`S\subseteq\{0,\ldots,L\}`$ and put $x_i=1$ for selected nodes and zero elsewhere, with $x_{L+1}=0$. At node zero the visible output is $B$. Other visible outputs are the question registers. Their joint state on the selected nodes has rank at most

$$
2^{\sum_{i\in S}e_i+\sum_{i=0}^L c_i|x_i-x_{i+1}|}.
$$

To see this, expand every internal wire crossing the selection boundary in its basis, including the terminal hidden memory if the last node was selected. For fixed basis indices the tensors on the two sides factor. The number of terms bounds Schmidt rank. Tracing out each export on the selected side multiplies the rank bound by at most its dimension, by expanding in an export basis.

For an exact product of full-support bits the required rank is $2^{\sum_{i\in S} q_i}$. Taking $S$ to be one interval proves necessity. For uniform bits the ideal selected state is maximally mixed. The projection onto the actual support then has probability one in the actual state and at most $2^{-D}$ in the ideal state for a maximizing $S$. This gives the trace-distance lower bound by a single event. Each subset splits into precisely the intervals used to define $D$.

## 4. Computing the deficit and attaining it

Start $b=0,D=0$ and process nodes $0,\ldots,L$ in order. At each node use

$$
w=b+q_t-e_t,\qquad
D\leftarrow D+\max(0,w-c_t),\qquad
b\leftarrow\max(-c_t,\min(c_t,w)).
$$

Indeed the best cut value through the preceding node as a function of whether the next node is selected has form $D+b x$. The update maximizes $D+w y-c_t|x-y|$ over $y=0,1$, where $y$ selects the current node. Evaluation at $x=0,1$ gives precisely these two updates. At the end the outside node has $x=0$, giving $D$.

Here is a wiring construction from the same computation. Plan the whole circuit before running it. Each question slot seeks one hidden slot to purify it. Each original input qubit also seeks a hidden slot to preserve its arbitrary state. Positive $b$ counts pending demands. Negative $b$ counts available hidden partners from earlier times. Cancel opposite demands and partners at each node and carry at most $c_t$ unmatched wires onwards. Discarding an unused partner in the **plan** means leaving its slot blank from the outset.

* Matching a question with a hidden slot uses a Bell pair $(|00\rangle+|11\rangle)/\sqrt2$. Create it at the earlier endpoint and carry the second half until its destination. If the hidden export comes first, one half is exported and the other waits to be sent as a question. At the same node create both halves locally. Use the square roots of the desired two probabilities for a biased bit.
* Matching an old input qubit with a hidden slot just routes its original wire there. Give these demands priority. At the end, the final memory can absorb all remaining positive $b$. Any unused positions stay blank.

When $w>c_t$, an excess $d_t=w-c_t$ has to be charged. If the number $h$ of still pending original input wires entering the node is at most $e_t+c_t$, there are enough old or current question demands to leave $d_t$ of them as fixed zero bits. An earlier unmatched question can be set to zero in the initial plan, freeing the wire that would have carried its partner. No entanglement is erased during a run.

If $h>e_t+c_t$, put $f=h-e_t-c_t$ old inputs directly into $f$ **current** question positions. These positions exist since $h\le c_{t-1}\le q_t+e_t+c_t$. All other incoming and current question demands at that step are assigned fixed zero. The old inputs fill the exports and carried memory. Each direct transfer consumes two unmatched demands, one original input and one question. Thus the charge is $2f$ plus the number of fixed questions, exactly $d_t$. The initial node simply supplies $a$ pending inputs. Whenever the incoming balance is negative there are no pending original inputs. Unused wire positions can be padded by zeros, so this plan requires only permutations and preparations of pairs from blank slots.

Across all steps let $r$ count direct transfers and $s$ fixed questions. The construction has $D=2r+s$. At $D=0$ it proves the exact assertion, including for biased independent bits. In the uniform case, average the output over the four Pauli operations on each of the $r$ transferred qubits and both bit flips (identity or flip) on each fixed question. The resulting state is precisely $\omega_Q\otimes\rho_B$ because averaging the Pauli operations replaces that qubit by $I/2$ and traces out its correlations, as direct expansion in its two basis states shows. This is a mathematical mixture, with no physical randomizer required. One term is the original output with weight $4^{-r}2^{-s}=2^{-D}$. By the triangle inequality the trace distance is at most $1-2^{-D}$ for every input. This proves attainment.

## 5. What the observer must pay for

**A timing failure.** Start empty and send one bit in each of two rounds, with no carried memory. Export two hidden slots in round one and none in round two. Both prefix counts pass. Round two alone violates its bound by one. The best worst-case error is $1/2$. Retaining one qubit between rounds repairs it by preparing the second pair early.

**Alternating sharp questions.** Begin with a known blank qubit $|0\rangle$ and no unknown input. Alternate Pauli $X,Z,X,Z,\ldots$ for $L\ge1$ steps. At each step coherently copy the sharp eigenvalue to a new question qubit by the isometry $v\mapsto\sum_b|b\rangle P_bv$ with the corresponding eigenprojections $P_b$. Each basis transcript has probability $2^{-L}$ because successive bases have squared overlaps $1/2$. Retain only the same one-qubit carrier as hidden memory and make no exports. Its final reduced state is $I/2$, since tracing the first answer gives $I/2$ and each subsequent unread projection preserves it. The joint question register therefore has just two equal nonzero eigenvalues by purity of the whole state. Its trace distance from the uniformly mixed register is exactly $1-2^{1-L}$. This attains the cut bound even though every prescribed basis answer has the desired law. Dephasing each answer in an external recorder would add hidden slots to the calculation.

**A repeated reset.** With $a$ old input qubits, no exports and terminal memory of $c$ qubits, the full interval requires $a+\sum_t q_t\le c$. Once this space is exhausted, resetting a visible dial alone cannot extend the run. Swapping a spent qubit into a fresh isolated slot is an export if the old slot is never used again. If all records and their effects can be coherently reversed, one can run the inverse circuit and reuse slots. There is then no retained transcript to which this bound applies. Postulating actual stochastic collapse or a free discard and replacement rule changes the resource model.

**Scale of earlier tests.** At sixteen bits, R530's three independent masks require 48 uniform setting bits per attempt. R532 Trial's $s,t,j$ with 64 equally likely masks require 38. For 534 attempts that is 20,292 visible bits plus at least that many hidden qubits for an exact independent classical transcript starting empty. R532 Protected instead asks for 3,213 independent binary decisions with probabilities one third and two thirds. Keeping that entire classical branch transcript exactly requires 3,213 visible and at least 3,213 hidden qubits in this model. These counts concern the full classical register under arbitrary joint measurements. Prescribed basis answers alone have the smaller cost in §1. This counts only the protected decisions. The independent replica preparations and the other equipment are still required. R530 counts storage across one delay. Here the entire transcript is retained at the specified interface.

The source is itself a finite quantum system. A positive history description alone does not specify separate registers, partial traces, trusted blank slots, timing of their availability or absence of feedback. These are physical inputs to this result. No heat, energy or duration follows from the number of wires.

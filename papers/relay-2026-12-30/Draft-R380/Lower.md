# How long can one binary question be fooled?

**Bounded Observer · R380 · finite-device lower bounds for review**

[Calculation](lower.py) · [Reproducible output](lower.txt)

A box can carry the same small clock throughout a trial. It reads a fixed instruction at each clock position. Without knowing the instructions, an observer faces a different problem from measuring an already calibrated box. The distinction gives a lower bound linear in the reservoir dimension, even for a tester with unrestricted coherent memory.

## Exact statements

A qubit port and a hidden reservoir interact by the same joint unitary at every call. The initial reservoir is maximally mixed, independent of the observer. Its dimension is at most $D$. No additional persistent state or fresh hidden randomness enters during a trial. The ideal gives independent uses of either dephasing in a known basis or replacement by $I/2$. A promise of $k$ exact calls means agreement through $k$ calls for **every** ordinary fixed-order intervention on **each** allowed device.

Write $H_k(D)$ for the first number of calls admitting one binary tester whose positive-answer probability differs from the ideal on every allowed device. The tester can retain quantum memory, adapt and privately randomize. It must compress its final report to one bit, with no postselection. The following bounds defeat even a test that counts differences of either sign.

| Target | Exact calls promised | Reservoir dimension used | Ideal process recovered by averaging fixed devices through | Lower bound |
|---|---:|---:|---:|---:|
| Either | 0 | $L$ | $L$ | $H_0(D)\ge D+1$ |
| Dephasing | 4 | $4L$ | $4+L$ | $H_4(D)\ge 5+\lfloor D/4\rfloor$ |
| Replacement | 4 | $16L$ | $4+L$ | $H_4(D)\ge 5+\lfloor D/16\rfloor$ |

Every positive integer $L$ works. The last two rows require $D\ge4$ and $D\ge16$, respectively. The floors use a capacity **bound**. For a specified exact dimension these constructions apply at the dimensions in column three, or at multiples by adding idle tracial factors. At the two minimal four-use dimensions this gives six as in R379. No general optimality claim follows.

### Why a mixture yields one fixed device

For an $n$-call device, feed halves of independent normalized Bell pairs, retaining the other halves and all outputs. The resulting joint state determines every tester probability linearly. Expanding each input and output in matrix units expresses any path probability as a contraction of this state with the tester's fixed operations. Summing paths and averaging private settings preserve linearity.

For each row we exhibit a finite distribution on **fixed** devices, independent of the tester, whose averaged state equals the independent target. Consequently, for any preselected binary tester, its ideal probability is a weighted average of the device probabilities. This alone precludes a common strict difference of one sign. To cover absolute separation, join two lists bracketing the ideal by a continuous path of allowed devices. The probability is continuous since it contracts finite products of matrix entries and their conjugates. Some one device on the path gives exactly the ideal answer. The entire list and the path parameter are fixed before that trial. The device may depend on the tester.

The averaging is a mathematical witness. It does not supply an extra random register to a device during the trial. The fixed unitary's list is unconstrained design information. A bound on description length or control precision would define another problem. Reporting the setting alongside the answer, repeating independently initialized trials, or calibrating to a known list also changes the comparison.

## 1. No initial promise

Use an $L$-state clock in $I_L/L$. At position $j$ apply $U_j$ to the port and advance the clock to $j+1$ modulo $L$. This is one joint unitary, a controlled unitary followed by a cyclic permutation. Conditional on any starting position, the first $L$ addresses are distinct. Average over lists whose entries were selected independently and uniformly from $`\{I,Z\}`$ for dephasing or $`\{I,X,Y,Z\}`$ for replacement. The first average removes off-diagonal elements. The second fixes $I$ and kills each traceless Pauli, so it replaces the port by $I/2$ even in a larger entangled experiment. By independence, for every starting position the averaged $L$-slot state is the required tensor product.

For dephasing interpolate entries by diagonal phases $\mathrm{diag}(1,e^{i\theta})$. For replacement join any two single-qubit unitaries by diagonalizing their relative unitary and continuously interpolating its eigenphases. Applying the interpolation entrywise supplies the required paths.

This particular average fails on call $L+1$. Prepare $|+\rangle$ and read $X$ on the first and last calls. The repeated address gives the same sign twice in each endpoint list, while independent uses give zero mean parity. This limits the construction. It does not rule out longer simulations by other mixtures.

## 2. Replacement with four exact initial calls

Attach a queue of four initially tracial qubits to the clock. Emit its front qubit after applying the current list entry, shift the queue, and append the input. This wiring is a permutation of the five qubits followed by a unitary on the emitted qubit, together with the clock update. The reservoir has dimension $16L$.

For a fixed starting position and any fixed list of unitaries, the first four emitted qubits are independent tracial states. In the Bell experiment the next $L$ emitted qubits are the first $L$ inputs in order, each rotated by the entry at its emission address. Those addresses are distinct. The last four inputs remain in the queue and their retained partners are tracial. Earlier appearances of an address on the first four outputs have no effect on their joint state, even when $L<4$. Averaging over the frozen Pauli lists therefore gives the full independent $4+L$-slot state. The interpolation of Section 1 preserves the four exact calls for every intermediate list.

The same proof gives $H_k(D)\ge k+1+\lfloor D/2^k\rfloor$ for replacement and any $k$ with $2^k\le D$. On the next call the displayed mixture has a repeated nonconstant Pauli character. Send $|+\rangle$ at calls $1$ and $1+L$ and read $X$ at calls $1+k$ and $1+k+L$. The two readings agree for every Pauli list.

## 3. Dephasing with four exact initial calls

Here four exact calls require only two extra reservoir qubits. A fixed sign list will hide differences between later histories. The two qubits must still distinguish every difference that the sign list misses.

### Five Pauli labels

Work over $\mathbb F_2$. Let $E$ be the four-dimensional space of even-weight vectors on five coordinates, with dot product modulo two. Put $p_i=e_i+e_{i+1}$ with indices cyclic modulo five, and let $M$ advance all indices by one. Any four consecutive $p_i$ are a basis. Their only relation among all five is that their sum is zero, as each vertex sees the coefficients of its two adjacent edges.

Give these labels the following two-qubit Pauli representatives, in order.

$$
 P_1=X\otimes I,\quad P_2=Z\otimes I,\quad
 P_3=X\otimes X,\quad P_4=I\otimes Z,\quad P_5=Z\otimes Y .
$$

Up to scalar phases, multiplication adds labels. Indeed the first four generate all two-qubit Paulis and their product gives the fifth up to phase. Two representatives anticommute exactly when the labels have dot product one, by checking the adjacent pairs and extending bilinearly. Only label zero has nonzero trace.

Define $R_i=(I+iP_i)/\sqrt 2$ and $W=R_4R_3R_2R_1$, using the imaginary unit in the numerator. Conjugation $R_i^\dagger P_v R_i$ leaves a commuting Pauli unchanged and adds label $p_i$ to an anticommuting one. The label map $v\mapsto v+(v\cdot p_i)p_i$ swaps coordinates $i,i+1$. Thus $W^\dagger P_v W$ has label $Mv$ by composing the four swaps. This constructs the needed rotation explicitly.

### A clock schedule that works at every length

Choose a list of $L$ labels $q_1,\ldots,q_L$ and a wrap rotation $W^m$.

* If $5\nmid L$, take $m=L$ and the first $L$ entries of the repeated five-cycle $p_1,\ldots,p_5,p_1,\ldots$.
* If $5\mid L$, take $m=L-4$. First write $p_1,p_2,p_3,p_4$, then restart at $p_1$ and write $m$ entries of the repeated five-cycle.

At address $j$ the computational port bit $x$ is left intact and controls the operation $`P_{q_j}^{\,x}`$ on the two reservoir qubits. Multiply the port amplitude by $z_j^x$, with $|z_j|=1$. After address $L$ apply $W^m$ to the two qubits, irrespective of $x$. Advance the clock on every call. All these instructions constitute one joint unitary on a reservoir of dimension $4L$.

Extend the labels by $q_{t+L}=M^m q_t$. For a start at address $s$ the effective Pauli labels of successive inputs are $q_s,q_{s+1},\ldots$. To see this, move all wrap rotations to the left of the ordered history product. A Pauli used after $a$ wraps becomes $W^{-am} P W^{am}$, with the indicated label. The remaining common final rotation cancels in history overlaps.

Every four successive extended labels form a basis. In the first schedule they simply follow the five-cycle. In the second schedule $L\ge5$. Windows crossing the restart at the inserted four entries are cyclic orders of $p_1,p_2,p_3,p_4$. At the outer boundary the first four labels of the next block are $M^m p_1,\ldots,M^m p_4$, exactly the continuation of the $m$ ordinary entries. The same verification applies in every transformed block. Finally $I+M^m$ is invertible on $E$. Since $m$ is nonzero modulo five, a fixed vector is constant on all five coordinates, and only the zero constant has even weight.

### All histories, including overlapping repeats

For binary histories $x,y$ of length $n$ put $d_t=x_t+y_t$ modulo two. For a fixed start $s$ the logical Choi entry is $2^{-n}$ times the normalized trace of the relative bath history, including its scalar phases. This follows by expanding the halves of Bell pairs in the computational basis. The trace vanishes unless

$$
                \sum_{t=1}^n d_t q_{s+t-1}=0.
$$

Diagonal entries are always $2^{-n}$. For the first four calls the basis property therefore gives exact dephasing for **every** phase list, including all interpolations.

Now take $n=L+4$ and average independently over $z_j=+1,-1$ once per list entry. A nonzero entry must have even total mismatch at each clock address. These parity constraints have rank $L$, since the first $L$ positions visit each address once. Their kernel has dimension four and is spanned by

$$
               e_t+e_{t+L},\qquad 1\le t\le4
$$

in the $n$-position space. These vectors have distinct leading positions, hence are independent even when repeats overlap. Their images under the bath-label sum are precisely

$$
                  (I+M^m) q_{s+t-1},\qquad 1\le t\le4 .
$$

These are a basis. The only mismatch surviving both tests is zero. Thus the average is independent dephasing through $L+4$ calls for every starting position, hence also for the initial tracial clock. Interpolating the signs continuously on the unit circle preserves the four exact calls.

**Retained failure.** Using only the unbroken five-cycle would give $M^L=I$ at multiples of five. At $L=5$ with no inserted block, histories $000000$ and $100001$ have identical bath products after removing their common final rotation and the repeated sign. Their normalized overlap is one for every starting phase. The extra four entries and adjusted wrap above repair this defect.

## 4. What was checked

Run `python -B lower.py` with NumPy. The script checks all starting positions for the two binary rank conditions up to $L=256$. It builds the physical two-qubit rotations and all the dephasing history matrices through $L+4$ for $L\le10$, checking every entry that survives the sign average. It reproduces the original failed five-cycle. For $L\le5$ it enumerates all frozen lists and all characters of the bare and queue constructions, and checks the queue permutation and complex phases on computational basis inputs for selected lists. The calculations are finite examples. The all-length statements above are paper proofs. No claim of empirical confirmation or priority is made.

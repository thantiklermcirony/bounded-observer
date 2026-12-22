[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Apparatus.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A reusable reader for all four competing steps

[The four steps](../Inside-Returns/Selection.md) · [Memory criterion](../../collection/Inside-Returns/MemoryLaw.lean) · [Circuit check](../../collection/Inside-Reuse/apparatus.py) · [Transcript](../../collection/Inside-Reuse/apparatus.txt)

**Reliable reading, action and reuse do not force the three return conditions.** One finite controller reads an external classical bit exactly, leaves it intact, uses the record to set a separate output, and returns its working registers to their initial states. It does this with the same operations and register sizes for all four competing steps. A second construction can even finish sensing before any inverse step is available. Both constructions count the inverse calls used to restore the device.

This is an existence result for a specified set of controls. It separates restoring the observer after reading a bit from the requirement that projecting **every** coherent stationary state of the underlying step onto the preparation space preserves stationarity. The [fastest repeat pulse](Principle.md) asks a stronger question by charging the energy spread of a repeated physical pulse and requiring optimality.

## 1. What enters the device

Use the common isometry $J:\mathbb C^2\to\mathbb C^5$ and the [aligned alternatives](../../collection/Inside-Returns/selection.py). Set

```math
s=(1,1)^\top/\sqrt2,\quad d=(1,-1)^\top/\sqrt2,\quad
\Pi=JJ^\dagger,\quad R=2\Pi-I,\quad
J^\dagger VJ=A=\tfrac14\begin{pmatrix}3&1\\1&3\end{pmatrix}.
```

The unknown step $V$ is one of the reference rotation, four-phase step, skew pair or aligned repeat involution. Each fixes $Js$ and sends $Jd$ to the **same** $\frac12 Jd+\frac{\sqrt3}{2}u$ with $u$ a common unit vector outside the port. The devices become distinguishable when used again. An interferometer comparing $V^2$ on $Jd$ with an idle arm gives the following probabilities.

| Step | Only condition violated | Excess $\Delta$ | Plus probability |
|---|---|---:|---:|
| Reference | None | 0 | $1/4$ |
| Four phases | Minimum active memory | $1/3$ | $1/3$ |
| Skew pair | Hermitian second return | $3/5$ | $2/5$ |
| Repeat | Stationary projection | $3$ | $1$ |

The variable being read is a classical exterior register $X$. Start the five-level register in $Js$. Load by swapping just $|1\rangle_X Js$ and $|0\rangle_X Jd$ while fixing the orthogonal complement. The exterior register is now zero in both cases. The actual probe entering the interferometer is $Js$ for bit zero and $Jd$ for bit one. During sensing the controller has no access to $X$, and tests only whether the five-level register lies in the common port. It never directly distinguishes the two port labels. The encoding and its inverse are supplied operations.

## 2. Three interfering paths

Prepare a uniform three-path label from a reference label $0$. Apply one of the following complete words coherently according to path, then invert the path preparation. Operators act right to left in the formula.

$$
V^2,\qquad VRV,\qquad V^\dagger RV.
$$

Call the resulting joint unitary $G$. Let $P=|0\rangle\langle0|\otimes\Pi$. The amplitude matrix to return to this whole subspace is

```math
\begin{aligned}
K&=(\langle0|\otimes J^\dagger)G(|0\rangle\otimes J)\\
&=\tfrac13\left[F_2+(2A^2-F_2)+(2A^\dagger A-I)\right]\\
&=\tfrac13(4A^2-I)=|s\rangle\langle s|,\qquad F_2=J^\dagger V^2J .
\end{aligned}
```

Thus the bit-zero input returns to $P$ with certainty. The bit-one input lies wholly outside $P$ with certainty. This uses actual second steps, including the differing $F_2$. The second path cancels their differences in the returning amplitude. The proof requires only the common Hermitian compression $A$ and unitary access. It works even for other completions of that compression.

Copy the result to a readable memory bit $M$ by $P\otimes I_M+(I-P)\otimes X_M$, where $X_M$ flips the bit. On either classical input the path and device now have precisely the state they had before this copy. Apply $G^\dagger$ and undo the load. The net action on the initialized work subspace is

$$
|x\rangle_X|0,Js\rangle|m\rangle_M
\longmapsto
|x\rangle_X|0,Js\rangle|m\oplus x\rangle_M .
$$

If the unknown step is replaced by identity, both inputs instead leave the memory unchanged. The load and unload alone transmit nothing to the record. As a further check, deleting all relative coherence among paths spoils the protocol. Even input zero then returns to the reference path with probability only $1/3$.

The controller is designed to read the bit despite uncertainty about $V$. Its output cannot identify which rival is installed. To identify the step, use the distinct experiment in the table. Merely preparing a fresh probe for each application would also miss the differences between the four full steps.

## 3. A version with forward calls only until the record exists

Suppose the sensing stage has controlled forward steps and the port sign $R$. The following eight equally weighted paths suffice for the four stated alternatives. Here each row lists the gates **in time order**, with idle slots allowed.

~~~text
VV
VVVV
VRVRVRV
VVRVRVRV
VVVRVVV
VVVRVRVRV
VVRVVRVV
VVRVRVRVRV
~~~

Prepare and invert the uniform path label as before. Every word fixes $Js$. To check the other input write $q(w)=\langle Jd|w|Jd\rangle$. All words preserve the complement of $Js$. Inserting $R=2\Pi-I$ then gives the scalar rule

$$
q(u R w)=2 q(u)q(w)-q(u w).
$$

For pure powers take the spectral moments from [Selection](../Inside-Returns/Selection.md). For each alternative these eight complex numbers sum to zero. The [script](../../collection/Inside-Reuse/apparatus.py) proves these sums by exact rational arithmetic on real and imaginary parts. Consequently $K=|s\rangle\langle s|$ again. The record is available after at most six forward calls. Uncomputing the work uses six inverse calls. Unlike the three-path result this construction uses the specified spectral promise.

**Six is sharp for this restricted forward experiment.** Allow arbitrary probabilities on words in $V,R$, with one path preparation and its inverse and a final test of $P$. For each word form the row

```math
q_*=(q_{\rm ref},q_{\rm four},\Re q_{\rm skew},\Im q_{\rm skew},q_{\rm repeat}).
```

The non-skew entries are real. Endpoint $R$ operations can be dropped in the return and adjacent pairs cancel. For at most five forward calls this leaves 32 words including identity. For each one the exact enumeration checks

```math
(10640,-2430,4573,-9786,1565)\cdot q_*\ \ge 4 .
```

No convex combination of these rows can vanish. The bound does not cover general adaptive controls, extra intermediate path mixing or access to inverse steps during sensing.

## 4. Use, storage and reuse

Initialize $M$ and a separate output latch $L$ to zero. After the read, the localized bit $M=x$ can be consulted independently of the interferometer. Use it to toggle $L$, then toggle $M$ from $L$. The accessible output is $L=x$, the original exterior bit is restored and $M=0$. The second toggle works because $L$ started blank. With an arbitrary old output $l$ and initial memory $m$ the same two toggles instead leave

$$
(M,L)=(l,l\oplus m\oplus x).
$$

Nothing was erased. A fresh output cell is needed per retained answer. If all $N$ arbitrary answers must remain independently readable after the targets leave, there must be at least $2^N$ distinguishable record states. The construction uses exactly $N$ output bits. When the old answers are no longer needed and the original inputs remain available, the overall inverse can clear the tape by undoing the actions. Thermal reinitialization after losing that side information is a separate [resource problem](../Inside-Cycles/Thermal.md).

The observer reuses the same five-level system, path register and one-bit working memory. With $p$ paths its working dimension is $10p$. Including one incoming bit and one action latch gives $40p$, or 120 and 320 respectively. The four-phase step does reach more internal directions, but the five physical levels are present in every comparison. Identical installed resources do not imply identical minimum active dimensions.

| Per bit, including work restoration | Three paths | Eight paths |
|---|---:|---:|
| Forward calls to $V$ | 3 | 6 |
| Inverse calls to $V^\dagger$ | 3 | 6 |
| Program steps under the convention below | 17 | 31 |

A controlled call on any chosen subset of paths counts once. In the three-path version the sensing sequence is preparation, $V$, conditional $R$, conditional $V$, conditional $V^\dagger$, inverse preparation. In the eight-path version use six controlled $V$ slots and five intervening controlled $R$ slots between preparation and its inverse. Add the reversed sensing sequence, two loads, one copy and two latch operations. These are logical gate counts. Synthesizing the path controls, the joint port test and the inverse step can be costly. Access to an unknown forward gate alone does not grant its inverse. No inverse specific to a particular rival is constructed from knowledge of its spectrum.

With exact classical inputs the retained answer is error-free under the model. If each step call or inverse differs by operator norm at most $\epsilon$ and all other gates are exact, a telescoping bound gives state-vector error at most $12N\epsilon$ for $N$ reads of either version. The probability of any wrong output on a fixed input string is then bounded by $\min(1,(12N\epsilon)^2)$. This assumes coherent unitary errors and supplies no protection against unmodelled memory loss or a missing phase reference.

## 5. A finite clock and an energy convention

For a finite run, take $N$ input and output pairs on a circular tape. Add one permutation advancing the tape by one cell after the program above. Write the resulting $h=18$ or $32$ gates as $G_j$ including that last permutation. A cyclic clock with $h$ orthogonal positions has joint step

$$
Y=\sum_{j=0}^{h-1}|j+1\bmod h\rangle\langle j|\otimes G_j .
$$

It is unitary. Starting at position zero, $h$ ticks execute the gates in order and restore the clock position. After $N$ rounds the tape has traversed one circuit and the output cells are occupied. Continuing from there would reuse old answers as incoming latches. The total dimension including tape and clock is $h(10p)4^N$. Reading at the prescribed tick or isolating a finished tape is an additional operation.

Use degenerate logical labels and assume the stated controls. At the level of a finite stroboscopic realization choose eigenphases of $Y$ in $(-\pi,\pi]$. Assigning energies $-\hbar\theta/\tau$ to these eigenspaces gives a static Hamiltonian with step $Y$ at spacing $\tau$ and norm at most $\pi\hbar/\tau$. Its total energy is conserved. This logarithm can be nonlocal and depends on the installed step. It neither implements arbitrary unknown gates for free nor establishes a microscopic common coupling. The [finite history clock](../Inside-Collisions/Clock.md) gives an alternative for a predetermined run with engineered gate-valued links. The explicit common resource comparison here is at the reversible circuit level.

[Run the circuit check](../../collection/Inside-Reuse/apparatus.py) with Python 3.12 and NumPy alongside the prior selection script. It applies the load, interferometer, copy, inverse, action and memory recovery as full unitaries. It checks all initialized-device columns including nonblank control bits, then reuses the same work space on all eight three-bit input strings and verifies every intermediate output. The [transcript](../../collection/Inside-Reuse/apparatus.txt) also checks the no-coupling control. The cyclic clock is an analytical construction. These checks provide a counterexample to deriving the three conditions from this kind of observer reuse alone.


# When a record can serve as its own clock

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written proof**

[Guide](README.md) · [Shared sign](../Draft-R400/Repeat.md) · [Width theorem](../Draft-R398/Copies.md) · [Calculations](prefix.py) · [Output](prefix.txt)

A receiver learns a hidden sign from a known first letter. With that sign it decodes each new letter and keeps the whole message so far. Anyone opening its memory at one of the allowed times must also be able to tell **how far the receiver has got**.

For a perfect reader, keeping the stage in the record costs less than one extra bit of initial order, however long the message. With errors allowed, an observer built with the least possible initial order has a surprising property. A part of its state still moves through perfectly distinguishable stages. That fact sets a minimum speed requirement on the machinery. The result concerns a finite observer and a supplied, read-only message.

## 1. What the observer must do

Take $n\ge0$ arbitrary payload signs $x_1,\ldots,x_n$. A fair hidden sign $k$ stays fixed. The source tape holds the signs

$$
y_0=k,\qquad y_i=k x_i\quad(1\le i\le n).
$$

The first entry is the response to a known positive pilot. The receiver can read $x_i=y_0y_i$. This is the classical sign relation in [R400](../Draft-R400/Repeat.md). We take the tape as given. We do not model the alternating transmissions that produced it. The guarantee below is for **every** tape, so no distribution over messages is needed.

At times $jT$, $T>0$, the required labels are

$$
a_0=\varnothing,\qquad a_1=(k),\qquad
a_{i+1}=(k,x_1,\ldots,x_i)\quad (1\le i\le n).
$$

There are $L=n+2$ possible inspection times. Across all tapes the labels form a binary tree with

$$
C=1+2+\cdots+2^{n+1}=2^L-1
$$

nodes. Reporting a label includes reporting its length. Each inspection is a possible **first** inspection, with no earlier intervention. The stage is never supplied to the readout.

A closed finite quantum observer of dimension $D$ starts in a state $\rho$ independent of the tape. In units $\hbar=1$ its evolution for tape $y$ is $U_y(t)=e^{-itH_y}$. The full law is the fixed Hamiltonian $\sum_y |y\rangle\langle y|\otimes H_y$. It leaves every classical tape unchanged. There is no external reset. The tape can control the dynamics but cannot be consulted separately by the final readout.

The observer contains $r\ge1$ disjoint reader factors and optional further memory, all charged in $D$. Reader $i$ uses a fixed local measurement with effects $E_{ia}\ge0$, $\sum_a E_{ia}=I$. All readers must report the required label simultaneously with probability at least $p$, for each tape and each inspection. This is a product measurement. Correlated preparations are allowed, including entanglement. An uncharged common random input to the readouts is excluded.

## 2. The joint minimum

Charge initial order in bits, relative to the completely mixed state. With $S$ the von Neumann entropy in bits, write

$$
J=\log_2D-S(\rho),\qquad
d_2(v\Vert u)=v\log_2(v/u)+(1-v)\log_2[(1-v)/(1-u)] .
$$

Use the continuous endpoint values in $v$. Minimize over finite observer dimensions, states, measurements and allowed Hamiltonians. For $C^{-r}\le p\le1$ the exact answer is

$$
\boxed{\displaystyle J_{\min}=d_2(p\Vert C^{-r}).} \tag{1}
$$

At or below chance $C^{-r}$, a completely mixed observer with equal-sized label spaces and zero Hamiltonian suffices.

At $p=1$ the minimum total cost is $r\log_2 C$ bits. The last record alone ranges over $2^{n+1}$ possibilities. The excess over its information content per reader is

$$
\log_2 C-(n+1)=\log_2(2-2^{-n-1})<1 .
$$

The short records need fewer places than the long ones. The stage is encoded by which set of places is occupied. This is an entropy and dimension comparison. A hardware design using a whole number of qubits may round up.

There is a second optimum. Suppose each term of each $H_y$ acts on at most $b$ reader factors, $1\le b\le r$. Terms can act on further memory as well. Set $m=\lceil r/b\rceil$. At the minimum (1), for **any** $p>C^{-r}$, every tape obeys

$$
\boxed{\displaystyle W_y T\ge2\pi m(1-1/L),\qquad
 W_y=\lambda_{\max}(H_y)-\lambda_{\min}(H_y).} \tag{2}
$$

Both bounds are attained together for every such $p$. The full controlled Hamiltonian can have the same width. The restriction on each term counts reader factors only. It places no limit on access to the tape.

## 3. Why there must be enough order

Let $\tau$ denote normalized trace on the space in question. The effect and trace weight for all readers giving label $a$ are

$$
E_a=\left(\bigotimes_{i=1}^r E_{ia}\right)\otimes I_{\rm other},
\qquad u_a=\tau(E_a)=\prod_i\tau_i(E_{ia}).
$$

Hölder's inequality gives

$$
\sum_a u_a^{1/r}\le\prod_i\left(\sum_a\tau_i(E_{ia})\right)^{1/r}=1 .
$$

Some $a$ therefore has $u_a\le C^{-r}$. Choose a tape and time that require this label. The evolved state $\sigma$ has the same entropy as $\rho$. Put $v=\mathrm{Tr}(\sigma E_a)\ge p$. The binary test for simultaneous success gives

$$
J\ge d_2(v\Vert u_a)\ge d_2(p\Vert C^{-r}).
$$

For the first inequality diagonalize $\sigma$ with eigenvalues $\lambda_s$ and let $e_s$ be the corresponding diagonal entries of $E_a$. Split each pair $(\lambda_s,1/D)$ into two pairs with factors $e_s$ and $1-e_s$. This preserves the relative entropy. Summing over $s$ in each outcome can only lower it by the log-sum inequality. The second inequality follows from monotonicity in each argument when $v\ge p\ge C^{-r}\ge u_a$. At $p=1$ one also gets $`D\ge C^r\mathrm{rank}\,\rho`$ since the successful effect must equal identity on the evolved support.

## 4. Equality forces a clock even with errors

Assume $J=d_2(p\Vert C^{-r})$ and $p>C^{-r}$. No $u_a$ can be smaller than $C^{-r}$, by strict monotonicity. Hence all equal $u=C^{-r}$ by Hölder. Each tape and time has $v=p$ and equality in the binary test.

In the split above the likelihood ratio $D\lambda_s$ must equal $p/u$ whenever $e_s>0$, and $(1-p)/(1-u)$ whenever $1-e_s>0$. For $p=1$ the second group has zero total state mass, giving the same conclusion. The ratios are distinct. Thus every $e_s$ is zero or one. Positivity of $E_a$ and $I-E_a$ forces all off-diagonal entries in this basis to vanish. Every $E_a$ is a projection, and the state at the corresponding inspection satisfies

$$
D\sigma=\frac{p}{u}E_a+\frac{1-p}{1-u}(I-E_a). \tag{3}
$$

In particular the eigenspace of **largest** eigenvalue is exactly the range of $E_a$. Each nonzero product projection forces its local factors to be projections too. Their largest eigenvalues must all be one, and any intermediate eigenvalue in one factor would survive in the product by choosing the largest in the others. Different labels of each local measurement are therefore orthogonal.

Fix a tape. Write $P=E_{\varnothing}$, $F=\sum_{j=1}^{L-1}E_{a_j}$ and $U=U_y(T)$. Conjugating the top eigenspace in (3) gives $U^j P U^{-j}=E_{a_j}$ for $`0\le j<L`$. Hence $U^jP=FU^jP$ for $`1\le j<L`$. Also $P H_y^s F=0$ for $`0\le s<m`$. In every product of $s$ terms some reader is untouched, and that reader's idle and later label spaces are orthogonal. These are precisely the two hypotheses of [R398, Copies, equations (1)–(2)](../Draft-R398/Copies.md). Its spectral width theorem gives (2).

There is a consequence for repeated readings at these times. With ordinary projective measurements that only project onto the reported reader subspaces, the all-correct subspace moves into the next all-correct subspace and its complement moves into the complement. The projection onto any tuple of answers preserves this distinction. Thus **either all readers are simultaneously correct at every tick or they never are**, with probabilities $p$ and $1-p$. Individual mistakes can change. Re-reading the same record cannot turn the joint successes into independent trials. This conclusion uses the specified measurement update.

## 5. One law attaining both bounds

Give each reader a $C$-state basis indexed by labels. Prepare a diagonal distribution with mass $p$ on the all-idle tuple and $(1-p)/(C^r-1)$ on each other tuple. Its deficit is (1). The readers need no entanglement. Their errors can be correlated.

Partition them into $m$ groups of at most $b$ readers. In a group of size $g$, for each tape, cycle the $L$ basis states $|a_j\rangle^{\otimes g}$ in order, returning the last to idle. Fix every other basis state. On this cycle let

$$
|f_\ell\rangle=L^{-1/2}\sum_{j=0}^{L-1}e^{2\pi i j\ell/L}|a_j\rangle^{\otimes g},
\qquad H_{y,g}=\sum_{\ell=0}^{L-1}\frac{2\pi\ell}{LT}|f_\ell\rangle\langle f_\ell|.
$$

The generator vanishes on the remaining states. At $T$ it implements the forward permutation. The sum of the disjoint group generators has width $2\pi m(1-1/L)/T$ since their extreme energies add. This holds for every tape with the same energy origin. Reading the label bases gives probability $p$ of joint success at each time. At $LT$ the whole observer returns to its initial state. The old message remains on the tape. The return does not preserve an additional permanent copy of the record.

## 6. Independently prepared readers

Now require a product preparation and separate evolution conditional on the tape, with any private scratch charged locally. For $p\ge C^{-r}$ the minimum becomes

```math
\boxed{\displaystyle J_{\rm independent}=r\,d_2(p^{1/r}\Vert 1/C).} \tag{4}
```

Choose one tape and inspection per label, the same representatives for every reader. Write $v_{ia}$ for reader $i$'s success there. Independence gives $\prod_i v_{ia}\ge p$. For $\bar v_i=C^{-1}\sum_a v_{ia}$, the arithmetic–geometric mean inequality gives $\prod_i\bar v_i\ge p$. The individual binary bounds and joint convexity of binary relative entropy give

$$
J_i\ge \frac1C\sum_a d_2(v_{ia}\Vert\tau_i E_{ia})
\ge d_2(\bar v_i\Vert1/C).
$$

Replace means below $1/C$ by $1/C$ on the right. This weakens the bound and can only increase their product. The function $x\mapsto d_2(e^x\Vert1/C)$ is increasing and convex on $[-\log C,0]$ with natural logarithm, by composition of increasing convex functions on the relevant ranges. Jensen applied to the logarithms of the adjusted means proves (4). Separate one-reader constructions with individual probability $p^{1/r}$ attain it.

For $r>1$ and $`C^{-r}<p<1`$ the independent cost is strictly higher. The attaining product distribution has different weights for one and two wrong readers on the complement of joint success. Equality in (3) would make that whole complement uniform. Independence here is between readers given a tape. Errors across successive readings of one reader can still be perfectly correlated.

For three payload signs and two readers $C=31$. At $p=0.9$, the initial order is 8.448708 bits with joint preparation and 8.820854 bits with independent preparation. At certainty both cost 9.908393 bits.

## 7. Two ways to misapply the result

**Extra initial order can buy lower width.** With one reader and one payload sign, $L=3$, $C=7$. Start in pure idle and multiply the cyclic generator by $3/4$. At tick $j$ success is $|\sum_{\ell=0}^{2}e^{2\pi i j\ell/12}/3|^2$. Its minimum at the three ticks is $4/9>1/7$, yet $WT=\pi<4\pi/3$. This costs $\log_2 7$ bits, above (1). The noisy speed theorem requires equality in the preparation cost.

**A preloaded tape is a real resource.** At the prescribed ticks the state in (3) depends only on the prefix. Between ticks the construction can reveal future letters. For the unscaled pure cycle with one payload sign, two tapes with the same pilot and different final signs give probabilities $1/9$ and zero for the first tape's final label at $T/2$. More generally every fixed readout probability under each finite constant Hamiltonian is real analytic in time. If two such probabilities agree on an open interval they agree forever. Exact concealment from every observer readout over an initial open interval followed by distinguishability is impossible in this model. Physical arrival of fresh inputs or approximate concealment requires a different analysis.

## 8. Scope and checks

The entropy measure has a history in [Horodecki, Horodecki and Oppenheim's work on reversible state transformations](https://arxiv.org/abs/quant-ph/0212019). The binary bound is a case of [Lindblad's relative entropy monotonicity](https://doi.org/10.1007/BF01609396). For orthogonal states and spectral width see [Margolus](https://arxiv.org/abs/2111.00297). The multiplicity step here uses the written R398 argument. We make no priority claim.

The [script](prefix.py) uses NumPy and SciPy. It checks all tapes for zero to two payload signs, one to three readers and every allowed group size. It tests the actual Hamiltonians at the ticks, their widths on the active cycles, the vanishing powers and the return. It also checks product preparations, seeded nonprojective measurements with an unread ancilla and both counterexamples. See the [recorded output](prefix.txt). These finite tests check the construction and examples. The general claims rest on the written proofs.

The initial order is relative to the trace state. A work cost requires a physical energy and bath model. The pilot, preparation of the tape, access to it by the generator, timing of the inspection and any external recording apparatus remain supplied. The theorem does not price fresh error correction, derive the observer's law from boundedness or establish that nature uses an optimal reader.

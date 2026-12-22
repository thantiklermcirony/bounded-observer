[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Compress.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A coherent count without an answer tape

[Stream algebra](../../collection/Inside-Matter/Stream.lean) · [Exact return](Recovery.md) · [Thermal cost](Thermal.md) · [Circuit check](../../collection/Inside-Cycles/compress.py) · [Results](../../collection/Inside-Cycles/compress.txt)

A reader can ask 442 alternating questions about the same three modes and preserve the complete agreement-count distribution using **nine count qubits and one reusable scratch bit**. The gates need no value of the colour size. Every step is reversible. The reader gives up the ability to retrieve the order of the answers.

There is a sharp memory boundary. If the final record alone must yield the exact count law for arbitrarily large sizes, any such record needs **at least 443 dimensions**, even with mixed states and an arbitrary fixed measurement. In the fixed reflection schedule of section 4, **442 queries are also necessary** for this exact distribution. With only three promised sizes, a different streaming circuit needs just **six live levels and one scratch bit**. After source recovery its final record fits in three levels, which are necessary and sufficient for the promised test.

These are workspace statements in the [controlled-reflection model](Recovery.md). They exclude the source, the classical programme of gates, the clock for scheduling them and the apparatus used to display an outcome. The question here is how to implement the original sequential statistic. For direct identification under a finite promise see the shorter [phase experiment](Phase.md).

## 1. The source carries the parity

Follow the sign convention of [Recovery](Recovery.md). Let $A$ test the original singlet on modes 23, $B$ the crossed one on 12. For a fixed input including its spectator, let $U$ be the original placement, $V$ the crossed placement. Set

$$
a=1/n,\qquad b=\sqrt{1-a^2},\qquad p=a^2,\qquad D'=(V-aU)/b,\quad n\ge2 .
$$

Use $0$ for a raw yes and $1$ for a raw no. In the original coordinates the even-step source directions are $(U,D')$ and the odd-step directions are $(V,(U-aV)/b)$. Call them $S_{j,0},S_{j,1}$. At each step use $P=B$ for odd $j$ and $P=A$ for even $j$. The [Lean update](../../collection/Inside-Matter/Stream.lean#L12) in normalized directions gives the amplitudes

| Previous answer | Next yes | Next no |
|---|---:|---:|
| Yes | $a$ | $b$ |
| No | $b$ | $-a$ |

For example, projecting $D'$ onto $V$ gives $bV$, with complementary component $-a(U-aV)/b$. The same coefficients act on every incoming column. They preserve arbitrary external entanglement with the incoming carrier.

Start with yes and count agreements. After $j$ questions and $k$ agreements the raw answer is $d(j,k)=(j-k)\bmod 2$. This fact lets the circuit reconstruct the previous answer from the count before each step.

## 2. One reversible step

Use $N+1$ count labels or a larger register of size $M$. Start at count zero with scratch zero. These instructions act on superpositions.

1. At step $j$ compute the projector answer into the scratch by $P\otimes I+(I-P)\otimes X$, where $X$ flips the bit. Two scratch Hadamards around a controlled $2P-I$ implement it, using one query.
2. With the **old** count $\ell$ as control, multiply the no-to-no branch by $-1$ using $d(j-1,\ell)$ and the scratch. This cancels the minus sign in the table. Flip the scratch if the previous answer was yes. It now holds $m=1$ for an agreement and $0$ for a change.
3. Add $m$ to the count modulo $M$, retaining $m$. The reachable counts never wrap.
4. At the **new** count $k$ apply to the scratch, in order change then agreement,

```math
R_{j,k}=\begin{pmatrix}
\sqrt{(j-k)/j}&\sqrt{k/j}\\
-\sqrt{k/j}&\sqrt{(j-k)/j}
\end{pmatrix},\qquad 0\le k\le j .
```

Use identity on $k>j$. All four gates are unitary on the entire space. The test is an orthogonally controlled flip. The phase, XOR and modular addition are reversible even with nonzero scratch or unused labels. The final gate is a direct sum of orthogonal matrices. Reversing the gates reverses the computation.

**Why the scratch comes back clean.** After step $j$ the claimed state is

```math
\sum_{k=0}^j\sqrt{\binom jk}\,a^k b^{j-k}
|k\rangle|0\rangle S_{j,d(j,k)} .
```

It holds initially. Given it at $j-1$, both paths to count $k$ have exactly the same source direction at step $j$. After the phase correction and addition, factor out $a^k b^{j-k} S_{j,d(j,k)}$. The remaining scratch amplitudes are

```math
\begin{pmatrix}\sqrt{\binom{j-1}{k}}\\ \sqrt{\binom{j-1}{k-1}}\end{pmatrix}
=\sqrt{\binom jk}
\begin{pmatrix}\sqrt{(j-k)/j}\\ \sqrt{k/j}\end{pmatrix}.
```

Out-of-range binomial coefficients vanish. The rotation gives the claimed state, including at $k=0,j$. The perpendicular scratch direction is left available to other inputs. This explains how two possible histories contribute to one amplitude under a unitary.

This is the familiar [Dicke-state recursion](https://arxiv.org/pdf/1904.07358#page=3) applied in reverse during interrogation. Related work covers [symmetric-state compression](https://arxiv.org/abs/0907.1764) and [one-at-a-time coherent discrimination](https://arxiv.org/abs/1201.6625). The source-specific ingredients here are the no-to-no sign and the fact that a shared count fixes the same post-query state.

**Scope.** The 442 queries have the same final count law as the [classical stream](../Inside-Matter/Renewal.md). The rotation schedule is substantial. A direct implementation lists up to $N(N+1)/2=97{,}903$ nonidentity count-controlled rotations. Exact gate parameters and coherent control are assumptions. A log-sized logical register alone says little about running time.

## 3. Reading the count and returning the source

For even $N$, even $k$ carries $U$ and odd $k$ carries $D'$. The count register by itself has no coherence between the two parities. Its odd weight is $[1-(1-2p)^N]/2$. Reading it already gives the binomial distribution. Calling the register a pure binomial superposition at this stage would miss the source entanglement.

For $`n\in\{2,3,4\}`$ apply the [clean rotation](Recovery.md#2-a-rotation-with-a-clean-clock) on odd counts only. It maps $D'$ to $U$ with the right phase, using 28 controlled reflections and four clock qubits returned clean. The scratch can serve as one of the four. The joint output factors into the original source and

```math
|\psi_n\rangle=\sum_{k=0}^N\sqrt{\binom Nk}\,a^k b^{N-k}|k\rangle .
```

This is 470 source queries including recovery. Exact finite recovery with an informative output for unboundedly many sizes is [obstructed](Recovery.md). The unrestricted counter alone makes no such return claim.

**What breaks the rotation?** At step two, omitting the sign leaves probability $2p(1-p)$ in dirty scratch. Fully dephasing the first count instead, while retaining the sign gate, leaves $p(1-p)$. The two paths to count one then add as probabilities and lose the cancellation. A tape already copied outside requires the [separate entropy accounting](Thermal.md).

## 4. A lower bound even for a randomized decoder

Suppose a finite-dimensional register in state $\rho_n$ must yield the exact count probabilities $P_k(n)$ for an unbounded set of integers $n$ by a single fixed measurement with positive effects $E_k$ summing to identity. The decoder may use fresh ancillary systems initially in a fixed product state with the register. No further access to the source or side information about $n$ is allowed.

Put $F_k=\sum_{\ell>k}E_\ell$. If the support of $E_k$ lay inside that of $F_k$, finite dimension would give $E_k\le c F_k$ for a finite $c$ by inverting $F_k$ on its support. But for $`k<N`$,

$$
\frac{\mathrm{tr}(F_k\rho_n)}{\mathrm{tr}(E_k\rho_n)}
=\sum_{\ell>k}\frac{\binom N\ell}{\binom Nk}(n^2-1)^{k-\ell}
\longrightarrow 0 .
$$

Thus $E_k$ adds at least one new support direction to those for all larger labels. $E_N$ itself is nonzero. Descending from $N$ to zero forces at least $N+1$ dimensions. Section 2 attains this with a count register, after ignoring the source and the clean scratch. This is an exact output bound. Fixed additive error can obscure the rare tails that prove it. For background on dimension via positive factorizations see [Fawzi et al.](https://arxiv.org/abs/1407.4095).

### The number of questions is sharp as well

Restrict to a fixed sequence of controlled $A$ and $B$ reflections with workspace gates, no source swap, and a final readout on the workspace alone. Controls may be coherent. Count each use of either projector separately. Group consecutive queries to the same projector into a block. In its own yes/no basis each block applies one of two size-independent workspace gates. Expand the calculation starting in the $A$ basis. Every switch of basis contributes the matrix

```math
\begin{pmatrix}a&b\\ b&-a\end{pmatrix}.
```

Let $s$ be the number of switches, including the initial one if the first block uses $B$. Every path with $t$ toggles of the answer sector contributes a size-independent vector times $\pm a^{s-t}b^t$. All paths ending in the same sector have the same parity of $t$. A workspace probability pairs paths only within one final sector, because the source sectors are orthogonal. Each cross term therefore has dependence

$$
p^{s-(t+t')/2}(1-p)^{(t+t')/2}.
$$

Every outcome probability is a polynomial of degree at most $s$. The probability of all $N$ agreements must be $p^N$. Agreement on infinitely many sizes forces polynomial equality. Hence **at least $N$ switches, and thus at least $N$ queries, are necessary**. Section 2 attains both lower bounds simultaneously. This polynomial argument uses the same access restriction as the [return obstruction](Recovery.md) without demanding return. It leaves room for the shorter finite-promise experiments and for approximate counts.

## 5. Six live levels under the three-size promise

The shorter memory is possible because the promise is known to the circuit designer. It is unnecessary to build a 443-level count first. The following construction compiles one set of gates for all three possible inputs.

For each answer $d$ and step $j$, collect the ideal count vectors restricted to that answer in three columns, one per candidate. Store their Gram matrix by representing the columns as vectors $f_{j,d}^{(n)}$ in three levels per answer. The two answer sectors are orthogonal. Initially the yes columns are identical unit vectors and the no columns vanish.

1. Query into the scratch and correct the no-to-no sign as before, using the stored answer sector. For raw scratch answer $d$, the incoming workspace column is the orthogonal sum
   $$
   g_{j,d}^{(n)}=a_n f_{j-1,d}^{(n)}+b_n f_{j-1,1-d}^{(n)} .
   $$
2. For each $d$, the three incoming columns span at most three dimensions. A complete QR factorization gives a unitary sending them into the first three slots of the old six-level register, even at deficient rank. Control this unitary on the scratch. The old sector label is now blank on the reachable inputs. Swap that label with the scratch. This stores the new sector and clears the scratch.

For any two candidate columns, the inner product after the step is the sum of the two previous sector inner products weighted by $a_n a_{n'}$ and $b_n b_{n'}$. This is precisely the recurrence for the corresponding ideal count vectors by Pascal's identity. Hence the Gram matrices agree at every step. All gates are obtained from the promised list before the experiment. The true column is never supplied to the gates.

At the end apply the same odd-sector source recovery. The three workspace columns now have the Gram matrix of $|\psi_n\rangle$. Equal Gram matrices define an isometry on their spans by sending corresponding columns to each other. Rotate the workspace span into three levels. The isometry into the count basis implements the final measurement, or one may use its induced 443-outcome measurement directly. The six levels and scratch fit in four qubits during the prefix. Including the clean recovery clock takes seven qubits at peak before display.

**Three final levels are optimal.** For any fixed decoder on $d$ dimensions, $`P_k(n)=\mathrm{tr}(E_k\rho_n)\le\mathrm{tr}\, E_k`$. Therefore $d\ge\sum_k\max_n P_k(n)=2.93379\ldots$ here. Even the [three threshold decisions](../Inside-Matter/Calibration.md) alone give $d>3(0.95)$ by summing their correct probabilities. The construction attains the integer lower bound of three for the full distribution. No optimality is claimed for intermediate scratch space.

## 6. Reproduction

Run **python -B compress.py** with NumPy. The [log](../../collection/Inside-Cycles/compress.txt) checks every column of small step unitaries including dirty scratch and unused labels, both failure examples, and the universal recurrence through 442 steps. For the smaller promised circuit the calculation contracts the actual three mode indices with a complex entangled spectator at every query, applies the 28 controlled reflection slots on the no sector and tests the returned clock, source and decoded amplitudes jointly. The norm tolerance is $3\times10^{-11}$. Numerical agreement checks the implementation. The identities in sections 2, 4 and 5 are algebraic arguments.

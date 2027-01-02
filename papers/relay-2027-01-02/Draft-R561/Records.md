# The cost of a loop and the survival of a record

**R561 · 2 January 2027 · Written proof, partial formalization, independent numerical checks**

[When does the alphabet last forever?](Horizon.md) · [Error bounds and sharp powers](Stability.md) · [Literature and general state identity](prior/TriplePrior.md) · [Three-copy tests](triple.py) · [Results](triple.txt)

Suppose a message crosses one of several doors and the receiver is never told which door was used. How large an alphabet can cross without a single error? The six-step expression used to weight worlds in [R560](../Draft-R560/Microscopic.md) vanishes exactly when **a full alphabet can cross in a single use**. This holds for a choice of code shared by sender and receiver. It need not hold for a code they chose beforehand.

Two extremes satisfy this test. All doors might do exactly the same thing. Or they might completely erase every relative phase in a preferred basis when their labels are forgotten. Both preserve every letter of that basis. In the first case the traveler cannot even tell which way it went. In the second case the channel need not preserve any entanglement with a reference. This is a test of classical records, with no guarantee of a map, a memory lifetime or a private quantum channel.

## 1. From a ring to one channel

Use $D$ unitary doors $U_i$ on a $q$ dimensional space, chosen independently and uniformly on repeated crossings. Define

```math
 S=\sum_{i<j<k}\left(q-\mathrm{Re}\,\mathrm{tr}\,
 U_iU_j^\dagger U_k U_i^\dagger U_j U_k^\dagger\right),\qquad
 \Phi(Z)=D^{-1}\sum_i U_i Z U_i^\dagger .
```

More generally, let $\Phi$ be any trace-preserving completely positive map between spaces of dimension $q$, with Kraus matrices $A_i$, so $\sum A_i^\dagger A_i=I$. Put $T=\Phi(I)$. Write $\rho$ for the normalized state obtained by sending half of a maximally entangled pair through the channel, output first. Use row vectorization and partial transpose on the reference. Define

$$
 p_3=\mathrm{tr}[(\rho^{T_B})^3],\quad
 \Delta=\mathrm{tr}(T^2)-q^3p_3 .
$$

**Identity.** With Frobenius norm,

```math
 \Delta=\frac12\sum_{ijk}\|A_i A_j^\dagger A_k-A_k A_j^\dagger A_i\|_F^2 .
```

Indeed $`q(\rho^{T_B})_{ab,cd}=\sum_i A_i[a,d]\overline{A_i[c,b]}`$. Multiplication around three index pairs gives $q^3p_3=\sum_{ijk}\mathrm{tr}(A_i A_j^\dagger A_k A_i^\dagger A_j A_k^\dagger)$. This is the real cross term in the square. The sum of the squared lengths of $A_i A_j^\dagger A_k$ is $\mathrm{tr}(T^2)$ by first summing over $i$, then $j,k$. The result is independent of the Kraus description.

For the doors $A_i=U_i/\sqrt D$, $T=I$. Each repeated index in the unscaled contraction contributes $q$. Each distinct triple contributes six copies of its real trace after cyclic rearrangement and reversal. Consequently

$$
 \boxed{ S=\frac{D^3}{6}\Delta=\frac{D^3}{6}(q-q^3p_3). }
$$

The assumption of uniform sampling matters for this normalization. The formula recovers the ring term before its multiplier. It does not recover the determinant in the equilibrium density.

## 2. Exact record theorem

**Claim.** For any channel above, $\Delta=0$ if and only if $q$ equiprobable classical messages can be sent with zero error in one use, without side information or preshared entanglement. Exact transmission here also implies unitality.

If the sum of squares vanishes, $A_i A_j^\dagger A_k=A_k A_j^\dagger A_i$ for every triple. The adjoints obey the same exchange rule. Apply these two identities successively to $A_i^\dagger A_j A_k^\dagger A_l$ to commute the first pair past the second. The family $A_i^\dagger A_j$ is closed under adjoints, so consists of commuting normal matrices and has an orthonormal joint eigenbasis $x_a$. The output spans of $`\{A_i x_a\}_i`$ for distinct $a$ are orthogonal. Trace preservation makes all $q$ spans nonzero. They must therefore be lines, with orthonormal representatives $y_a$. Each $A_i$ is diagonal between these bases. Sending $x_a$ gives $y_a$ with certainty, and $\sum_a\Phi(|x_a\rangle\langle x_a|)=I$.

Conversely, a measurement that perfectly distinguishes $q$ states has each corresponding effect equal to the identity on that state's support and zero on all the other supports. This follows by positivity of the effect and its complement. Thus those supports are orthogonal. Pull the measurement back through the channel to obtain the same statement on the input side. Dimension forces rank one on both sides, even if arbitrary mixed inputs and measurements were allowed. Each Kraus output must lie on the corresponding line. Simultaneous diagonal form gives the triple exchange rules entry by entry.

This is a specialization of a relation with simultaneous Schmidt decomposition. The [source note](prior/TriplePrior.md) traces the six-factor contraction to earlier work and derives a version for arbitrary bipartite states. [ThreeCopies.lean](ThreeCopies.lean) checks the finite index contraction. [Alphabet.lean](Alphabet.lean) checks exchange, commutation and square identities. The spectral argument and the operational interpretation are written mathematics.

## 3. What a reader would actually measure

Prepare three independent copies of $\rho$ in a stationary world. Apply opposite cyclic shifts on the three outputs and three references. The Hermitian part of this unitary has expectation $p_3$ by index contraction. Its possible readings are $1,-1/2$. No physical transpose is required. For a channel with $T\ne I$, also measure the swap on two outputs to obtain $\mathrm{tr}(T^2)/q^2$. These measurements require coherent references, access to the separate systems and repeatable preparation. For the door case the three-copy statistic is unbiased, subject to sampling error. For example, a sample mean over $M$ independent triples gives standard deviation for $S$ at most $D^3 q^3/(8\sqrt M)$ by the range bound. Near zero the absolute precision needed can be severe.

**Three is minimal for this task.** Consider protocols whose unconditional expected numerical reading must equal $S$ for every five-door qubit mixture, using a fixed maximum number of calls to the unlabelled memoryless channel. No conditioning on success and no other access to the doors. With two calls the expected reading restricted to an affine line of channels has degree at most two. Each call is linear in the channel on unnormalized branch states. Subsequent fixed operations and summation over branches preserve that degree bound even under adaptive control.

Take one identity and four matrices $`\sqrt{x}I+i\sqrt{1-x}\,n_j\cdot\sigma`$, where $0\le x\le1$, the $n_j$ are tetrahedral unit vectors and $\sigma$ are Pauli matrices. Their vector mean vanishes and mean outer product is $I/3$. Write $b=4(1-x)/3$ and $a=5-3b$. The resulting map contracts the Bloch vector by $1-4b/5$. Its Bell weights are $a/5,b/5,b/5,b/5$. The partially transposed eigenvalues are one half minus those weights, as follows by diagonalizing the swap and identity combination. Thus the map is affine in $b$ and

$$
 S=4(15b^2-8b^3).
$$

The third forward difference at $0,1/3,2/3,1$ is $-64/9$. This excludes two uses. It does not exclude estimating the channel from many single-copy observations or using a biased estimator.

## 4. A pair the return experiment cannot separate

Use $x=3/8$ above, with Bloch gain $1/3$. For the rival take five $i n_j\cdot\sigma$ with $n_j=(\sqrt2\cos(2\pi j/5),\sqrt2\sin(2\pi j/5),1)/\sqrt3$ for $0\le j<5$. The mean outer product is again $I/3$, so the gain is $-1/3$. Write $X$ for the matrix of the channel on vectorized inputs. Both $I-XX^\dagger$ and $I-X^\dagger X$ coincide for the pair. Hence every compressed same-side return amplitude in the [reflection protocol](Walk.md) agrees, while

$$
 S_+=625/27,\qquad S_-=500/27 .
$$

Tensoring each door with an identity of dimension $m$ multiplies both costs by $m$ and preserves equality of the two width operators. This includes $q=6,8$. The three-copy measurement separates these worlds. A calibrated one-way experiment can distinguish the sign too. [Slow modes](Slow.md) explain why a width-only estimator can nevertheless be very accurate on a restricted family.

## What this buys the programme

The proposed cost has an observer-level meaning without an externally supplied spatial metric. The reverse inference fails. An observer who cares only about perfect records cannot select the equilibrium measure, the power assigned to this cost, the number of doors or a law of motion from this zero set. The [repetition test](Horizon.md) and [return identity](Lifetime.md) follow the same code over several crossings. The remaining question is which dynamics can create, retain and use the code while also paying for the calibration and reset operations.

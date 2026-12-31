# From loop values to an experiment an observer could perform

[Overview](README.md) · [Main proof](Mixed.md) · [Lean scope](Kernels.md) · [Synthetic replay](Swap.py)

## 1. What comes from the founding law?

At a single place, [Law.lean](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) starts with a monoid of histories with reversal and complex loop values $W$. Its positivity test ranges over all permitted mixtures, exchanges and traveller counts. Under that law there are a natural number $m=W(1)$ and an action $K$ by complex $m\times m$ matrices such that

```math
K_{uv}=K_u K_v,\quad K_{u^*}=K_u^\dagger,\quad W(u)=\mathrm{Tr}\,K_u .
```

[Reconstruction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1110) gives uniqueness up to unitary conjugation under its rules. A real-valued return need not provide a real physical state space. The [real-input result](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L388) still lands in complex matrices. [Held](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L344) has extra conditions on joint readings.

Here are exact consequences usable without choosing coordinates. Let

```math
g(u,v)=W(u^*u)-W(u^*v)-W(v^*u)+W(v^*v).
```

This equals $`\|K_u-K_v\|_2^2`$ in Hilbert–Schmidt norm. So $`g(u^*u,1)=0`$ detects unitaries. The three tests $W(p)=1$, $`g(p^*,p)=g(p^2,p)=0`$ detect rank-one orthogonal projections. $`W(x^*x)=0`$ detects zero actions. For nonzero one-dimensional outputs the test

```math
W(xx^*yy^*)=0
```

detects orthogonality, since it is the squared norm of $K_x^\dagger K_y$. An ordered product of the positive tables $K_xK_x^\dagger$ gives cycle data by taking the corresponding loop. The zero condition and the non-real phase condition do not depend on positive normalization factors.

## 2. Which records are physically available?

Take $m\ge2$ and separately specify the actual memory carrier, allowed preparations and available controls. One route assumes the ability to prepare $I/m$ and implement each permitted history as a branch with one contraction $K_x$, recording whether it succeeded. Its success probability is $`W(x^*x)/m`$ and its conditional state is

```math
\rho_x=K_xK_x^\dagger/W(x^*x).
```

This formula uses the quantum probability rule. It also presumes the trace dimension is the dimension of this memory. With a pure herald $p$, include only $x=wp$ for executable forward words $w$. Either calibration can be replaced by independently characterized states. Formal reversal in the source does not give a laboratory inverse. Separately delivered inputs and matched outputs must refer to the same memory. An unobserved branch label generally produces a mixture.

**Why the distinction survives even perfect algebra.** Consider a two-level system with a rank-one initial label, the bit flip $X$ and the sign change $Z$. Their products span all complex matrices over complex coefficients. Their executable words on that label give just the two coordinate rays. Complete loss of phase passes every available test. With the *same* allowed algebraic histories and $W$, letting the observer operate a real Hadamard gate and a phase gate as well makes three suitable rays available. Thus changing the list of executable controls alone can change the answer while leaving the formal loop data fixed. Also, in a representation $K_x=B_x\otimes I_r$ with $r>1$, even minimal nonzero projections of that algebra may have rank $r$. A logical subsystem would require a separate identification.

A genuine record test additionally assumes independent copies with repeatable preparations, a common positive trace-preserving joint law on the full joint cone, and reliable comparison instruments. In particular $W$ is the trace of the whole representation. The normalized return from a selected state is a different functional. Applying the entire founding positivity law afresh to that normalized reading would impose the [two-traveller multiplicativity restriction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L394).

## 3. All comparison trees have loop predictions

For each successful leaf write $B_x=K_xK_x^\dagger$. At a fork of a tree combine its child tables as $B_{(s,t)}=B_sB_t+B_tB_s$. To obtain the loop list start with the single word $`xx^*`$ at each leaf. At each fork concatenate every left and right pair in both orders, retaining multiplicities. Then $\mathrm{Tr}(B_sB_t)$ is the sum of $W(uv)$ over one word from each list. This holds for every finite tree. [Word507.lawToMixed](Word.lean) proves the statement directly from the founding theorem. Divide by the leaf traces and by two per internal fork to recover the normalized Jordan products.

Use those real Gram entries to select linearly independent trees. Include $I$ in the algebraic search. Its squared norm is $m$ and its pairing with any table is the trace. Repeatedly adjoin a product of basis members that increases rank. At most $m^2$ independent tables fit. When none are new, bilinearity proves closure. By [the main theorem](Mixed.md) the rank completely decides whether perfect returns on the designated leaves force protection of all joint inputs.

If the list of histories is unbounded but generated by a finite alphabet, first keep a basis of reachable unnormalized outputs. Start with the seed, and extend retained outputs by $X\mapsto K_a X K_a^\dagger$. With one nonzero seed, either the linear span stabilizes or its dimension increases. Words through depth $m^2-1$ suffice. This bound is for a fixed memoryless alphabet with all forward concatenations available. Controls with restrictions depending on the history require modelling that restriction too. [Sharper bounds](Depth.md) hold for pure initial records.

## 4. Measure the rank and the return without an outside phase reference

Consider an additional instrument measuring swap $S$ on two carriers, with Lüders branches $P_\pm=(I\pm S)/2$. Keep the outcome sign and discard one carrier. For input $X\otimes Y$ the difference of the two unnormalized retained states is

```math
\mathrm{Tr}_2[P_+(X\otimes Y)P_+-P_-(X\otimes Y)P_-]
=(XY+YX)/2.
```

The mean sign is $\mathrm{Tr}(XY)$. This extends the signed swap calculation of [R485](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R485/Recurrent.md) to comparison trees. Use fresh copies for disjoint subtrees, multiply outcome signs and average. Bilinearity proves the formula by induction. Signed branch differences are data analysis. An intermediate difference need not be a physical state. Evaluating arbitrary trees may require holding more carriers than two. A tree with $n$ leaves always fits in $n$ slots, with fewer possible by reusing slots.

Directly compare two copies of the input $X$, two of the output $Y=T(X)$, and one of each. The three mean signs yield

```math
p+q-2r=\mathrm{Tr}(X^2)+\mathrm{Tr}(Y^2)-2\mathrm{Tr}(XY)=\|X-Y\|_2^2.
```

It is zero exactly at equality. If the three means are estimated within $\delta$ the discrepancy error is at most $4\delta$. For $N$ independent trials **per mean**, the bounded-variable exponential inequality and a union bound give probability at most $6e^{-N\delta^2/2}$ that any one of the three errors exceeds $\delta$. This assumes accurate instruments and independent trials.

**Three-level example.** For the twisted second state in [the two-record construction](Mixed.md#3-two-full-rank-records-can-suffice), the identity gives discrepancy zero and the transposing rival gives $1/18$. A decision at $1/36$ with $\delta=1/150$ separates these two specified models. At $N=216000$ per mean, the bound is below 5%. The trial count is conservative and omits preparation losses. This is a design calculation, with no experimental data. The rival is allowed under mere positivity. If physics already requires complete positivity, a transposition on the full memory is excluded in advance. A physical dephasing channel instead gives $1/24$ and admits the same test with a smaller threshold and error allowance.

## 5. Two simultaneous slots for a pure family

With pure states, pair means give the graph. To check spanning, mix every chosen ray with nonzero weight into $\sigma$. Compare a retained carrier starting at $\sigma$ successively against fresh $\sigma$ copies. The signed means after $k-1$ swaps give $`\mathrm{Tr}\,\sigma^k`$. Newton identities through order $m$ determine the determinant. Spanning is equivalent to a positive determinant.

To test complex orientation, a shortest non-real cycle is chordless. A chord would split it into two shorter cycles whose product is the original product times the squared modulus on the chord. For a chordless cycle of length $k\ge3$, compare the first ray with the second, retain one output, compare with the third, and continue through the last. The product of the $k-1$ signs has mean

```math
s=2^{3-k}\mathrm{Re}\,B,\quad B=\mathrm{Tr}(P_1\cdots P_k).
```

Indeed the final trace identifies left and right insertion of the last factor. Among the $2^{k-2}$ orders from the preceding choices, only the two orientations around the cycle avoid a zero overlap. Pair means give $r=|B|^2$ by multiplication around the cycle. Thus $2^{6-2k}r-s^2>0$ detects the required imaginary component without assigning its sign. [Wang and Guo, Theorem 1](https://arxiv.org/pdf/2612.22054#page=15) show cycles up to length $m+1$ suffice.

Two simultaneous slots here count the geometry checks. Testing a joint law also needs the active preparation, a way to separate it from memory, and independently repeatable runs. Exact nonzero decisions, branch availability and a guaranteed supply of fresh records are different resources.

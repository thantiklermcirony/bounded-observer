# From the One Law to a limit on repeated answers

**R524 · A direct implication with two finite calibration tests**  
[Lean proof](Returns.lean) · [Instrument interpretation](Commands.md) · [Verification](Kernels.md)

The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) takes composable and reversible journeys, complex weights $W$ and a positivity requirement for mixtures of exchanges. It yields a finite matrix representation $Q$ with $`W(x)=\mathrm{tr}\,Q(x)`$, multiplication for composition and conjugate transpose for reversal. In particular $W(1)$ is the matrix size. The positivity requirement is an assumption.

Can this law say something about a sequence of answers before choosing a dimensionality or building a machine? Give it named marks that satisfy two tests involving short journeys. A single inequality then holds at every depth.

## The deduction in the native language of the law

For a finite family $b$ of marked journeys define

```math
\Delta(b)=
\sum_{i,j} W(b_i b_i^* b_j b_j^*)-
2\sum_i W(b_i b_i^*)+W(1).
```

Use a family $k_a$ of successful steps and two launch branches $r_0,r_1$. Require $\Delta(k)=\Delta(r)=0$. For a word $w=(a_1,\ldots,a_T)$ put $K_w=k_{a_T}\cdots k_{a_1}$. Then

```math
\boxed{\sum_{|w|=T} W(K_w r_1 r_1^* K_w^*)\ \le\ W(1).}
```

There is no probability or prescribed geometry in this statement. The left side is real and nonnegative. The total sums over all words, so the order of enumeration in the Lean recursion is immaterial.

**Proof.** Write $S_b=\sum_i Q(b_i)Q(b_i)^\dagger$. The tested scalar is the squared Hilbert–Schmidt norm of $S_b-I$. Thus one zero gives $S_b=I$ and hence, simultaneously for every journey $g$,

```math
\sum_i W(g b_i b_i^* g^*)= W(gg^*).
```

Each term is a squared norm. At a leaf retain only launch branch 1, losing a nonnegative amount. Sum back through the tree, using the displayed identity for $k$ at every level. This proves the bound. [Returns.fromLaw](Returns.lean) imports the original theorem and checks the implication, including the inference from each scalar equality to the identity for arbitrary continuations.

**Stability on paper.** If the law itself is exact but the two tests have nonzero residuals, then $S_b\preceq(1+\sqrt{\Delta(b)})I$ by the operator norm bound. Multiply the right hand side of the boxed inequality by $(1+\sqrt{\Delta(r)})(1+\sqrt{\Delta(k)})^T$. Thus a fixed calibration error matters at large depth. Any empirical use needs upper confidence bounds on those unnormalized residuals.

**Converse for the calibration.** If the equality for all continuations holds, use $g=1$ to get $`\mathrm{tr}\,S_b=W(1)`$. Use $`g=b_i^*`$ and sum over $i$ to get $`\mathrm{tr}\,S_b^2=\mathrm{tr}\,S_b`$ by cyclicity. These two equalities imply $\Delta(b)=0$. So the scalar calibration is equivalent to exact additivity in every continuation under the law. This converse does not follow merely from observing a good success rate.

## Where the experimental meaning enters

Provide a marked model with $Q(k_a)=P_a U_a$, where the $P_a$ partition the pointer, and each $U_a$ is unitary. Take $Q(r_1)=R$, a nonzero launch projector and $Q(r_0)=I-R$. Both calibrations hold identically. For the uniform state on the range of $R$, with fresh uniform commands and projective readout as in [Commands](Commands.md), the success probability of a word equals its return weight divided by $`\mathrm{tr}\,R`$. For $k$ possible commands, averaging gives

```math
k^T p\,\mathrm{tr}\,R\le W(1).
```

For a uniform mixture of two orthogonal initial display states and 16 fair binary commands, perfect performance needs $W(1)\ge131072$. The proof of the weighted bound does not require the state interpretation. The probability interpretation uses additional physics. A rank-two uniform mixture calibrated only for one chosen launch is a special case of the more general dimensional inequality in [Commands](Commands.md).

## A limit on what the bare law can name

Use the product of the absolute slot device and the two-state change device from [Commands](Commands.md). Apply the same binary command to both factors. Prepare both displays in the same fair bit with all future slots blank. Either display separately gives the same fair movie for the first $T$ replies. The unmarked transformations, reversal by adjoint, all their return weights, and even the launch are identical because this is a single machine.

A marked journey separates them. For the projector $P$ marking a 1 on the selected display and command zero with step $U_0$, the normalized return

```math
\frac{\mathrm{tr}[(P U_0 P R)^\dagger(P U_0 P R)]}{\mathrm{tr}\,R}
```

is zero for the absolute display and one half for the change display. In the latter, an initial 1 stays 1 under command zero. The bare return law does not choose which display a reader meant. Once the marks and calibration are specified, the law constrains how much can pass through them.

These calculations separate the original representation theorem, a derived bound on compositions, and the protocol that makes that bound observable. They leave open why physical observers can supply the relevant marks, repeat them consistently and arrange fresh choices inside the same world.

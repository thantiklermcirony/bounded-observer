# When an answer becomes shareable

**Daniel John Murray · Bounded Observer · R340 · Conditional mathematics**

[Guide](README.md) · [Order test](Orders.md) · [Examples](records.py) · [Two-reader theorem, R125](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/holding/Inside-R125/Selection/README.md)

Suppose the same process can tell two people the answer to one question. Could it respect every change that mixes the signal? In a finite model one question distinguishes a receiver that takes over a quantum signal from two receivers that can both read a fact.

## The experiment

Take one fixed quantum channel from a finite signal A to disjoint outputs B and C. A binary question is a nonzero proper projection $P$ on A. B receives the answer perfectly if an effect $0\le M\le I$ on B gives the probability $\mathrm{Tr}(P\rho)$ for every input $\rho$. It suffices that the normalized uniform states on the ranges of $P$ and $I-P$ be distinguished perfectly. Positivity then forces the pulled-back effect to be identity on the first space and zero on the second.

For each command $s$ let $U_s$ act on A and $W_s,Z_s$ on B and C. Assume **covariance of each marginal**, for example

$$
\Phi_B(U_s\rho U_s^\dagger)=W_s\Phi_B(\rho)W_s^\dagger .
$$

No requirement on unobserved joint correlations is needed. The preparation of the writer and the channel must be independent of the question and input. Covariance follows, for example, if the contact commutes with each joint change, the blank is invariant and the output change acts separately on the readers. A prepared direction in the blank can break the premise. We assume exact identities first. They extend to products and inverses.

## 1. What a single perfect receiver inherits

Define $P_w=U_w P U_w^\dagger$. B can answer each question $P_w$ by rotating its effect to $M_w=W_w M W_w^\dagger$. Let $J$ be an isometric dilation of the channel, retaining all other outputs. Then

$$
(M_w\otimes I)J=JP_w .
$$

Indeed the squared norm operator of the difference is $J^\dagger(M_w^2\otimes I)J-P_w\le0$, since $M_w^2\le M_w$. The same intertwining holds for sums and products using the corresponding input operators.

**One perfect bit can force the entire signal to be recoverable.** Suppose conjugation on traceless matrices of A is irreducible, as certified by $F_A<2$ in [Orders](Orders.md). The complex span of the centered orbit of $P$ is invariant and nonzero, so is the full traceless space. The identity and rotated questions span all matrices.

Let $K$ be the support of $\Phi_B(I/d)$. This is the span of all partial components of $J$ obtained by contracting the other outputs with arbitrary bras. The intertwining shows $K$ is invariant under every $M_w$. It also shows that any algebraic relation between input questions holds for their representatives on $K$, since the difference annihilates each spanning component. Thus the full input matrix algebra has a unital star representation on $K$.

Represent the matrix units $E_{ij}$ by $L_{ij}$. The projections $L_{ii}$ are orthogonal and sum to identity on $K$. The maps $L_{i1}$ identify their ranges with the first range $D$. Hence in a single basis $K=A\otimes D$ and $L_{ij}=E_{ij}\otimes I_D$. Intertwining with these units gives $J|i\rangle=|i\rangle\otimes|\xi\rangle$ with the same ancillary vector for every $i$, grouping all remaining systems into the second term. Discarding D recovers the arbitrary input on B. The rest of the world has an input-independent marginal.

Moreover $K$ is invariant under the output commands since the mixed input is fixed. Conjugation by $W_s$ transports the representatives like $U_s$ transports the questions. Consequently $`(U_s^\dagger\otimes I)W_s|_K`$ commutes with every matrix unit and equals $I\otimes T_s$ for a unitary $T_s$. This proves

```math
W_s|_K=U_s\otimes T_s .
```

A receiver can have additional motions. The actual input action travels as a factor on its used support. This is stronger than matching a table of probabilities. It costs a perfect record, even though only **one** question was stipulated. A used support whose dimension is not a multiple of $d$ rules it out. Maximum mixing of the entire output is unnecessary.

## 2. What two separate readers force

Now suppose B and C can *each* answer the same question perfectly. Two effects on disjoint outputs commute. Applying their intertwining relations in both orders and using injectivity of $J$ gives

$$
[P_w,P_v]=0\qquad\text{for all }w,v .
$$

This includes every pair drawn from any collection of questions that both can read. All their translates have one simultaneous diagonalization. They generate a commutative algebra whose minimal nonzero projections form a finite partition into mutually exclusive alternatives. The commands permute those alternatives, since conjugation and its inverse preserve the algebra. Every connected continuous family through identity must fix each of them, since a continuous path in a finite set is constant. Equivalently a continuous generator of that action commutes with every shared sharp question.

This restricts the **input** meaning of a shared record, even if the readers and their measurements differ. It is attainable if one is free to design the outputs. Measure the partition once and write its label twice. Transform each recipient by the induced permutation. This channel has precisely the required covariance. Irreducible conjugation excludes a nontrivial such partition. These arguments use observable correction and compatibility ideas from [Bény, Kempf and Kribs](https://arxiv.org/abs/0705.1574) and [Heinosaari and Miyadera](https://arxiv.org/abs/1608.01794).

## 3. A quantitative consequence for a two-level observer

Use the two equally probable eigenstates of $n\cdot\sigma$, where $n$ is a unit vector. Suppose both readers have success at least $`p>p_*=(1+1/\sqrt2)/2`$, about 85.36%, on that one question. With exact marginal covariance the rotated questions $R_w n$ all have this guarantee. Here $R_w$ is the rotation induced by $U_w$.

**The commands must preserve a common unoriented line.** For each finite list of rotated questions, the [R125 selection theorem](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/holding/Inside-R125/Selection/README.md) gives a unit $u$ with $|u\cdot R_w n|\ge 2p-1$. Its hypotheses include a single channel, balanced antipodes, no other input route and disjoint readers. The inequalities can be made simultaneous by compactness of the unit sphere. In the closed convex hull of $R_w nn^tR_w^t$ choose the matrix $Q$ of minimum squared Frobenius norm. It exists and is unique by compactness and strict convexity. Conjugation preserves this hull and the norm, so $Q$ commutes with the rotations. It has trace one, is positive, and $u^t Q u\ge(2p-1)^2>1/2$. Its top eigenspace is therefore a single invariant line. The original question need only lie close to it. A connected group fixes the line pointwise.

For two noncommuting continuous qubit generators such a line cannot exist. Their nonparallel rotation axes exclude it. For a finite group of rotations mixing all directions, it cannot exist either. The strict threshold comes from R125. We do not claim it is optimal for every group.

**A finite test with imperfect covariance.** Take an ensemble of words as in [Orders](Orders.md), with $\lambda=\sqrt{F_A-1}<1$. Repeat the draw independently $k$ times, using the product word. The mean of $R_w nn^tR_w^t$ is within $\lambda^k\sqrt{2/3}$ of $I/3$ in Frobenius norm. This follows by iterating the contraction on $nn^t-I/3$. Every Rayleigh quotient of the mean is at most $1/3+(2/3)\lambda^k$ by taking the inner product with $uu^t-I/3$. Choose $k$ with $\lambda^k\le1/4$. The twelve qubit rotations in Orders suffice at $k=1$.

For each tested word and reader compare the actual output on the two rotated inputs to the correspondingly rotated output on the original inputs. Let $\delta$ bound their balanced mean trace distance, with trace distance defined as half the trace norm. It bounds the decrease in success of the rotated decoder. If $`p-\delta>p_*`$, R125 forces one axis whose squared overlap with **every** tested direction exceeds one half, contradicting the mean bound. Thus

```math
\boxed{\delta\ \ge\ p-p_* .}
```

For example, 99% success at each reader requires at least one comparison to have mean trace distance at least 13.64 percentage points. One can use the decrease in success of the actual rotated decoders in place of trace distance in this argument. Finite tests should use simultaneous confidence bounds, count losses and check the preparation promises. Attainment of the bound is not asserted.

## 4. Why a shared world is possible

There is no paradox in two people reading the same clock. A pointer has a chosen basis. A device that copies its reading can distinguish that basis from other ways of interrogating the clock. For instance, copying the computational label to two blank registers respects rotations about that axis on the input with trivial output actions. It fails covariance for a quarter turn about a transverse axis. A swap to one receiver can respect all rotations.

The calculation identifies a choice that a physical account must explain. Which interactions and prepared resources select the questions that many observers can answer, and which retain the freedom to carry a whole quantum signal? It explains a limit on sharing records. It does not explain awareness, select one actual outcome or guarantee a stable memory through time.

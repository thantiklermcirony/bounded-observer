[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Routes.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many ticks does a message need?

[Guide](README.md) · [Simulation](../../collection/Inside-Atlas/routes.py) · [Results](../../collection/Inside-Atlas/routes.txt) · [Graph from records](Reconstruction.md)

A single pulse can reveal which sites can affect which others. Does following those arrows tell us how soon a message can arrive? The answer depends on what the observers can do between ticks. With freely chosen local rotations the directed distance gives the exact first possible arrival. With the pulse running on its own, an entire route can stay silent.

This is a mathematical result for a finite, fully accessible unitary model. It uses the site algebras once identified. The exact probabilities below concern ideal experiments.

## 1. From a one-tick test to the first possible signal

Let the site algebras $M_i$ be commuting full matrix factors generating the full matrix algebra of the apparatus, with local dimensions at least two. Use their tensor realization. Write $\alpha(C)=UCU^\dagger$ for one tick. A site is in the support of $C$ if some matrix at that site fails to commute with $C$. Thus an operator supported inside $S$ acts as identity on the complementary factors. This follows by expanding in matrix units at each site outside $S$.

Draw $i\to j$ if there are $A\in M_i$, $B\in M_j$ with $[\alpha(A),B]\ne0$. Include self-arrows when this test succeeds. Conjugating the commutator by $U^\dagger$ shows that running the tick backwards transposes the arrows. These are one-tick influences and can include the net effect of many gates.

Fix a positive integer $k$. The two alternatives differ by an optional local unitary at site $a$ on a product input. Before each tick allow a product of local unitaries $V_\ell$, fixed in advance and identical in the two alternatives. A readout at site $b$ follows the last tick. Assume all such local unitaries, product preparations and local binary effects are available. Count only uses of $U$.

**Theorem.** There is a choice giving different probabilities at $b$ if and only if there is a directed walk of exactly $k$ arrows from $a$ to $b$. Consequently the first possible arrival at a different site is its directed distance. With no such walk at a given length every control sequence is silent at that length. A missing self-arrow matters for later arrival times.

### The overlap argument

If two operators $C,D$ have a common site $j$ in their supports, some product unitary $V$ gives $[VCV^\dagger,D]\ne0$.

Suppose instead that this commutator vanishes for every $V$. Conjugating by an arbitrary additional product unitary shows that the two linear spans of the product-unitary conjugates of $C$ and $D$ commute with one another.

Choose a basis at $j$ in which the $01$ block of $C$ is nonzero. If there were no such basis, the operator would be block diagonal in every basis and would commute with every rank-one projector there. On the other sites choose a product basis in which that block has nonzero all-zero diagonal entry. This is possible because product rank-one projectors span the matrix space, by polarization on each factor.

Averaging independent diagonal sign changes on the other sites keeps only their diagonal entries. At $j$ conjugate by diagonal matrices with independent cube roots of unity $\omega_s$ and average with weight $\overline{\omega_0}\omega_1$. Only the $01$ block remains. Thus the first span contains $|0\rangle\langle1|\otimes\mathrm{diag}(c)$ with $c_{\mathbf 0}\ne0$. The second contains $|1\rangle\langle0|\otimes\mathrm{diag}(d)$ with $d_{\mathbf 0}\ne0$ by the same construction in the same final coordinates. Their commutator on the all-zero vector is nonzero. This proves the argument. The linear combinations here prove existence and require no physical superposition of controls.

### Following the arrows

For any $C$ supported on $S$, $\alpha(VCV^\dagger)$ is supported on the union of outgoing neighbours of $S$. Indeed products of one-site matrices span the algebra on $S$, and $\alpha$ preserves products.

Conversely take $j$ in the actual support of $C$ and an arrow $j\to l$. Some $B\in M_l$ has $\alpha^{-1}(B)$ supported nontrivially at $j$. The overlap argument supplies $V$ making $[\alpha(VCV^\dagger),B]\ne0$. Starting with any nonscalar unitary $A$ at $a$, apply this argument along the desired walk, one step at a time.

Write $T=UV_k\cdots UV_1$. If $TAT^\dagger$ acts nontrivially at $b$, some binary effect $F$ there fails to commute with it, since rank-one projections span $M_b$. Then

$$
A^\dagger T^\dagger FT A-T^\dagger FT\ne0.
$$

Some product input has nonzero expectation of this Hermitian difference, by the same spanning argument. This is a change in a local outcome probability. The support upper bound proves the converse. The construction need not transmit a perfect bit. It identifies a nonzero contrast and permits changing the input, controls and readout to witness a different walk.

### Why the clock and the permitted controls matter

Use three qubits on a line, with $U$ the product of controlled signs on $01$ and $12$. The tick sends $X_0$ to $X_0 Z_1$. A Hadamard at site 1 followed by the next tick gives $Y_0Y_1 Z_2$ up to sign. For a concrete message start at $|0\rangle|{+Y}\rangle|{+Y}\rangle$. Alice applies or skips $X_0$. Bob measures $(I+X_2)/2$. With the middle Hadamard the positive probabilities are zero for a flip and one for no flip. Without it both are one half. This gives a perfect two-tick bit in this ideal circuit. Without the intermediate change, $U^2=I$ and there is no such message at any time. A clock that allows access only every second tick sees an identity channel here, even with arbitrary interventions at those coarser boundaries. In general a sampled pulse $U^m$ has arrows contained in the length-$`m`$ walk relation for $U$, with possible strict containment.

Linear spanning of the matrix algebra by the available controls does not guarantee arbitrary rotations. For example the Pauli words on this line span the full matrix algebra. Pauli changes between these ticks can alter the sign of a Pauli string and leave its support trajectory unchanged. They cannot replace the middle Hadamard.

## 2. Predicting strength with a finite menu of rotations

Take $n$ qubits and use fresh, independent, uniform single-qubit Clifford changes at each site before each tick, including the first. These are the 24 proper signed permutations of the three Pauli axes. The pulse $U$ can be any unitary. Let $P,Q$ range over unsigned tensor products of $I,X,Y,Z$. Use normalized trace $\tau=2^{-n}\mathrm{tr}$, so these products are orthonormal. Write $s(P)$ for their support and set

$$
R_{QP}=\tau(QUPU^\dagger),\qquad
K_{TS}=\frac{1}{3^{|S|}}
\sum_{s(P)=S,\ s(Q)=T}|R_{QP}|^2 .
$$

$R$ is real orthogonal, so the columns of $K$ sum to one. The reversed pulse has
$`K^-_{ST}=3^{|S|-|T|}K_{TS}`$. These numbers can be obtained from one-tick trace data. In general the table uses exponentially many supports.

Start with a single Pauli at $a$. For each evolved operator, sum the squared Pauli coefficients with support exactly $T$, then average over the random changes. At step $k$ this vector is exactly $`K^k e_{\{a\}}`$.

**Proof.** A uniform local Clifford can be sampled by first applying a uniform local Pauli and then a uniform permutation of the axes with fixed admissible signs for each permutation. The first conjugation averages the cross terms between different Pauli strings to zero because at any differing site the product of their signs has zero mean. The permutation spreads the remaining squared coefficients uniformly among the $3^{|S|}$ strings on their own support. One pulse then acts by $R$, giving the stated transition. Fresh randomness each time permits iteration.

Define the mean presence at the receiver by

```math
p_k(b|a)=\sum_{T\ni b}(K^k)_{T,\{a\}},\qquad
w_{ba}=p_1(b|a).
```

For a uniform independent Pauli axis $Q_b$ at $b$ and the evolved sender Pauli $C$, the expected normalized squared commutator $`\mathbb E\,\tau([C,Q_b]^\dagger[C,Q_b])`$ is $8p_k(b|a)/3$. Distinct strings remain orthogonal after multiplication by $Q_b$. Each string touching $b$ anticommutes for two of the three axes and then contributes four times its squared coefficient. Thus $p_k$ measures operator influence. Actual binary readout probabilities are treated in section 3.

### What single-edge weights predict

Write $w(b|S)=\sum_{T\ni b}K_{TS}$. By evaluating the same commutator backwards, for a uniform initial Pauli string on $S$ we obtain

```math
w(b|S)=\sum_T K^-_{T,\{b\}}\,
\frac34\left[1-(-1/3)^{|S\cap T|}\right].
```

Indeed, for each backwards string the average commutation sign is $-1/3$ per shared site, independently. Only an odd number of local anticommutations gives a nonzero commutator. The orthogonality argument applies in this direction as well.

The factor multiplying $K^-$ vanishes for empty intersection and lies between $2/3$ and $1$ for nonempty intersection. For $`S=\{i\}`$ it is simply the indicator of $i\in T$. For nonempty $S$ this proves

$$
\frac23\max_{i\in S} w_{bi}\ \le\ w(b|S)\ \le\ \sum_{i\in S}w_{bi}.
$$

Averaging over the preceding support distribution gives $p_{k+1}(b|a)\ge (2/3)w_{bi}p_k(i|a)$ for every fixed $i$, and the sum gives the upper bound. Starting with the exact first step yields

```math
(2/3)^{k-1}\max_{i_0=a,\ i_k=b}
\prod_{\ell=1}^k w_{i_\ell i_{\ell-1}}
\ \le\ p_k(b|a)\ \le\
\min\{1,(w^k)_{ba}\}.
```

The edges of positive weight are exactly the commutator arrows, by spanning of the single-site axes. Thus even this finite control menu detects every allowed walk in principle. The lower bound can become very small.

## 3. A direct binary measurement

Choose each initial qubit independently and uniformly from the six Pauli eigenstates. Compare applying $X_a$ with skipping it, before the random changes. Use the same product state, changes and receiver axis in the two alternatives. At $b$ read the plus projector of a uniformly chosen Pauli axis. Let $\Delta p$ denote the probability difference **conditional on the chosen setting**. Then

```math
\boxed{\mathbb E[(\Delta p)^2]=
\frac23\sum_{S\ni a}3^{-|S|}\big((K^-)^k\big)_{S,\{b\}}.}
```

To see this pull the receiver axis back through the whole experiment. The first backwards tick starts on a uniform axis. Successive backwards ticks are separated by independent uniform changes, and the last backwards change randomizes its output. Hence the expected squared coefficients by support have distribution $`(K^-)^k e_{\{b\}}`$. Comparing the plus probabilities cancels strings commuting with $X_a$. For each anticommuting string the factor of two from subtraction cancels the half in the projector. A fraction $2/3$ of the squared weight touching $a$ anticommutes after the last randomization. Finally, over the independent input states the expectations of distinct strings have zero cross moment, and a string on $S$ has second moment $3^{-|S|}$. This proves the formula.

An unbiased experiment uses two independent pairs of binary trials at each setting. Compute the difference of the two outcomes within each pair, then multiply the two differences and average over settings. Their conditional independence gives $(\Delta p)^2$. Averaging signed changes before squaring can erase the effect. The result is positive precisely when there is a length-$`k`$ walk, by the reversed graph and the bounds above. The ideal prediction assumes independent preparations and accurate control. A finite sample cannot certify exact zero.

## 4. Two pulses with the same single-edge weights

Use three sites $0,1,2$. Pulse A applies CNOT $0\to1$, a controlled sign on $02$, then CNOT $1\to2$, in that order. Pulse B applies controlled signs on all three pairs. Both have $w_{ii}=1$ and $w_{ji}=2/3$ for $i\ne j$.

For both pulses a uniform axis on 0 has output support $`\{0\}`$ with probability $1/3$ and all three sites with probability $2/3$. Yet the reversed axes from 1 in A have supports $`\{0,1,2\},\{0,1\},\{1,2\}`$, each once. In B they give $`\{1\}`$ once and all three sites twice. The backwards formula therefore gives $`w(1|\{0,1,2\})=19/27`$ for A and $23/27$ for B. That difference already changes the next pulse.

| Prediction from site 0 to site 1 | Pulse A | Pulse B |
|---|---:|---:|
| Presence after one tick | $2/3$ | $2/3$ |
| Presence after two ticks | $56/81$ | $64/81$ |
| Mean squared binary contrast after one tick | $8/243$ | $4/243$ |
| Mean squared binary contrast after two ticks | $232/6561$ | $64/2187$ |

For a short check of the last row, order the subsets by bit mask with site 0 the low bit. Starting at $`\{1\}`$, the reversed two-tick support vectors have numerators $(0,2,7,8,4,14,14,32)$ and $(0,4,13,0,4,0,0,60)$ over 81 respectively. Substitute the entries at masks $1,3,5,7$ into the binary formula.

Single-edge weights therefore determine which routes can carry an influence and constrain its strength. The joint support distribution carries further information that can affect even a one-tick readout. The protocol uses specified controls and a specified clock. It supplies no argument that the physical world privileges either choice.


## 5. Independent checks and context

The [calculation](../../collection/Inside-Atlas/routes.py) constructs both three-qubit circuits from their gates. It obtains the Pauli transfer matrices by multiplying the original unitary matrices, checks that the Clifford entries are integral up to rounding, then uses rational arithmetic for the support distributions and the table. It tests the presence bounds for another 25 dense unitary pulses through five ticks. Finally, direct state-vector experiments use 40,960 random settings per device, including a further dense pulse. Each setting supplies the conditional probabilities and four simulated binary trials. Finite samples fluctuate, as the [results](../../collection/Inside-Atlas/routes.txt) show.

This analysis draws on the usual Pauli description of [operator spreading](https://arxiv.org/abs/1705.08975) and the use of [randomized measurements to probe scrambling](https://arxiv.org/abs/1807.09087). The particular protocol here specifies a fixed tick, interleaved changes, a sender flip and a binary receiver effect. The $K$ here indexes exact support sets. The $K_{ij}$ in [Tolerance](Tolerance.md) is an edge score with a different normalization. For distinct qubit sites they are related by $K_{ij}^{\rm edge}=3w_{ji}/2$, since $p_{QP}$ there is one quarter of the squared commutator and the sum is over nine pairs of axes. No priority claim is made.

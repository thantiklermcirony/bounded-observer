# What can an observer recover before drawing a boundary?

**Daniel John Murray · Bounded Observer · R348 · 28 December 2026**

[Short guide](README.md) · [The signal version](Sharp.md) · [The theorem in Lean](Return.lean) · [What unequal durations reveal](Cycles.md) · [Checks](Checks.md)

A physicist often begins by drawing a line around a system, leaving the apparatus outside. Here we begin with the comparisons the physicist can make. Can those comparisons identify a physical subsystem? Can they identify its evolution? What could two descriptions still disagree about after every ordinary test agrees?

## 1. The input and a theorem directly from the law

Let $F$ be a complex return function on a star monoid satisfying the [programme's founding law](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). Require $F(1)\ne 0$. The representation theorem supplies a finite complex matrix model with ordinary unnormalized trace and dimension $d=F(1)$. We choose a reversible path $u$ and a finite labelled list $c_a$ including $c_e=1$. For chronological words $w=(a_1,\dots,a_n)$ the lab path is

```math
P_w=(u c_{a_n})\cdots(u c_{a_1}),\qquad G_n(v,w)=F(P_v^* P_w).
```

Postulate access to the exact complex comparisons $G_n$ at equal durations. These data include interference. In particular a list of absolute squares, ordinary expectation values of one observable, or simultaneous readings by different observers need not suffice. Time is discrete and the identified tick repeats. No spatial metric, spatial dimension, signal factor, prepared memory state or reset is part of this mathematical input. Choosing the operations and being able to compare them are substantive extra premises.

**Finite return theorem.** Search each table $G_{n+1}$ for the following condition. Its columns indexed by words whose **last chronological action is idle** span every column. This condition must hold for some $n\le d^2-1$. At any such table, every other system satisfying the same law, with its own tick and actions carrying the same labels and agreeing on this table, agrees on all equal-duration tables, however long.

[Return.lean](Return.lean) proves the statement as finite_observer, using the actual Law, the existing representation theorem and [Stop.lean](../Inside-R347/Stop.lean). Lean lists store the latest operation at the head. The theorem holds even for an infinite label type, though only a finite label set gives finite tables. Its conclusion concerns all pairs of the same length. The longer forecasts use the same labelled interface. It does not assert equivalence on untested operations.

## 2. Why the last idle and the first idle play different roles

Write $U,C_a$ for the represented matrices and $\alpha(X)=U^\dagger XU$. Remove the common left factor $U^n$ at any fixed length, leaving $X_w=U^{-n}P_w$ in matrix notation. This leaves every overlap unchanged. There are two ways to add an idle tick.

$$
X_{we}=X_w,\qquad X_{ew}=\alpha(X_w),\qquad X_{aw}=\alpha(X_w)C_a .
$$

Consequently the spaces $`S_n=\mathrm{span}\{X_w:|w|=n\}`$ are nested. Columns encode the vectors injectively on their span because a vector orthogonal to its own span is zero. The column test is equivalent to $S_n=S_{n+1}$, or equality of the two ranks. The first dimension is one and the whole space of matrices has dimension $d^2$. If the space has stopped growing then it is closed under every prefix map $T_a(X)=\alpha(X)C_a$, hence under all further histories.

A Gram factorization at this step reconstructs the space using the end-padded words as spanning vectors. Match those vectors to the words prefixed by each action. Their linear dependencies are preserved, so $T_a$ is determined. From the all-idle vector $I$, iterating $T_a$ from last letter to first gives every future comparison. A different choice of coordinates conjugates all these maps by one isometry. This is why matching the data suffices without matching coordinates.

### How many comparisons would be needed?

The full table at depth $n+1$ for $p$ labels has side $p^{n+1}$. With exact individual overlap queries a smaller certificate is possible. Keep a queue of independent words, starting with the empty word. Prefix each accepted word with each label once. Test every candidate against the current basis by measuring its norm and overlaps and checking the Schur complement. Compare words of different lengths by adding **trailing** idles to the shorter one. Accept only independent candidates. Stop once the queue is empty.

For final rank $r$ this takes at most $1+pr(r+1)$ complex entries, counting the start, the norm and at most $r$ overlaps for each extension. Breadth-first processing finishes at the first plateau depth, since the accepted words through a depth span all words up to that depth by induction. The measured coordinates of a rejected candidate suffice to propagate its extensions by linearity. No claim about the number of experimental repetitions needed to estimate these entries is implied. [Exact query check](sparse.py) · [Results](sparse.txt)

## 3. Recover products, adjoints and time

Write $\mathcal D$ for the unital algebra generated by all forward translates $\alpha^j(C_a)$. For the remainder assume reversible controls or a list containing the adjoint of every control. In the reversible case each inverse belongs to the algebra by the characteristic polynomial. Thus $\mathcal D$ is a star algebra.

At equality $T_e=\alpha$ takes $S_n$ into itself and is injective. Finite dimension makes it onto. Hence $R_{C_a}=T_a\alpha^{-1}$ on the space is right multiplication by $C_a$. Conjugating this map by the reconstructed shift gives right multiplication by any translate. Applying to the identity then proves $S_n=\mathcal D$. The opposite inclusion is immediate from the product formula.

The data determine ordinary multiplication by composing right actions in reverse order and extending linearly over spanning words. The trace is $\langle I,X\rangle$. In the trace inner product the adjoint of $R_X$ is $R_{X^\dagger}$ when the space is star closed, so $X^\dagger=R_X^\dagger I$. Negative translates follow by inverting $\alpha$. In particular, **time-ordered comparisons determine traces of products in arbitrary time order** under these assumptions. This is an inference from coherent data. It does not require performing a backwards physical trajectory.

If two models have the same table, the isometry mapping corresponding words to words fixes identity and intertwines the $T_a$. The argument shows that it preserves the products, adjoints, trace, tick and labels. [Algebra.lean](Algebra.lean) checks the multiplicative and star implications for an intertwining linear map on generated algebras. The finite-dimensional restrictions and their assembly with the return theorem are given here on paper. [recover.py](recover.py) performs reconstruction without the hidden matrices as inputs. Its comparison to the simulated device includes basis products, adjoints, negative shifts and out-of-time-order traces.

**Failure without adjoint closure.** In four dimensions choose $I,N=|0\rangle\langle1|$ as the controls. Compare tick permutations $`(0\,2)`$ and $`(0\,2)(1\,3)`$. In either case the translates of $N$ alternate between two orthogonal matrix units. Every product of two such units vanishes because each maps an odd index to an even one. Consequently all equal-duration tables match at every length. Yet

$$
\mathrm{tr}\big(N^\dagger N\alpha(N)^\dagger\alpha(N)\big)
$$

is one in the first model and zero in the second. This limits the stronger star conclusion. The finite return theorem still applies.

## 4. Where a subsystem comes from

Within the reconstructed algebra form the unital star algebra $\mathcal C$ generated by the original, untranslated controls. Its simple block sizes and the unnormalized traces of its minimal projections are now known. The matrix-unit decomposition of the original representation is

$$
\mathcal H\simeq\bigoplus_\lambda\mathbb C^{s_\lambda}\otimes\mathbb C^{d_\lambda},
\qquad
\mathcal C\simeq\bigoplus_\lambda M_{s_\lambda}\otimes I_{d_\lambda}.
$$

To obtain the decomposition, choose matrix units in each simple block. Pick orthonormal vectors in the range of one diagonal matrix unit. Transport them with the other units in that column. The matrix-unit relations make the resulting vectors orthonormal and complete in the block. Their original number is $d_\lambda$, the trace of that minimal projection.

A single full matrix block gives one signal factor and its multiplicity space, unique up to the corresponding changes of basis. Scalar controls give a trivial signal. Several central blocks give sectors that must be specified before one can speak of one factorization of that form. The tick can mix those sectors. There is no assertion of a unique partition independent of the chosen controls.

Suppose two sets of operations belong to two people. If their reconstructed full matrix algebras commute and together generate the whole matrix algebra, there is a joint tensor splitting with no extra factor. To see this, split the first algebra as above. The second lies in its commutant, hence acts only on the multiplicity space. Generation forces it to fill that space's entire matrix algebra. If either condition fails, that conclusion is unwarranted. Verifying the conditions requires **joint** comparisons. [Two-observer test](Together.md)

There is prior work on how access to observables can define subsystems. See [Zanardi on virtual subsystems](https://arxiv.org/abs/quant-ph/0103030) and [Zanardi, Lidar and Lloyd on observable-induced tensor products](https://arxiv.org/abs/quant-ph/0308043). Our question here is what finite comparison data suffice to reconstruct and test that structure under the programme's law. No claim of priority is made.

## 5. Connection to a laboratory opening

Suppose $\mathcal C=M_s\otimes I_d$ and the linear span of the individual actions contains the signal matrix units $E_{ij}$. This last condition is stronger than algebra generation. For $n$ signal passages, choose controls giving the following expression, dropping a common left $U$ at the last tick.

$$
E_{0 y_n} U E_{x_n y_{n-1}} U \cdots U E_{x_2 y_1} U E_{x_1 0}
=E_{00}\otimes A_{y_n x_n}\cdots A_{y_1 x_1}.
$$

Here $A_{yx}$ is the hidden block of $U$ from signal input $x$ to output $y$. The intermediate units reconnect the output of one slot to the next input. Taking pairwise traces and dividing by $d$ gives the complete record Gram of [the R347 paper](../Inside-R347/Paper.md) for initial hidden state $I_d/d$. This is a linear combination of equal-duration overlaps. It does not require applying a nonunitary matrix unit as a deterministic gate.

Allowing arbitrary outer endpoints gives the entire span $`M_s\otimes S^{\rm hidden}_n`$ after stripping that last common unitary. Thus the rank after $n+1$ whole-system actions is $s^2$ times the hidden product rank at length $n$. This is one way to connect the two rank tests. [The sharper signal proof](Sharp.md) works also for an arbitrary positive definite preparation. It uses a direct two-ended construction and needs only the signal history Gram at the first equality.

**The remaining distinction.** Equal durations determine $\alpha$ on the recovered algebra, while the full $U$ may still be ambiguous. [A comparison of different elapsed times](Cycles.md) identifies exactly which extra complex data fix this ambiguity in finite dimension. The existence of a physical reference for that comparison is a separate question.

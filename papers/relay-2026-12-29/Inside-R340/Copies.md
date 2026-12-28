# How a future record constrains a present transition

**Daniel John Murray · Bounded Observer · R340 · A sharp finite bound and a static writer**

[Guide](README.md) · [Calculation](copies.py) · [Results](copies.txt) · [Sharing a question](Records.md)

A source can start in either of two states. Much later nine separate readers can each tell which it was. No term of the fixed dynamics ever touches more than two of those readers at once. What must have been true **at the source**, before anyone read it?

In the model below, four successive derivatives of a particular transition amplitude had to vanish. The fifth may be nonzero. A clock that actually writes all nine records attains this limit. There is no influence travelling backwards in time. These are two tests of one unchanging generator.

## 1. Statement

Let $x,y$ be orthogonal unit launch vectors in a finite world. Include the writer, clock, blank memory and unused environment. A common mixed blank can be purified with an untouched register. Take a single time-independent Hermitian generator $H=\sum_a h_a$ and evolution $U(t)=\exp(-itH)$ in units with $\hbar=1$.

At one common time $T$ there are $m$ disjoint tensor registers. Each one alone distinguishes $X=U(T)x$ and $Y=U(T)y$ perfectly. Arbitrary basis choices, correlations and unequal register sizes are allowed. No independence of the errors is inferred. Each term $h_a$ acts trivially on all except a set $S_a$ of at most $k$ of the registers. It may act on uncounted systems including the source or clock. This is a restriction on interactions, with no spatial coordinates or distances.

Put $q=\lceil m/k\rceil$, for $1\le k\le m$. Then

```math
\boxed{\ \langle x|H^n|y\rangle=0\quad(0\le n<q)\ } .
```

One can replace $q$ by the smallest number of supports $S_a$ whose union covers all readers, with infinity if there is no cover. Thus the first nonzero Taylor power of $f(t)=\langle x|U(t)|y\rangle$, if finite, is at least $q$. This is a transition between the **complete launch vectors**. It is not the probability of a flip of the source with arbitrary changes elsewhere. Its square modulus is a return probability for preparation $y$ and a test for $x$.

## 2. Proof

A reader $j$ has an effect $M_j$ with $M_jX=X$ and $M_jY=0$ by perfect distinguishability and positivity. Every operator $O$ missing this reader commutes with the effect. Consequently $\langle X|O|Y\rangle=\langle X|M_j O|Y\rangle=0$. Every length-$`n`$ product in the expansion of $H^n$ misses some reader if $`nk<m`$. This argument permits a different missing reader for each product and requires no commutation between terms. Sum the zeros. Finally $U(T)$ commutes with $H^n$, so the matrix element at launch is identical.

For two readers and additive conserved quantities this is closely related to the distinguishability restriction of [Miyadera and Imai](https://arxiv.org/abs/quant-ph/0605213) and [their interaction bound](https://arxiv.org/abs/quant-ph/0608218). The questions here are the order of the first transition, its relation to the finite return rank and whether the bound can be met by an autonomous writer. The argument is also the off-diagonal part of a quantum code distance calculation. The diagonals need not agree, since the readers distinguish the labels.

## 3. Consequences for an observer with finite data

* **Short times.** Write $\Delta$ for half the spectral width of $H$. Subtracting the spectral midpoint changes only a phase and preserves the zero moments. The integral Taylor remainder with a unitary last factor gives $|f(t)|\le(\Delta |t|)^q/q!$. A positive transition probability $P(t)$ therefore requires $\Delta |t|\ge(q!\sqrt{P(t)})^{1/q}$. This is a bound on size at fixed time, not an interval of exact silence.
* **Return rank.** Let $r$ be the dimension spanned by $y,Hy,H^2y,\ldots$. Equivalently it is the number of distinct energies with nonzero weight in $y$, by the Vandermonde determinant. It is also the supremum of the ranks of the finite return tables $\langle y|U(t_j-t_i)|y\rangle$. Those are Gram matrices of $U(t_i)y$, whose span is the same by differentiation and finite-dimensional closure. If $r\le q$, then $f$ vanishes identically. Thus **a single observed nonzero cross return implies $m\le k(r-1)$**. A finite sample supplies only a lower bound on rank unless more is known. Mistaking a sampled rank for an upper bound reverses the test.
* **The first moment.** For $m>k$ the compressed generator on the launch pair must be diagonal. If $H$ at launch compresses to a bare qubit Hamiltonian plus a scalar, the question being copied must commute with that Hamiltonian. A finite prepared reference by itself cannot evade this exact statement. A cancelling interaction in the launch compression can. This is an alternative to the covariance premise in [Records](Records.md), with different physical requirements.

[Copies.lean](Copies.lean) proves the vanishing for $`nk<m`$ and transports it through a common isometry commuting with the generator. It needs only that a term commute with each reader outside its support. Even a tensor geometry can be replaced at this step by incidence data saying which operations can affect which readouts.

## 4. Imperfect readers

Suppose each reader has balanced error at most $\delta\le1/2$ on the same two labels. For an omitted reader write $\alpha,\beta$ for its errors on the individual launches. Insert its effect and the complementary effect into the transition. Commute their square roots past $O$ and apply Cauchy–Schwarz. The result is

```math
|\langle X|O|Y\rangle|\le\|O\|(\sqrt{(1-\alpha)\beta}+\sqrt{\alpha(1-\beta)})
 \le 2\sqrt{\delta(1-\delta)}\|O\| .
```

For the last step the squared expression in parentheses plus $(1-\alpha-\beta)^2$ is at most one. This follows by expanding and subtracting the nonnegative square $(\sqrt{\alpha(1-\alpha)}-\sqrt{\beta(1-\beta)})^2$ from one.

Write $`J=\sum_a\|h_a\|`$. The triangle inequality over products gives

```math
|\langle x|H^n|y\rangle|\le 2\sqrt{\delta(1-\delta)} J^n,\qquad 1\le n<q .
```

This conservative estimate uses the actual decomposition. For a measured normalized moment $\mu=|\langle x|H^n|y\rangle|/J^n$ at such an order, at least one reader has error at least $(1-\sqrt{1-\mu^2})/2$ if $J>0$. No products of error probabilities were assumed. Small individual errors need not yield exact zeros.

## 5. A static writer attaining the first allowed power

Take $m\ge2$, first with $2\le k\le m$. Use $m$ qubits, the first holding the source bit $b$ and the rest blank. All $m$ count as readers, so $m-1$ records will be new. Use one extra clock with sites $0,\ldots,L$, where $L=m-1$. The clock is uncounted. The following construction uses time-independent couplings. It is an existence proof with engineered controls.

Partition the bits into $q$ consecutive blocks of at most $k$, filling each block except possibly the last. Define $G$ as the sum over blocks of the product of Pauli X flips on that block. These products commute and square to identity, so $\exp(-i\pi G)=(-1)^q I$. Between uniform strings of zeros and ones the amplitude at time $t$ is $(-i\sin t)^q$.

Construct a reversible circuit taking $b^m$ to $b0^{m-1}$.

1. In each block use its first bit to control a flip on each other bit, once. This leaves just the first bit of each block carrying $b$.
2. In decreasing order of the remaining representatives, use the preceding representative to control a flip on the current one. This clears all but the first.

There are $L$ controlled flips. Let $F_0$ be this entire circuit, $F_1$ the circuit with its last gate deleted, and so on to $F_L=I$. At every prefix, conjugating a block flip by that prefix still gives a flip on at most $k$ bits. During the first stage its support only shrinks. After that stage it is a single flip on a representative. The decreasing order in the second stage can spread this flip to its successor only, since the successor has already had its turn as a control if it had one.

Take the clock matrix $C$ with zero diagonal and nearest-site couplings $\sqrt{(j+1)(L-j)}/2$ between $j$ and $j+1$. On the symmetric subspace of $L$ auxiliary qubits this is the sum of $X/2$ on those qubits in the normalized weight basis, as follows by counting single flips. Hence at time $\pi$ the clock transfers from zero to $L$ with amplitude $(-i)^L$, and its return amplitude at either endpoint is $\cos^L(t/2)$.

With $F=\sum_j |j\rangle\langle j|\otimes F_j$, use

$$
H=F(C\otimes I+I\otimes G)F^\dagger .
$$

Its diagonal clock blocks are exactly the prefix conjugations above. Each clock hop carries $F_{j+1}F_j^\dagger$, one controlled flip touching two readers. Group each hop with its adjoint. Thus every term touches at most $k$ readers. This counts the clock separately. In particular the physical term for a controlled hop can involve a clock and two registers.

Starting at clock zero on $b0^{m-1}$, undoing $F$ in the calculation gives $b^m$. Evolution for $\pi$ transfers the clock and restores every bit up to a common phase. At the far endpoint $F_L$ is identity. The final state has all $m$ records as promised. At launch, the exact cross amplitude and first nonzero moment are

$$
f(t)=\cos^L(t/2)(-i\sin t)^q,\qquad
\langle x|H^q|y\rangle=q! .
$$

For nine readers and two-reader terms, $q=5$. The fifth moment is $120$ in the chosen energy units. It is a coefficient multiplied by a factorial, never a probability. At $t=0.71$ the amplitude modulus is about $0.07031$. The exact writing at $\pi$ coexists with this earlier transition.

### One reader per term

With $k=1$ use $m$ uncounted blank auxiliary bits. Use single flips on the readers in $G$. In the circuit defining $F_0$, swap each reader into its own auxiliary, clear all but the first auxiliary by flips controlled by the first, then swap that bit back to the first reader. This takes $L=2m$ gates. Each gate touches at most one reader. Each initial single flip first moves onto a single auxiliary. During the controlled flips it can spread only inside the auxiliary bank. The final swap can reach only one reader. Thus the same formula attains $q=m$ with an explicitly larger writer.

### Limits of the construction

The elapsed time $\pi$ does not give free copying at any size. The clock norm grows as $L/2$ and the other part has norm $q$. Rescaling to a fixed spectral width increases the writing time. Testing the return to a launch can be experimentally costly. The device preserves the classical label when read at the specified moment. A superposition becomes a superposition of two record strings, with no independent local copies of its relative phase. There is no proof of lasting storage or autonomous reset. The count bound supplies a falsifiable restriction on a fixed model, without explaining the origin of a particular physical interaction.

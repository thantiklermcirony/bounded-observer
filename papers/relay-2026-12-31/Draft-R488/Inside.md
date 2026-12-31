# An internal comparison driven by one fixed Hamiltonian

**R488 · A constructed realization and its measurement cost**

[Main model](Main.md) · [Complete example](autonomous.py) · [Transcript](autonomous.txt) · [Formal components](Panel.lean)

Can a finite machine make the comparison without someone outside preparing each singlet and deciding when to open and close a gate? This construction can. It starts with a pair of ordinary energy labels, an interior ladder level, a lag label, a pointer blank and a path at its first site. One static Hamiltonian prepares the pair, carries out two visits and moves the answer into the pointer. The lag label and the working pair return to their initial states at the output. The pointer now carries a record.

The machine **implements the phase of a specified number of relative steps**. It does not time an unknown duration of common free evolution. The relative step is built into its couplings, and an unknown lag is encoded as an initial internal displacement. A clock in laboratory seconds has not been derived.

## 1. Conserved energy and internal displacement

Let the carrier gap and the spacing of a three-level register be $g$. Use the shell of bare energy $2g$ with basis
$$
u=|01,1\rangle,\quad v=|10,1\rangle,\quad a=|11,0\rangle,\quad b=|00,2\rangle .
$$
The extra path, lag and pointer labels have zero bare energy. Put $S=(u-v)/\sqrt2$ and $T=(u+v)/\sqrt2$. Visits on the first and second carriers give the permutations $`A=(u\,a)(v\,b)`$ and $`B=(u\,b)(v\,a)`$ in this shell. Up to a scalar, the relative step on the register is
$$
V=\mathrm{diag}(1,1,e^{i\phi},e^{-i\phi}).
$$
Equivalently the relative generator on this shell is $(H-G_1-G_2)/2$. The bare energy sum itself is a scalar here and cannot give the required signal.

Give the lag register $M$ positions and start it at $`n\in\{0,\ldots,M-1\}`$. All initial positions use the following **same sequence of edges**.

1. Map $u,v$ to $S,T$ respectively, leaving $a,b$ unchanged. Start from $u$ and a blank pointer.
2. Apply the first visit $A$.
3. Use $M$ identical edges. On each, apply $B$ when the current lag label is zero and $V$ otherwise. Decrement the label modulo $M$ in either case. The lag label returns to $n$. Exactly $n$ relative steps precede $B$. The remaining steps act trivially on the returned register.
4. In the three-state pointer use labels blank, return and escape. Exchange $S$ with blank pointer and $u$ with return pointer, and likewise $T$ with blank and $u$ with escape. These exchanges are between two orthogonal pairs of joint states. Complete by identity on their complement.

The state just before writing is
$$
BV^n A S=-\cos(n\phi)S+i\sin(n\phi)T .
$$
After writing, the work is $u$ and the pointer carries these two amplitudes. The machine has transferred the state to a new degree of freedom. The transfer is unitary. A measurement in the label basis produces the advertised probabilities. Extra blank two-state registers may copy the **labels** with controlled permutations, creating correlations before any reading. They do not copy arbitrary quantum states.

## 2. One generator instead of a sequence supplied at run time

Include $r$ sites with complete output, counting the first one just after writing. Use $D=M+3+r$ path sites and put identity on the remaining $r-1$ edges. For the edge unitaries $O_j$ above set
$$
H_{\rm full}=E_0+J\sum_{j=0}^{D-2}
\left(|j+1\rangle\langle j|\otimes O_j+|j\rangle\langle j+1|\otimes O_j^\dagger\right)
$$
with $J>0$. Each edge preserves the bare energy $E_0$. Define $P_0=I$, $P_{j+1}=O_jP_j$, and $W=\sum_j|j\rangle\langle j|\otimes P_j$. Removing the bare scalar, the generator is exactly the path adjacency times $J$ conjugated by $W$. In particular the work at site $j$ is $P_j$ applied to its initial state at every time that site has nonzero amplitude.

The path distribution is independent of the lag. The pointer is blank at all pre-output sites. At every time with a positive chance of a record, the conditional escape probability is $\sin^2(n\phi)$. The same is true for any distribution of inspection times with positive total readiness. The unconditional law includes the blank outcome. With the inspection time uniform over an increasingly long interval, the limiting chance of readiness is
$$
\frac{r+1/2}{D+1}.
$$
Indeed the path eigenvectors have components $\sqrt{2/(D+1)}\sin(\pi l(j+1)/(D+1))$ for $1\le l\le D$. The eigenvalues are distinct, so time averaging keeps their diagonal contributions. From an end launch the mean probability at each interior site is $1/(D+1)$ and at each endpoint $3/[2(D+1)]$, by summing the products of the two squared sines. Exactly one endpoint is ready. With nine lag choices and 120 ready sites this is about 90.6%. With 1,200 ready sites it is about 98.97%. These are different finite machines. A long mean gives no lower bound at a particular inspection time.

## 3. Where an observer still pays

On the specified shell let $F$ be a pointer-only effect. Write $b,y,z$ for its diagonal responses on blank, return and escape. All edges except the write commute with $F$. Take the matrix element of the commutator across the write edge from its input to the corresponding output. It equals $J$ times the difference of the two diagonal responses, up to sign. Consequently, in operator norm,

```math
\frac{\|[H_{\rm full},F]\|}{J}
\ \ge\ \max\{|y-b|,|z-b|\}\ \ge\ |y-z|/2 .
```

This uses only the displayed basis states and holds for effects with off-diagonal entries too. For a diagonal effect the write is a pair of disjoint exchanges, so the first bound is exact. A sharp return test that rejects blanks costs $J$. Accepting a blank with probability one half reduces the smallest cost for unit contrast to $J/2$. If the blank and escape false-positive probabilities are at most $e$ and the return true-positive probability is at least $1-e$, the cost is at least $J(1-2e)$.

Thus no effect confined to this pointer and commuting with the full generator can distinguish those two written labels. More generally its expectation stays equal to its blank value on every launch, by invariance. This commutator is a compatibility measure in energy units. It is not the mean work of operating a detector. Access to the path, a separate reference or a different mechanism can change the question.

For one exact path eigenmode $l$ let $r_l$ be its weight on ready sites. A sharp projection onto the ready region, conditional on success, stays in the original full energy with probability $r_l$. In the conjugated basis this is the ordinary normalized projection of one sine eigenvector onto the ready sites, with overlap $\sqrt{r_l}$ with the original vector. The read can therefore disturb even a stationary history. The unitary machine also propagates back and can erase the pointer. A lasting sequence of records requires additional storage.

## 4. What was checked and what was borrowed

[The direct simulation](autonomous.txt) propagates a 1,080-dimensional matrix for five lag labels at 51 times, keeps the blank outcome and checks all 18 sine modes of that design. The input state and the edges are supplied. The path is nearest-neighbor in its program coordinate. The gates also couple the work and lag registers. No spatial locality claim about a fundamental Hamiltonian is made.

The construction uses established Hamiltonian computation and output padding. See [Nagaj and Wocjan](https://arxiv.org/abs/0802.0886), [Caha, Landau and Nagaj](https://arxiv.org/abs/1712.07395) and the programme's [earlier programmed apparatus](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R415/Apparatus.md). The restriction on an invariant observer is related to the [earlier readiness obstruction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R417/Invariant.md). Here the lag comes from a cyclic offset and the price can be calculated directly on the one edge that turns a blank into a record.

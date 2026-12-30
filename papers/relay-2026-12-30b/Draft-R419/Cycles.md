# The price of forgetting one connection

**Daniel John Murray · The Bounded Observer · R419 · 30 December 2026 · Written results for review**

[Guide](README.md) · [Three paths](Game.md) · [One bit](Bit.md) · [One qubit](Qubit.md) · [Route checks](route.py) · [Cycle checks](cycles.py)

A program stores a connection between two neighbours. Later someone names one endpoint and asks for the other. The program must write its record **before** finding out which endpoint will be named. On a ring, one bit always suffices if the ring has even length. Change its length by one and the answer changes. Every local query still has exactly two possible answers.

This gives two versions of one question. What must the observer retain before learning what it will have to do?

* **Routing.** Read the endpoint as an ordinary label and answer with its partner.
* **Coherent return.** Act on an unknown input in the [return game](Game.md). Sometimes it is one endpoint. Sometimes it is a sum or difference of both. The device must preserve the signs' interference to score well.

In both tasks the edge is uniform. For routing the queried endpoint is conditionally uniform. For coherent return the two endpoints each have conditional probability $1/6$, the two signs each $1/3$. The record depends only on the edge. There is no extra message about the query or shared entanglement unless explicitly supplied.

## 1. Exact scores on a cycle of length $n\ge3$

For even $n$ all four optima are 1. For odd $n$ put $c_n=\cos(\pi/(2n))$.

| Best probability of success | One classical bit | One qubit |
|---|---:|---:|
| Routing | $1-1/(2n)$ | $(1+c_n)/2$ |
| Coherent return | $1-(5-2\sqrt2)/(6n)$ | $(2+c_n)/3$ |

One classical bit with any amount of prior finite shared entanglement has the optima in the qubit column. One shared Bell pair suffices. In the coherent task, measuring an unassisted qubit **separately before** touching the input, then retaining only the measurement result, gives the classical-bit optimum by the payoff argument in [section 3](Qubit.md). That ordering restriction is essential. Routing allows the measurement to depend on the queried endpoint.

On a triangle the ordinary software test permits just six queries, ordered by the stored connection and the endpoint supplied later. A one-bit record can answer five of them. [Exhaustive enumeration](route.txt) checks every encoder and decoder for record sizes one, two and three. No learning algorithm receiving the same record can beat that optimum.

For odd cycles the coherent-return failure probability is proportional to $1/n$ for an ordinary bit. For a qubit it is $(1-c_n)/3\sim\pi^2/(24n^2)$. The bit can concentrate its errors at one collision. The optimal qubit spreads a small mismatch over every vertex. This separation uses exactly the same set of possible future questions.

## 2. The classical collision

Condition on all independent random seeds. A deterministic bit assigns one of two colours to each edge. Alternation works perfectly on even cycles. On an odd cycle a vertex must have two incident edges of the same colour. Those two routing questions have identical inputs and different answers, forcing at least one wrong case among $2n$. Alternating until one collision remains attains that bound.

In the coherent task the two edges meeting at the collision are precisely the grouped-edge experiment of [the bit proof](Bit.md). Their conditional average score is at most $`q_*=(7+2\sqrt2)/12`$ even when extra output paths exist. All other edges can score at most 1. The global optimum is at most $`1-2(1-q_*)/n`$. In a colouring with a single collision the offending colour consists of a two-edge path and disjoint isolated edges. For that message implement the optimal grouped channel on the path and swaps on the isolated edges. For the other message use disjoint swaps. Any unused input can be completed to a channel. This attains the bound. Separate components of one colour are never coherently compared by the test.

## 3. Why the same cosine controls both quantum tasks

At vertex $i$ let $T_i$ be half the trace norm of the difference between the programs of the two incident edges. The best binary decision with equal priors succeeds with probability $(1+T_i)/2$ by taking the positive spectral projector of the difference. For a fixed program assignment put $p=1/2+\sum_i T_i/(2n)$. This is the best routing score.

Any coherent processor has mean score $s\le(1+2p)/3$. To see it, on a basis input guess the partner from the outgoing path, splitting any stay or exit from the two neighbours equally. In the notation of [the qubit proof](Qubit.md), the edge score is

```math
 s_{ij}=\tfrac13+\tfrac16(2\mathrm{Re}\,\langle a,b\rangle+\|c+d\|^2)
 \le\tfrac13+\tfrac16(\|a\|^2+\|b\|^2+2\|c\|^2+2\|d\|^2).
```

The added term is at most one third of the sum of the two correct routing probabilities for that edge. Average over edges and use the optimal binary decisions. In particular on a triangle a bit gives a routing ceiling of $8/9$ **for the coherent score**. The true coherent optimum falls short by $(3-2\sqrt2)/18$. Good routing alone need not preserve the sign.

For qubits, label edges cyclically by $j$ and let $r_j$ be their Bloch vectors. Then $`2T_i=\|r_{i-1}-r_i\|`$ and $`\|r_j\|\le1`$. On an odd cycle,

```math
 4\sum_i T_i^2\le 4c_n^2\sum_j\|r_j\|^2\le4nc_n^2 .
```

Indeed the cyclic difference multiplies Fourier mode $k$ by $1-e^{2\pi\mathrm i k/n}$. The largest squared modulus is $4c_n^2$. Apply Parseval in each coordinate. Thus $\sum_i T_i\le nc_n$ by Cauchy–Schwarz. The same vector inequality works for one bit assisted by entanglement. In the [assisted proof](Bit.md) replace $r_j$ by the Hilbert–Schmidt vector $(2A_j-I)\sqrt\sigma$. It has norm at most one, and its consecutive distances dominate $2T_i$. This proves both upper bounds without restricting the dimension of the shared state.

**Attainment.** For odd $n$ put $\beta=\pi-\pi/n$. Give edge $j$ the real unit vector $(\cos(j\beta/2),\sin(j\beta/2))$. The Bloch vectors turn by $\beta$ at every step and close around the cycle. Every $T_i=c_n$. Each vertex has an orthonormal decision basis $w_{i\to j}$ for its two neighbours. Correct decisions on both pure states have equal probability $p=(1+c_n)/2$, by reflection symmetry exchanging the two rays. Choose phases so the intended amplitudes are both $\sqrt p$.

One channel suffices. Give edge $ij$ the Kraus operator
$$
 K_{ij}=|j\rangle\langle i|\otimes\langle w_{i\to j}|
 +|i\rangle\langle j|\otimes\langle w_{j\to i}|.
$$
The bases imply completeness. A single endpoint always leaves. On a signed state the true edge swaps the two amplitudes with factor $\sqrt p$. The other terms leave the pair. Hence $s=(1+2p)/3$. Since all program vectors are real, the [one-bit remote preparation](https://arxiv.org/abs/quant-ph/9907022) attains this same score with one shared Bell pair. On even cycles use two orthogonal alternating programs.

## 4. The record that survives in the machine

**An optimal qubit processor on every odd cycle requires at least three orthogonal dimensions in its discarded system, and three suffice.** Count the entire environment of an isometric realization with pure initial ancillas. The designated output consists of the path levels. The processor is fixed across all inputs.

At equality the norm and Cauchy bounds force every Bloch vector to have unit length and every $T_i=c_n>0$. Each optimal binary decision is a unique pair of complementary rank-one projectors. The operator assigned as a half-guess to both outcomes must vanish because it lies below both projectors. Thus only actual transfers to neighbours occur. Each transfer map has a rank-one effect and sends its selected component to a fixed unit environment vector. Equality of the two transfer amplitudes on the true edge identifies these unit vectors in both directions after choosing phases as above.

Two edges incident at a vertex have orthogonal environment vectors. Indeed their other endpoints have just that one common output neighbour on any odd cycle, including the triangle. Isometry between those two input columns forces the cross term there to vanish. In dimension two successive orthogonal rays would alternate, impossible around an odd cycle. Three dimensions suffice by assigning a three-colouring of the edges to orthogonal environment axes, sharing an axis only between disjoint edges. Sum the displayed Kraus operators within each colour. Cross terms in completeness vanish on disjoint edges, and the return on each tested pair is unchanged. In an isometric implementation this gives a fixed map from $2n$ to $3n$ dimensions. With an agreed embedding it extends to a unitary by completing orthonormal bases. A Hermitian logarithm gives a finite time-independent generator at one duration. Its choice and the cost of supplying the states remain open.

## 5. Context and reproduction

The cosine is familiar from [Wehner's bound on chained correlations](https://arxiv.org/abs/quant-ph/0510076). This experiment is a communication and return task with trusted preparations. It is not a Bell test. The distinction here is between reading a label and acting coherently on a state. The perfect classical case is edge colouring. For general connections, a perfect quantum program requires orthogonal states on incident edges by the common-endpoint argument in [the game](Game.md). Conversely choose a unit vector for each edge, orthogonal on incident edges, use it for both endpoint bras in the Kraus formula and complete on the unused inputs. This relates to [conflict graphs in communication games](https://arxiv.org/abs/2608.05092). No priority claim is made.

[Six queries](route.py) · [Output](route.txt) · [Full cycles](cycles.py) · [Output](cycles.txt). The proofs are on paper. All checks use synthetic systems.

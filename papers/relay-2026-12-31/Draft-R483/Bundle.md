# An entire bundle can carry what every smaller group loses

**Daniel John Murray · Bounded Observer · R483 · Written proof and finite tests**

[Main paper](Main.md) · [The six science paths](../Draft-R482/Moving.md) · [Hard alternatives](../Draft-R482/MovingCost.md) · [Calculation](bundle.py) · [Transcript](bundle.txt)

For three moving qubits the missing comparison passes through a single number. Four moving qubits still give only triple tests. **Five can transmit the comparison even when every proper subset completely erases its inputs.** For three-level carriers the same phenomenon starts at four. The extra information is a correlation among the motions in one visit.

## A test for any number of parallel transmissions

Two laboratories have the real swap controls of the main paper, local storage, fresh mixed carriers and free classical communication. They have no other shared reference. Each visit has one use of each of $m$ parallel links between the two laboratories, with directions fixed in advance. They carry product unitary motions with a joint probability law independent of the science paths and unobserved by the laboratories. Each visit draws afresh. Prior records are classical. Allow storage until all local comparisons can be completed. Include every link used to share a reference.

Read the cut from A to B. Use the actual unitary on each forward wire and its adjoint on each reverse wire. Write $V$ for their tensor product and $\Phi(M)=\mathbb E[V M V^\dagger]$. For a permutation $\pi$ of the $m$ slots let $P_\pi$ move each factor to its image. Put
$$
 G_\pi=\frac{P_\pi-P_{\pi^{-1}}}{2i},\qquad
 C_{\sigma\pi}=\mathrm{Tr}\big(G_\sigma\Phi(G_\pi)\big).
$$
The entries are real. No linear independence of these matrices is required.

**Criterion.** The five R482 means can be recovered uniformly over science ensembles from exact probabilities if some entry of $C$ is nonzero and its value is known. If $C=0$, there are different science ensembles with identical transcript laws for every allowed protocol, even given the full link law. This is an exact yes-or-no test for a specified link law. It gives no calibration of an unknown nonzero coefficient.

**Necessity.** Use [the alternatives that differ only in order](../Draft-R482/MovingCost.md). The science output difference for any permitted preparation with no retained quantum side system is a scalar times $L\otimes L$ with $L=G_{(123)}$. Fix a transcript. As in the cut proof, contract each side with its $L$ using the trace pairing on open wire legs. The two resulting Hermitian, purely imaginary matrices commute separately with all collective rotations. Each is a real linear combination of the $G_\pi$. Indeed the commutant is spanned over the complex numbers by the permutations. Taking the imaginary skew part gives that claim. [Collins and Śniady, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4)

Link averaging thus pairs the two matrices through $C$. A skipped wire contributes an identity leg. Adaptation fixes the branch tensors once the transcript is fixed, so no conditioning on the hidden draws enters this unnormalized calculation. When $C=0$, every such difference vanishes. Independent repetitions with classical records preserve equality.

## Why every entry is operational

A signed preparation is a linear combination of actual unnormalized output states, using recorded outcome weights. A signed effect works the same way for measurements. Overall factors can be restored in the weights. There are no physical states with negative probabilities.

**Local synthesis.** Every real symmetric element of the real permutation span on finitely many carriers admits a signed preparation and a signed effect, using extra local mixed carriers as needed. This is a span statement. The number and size of weights can grow rapidly.

1. Identity and swap are available directly. On three slots $H=(R+R^\dagger)/2$ is available from successive adjacent signed swaps, where $R$ is a cycle. For $Q=R-R^\dagger$, the seven-carrier identity of the main paper gives $Q\otimes Q$ on any two disjoint triples. Reversing a measurement sequence interchanges effect and preparation up to the mixed-state normalization, because each parity projection is self-adjoint.
2. A second way to obtain $Q\otimes Q$ follows from [R482, section 3](../Draft-R482/Moving.md). Its two effects obey $E_1+2E_2=Q\otimes Q/8+Z$ with every permutation term in $Z$ fixing some slot. For each slot $j$ apply $\mathrm{id}-\Omega_j$ in the signed calculation, where $\Omega_j$ discards that slot and inserts $I/D$. Expand the product as a signed sum of physical replacements. This kills $Z$ and preserves $Q\otimes Q$ because $Q$ has zero partial trace on each slot. Multiply by eight. No assumption on the eventual input is needed.
3. Join two disjoint cycles by tracing one leg from each against a swap. This gives a longer cycle. For example

```math
 \mathrm{Tr}_{xy}\!\left[S_{xy}
 \big(P_{(a\,b\,x)}\otimes P_{(y\,c\,\ldots\,z)}\big)\right]
 =P_{(a\,b\,c\,\ldots\,z)} .
```

The trace equates the output on $x$ to the input on $y$ and conversely. There is no closed free index. This is exactly measuring the parity on the two legs with sign weight and discarding them. Iterating gives any cycle from triples, and disjoint cycles give any permutation.
4. In this expansion take the half-sum of a permutation and its transpose. Transposing the whole construction reverses each constituent cycle because all contracted swaps are symmetric and act only on discarded legs. Expand each triple as $H+Q/2$ or $H-Q/2$. Terms with odd numbers of $Q$ cancel. Pair the remaining $Q$ factors **before** making the joins, when the triples are disjoint, and use step 1 or 2. This constructs each symmetric half-sum, hence their real span. Reversing the network gives the effect version, with mixed-state factors restored.

In particular $L\otimes G_\pi$ is real symmetric. Prepare it at A in the signed sense, keep the triple and send the other $m$ carriers. For a reverse wire B prepares a signed swap pair $S/D^2$, keeps one and sends the other to A. A contracts it against the corresponding prepared leg by a signed swap. The trace pairing implements the adjoint motion with known factor $D^{-2}$, restored in the weights. At A measure $L\otimes L$ on the science triple and retained triple. At B measure $L\otimes G_\sigma$ on its science triple and the delivered legs. The effective science observable after restoring all factors is

```math
 \mathrm{Tr}(L^2)\, C_{\sigma\pi}\ (L\otimes L).
```

The product of the three initial science-pair signs inserts the exchange divided by $D^6$. Its joint expectation with this observable is $`\mathrm{Tr}(L^2)C_{\sigma\pi}\,\mathbb E(T-K)/(2D^6)`$. Thus any known nonzero entry suffices. The three pair means and the sum $T+K$ already have separate real readouts.

## Why four qubits still reduce to triples

In a tensor product of Pauli matrices and identities call the set of nonidentity factors its support. Under transpose followed by conjugation by $Y$ on each qubit, a basis tensor of support size $s$ gets sign $(-1)^s$, by direct multiplication of the three Pauli matrices. Each $G_\pi$ gets sign $-1$ because it is skew under transpose and invariant under collective $Y$. Only odd support occurs.

Each exact-support projection preserves collective invariance and transpose parity. It is a product of the maps $\Omega_j$ and $\mathrm{id}-\Omega_j$ above. Support one has no invariant traceless direction. Support three has just the skew cycle direction. Conjugation by product unitaries preserves exact support, so distinct supports have zero pairing. For $m=4$ all of $C$ therefore vanishes exactly when the four triple visibilities vanish. More generally an even number of qubits cannot give a signal invisible to every proper subset. This parity argument is specific to two-level carriers.

## Explicit distributions with no useful proper subset

Take all links forward. The following construction works for every odd $m\ge3$ at $D\ge2$, and every even $m\ge4$ at $D\ge3$. Write $\omega=\exp(2\pi i/D)$, $X|j\rangle=|j+1\bmod D\rangle$, $Z|j\rangle=\omega^j|j\rangle$ and $W(a,b)=X^aZ^b$. Use $e=(1,0)$ and $f=(0,1)$. Form a list $p_j=(a_j,b_j)$ starting with

* $e,f,-e-f$ for odd $m$,
* $e,f,-e,-f$ for even $m$.

Append $e,-e$ pairs up to length $m$. All labels are read modulo $D$. Draw the $m$ motions $W(s_j,t_j)$ uniformly subject to the single condition
$$
                \sum_j (t_j a_j-s_j b_j)=0\pmod D .
$$
On deleting any one wire there are exactly $D$ choices for its two coordinates given all the others, since some coefficient on that wire is $\pm1$. Every proper marginal is independent uniform. Averaging on those wires destroys every traceless input and all its correlations with anything retained. Indeed conjugation multiplies $W(a,b)$ by $\omega^{ta-sb}$, which averages to zero for every nonidentity basis element under the unrestricted uniform draw.

On the full bundle this average is an orthogonal projection onto the span of

```math
             B_k=\bigotimes_j W(k a_j,k b_j),\qquad 0\le k<D.
```

To check this, eliminate $t_1$ using the condition. In the exponent for any test string subtract the matching multiple of that condition to cancel its $t_1$ term. Unless the entire exponent vanishes modulo $D$, one free coordinate averages it to zero. This also works in composite dimensions. The $B_k$ are orthogonal and have squared norm $D^m$.

Take $G$ for the cycle of all $m$ slots. The two traces of the opposed cycles against $B_k$ are traces of products in opposite orders. The labels sum to zero, so each product is scalar, and its trace has magnitude $D$. Since
$$
 W(a,b)W(c,d)=\omega^{bc}W(a+c,b+d),
$$
the two phases differ by $\pm 2\pi A k^2/D$, where $`A=\sum_{j<l}(a_j b_l-b_j a_l)`$ is one for the odd list and two for the even list. The appended pairs contribute zero. Thus $|\mathrm{Tr}(G B_k)|^2=D^2\sin^2(\pi A k^2/D)$. Also $\mathrm{Tr}(G^2)=(D^m-D^{\gcd(2,m)})/2$ by counting cycles of the squared permutation. Consequently
$$
 \frac{\mathrm{Tr}(G\Phi(G))}{\mathrm{Tr}(G^2)}
 =\frac{2D^{2-m}}{D^m-D^{\gcd(2,m)}}
    \sum_{k=0}^{D-1}\sin^2(\pi A k^2/D).
$$
The $k=1$ term alone proves positivity in the stated ranges.

| Levels | Wires | Equally weighted link tuples | Full cycle ratio |
|---:|---:|---:|---:|
| 2 | 4 | 128 | 0 |
| 3 | 4 | 2,187 | $1/216$ |
| 2 | 5 | 512 | $1/120$ |

For five qubits the simpler $G=L\otimes(S-I/2)$ gives **$1/18$**. To see the improvement, the only surviving nonidentity string is proportional to $X\otimes Z\otimes Y\otimes X\otimes X$. The squared overlap of $L$ with the first three factors is four by the two oriented traces. That of $S-I/2$ with $X\otimes X$ is also four. The string has squared norm 32 and each observable factor has squared norm three. The normalized projection is $16/(32\cdot3\cdot3)=1/18$.

The [exact calculation](bundle.py) enumerates every tuple in the table, tests every single deletion for uniformity, and applies each motion to computational-basis matrix entries to evaluate the ratios. It also checks the cycle join at lengths four to seven in dimensions two and three. See the [recorded results](bundle.txt).

The disappearance occurs **after averaging unrecorded motions**. Individual draws need not have silent triples. The examples require correlations among wires in a visit, and they say nothing about whether a particular physical network supplies these correlations. They show why testing every triple separately can miss a usable reference.

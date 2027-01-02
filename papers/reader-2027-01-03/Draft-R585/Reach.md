# The number of switches needed to force an equilibrium prediction

**Daniel John Murray · Bounded Observer R585 · Graph theorem and countermodels**  
[Six-switch experiment](Switches.md) · [Size of the effect](Size.md) · [Positive result with a preparation promise](Balance.md) · [Checks](reach.py) · [Output](reach.txt) · [Recurrence in Lean](Switches.lean)

A small laboratory can see how often a switch changes. A harder question is whether the measured temperature, the specified Hamiltonian and the absence of a profitable cycle **already force** the rate it should see. These can be very different requirements.

Take a connected simple graph with $N\ge4$ vertices and one qubit on each edge. Use the commuting star Hamiltonian

$$
 H=-J\sum_{v} B_v,\qquad B_v=\prod_{e\ni v} Z_e,\qquad J>0 .
$$

The star constraint is familiar from lattice models, for example the [finite-temperature toric code](https://arxiv.org/abs/0704.3616). Here only one commuting family is present. We ask a question about laboratory access. For background on related spin flip hierarchies see [classical Gibbs constraints](https://arxiv.org/abs/2506.06125).

A laboratory chooses at most $h$ edges and can use arbitrary joint unitaries on those edges across independent copies and free waits. Its complete no-work condition holds at common measured inverse temperature $\beta>0$ in the sense of [Pool](../Draft-R583/Pool.md). Equivalently the state restricted to its full history algebra is Gibbs for the visible dynamics inside each simple block, with arbitrary central probabilities. Every chosen set must pass separately. No assumption is made here on the order of $-\log\rho$.

Set $t=\tanh(\beta J)\in(0,1)$. A star sign record has $\prod_v B_v=1$, the only constraint. Indeed choose signs on nontree edges freely, then solve for each leaf edge in turn with the last vertex fixed by parity. Thus all allowed patterns have equal multiplicity. Under global Gibbs, the signs have independent mean $t$ conditioned on even parity. For $D$ a vertex set and $\delta D$ its edge boundary define

$$
 P_D=\prod_{v\in D}B_v=Z_{\delta D},\qquad
 m_D=\mathrm{tr}\rho P_D,\qquad
 g_j=\frac{t^j+t^{N-j}}{1+t^N}.
$$

Global Gibbs gives $m_D=g_{|D|}$. The single switch at $ij$ changes its $X$ reading at delay $\pi/(4J)$ with probability $`(1+m_{\{i,j\}})/2`$ by [Switches](Switches.md). Define $`h_*`$ to be the least laboratory budget forcing this prediction to equal $(1+g_2)/2$ for every edge. This is a statement about one observable. It does not demand an entirely Gibbs density matrix.

**Two answers.**

* On the complete graph, $`h_*=\lfloor N/4\rfloor+1`$.
* On a periodic $L$ by $L$ square grid for $L\ge16$, $`2L\le h_*\le2L+2`$. The number of qubits is $2L^2$. Every Hamiltonian term involves just four qubits.

These are exact-inference thresholds. The counterexamples below work at any fixed finite positive temperature. Their discrepancies may be small. [Size](Size.md) addresses how large the discrepancy can be at fixed laboratory budget on the complete graph.

## 1. A common lower-bound construction

Choose a diagonal probability law uniform on strings with the same star signs. Prescribe its moments by

$$
 m_D=(1-\epsilon)g_{|D|}+\epsilon t^{\min(|D|,N-|D|)}
$$

for sufficiently small $\epsilon>0$. This always defines a faithful state. On the even sign patterns the characters $P_D$ for one representative of each complementary pair form an orthogonal basis. Indeed nonconstant characters average to zero by flipping one sign inside $D$ and one outside. The target table respects complements and normalization. Its inverse is a finite real signed table. Mixing a sufficiently small amount into the strictly positive Gibbs distribution therefore works. The edge prediction differs from Gibbs since $g_2-t^2=t^{N-2}(1-t^4)/(1+t^N)>0$.

To check local equilibrium, fix controlled edges $S$ and write $A$ for their endpoints. The laboratory's history algebra is contained in the span of products of Pauli operators on $S$ and the $B_v$ for $v\in A$. Indeed every other term of $H$ commutes with all these operators. For a diagonal preparation only the diagonal characters $Z_F P_D$, $F\subseteq S,D\subseteq A$, need be compared.

**Sufficient condition.** For each $S$ of size at most $h$, suppose the graph obtained by deleting $S$ has a component $C$ such that

$$
 |(V\setminus C)\cup A|\le N/2 .
$$

If $F$ is not a cut, both the proposed preparation and any density depending only on the stars have expectation zero on $Z_F P_D$. One can flip a cycle having odd intersection with $F$ while preserving every star. For an elementary proof, assign vertex bits along a spanning tree to realize $F$ there as a cut. Any inconsistent extra edge completes such a cycle. If $F=\delta R\subseteq S$, choose the side $R$ disjoint from $C$. The character then equals $P_{R\triangle D}$, whose representative has size at most $N/2$.

Choose a vertex $v_0$ in $C$ outside $A$. On all these characters the second table, with moment $t^{\min(|D|,N-|D|)}$, agrees with a genuine Gibbs state in which **only the term at $v_0$ is omitted**. Indeed the other $N-1$ signs are independent, the last is their product, and the representatives just chosen never use it. The omitted term is invisible to this laboratory and commutes with all its actions. Each laboratory therefore sees a mixture of two equilibria for the very same visible dynamics at the same $\beta$. This changes only the weights of its central blocks. Equivalently, for each independent copy in the mixture one may use the corresponding drift, adding back a term whose expectation no cycle there can change. This proves the full local condition, including arbitrary numbers of copies. The missing vertex can differ between laboratories.

On the complete graph with $h\le N/4$, deleting the controlled edges cannot disconnect it, since the smallest nontrivial cut has $N-1$ edges. At most $2h\le N/2$ vertices are endpoints. This proves its lower bound.

## 2. A complete graph gives a sharp threshold

Take $h\ge2$. For vertices $v,w$ and any $D$ avoiding them, $|D|\le2h-2$, the following holds for every list $b$ of signs on $D$.

$$
 \Pr(B_v=B_w=+1,\ B_D=b)
   = e^{4\beta J}\Pr(B_v=B_w=-1,\ B_D=b).
$$

Here $B_D$ denotes the list, distinct from the product $P_D$. The history of edge $ij$ contains $B_i+B_j$ by multiplying the derivative $i[H,X_{ij}]$ by $X_{ij}$ and a scalar. It thus contains the projectors onto ++ and -- and the product $B_i B_j$ by squaring. Flipping $vw$ interchanges its equal-sign classes with an energy difference $4J$. For each $R\subseteq D$ we need the ratio identity weighted by $P_R$. Pair off vertices in $R$ by internal edges. For odd size at least three, use a path of two edges for three vertices. Their separate signs are accessible since conjugating one edge sum by the other edge's $X$ changes just the shared sign. For size one use the additional edge from that vertex to $v$, alongside $vw$. These constructions use at most $h$ edges including $vw$. The product $P_R$ is invariant under flipping $vw$. On the two equal-sign projectors its weighted expectations obey the thermal ratio within every visible block. Expanding the indicator of $B_D=b$ into such products proves the displayed identity. Different terms need not come from the same laboratory.

For any $s$ vertices with $3\le s\le\min(2h,N-1)$, the identity fixes their probabilities up to a weight per parity class. Flipping ++ to -- or back connects all patterns of each parity. Reduce pairs of negatives until at most one remains. A lone negative can be moved by creating two more at the destination and a third site and removing the original and the third. Thus the distribution is proportional within each parity to independent signs of mean $t$. It has density $a_0+a_1\prod B_i$ relative to that product. Normalization gives $a_0+a_1t^s=1$. Hence its subset moments have the form

$$
 m_j=t^j+a(t^{-j}-t^j),\qquad a=a_1t^s .
$$

Overlapping $s$-sets agree on the one-point moment, which fixes $a$. Successive single-vertex replacements connect all such sets, so one common $a$ works for every $j\le s$.

If $4h>N$, take $s=\min(2h,N-1)>N/2$. Since $m_s=m_{N-s}$ the formula uniquely fixes $a=t^N/(1+t^N)$, giving the global value $g_j$ through $s$. This proves the sharp threshold together with section 1. If $4h\le N$, there is a converse for diagonal preparations uniform within each sign pattern's fiber. Any such actual law with these moments for $j\le2h$ works. Indeed only $F=\varnothing$ in section 1 can be a cut. The law of the incident signs is a parity reweighting of the independent tilted signs by the moment formula. This is nonnegative since the law exists. Its parity is central for the lab since every controlled edge flips two incident signs. Weighting the omitted-vertex equilibrium by this central factor gives the required restriction.

## 3. Four-body interactions on a periodic square

Remove at most $h<2L$ edges. For any cut of size at most $h$, there must be a row entirely on one side. Otherwise each periodic row contributes at least two crossing edges. There must likewise be a column entirely on one side. The two sides agree at their intersection. The other side, meeting $r$ rows and $c$ columns, has at most $rc$ vertices and at least $2r+2c$ crossing edges. Its size is at most $h^2/16$.

Apply this to every union of remaining components. There is a component of size at least $N-h^2/16$. Otherwise all components have size at most $`h^2/16<N/4`$ and one can add them until first exceeding this number, violating the bound on the smaller side. For $h=0$ the graph is connected. For $L\ge16$,

```math
 |(V\setminus C)\cup A|\le h^2/16+2h<N/2 .
```

This proves the lower bound, with no increase in the number of qubits per Hamiltonian term.

For the upper bound order the vertices by a path that traverses each row and reverses direction in the next. Every prefix $D_j$ of length $j$ has at most $2L+2$ boundary edges. Each column has at most two vertical crossings and at most one row contributes two horizontal crossings. Choose the controlled set to be this boundary. It contains the next path edge $e=vw$, from the last vertex in the prefix to the next. It can read $P_{D_j}$, which changes sign under $X_e$. The visible operator $B_v+B_w$ also changes sign. Comparing the paired terms in the thermal trace gives

$$
 \langle P_{D_j}\rangle
 =\langle P_{D_j}\tanh(\beta J(B_v+B_w))\rangle
 =\frac{t}{1+t^2}\big(\langle P_{D_{j-1}}\rangle+\langle P_{D_{j+1}}\rangle\big).
$$

Indeed in each visible block $X_e$ takes any joint eigenvector of the diagonal signs and visible energy to the opposite $P$ and opposite field with energy increased by $2J(B_v+B_w)$. The expectation in this pair gives the first equality, including zero field. For the second equality evaluate the hyperbolic tangent at the three field values. Only the field sum is needed in the algebra. Multiplication by the two summands toggles the last or next vertex respectively in the full matrix identity.

Both endpoint values are one since the empty and full products agree. This recurrence forces $g_j$. More generally if every equation has additive error at most $\eta$, the maximum error from $g_j$ is at most

$$
 \eta(1+t^2)/(1-t)^2.
$$

Subtract the exact recurrence and consider the largest absolute discrepancy. At interior indices it is at most itself times $2t/(1+t^2)$ plus $\eta$. [Lean](Switches.lean) checks this estimate. A graph symmetry can send the first path edge to any desired edge. This establishes the upper threshold on every edge. The graph symmetry here is used to choose a new path. The preparation need have no such symmetry.

This is a case in which the required access budget scales with a boundary, although the count of switches scales with area. The torus is an assumed interaction pattern. No underlying space was reconstructed from boundedness. The lower proof uses a possibly tiny exact discrepancy. [Finite access](Horizon.md) addresses a different question, how long physically bounded laboratories can mistake a high-work input for a genuine Gibbs state.

## 4. What failed in the shorter argument

A tempting inference is to choose a maximum entropy extension of all $k$-laboratory records. Its log lies in the span of those local history algebras. One might hope the tests on $k+1$ sites would force that extension to be Gibbs. But its additional pairings with a new site need not equal the actual $k+1$-lab pairings. Replacing the state between the two steps loses a premise of [Balance](Balance.md). The lower bounds above show the problem is substantive even when *all* laboratories within the larger budget obey equilibrium. The [script](reach.py) checks graph counts, moment identities and the omitted-vertex construction on small examples. The proofs supply the size-independent claims.

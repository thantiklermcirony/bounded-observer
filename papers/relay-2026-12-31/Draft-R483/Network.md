# How many carriers must cross between the two laboratories?

**Daniel John Murray · Bounded Observer · R483 · 31 December 2026 · Written proof**

[Main paper](Main.md) · [Six moving carriers](../Draft-R482/Moving.md) · [Finite checks](network.py) · [Results](network.txt)

Two laboratories each hold three arrivals. They can already compare three pairs and the sum of the two order readings by telephone. What would let them recover the difference? With the swap controls specified below, **three transmissions across every separating cut** are necessary and sufficient. Even a link pointing the wrong way can contribute to a joint statistic. A local device capable of giving a physical phase reference can change the answer all the way to zero.

## 1. What is being counted?

The targets are the means of the three squared pair traces, $T$ and $K$ in [R482](../Draft-R482/Moving.md). Write $\Delta=T-K$, $\ell=D^3-D$, and take $D\ge2$. Here recovery means identification from exact probabilities, uniformly over the allowed distributions of paths.

* In each trial one independent draw from the same distribution acts on six carriers by a product of six unitaries. The first triple arrives at $A$, the second at $B$. The source uses the R482 pair preparations. Its only other outputs are classical records. For the lower bound one may even choose an arbitrary six-carrier input given the classical past, isolated from the comparison apparatus, with no retained quantum system. The six science paths have no additional uses.
* A finite multigraph describes the comparison apparatus. Every edge is one transmission of a $D$-level system in a specified direction. Parallel uses count separately. Ideal storage is allowed during a trial. No quantum system survives to the next trial. A shared reference must be built with the listed edges, even if built before the science arrivals. All initial local apparatus is independent apart from classical randomness.
* Each station can add maximally mixed carriers, permute carriers, measure swap parity by the two projections $(I\pm S)/2$ with Lüders update, and discard. Classical messages, randomized choices and adaptation to earlier outcomes are free. Every protocol is finite, with an ordinary causal order.
* In the ideal theorem each transmission preserves its carrier. The same result holds when local bases can be chosen so every link does this up to overall phase. These choices can differ across trials. Common changes of basis on each triple preserve the five targets. No experimenter needs to know those bases.
* A cut partitions the stations with $A$ and $B$ on opposite sides. Its size counts edges in **both** directions. A carrier travelling across and back consumes two edges. A coherent superposition of different routes outside this circuit model is excluded.

**Theorem.** For the ideal apparatus the five means can be recovered if and only if every separating cut has size at least three. The statement holds both with freely scheduled transmissions and with fixed transmission times given free preparation before the first departure and storage through final readout. We require time for each indicated local operation, or simultaneous ports serviced separately. In the latter case an arrival too late to use for a departure can still be stored and compared later.

With independent unrecorded frame averages at the three starts and two ends as in [Five](../Draft-R482/Five.md), the complete transcript classification below threshold is the three pair means and $\mathbb E(T+K)$. Above threshold it is the five means. For $D=2$, the sum already follows from the pairs, so the independent counts are three and four. Without those frame averages we claim uniform recovery or its impossibility, allowing that raw transcripts might contain additional information.

## 2. Why a cut of two cannot work

Put $R|i,j,k\rangle=|k,i,j\rangle$, $L=(R-R^\dagger)/(2i)$ and $H=(R+R^\dagger)/2$. The key is that $L$ is Hermitian, invariant under $U^{\otimes3}$ for every unitary $U$, and **odd under transpose**. The two opposite three-cycles transpose to each other.

Take the two ensembles in [R482, The order and the commutator](../Draft-R482/MovingCost.md). Their pair means and $T+K$ agree. Their $\Delta$ means differ by $4\lfloor D/2\rfloor$. On every six-carrier input the difference of their average output states is a scalar multiple of $L\otimes L$. This statement for the whole channel is what permits the stronger input allowance above.

Fix a complete transcript, including the random choices and every message. Use unnormalized branches, so there is no division by a transcript probability. Contract the apparatus on the $A$ side, inserting $L$ at its science terminal. Keep the $m$ ports of the used crossing edges open. The result is a tensor $Z_A$ of $m$ Hermitian matrix spaces. The following construction makes the convention for a port explicit.

1. At an incoming port insert a variable Hermitian matrix. At an outgoing port pair with a variable Hermitian matrix by $\mathrm{Tr}(XY)$. All variables enter multilinearly. Arbitrary Hermitian inputs here are a linear extension of the circuit calculation. Represent the resulting real multilinear functional by its coefficients in an orthonormal Hermitian basis on each port. This identifies each dual with the original real space. Connecting two ports by an identity wire sums matching coefficients by completeness of the basis.
2. Simultaneous conjugation by $U$ is orthogonal for this pairing. All internal operations commute with that change of basis on all their carriers, and $L$ is invariant. Hence $Z_A$ commutes with $U^{\otimes m}$. This works for any mix of incoming and outgoing ports.
3. Transposition is also orthogonal. It passes through real permutations, both swap projections on the two sides of a branch update, the mixed states and every partial trace. The inserted $L$ changes sign. Consequently $Z_A^T=-Z_A$ under transpose of **all** the ports together.

Thus the lower bound also covers local branches preserving both symmetries. The invariant matrices are spanned by permutations by [Schur–Weyl duality, Collins and Śniady, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4). On zero, one or two ports the identity and, when available, the swap are symmetric. Therefore $Z_A=0$. With three ports the only odd Hermitian direction is $L$, since the only pair of different inverse permutations consists of the two cycles and $\mathrm{Tr}(L^2)=\ell/2>0$.

Repeat the construction at $B$. The unnormalized transcript difference is proportional to the contraction of these two tensors. A zero tensor on **either** side suffices. It follows that no fine-grained record separates the witnesses on a cut of size at most two. Summing records, postselecting on any event of positive probability and conditioning later trials on earlier records preserve equality. The proof also covers classically selected routes when each fine-grained branch has such a cut.

For the classification with frame averages, average the effective terminal effect independently on the two triples. The preceding argument annihilates its $L\otimes L$ coefficient below threshold. The effect is real symmetric, so mixed transpose parities are absent. The [R482 table](../Draft-R482/Five.md) now leaves only the pairs and $T+K$, all accessible by separate local swaps. Above threshold the same table bounds the data by the five means, and the next construction attains them.

## 3. How to use all three paths, including backward edges

Three edge-disjoint paths exist in the underlying undirected graph whenever the stated cut condition holds. For a short proof, put a signed integral flow of capacity one in either direction on each edge, initially zero. Augment by one along a simple path from $A$ to $B$ wherever increasing the flow in the traversal direction keeps it at most one. If stuck before three units, the reachable set has every outgoing edge saturated in that direction. Summing the flow there gives a cut of size below three. At value three, remove directed cycles and extract three unit paths. Vertices may be shared.

Read a selected path from $A$ to $B$. Each intermediate station can forward one incoming carrier to one outgoing edge. Two incoming edges meet at a swap measurement weighted by its sign. Two outgoing edges start with two independent mixed carriers measured for swap parity, again weighted by the sign. The signed effect of the first device is $S$ and the signed preparation of the second is $S/D^2$. Indeed summing over signs subtracts the two orthogonal projections. The latter operator is a weighted average of physical branches. Its negative eigenvalues never serve as probabilities.

Treat the science slot at $A$ as an incoming port and a retained slot at $B$ as an outgoing port. This convention also handles a path consisting solely of a transmission from $B$ to $A$. In that example $B$ prepares a pair and keeps one, and $A$ compares the arrival with its science slot. The two identities

```math
 \mathrm{Tr}_1[(X\otimes I)S]=X,\qquad
 \mathrm{Tr}[S(X\otimes Y)]=\mathrm{Tr}(XY)
```

show that the signed route gives the identity map scaled by $D^{-2}$ for each prepared pair. They follow immediately by expanding $S=\sum_{ij}|i\rangle\langle j|\otimes |j\rangle\langle i|$. The identities hold on a matrix basis, so also when the science slot is correlated with all the other slots. An edge acting by $X\mapsto U X U^\dagger$ instead contributes this map for forward traversal and its trace adjoint $X\mapsto U^\dagger X U$ for backward traversal. There is no physical use of an inverse device.

For free scheduling, transmit along each consistently directed segment in physical order. The number $b$ of prepared pairs equals the number of maximal runs of backward edges over the selected paths, including a run ending at $B$. For fixed times, split every impossible forwarding operation into an earlier pair preparation with one half sent and one half retained, followed by a later comparison of the retained half with the arrival. Each split adds one to $b$, including a departure from $A$ before the science slot is available. This construction gives a cost for the specified route and schedule. It makes no optimality assertion.

Now $B$ uses the six-slot measurement of [Moving](../Draft-R482/Moving.md) on its three retained route slots and its science triple. Multiply its score by the intervening signs and by $D^{2b}$. Multilinearity gives precisely the desired expectation on ideal links. The statistic can have large variance. Only comparing records afterwards reveals the correlation, so there is no signal against the physical direction of an edge.

## 4. A three-edge cut in motion

Suppose the interiors on **both** sides preserve the two symmetries from section 2 in chosen local bases. Let the three crossing edges have product transport $V=V_1\otimes V_2\otimes V_3$ read from side $A$ to side $B$, using the adjoint on backwards edges. On each branch using all three, the two cut tensors for the witness difference must be $a L$ and $b L$. Hence the only transport dependence of that difference is the factor

$$
 \lambda=\frac{\mathrm{Tr}(L V L V^\dagger)}{\mathrm{Tr}(L^2)}
         =\frac{T_{\rm link}-K_{\rm link}}{\ell}.
$$

The last equality is the R482 cycle contraction. A common rotation has $\lambda=1$. If the unrecorded crossing transport is drawn independently of the science, internal apparatus and external choices, with $\mathbb E\lambda=0$, every record difference vanishes. This calculation uses prior averaging of unnormalized probabilities with fixed branch operations. It never assumes the conditional distribution of transport given an observed outcome equals its prior. If one can select different bundles, the zero condition must hold for each selected full bundle. Hidden link labels correlated with controls or internal reference devices require a new calculation.

More generally a cut with at most two edges is still an obstruction for arbitrary independent crossing channels if just one interior has the required symmetries. A nontrivial circuit of motions **within** both interiors can change the answer. The next examples locate that assumption explicitly.

## 5. Countertests with calibrated motion inside each laboratory

Enlarge the apparatus by allowing extra paths within each side that implement chosen one-carrier unitaries. These are additional physical resources. With arbitrary such paths the sharp minimum number of transmissions **between the laboratories** for the same five means becomes **one for qubits and zero for $D\ge3$**. The internal paths are excluded from this particular count. Thus the three-link law concerns the real, rotation-covariant apparatus and cannot be applied to all networks with arbitrary motion.

To see this, let $E$ be an attainable terminal effect with a signed score. Average it over independent common rotations of the two triples. Then independently relabel each triple uniformly and weight by the two permutation signs. This projects $E$ onto

$$
 \frac{c}{\nu^2}L\otimes L,\qquad
 c=\mathrm{Tr}[(L\otimes L)E],\qquad \nu=\ell/2.
$$

Indeed after the rotations the two factors are in the permutation spans. Alternating relabelling kills the identity, every swap and $H$, and fixes $L$. Both projections are orthogonal. One may use the original independent output frame averages when present. Otherwise the added one-carrier controls can realize the rotation average with finitely many settings. The orbit of an effect is compact in a finite-dimensional real space. Any convex combination with more than the dimension plus one terms can shed a term by varying weights along an affine dependence until one first vanishes. Thus its convex hull is compact as the image of a compact simplex times finitely many copies of the orbit. The Haar average, a limit of convex combinations, belongs to this hull. This is an existence argument for exact settings. Combining with the three uncentred input signs gives mean $`c\,\mathbb E\Delta/(2D^6\nu^2)`$. Any known nonzero $c$ suffices.

**No crossing for $D\ge3$.** Set $G=\mathrm{diag}(1,\ldots,1,i)$ and $F=\mathrm{diag}(1,\ldots,1,-1,i)$, with the last two entries of $F$ equal to $-1,i$. Apply $V=I\otimes G\otimes F$ at each end and use the two successive adjacent parity signs there. This measures $E=Y\otimes Y$ with $Y=V^\dagger H V$. Directly,

$$
 \mathrm{Tr}(Y L)=-\tfrac12\mathrm{Im}
   [\mathrm{Tr}(F)\mathrm{Tr}(G^\dagger)\mathrm{Tr}(GF^\dagger)]
 =-(D-2).
$$

In the expansion the two same-direction cycles give equal traces $D$, and the opposite cycles give the product shown and its conjugate. Hence $c=(D-2)^2$.

**One crossing for $D=2$.** At each end apply $G$ to the first slot and read the swap of the first two. Send slot three from $A$ to $B$ and read the swap of the two third slots. Multiply the three signs. With $W=(G^\dagger\otimes I)S(G\otimes I)$, contracting the first two slots of $L$ gives

```math
 M=\mathrm{Tr}_{12}[(W\otimes I)L]
   =\mathrm{diag}(-1,1).
```

In general on diagonal entries $g_j$ of $G$, the two cycle contractions give $`M_{jj}=\mathrm{Im}(g_j\overline{\mathrm{Tr}\,G})`$ and all off-diagonals vanish. The last swap yields $c=\mathrm{Tr}(M^2)=2$ for qubits.

**Why zero still fails for qubits.** On $n$ carriers let $\Theta(X)=Y_2^{\otimes n}\bar X Y_2^{\otimes n}$ with $Y_2$ the Pauli $Y$ matrix. For a two-dimensional unitary $U$, $Y_2\bar UY_2=U/\det U$ by the two-by-two inverse formula. Thus conjugation by any one-carrier unitary commutes with $\Theta$. Permutations and both swap projections are real and commute with the collective $Y_2$ action. Mixed inputs, partial traces and storage respect the same transformation. Yet $\Theta(L)=-L$. A local branch ending in a real scalar on Hermitian inputs must therefore vanish on $L$. With no crossing, each fixed classical transcript factors and the R482 witnesses remain indistinguishable. Arbitrary complex gates on several carriers would be a different allowance.

## 6. Reproducible scope

[The script](network.py) exhausts all 4,096 four-vertex multigraphs with multiplicities zero through three, comparing cuts with a separate enumeration of triples of simple paths. For $D=2,3$ it builds the physical source and sink from their projectors, checks every orientation and strict order of transmissions through five edges, and compares the complete signed linear map with the predicted ordered transports and penalties. It uses complex unitary examples with a fixed seed and numerical tolerance $10^{-11}$. It also checks the small permutation ranks and both calibrated countertests through $D=7$. [Recorded results](network.txt) are finite checks. The general arguments in this note are written mathematics. The threshold counts carriers under specified operational constraints and gives no inference about the number of spatial dimensions.

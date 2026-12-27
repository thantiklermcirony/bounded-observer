# What the return law supplies

**R267 · From a finite web to a two-direction channel**

[Guide](README.md) · [Reconstruction from counts](Counts.md) · [Formal algebra](Record267.lean)

The spatial assumptions can be stated without coordinates. Here is one route, including a way to break it.

## 1 · Capacity and observed counts

Take the programme's [return law for a finite web](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) and suppose the weight of the identity at every place is two. The formal reconstruction gives complex vector spaces with precisely two components per place, matrices $Q(g)$ for journeys, composition by multiplication, reversal by adjoint and loop weights by trace. In particular for two journeys from $x$ to $y$,

$$
W_x(g^\dagger f)=\mathrm{Tr}(Q(g)^\dagger Q(f)).
$$

[The local trace statement](Record267.lean) invokes the earlier web theorem directly. The factor of two in the capacity is a premise, measurable in the proposed return calculus. The law permits other capacities.

Choose a repeatable step with a matrix block $U_{yx}$ for each allowed move. Require that for every coherent incident vector the sum of the squared outgoing norms equals the incident squared norm. Polarization gives $U^\dagger U=I$. Equal finite input and output dimensions then give unitarity. A single initial place with directions uniformly mixed assigns a combined amplitude $M$ the count $\mathrm{Tr}(M^\dagger M)/2$. This is the normalized loop weight extended by linearity to coherent alternatives. It is also the arithmetic mean of the probabilities for two orthogonal preparations. Using these normalized weights as frequencies is an operational assumption. Product preparation and independent tensor evolution of multiple carriers are additional assumptions.

## 2 · A sufficient support test for the cycle

Ignore stays when drawing edges. Assume the support is connected, undirected, every vertex has at least two neighbours, and there are no triangles or four-cycles. These conditions only refer to possible one-step moves. In the ideal count model any nonzero block gives a strictly positive count for the uniform local preparation.

Pick two distinct neighbours $i,j$ of $x$. Their only common output is $x$. Another common output would give a four-cycle, or a triangle if that output was $i$ or $j$ itself. Column orthogonality gives

$$
0=\sum_y U_{yi}^\dagger U_{yj}=U_{xi}^\dagger U_{xj}.
$$

The nonzero ranges into $x$ are pairwise orthogonal. Two components allow at most two such neighbours, and with two both blocks have rank one. In fact the same argument excludes capacity one. Thus two is the least possible capacity for this support requirement. A finite connected graph of degree two is a cycle. Number its sites by following one of the two edges without backtracking. No distance or embedding has been used. This is one conditional way to obtain a line locally. It does not select the dimension of space in nature.

## 3 · Where the assumptions still matter

Repeat the model on cycles large enough for the test deadline. For launches at $-L,+L$ and deadline $T$, taking the number of sites greater than $2L+2T+2$ prevents wrapping even for the adjacency test. A sequence of such rooms suffices for every fixed scaled deadline. The lifetime calculation on the infinite line takes the room size to infinity first. A fixed ring with repeated passages is a different experiment.

Assume now that compatible internal bases make the repeatable step homogeneous around the cycle, or on the probed segment of a larger homogeneous model. The preceding support proof does not give this symmetry. In these frames the free symbol on the line is $e^{ik}R+E+e^{-ik}D$. On cycles of length at least five the same unitarity equations hold since Fourier powers from −2 to +2 remain distinct. The direction basis, orientation of the cycle and initial site are choices.

Without the local support restriction, a two-component site easily admits higher valence. For example on the complete bipartite graph with three sites on each side, use the three-point unitary Fourier matrix from one side to the other and its inverse on return. Tensor with the identity on two components. Each site now has three neighbours and the support has four-cycles. The global step is unitary. The earlier trace rule allows it. Even a single component suffices on this graph.

[Severini](https://arxiv.org/abs/math/0205187) treats support restrictions for scalar unitary matrices. [Narimatsu, Ohno and Wada](https://arxiv.org/abs/2104.13529) study unitary equivalence and canonical forms for a class including split-step walks. The inverse problem here is which position probabilities determine **all** future records for a specified apparatus, and whether an observable clock can be recovered when only that information survives.

The no-triangle and no-square conditions are sufficient, and we have not shown them necessary. They deliberately pick out a sparse class. This is a conditional construction in a finite observer network. It gives no physical argument that three-dimensional space has this support.

# Every population agrees. The futures still diverge.

**Bounded Observer · Daniel John Murray · R21 · Follow-up to R20 · 23 December 2026**

[Published starting point](https://github.com/thantiklermcirony/bounded-observer/blob/d1085f4259ef2d17cc6dd618175c63698ad9e2bd/papers/memory-2026-12-23/Inside-Delay/Room.md) · [Lean](Phase.lean) · [Reports](Phase-log.txt) · [Calculation](phase.py) · [Results](phase.txt)

## What changed

R20 lets randomly chosen partners meet and removes coherence after contact. The conserved amount per member then controls a stationary prediction. Can the same contact, running continuously inside one isolated group, justify that conclusion on its own?

**No, even at exactly fixed total.** On an even ring one can prepare three states that give the same probabilities for every possible initial measurement in the level basis, including a simultaneous reading of every site. One state never populates the middle level. The other two do. A phase-sensitive experiment distinguishes these cases. No assumption of Euclidean distances is needed. Only which sites can interact enters the graph.

For six sites, three in level 2 and three in level 0 in every initial configuration, let the common coupling be one. These are computed fractions in level 1 at time one, with no intermediate measurements.

| Interaction | Alternating phase | Incoherent mixture | Uniform phase |
|---|---:|---:|---:|
| Six-site ring | 0 | 0.35305687 | 0.59251385 |
| Same ring, one extra edge from 0 to 2 | 0.14799525 | 0.37994804 | 0.58575629 |

All twenty configurations have probability 1/20 in all three preparations. The two pure states differ only in their signs. The mixture completely removes the phase relations. A full population measurement performed on the actual input would disturb those relations. Compare separate, matched preparations.

## The dynamical question

Let $G$ be a finite connected simple graph with $n$ sites. For each edge $e=ij$ choose a nonzero real coupling $g_e$. Put

```math
b_e=(|02\rangle+|20\rangle)/\sqrt{2},\qquad
H=\sum_e g_e(|11\rangle\langle b_e|+|b_e\rangle\langle11|)_{ij}.
```

An equal local level spacing on all sites adds only a scalar at fixed total. Initially use only endpoints 0 and 2, with $k$ sites at 2, $`0<k<n`$. Write $a_S$ for the complex amplitude of the configuration with level 2 at the sites in $S$. Let $M$ be the fraction of sites in level 1, represented as a diagonal operator, and $m(t)=\langle M\rangle_t$ under $e^{-itH}$.

**Criterion.** In this sector a nonzero state with $m(t)=0$ for every time exists exactly when the graph can be two-coloured, so every contact joins opposite colours. It is unique up to complex scalar at fixed $k$. Its amplitudes are proportional to $(-1)^{|S\cap A|}$, with $A$ one colour class. For mixed inputs permanent zero requires support on that same line.

### From contact to graph

Each action of $H$ creates precisely two middle sites from an endpoint input. The sites identify the edge, and the remaining configuration identifies the two possible parents. Their amplitudes add. Consequently

```math
m''(0)=2\langle H\psi,MH\psi\rangle
=\frac4n\|H\psi\|^2
=\frac2n\sum_{ij\in G}g_{ij}^2
  \sum_T |a_{T\cup\{i\}}+a_{T\cup\{j\}}|^2 ,
```

where $T$ runs over the $(k-1)$-subsets avoiding $i,j$. Here $m(0)=m'(0)=0$. The derivative vanishes exactly if $H\psi=0$, which suffices for permanence. There is no cancellation between distinct output edges. Positivity extends the criterion to mixtures by decomposing them into pure states.

Construct a graph whose vertices are the $k$-subsets and whose edges move one occupied site along a contact into an unoccupied site. It is connected. To see this, take a spanning tree and match occupancy with a target at a leaf. If necessary, move the nearest occupied site to an empty leaf along the path of empty sites, or the nearest vacancy to a filled leaf. Freeze that leaf, delete it and repeat. Every allowed move requires a sign change for a zero signal. Thus all magnitudes coincide and signs propagate uniquely. Any odd closed walk makes a nonzero solution impossible.

A two-colouring of $G$ gives the alternating solution by counting occupied members of $A$. Conversely, on an odd cycle of length $L$, put $j$ consecutive occupied sites along it with $`1\le j<L`$ and place the rest outside. Such $j$ exists since $`0<k<n`$. Starting with sites $1,\ldots,j$ filled, move the last occupied site forward to $L$, move the other $j-1$ occupied sites forward one step each in decreasing order, then move $L$ to 1. This returns to the same configuration in exactly $L$ moves. A connected graph with no odd cycle is two-colourable by parity of paths from one root. This completes the proof.

[Phase.born](Phase.lean) checks the equivalence of a nonzero zero-signal solution and a two-colouring on the connected configuration graph. It permits directed listings of both orientations with the weights divided between them. [Phase.unique](Phase.lean) checks uniqueness. The Schrödinger expansion, connectivity and conversion between the two graphs are written arguments.

## A measurement that distinguishes missing contact from cancellation

On fresh inputs change only the relative sign in every contact to use $(|02\rangle-|20\rangle)/\sqrt2$ with an agreed orientation. For a pair let $D_e$ be its probability of unequal endpoints and $`J_e=2\mathrm{Re}\,\rho_{02,20}`$ its exchange coherence. The two curvatures are

$$
m_\pm''(0)=\frac{2}{n}\sum_e g_e^2(D_e\pm J_e).
$$

Their sum removes the phase contribution. Their difference isolates it. [Phase.two](Phase.lean) checks the weighted parallelogram identity behind this statement. One can also measure the pair projector onto each of the two combinations on separate preparations. Replacing every plus sign by a minus sign is a change of the interaction. It requires calibrated control.

On the six-site ring the two derivatives for the alternating preparation are $(0,2.4)$, for the mixture $(1.2,1.2)$, and for the uniform preparation $(2.4,0)$. The equal sums hold for the initial curvatures. They need not hold at finite time. Adding the edge between same-colour sites creates a triangle. The alternating state then has plus curvature 0.4. The example is falsifiable as a contact model with specified controls. It is not a distinct prediction against ordinary quantum theory.

## A sharp bound with all contacts present

For the complete graph with unit coupling let $l=\min(k,n-k)$ and label the minority endpoint as occupied. Let $B$ send each configuration to the sum of all configurations formed by deleting one occupied site. Then $B^\dagger B=lI+A$ where $A$ is adjacency on the configuration graph. Every configuration has degree $k(n-k)$. Expanding the sum of squared amplitudes gives, for a normalized state,

```math
m''(0)=\frac2n\left[k(n-k)-l+\|B\psi\|^2\right]\ge\frac2n[k(n-k)-l].
```

Pair $2l$ sites into disjoint pairs, put one minority label in each pair in the antisymmetric superposition, and fill the rest with majority labels. Each deletion has two cancelling parents. Hence $B\psi=0$ and the bound is attained. This is a short-time bound with a specified coupling convention. Even a positive lower bound on initial curvature does not establish equilibration.

## Scope and prior work

The alternating state has a close antecedent in [Schecter and Iadecola’s spin-1 XY states](https://arxiv.org/abs/1906.10131). The interaction here keeps just the two-endpoint conversion channel. The configuration graph is the [token graph studied by Fabila-Monroy and colleagues](https://arxiv.org/abs/0910.4774). The argument here applies those ideas to the preparation assumption in R20. No priority claim is made.

The calculation checks 3,035 combinations of graph and nontrivial total on all 771 connected labelled graphs with two through five vertices. It checks the complete-graph bound through nine sites and constructs the full six-site fixed-total Hamiltonian separately. All time values are model calculations. No physical measurements have been taken.

Run Python with NumPy and assertions enabled. The formal file uses Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e with Lean v4.37.0-rc2 and no earlier project module.

    python -B phase.py
    lean -j4 -DwarningAsError=true Phase.lean

[R22](../Inside-Absorption/README.md) constructs a finite engineered apparatus with its own physical record. The late-time behaviour of the bare coherent interaction remains open. Removal of this exact zero channel on a graph with an odd cycle does not remove all other barriers to mixing.

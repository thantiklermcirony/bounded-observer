# When the measuring instrument is made of the field

**Daniel John Murray · The Bounded Observer · R474 · 31 December 2026 · Research draft**

[Guide and verification](README.md) · [Interactive experiment](Record.html) · [Finite bounds](Finite.md) · [Scattering calculation](Resonance.md)

## Abstract

The previous timing theorems allowed a reader to choose an operation at every step. We remove that freedom after preparation. One translation-invariant reversible step on a ring couples a travelling system to a three-state cell at each site. The same cells set its local propagation and retain a mark when it passes. In one finite example, changing a single input cell changes the answers at **five separate cells**. For either input, the probability that all five carry the correct indication at any specified tick throughout a 513-tick window exceeds 97%. A second example distinguishes the two [R473 field profiles](../Draft-R473/Turns.md) with a separate stationary binary detector. Its finite guarantee exceeds 99.3% for both profiles. We prove the limits on what these records store and exhibit the preparation, size, time and control assumptions.

## 1. The fixed step

Use the spin and route matrices of [R472](../Draft-R472/Walk.md). Four Hermitian involutions $\Gamma_j$ anticommute in pairs. Write $\chi=\Gamma_1\Gamma_2\Gamma_3\Gamma_4$, $P_j^\pm=(I\pm\Gamma_j)/2$. For unitary transports $T_j$ on the physical register, set
$$
 D_j=P_j^+\otimes T_j+P_j^-\otimes T_j^\dagger,\quad
 S=\mathrm{diag}(\chi,-\chi D_1,-\chi D_2,-\chi D_3,-\chi D_4).
$$
The isometry $V$ appends the route vector $(2,1,1,1,1)/\sqrt8$. Let
$$
 R=2VV^\dagger-I,\quad H=V^\dagger S V=\chi(4I-\sum_j D_j)/8,
 \qquad W=\frac{I-iR}{2}(I+iS).
$$
Both $R$ and $S$ are Hermitian involutions. The step $W$ is unitary and differs from the earlier tick only by a common phase. We keep all twenty internal components. There are no intermediate measurements, resets, changes of control or choices of a later route.

Here the carrier has one position $z$ on a ring of $N$ sites and there is one stationary three-state cell per site. Write a basis configuration as $`s\in\{0,+1,-1\}^N`$. Let $F_j$ negate its $`j`$th entry, fixing zero. Choose $\cos\mu=2/3$, $0<\mu<\pi/2$, and use
$$
 T_1=T_2=I,\quad
 T_3|z,s\rangle=|z+1,F_zs\rangle,\qquad
 T_4|z,s\rangle=e^{i\mu s_z}|z,s\rangle.
$$
The inverse of the third transport negates the cell at the **arrival** site $z-1$. This makes the two traversals undo one another. These rules are the same at every site, including the input and detector. The qutrit is a physical degree of freedom within the model. Giving it a chosen basis and an initial pattern are explicit assumptions.

The one-dimensional reduction is important. We impose a cyclic order and a unitary instruction compatible with that order. We derive no unique geometry or reason that nature must use this interaction. For a separate three-dimensional embedding of the profile test see [Strip](Strip.md).

## 2. Why the apparently huge memory has an exact solution

Choose a cut just before site zero. Write $s^{(0)}=s$, $s^{(1)}=-s$. For each sheet $b=0,1$ define the configuration at position $z$ by

```math
 C(b,z)_j=\begin{cases}
 -s^{(b)}_j & j<z,\\
 s^{(b)}_j & j\ge z.
 \end{cases}
```

The carrier reads $`s^{(b)}_z`$ at its current site. On advancing, the single flip turns $C(b,z)$ into $C(b,z+1)$. At the seam it produces $C(1-b,0)$. The inverse precisely reverses this step. At least one nonzero cell makes the sheets distinct. Thus the map

$$
 |bN+z\rangle\longmapsto |z,C(b,z)\rangle
$$

is an isometry intertwining **both** transports, their adjoints and the whole tick. In its image the field is a fixed phase sequence on a ring of length $2N$, with the second half carrying the negated signs. For the all-zero word just one copy suffices. This is an exact invariant subspace of a larger quantum system. No mean-field or classical path approximation was taken. [Lean checks](Memory.lean) cover the basis writes, seam, inverse and readout cases. [Direct simulation](direct.txt) independently compares the reduced calculation with all 24,300 components of a five-site example.

A packet supported entirely in the quiet run before the first active site has $C(0,z)=s$ throughout its support. It can therefore be launched as a product with the given pattern. Launching a coherent packet across already active cells without the specified correlations need not have the same reduction.

The representation explains the cost. Once the initial pattern is fixed, position and one parity bit are enough to reconstruct the entire record. More marked sites provide more places to read the answer. They do not make independent trials. Two histories ending at the same lifted position interfere without a surviving mark of their detours. Returning over a bond negates the same cell again. No function of the cells alone can distinguish a traversal immediately followed by its inverse from doing neither. A memory of first arrival would require a different interaction or additional dynamics.

## 3. A finite measurement with no control after launch

The twelve cells of the active region, in order of travel, are

~~~text
+   0   0   0   σ   0   0   +   +   0   +   +
~~~

Only $\sigma$ changes between the two preparations. All other sites of the 7,180-site ring are initially zero. A common incoming wave is launched entirely in the quiet region. The five positive cells are the detectors. Each is read in the same basis in which it affects the motion. Assign a negative mark to input $+$ and a positive mark to input $-$. This sign convention follows directly from transmission and reflection.

| Initial input | Successful outgoing region | Five detector cells | Final input cell there | Joint lower bound |
|---|---|---|---|---:|
| $+$ | Past the pattern | All negative | Negative | 97.1085% |
| $-$ | Before the pattern | All positive | Negative | 97.1517% |

The [integer calculation](packet.txt) proves these bounds for **each** tick from 45,824 to 46,336 inclusive. One may choose any one of these times, or an independent distribution over them. The result concerns a single read after unobserved evolution. Repeated invasive reads are another experiment. The calculation counts every outcome, including amplitude still in the apparatus.

**The input can be overwritten.** In both successful regions the source ends negative. Its initial distinction has moved into the other cells and the outgoing motion. Unitarity preserves distinguishability of the complete orthogonal inputs. It does not require their source cells to stay distinct. This is a reversible measurement of a basis value. A superposition evolves linearly into entanglement. No conclusion about copying an arbitrary quantum state or producing one unique experienced outcome follows.

For a superposition of the two tested inputs the same readout probabilities are the corresponding classical mixture: each sign preparation belongs to a distinct invariant orbit. At a common carrier position the two configurations still differ at the source on equal sheets, or at each of the other active sites on opposite sheets. The position-diagonal detector projectors do not connect the orbits. A coherent phase can remain in the full state while being absent from this record.

## 4. Which extra structure did the work?

The [first echo](Echo.md) proves that a point launch can detect an altered remote phase, but the leading amplitude can be tiny. The [resonant arrangement](Resonance.md) uses interference to exchange time and preparation width for sensitivity. In the same twelve-cell example a narrower incoming packet has only a 53.8% **lower bound** for detecting the positive input at its tested window. Monochromatic transmission probabilities are poor substitutes for finite-packet checks.

This example pays with a specified initial material pattern, a prepared direction and spin, phase calibration, coherence across many sites, a long quiet lead and a final choice of where and when to read. It has removed the intervening controller. It has not supplied a self-preparing observer. The three-state medium itself is reversible and retains the record only conditionally on later motion. A completely isolated forever-localized eigenmode would be unable to absorb a new record from its orthogonal complement. Even a perfect temporary detector is not a permanent history.

## 5. Relation to earlier work

A passing particle recording information in a chain has established precedents in the [Coleman–Hepp family studied by Nakazato and Pascazio](https://arxiv.org/abs/hep-th/9301116) and [Sewell's analysis of measurement](https://arxiv.org/abs/quant-ph/0512098). Site memory in quantum walks appears in [Camilleri, Rohde and Twamley](https://arxiv.org/abs/1401.1869) and [neighbourhood-history walks](https://arxiv.org/abs/1611.07495). The two-reflection construction is related to [qubitization](https://arxiv.org/abs/1610.06546). Our narrower question is how a particular return-law implementation can read its own cells, with finite guarantees and an explicit account of what it forgets. There is no priority claim about autonomous measurement as a general idea.

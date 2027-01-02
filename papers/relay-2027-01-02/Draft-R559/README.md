# Can the reader move with the signal?

**Daniel John Murray · R559 · Local mathematical addendum for review**

[Six Lean statements](Mobile.lean) · [Compiler report](Mobile-log.txt) · [Direct check](mobile.py) · [Results](mobile.txt) · [R558 arrival calculation](arrival.py)

A fixed origin is dispensable in a relative two-gap model. The two moving ends can carry a shared record and read it when they meet. Two resources still matter. The pair can tell the two sides of a meeting apart, and its bits start in an entangled state. Independent zeroes lose exactly half the ready probability in the construction below.

## The device

Each of two otherwise identical mobile ends has a front and rear port. Their fronts face the same arc, initially of length $x=1$. Their rears face the other arc $y=L-1$. Both arcs stay positive. Neither endpoint is distinguished. No site serves as an origin. The two arc types are distinguished by the prepared ports. A global reflection preserves this description.

The dynamical model is defined **directly on relative configurations**. Each end can move one step at amplitude 1 and flip only its own bit, subject to hard exclusion. The two changes that give the same new gaps add coherently. At short range, toggle either gap between 1 and 2 at strength $m$. A front toggle acts trivially on the bits. A rear toggle acts by $(X_1+X_2)/2$, the sum of two one-end flips with coefficients $1/2$, conditioned on the same short gap. The rear toggle therefore acts on a pair at distance at most two. The average of flips is a Hamiltonian matrix element. It need not be a unitary gate. On the prepared subspace it is a logical flip.

At rear contact $y=1$ the two ends can jointly enter the receiver states with the same entrance and internal amplitude 2 and depth 112 as in R558. They are parked while receiving. The reader at this meeting can test whether the bits agree. An observed readiness flag and that comparison are the entire terminal answer. The read is defined on the pair wherever it is. Times, preparation and the contact-dependent receiver are supplied.

## Exact reduction

Let $S$ contain the front toggles and receiver motion. Let $T$ contain one contribution of weight 1 per transfer and $m/2$ per rear toggle. On the full pair of bits the Hamiltonian is

$$
H=S\otimes I+T\otimes(X_1+X_2).
$$

Introduce normalized vectors
$$
\Phi_\pm=(|00\rangle\pm|11\rangle)/\sqrt2,\qquad
\Psi_+=(|01\rangle+|10\rangle)/\sqrt2 .
$$

Write $E|0\rangle=\Phi_+$ and $E|1\rangle=\Psi_+$. Flipping either single bit sends one of these two codewords to the other. The sum of the flips annihilates $\Phi_-$. Consequently

$$
H(I\otimes E)=(I\otimes E)(S\otimes I+2T\otimes X),
\qquad H(w\otimes\Phi_-)=Sw\otimes\Phi_- .
$$

Every power and hence the exponential obey the corresponding reduction. The logical motion flips on each transfer and each short rear toggle. It preserves the bit on all other edges. Thus the logical label plus $y-1$ modulo two stays equal to $L-2$ until entry, where the label alone is $L-2$ modulo two. The evolution on that sector has exactly the R558 amplitudes. The same argument works without a cap by boundedness of the operator and convergence of the series. The Lean file treats finite configuration sets.

**With the shared blank $\Phi_+$**, ready and unequal means 35, ready and equal means 36. With both outcomes counted and a blank counted as failure, the probability of a correct answer exceeds 95% for either start in the R558 window, $48\le t\le60,\ 0.45\le m\le0.55$, for any fixed cap at least 48 or no cap. This is an inherited mathematical bound. The new code checks the reduction. It supplies no new observation of nature.

**With the product blank $|00\rangle$**, the decomposition is $(\Phi_++\Phi_-)/\sqrt2$. On the second component $S$ alone acts. From the start $y=L-1>2$ stays fixed there. The rear receiver cannot be entered. The ready probability is therefore precisely half the previous one at every time. This conclusion applies to this preparation, choice of couplings and ready test. It does not rule out other product protocols.

## How far the removal of an origin goes

The two port types carry a relative reference. Suppress that distinction and let the same receiver accept at **either** adjacency without an additional internal guard. Both preparations are then already at an eligible contact. At first order a direct load writes the same blank for both, so a fixed memory-only decoder must misidentify at least one input. With a unique immediate load of amplitude 2 the leading wrong probability for that input is $4t^2$. Analyticity forbids exact zero error on a later open time interval. This rules out that immediate-load rule only. A recorder that must first change state before opening its entrance is still a candidate.

The graph combines the two endpoint motions coherently at identical relative gaps. Localized particles on an independently labelled lattice can also carry distinguishable centre-of-mass motion, which changes the amplitudes. R558's fixed-ring study illustrates that difference. We have not inferred that the relative graph is the reduction of every such lattice, or derived its two port types, entangled preparation, legal size changes or terminal read from a more primitive law.

## Checks and dependencies

[Mobile.lean](Mobile.lean) uses unnormalized coefficients. Code amplitudes depend on exclusive-or of the bits and the second component has opposite amplitudes on 00 and 11. The blank theorem uses twice the product blank, avoiding square roots. The split and powers theorems prove the two-sector identity. The blocked and outside theorems show that on sites outside a closed set supporting the second component, only the logical component remains. Use the set of active configurations at the original return gap. The swap lemma checks exchange of the bits on the represented subspace.

With Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 run **python -B mobile.py**. It compares both sectors on three small graphs and tests the exact integer matrix identity at cap 48 and depth 112, with $m=1/2$. The last check compares the scalar graph to [arrival.py](arrival.py), copied unchanged from R558. The numerical checks use later first samples on the larger small graph because at time 0.8 the full traversal probability can be below the diagnostic floor. No sampled time determines the analytic statement. With a copy of Lean 4.37.0-rc2 and built Mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e run **lake env lean -DwarningAsError=true Mobile.lean** and compare [the report](Mobile-log.txt). The finite time-window bound is explained in R558's Receiver.md and checked by its separate integer replay.

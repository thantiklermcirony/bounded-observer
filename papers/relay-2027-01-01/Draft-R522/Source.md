# Can the sender make the signal without a reference?

**R522 · Resource accounting for the active two-level carriers**  
[Packet theorem](Packets.md) · [Collector protocol](Arrival.md) · [Matrix checks](source.py) · [Output](source.txt)

The packet theorem gives the observer a choice of states. Could this choice itself hide an external reference? Put the source and everything that can absorb its spin inside the calculation. This note uses the internal $SU(2)$ action. An identification with mechanical angular momentum would be additional physics.

## Pay for the retained carrier

Start with an even number $n$ of flying qubits already in singlets and $t$ retained qubits. The retained source can occupy its spin $s=t/2$ sector. Each setting selects a unitary on these $n+t$ carriers that commutes with the collective two-level action. The selector is a classical control transforming trivially. No other spin-carrying environment or selection of successful outcomes is allowed. The source may retain correlations, and neither the source nor a description of its state travels as side information.

With exactly $\ell$ losses and up to $b$ other damaged carriers as in [Packets](Packets.md), the sharp number of perfect messages in one transmission is

$$
1+\left\lfloor\frac{\min(t,n/2)}{\ell+2b+1}\right\rfloor.
$$

In particular one perfect bit costs two transmitted qubits and one retained qubit without errors. With one unknown corruption it costs at least six transmitted qubits and three retained ones in this model. The use of many qubits assumes the usual tensor product for distinguishable modes.

**Upper bound.** The initial total spin is at most $t/2$ and is preserved by the unitary. Any final retained spin is also at most $t/2$. If the packet has spin $j$, the total spin is at least $j-t/2$ by angular momentum addition. Thus $0\le j\le \min(t,n/2)$. In the packet index $k=n/2-j$ this is a terminal interval. The separation criterion of [Packets](Packets.md) applies unchanged to this interval, including endpoints. Random mixing of indices cannot improve zero-error packing.

**Achievability.** Use the spin-$`s`$ subspace of the retained carriers. Every integer $j$ from zero to $\min(2s,n/2)$ occurs in the packet. The product $j\otimes s$ contains total spin $s$ since $|j-s|\le s\le j+s$. Here the standard two-spin addition rule follows by multiplying the weight sums $\sum_{a=-j}^j x^a$ and $\sum_{b=-s}^s x^b$ and regrouping into the sums for $|j-s|,\ldots,j+s$. An invariant unitary can exchange the initial copy of spin $s$ with the desired copy. This is a change solely on multiplicity indices between equivalent irreducible subspaces, extended as identity elsewhere. Choose $j=0,\ell+2b+1,\ldots$ in range.

The output packet has the selected spin for every input on the retained spin-$`s`$ subspace, even one correlated with older packets. The retained state remains supported there. For an initially maximally mixed state on that subspace its marginal returns exactly by invariance and irreducibility. This proves repeated **sector encoding** with fresh neutral packets. It does not imply independent repeated quantum outputs. Nor does it supply a free factory of singlet pairs or an invariant gate set capable of every allowed exchange.

## A concrete three-qubit writer

Label the outgoing slots 1,2 and the retained slot 3 within the source. Let $a$ be the isometry appending an arbitrary retained qubit to a singlet on the first two slots. Let $F$ exchange slots 2 and 3, and put

$$
b=(2F-I)a/\sqrt3,\qquad U=I-(a-b)(a-b)^\dagger.
$$

Since $a^\dagger F a=I/2$, the isometries $a,b$ have orthogonal ranges. $U$ is a unitary reflection switching them. All three collective spin generators commute with it. Leave the packet alone for spin zero, or apply $U$ for spin one. The receiver can distinguish the results by exchange symmetry without a shared basis or a slot order. The [matrix test](source.py) verifies these statements and checks the correspondence with the packing formula.

## The price of an exact reset

Now require a fresh use to leave the source **uncorrelated with the packet** and in its original state, starting maximally mixed on its spin sector. This is stricter than restoring its marginal. The initial expected squared total spin is $s(s+1)$. At product return the cross term is zero because the source has zero mean spin. The final expectation is therefore

$$
s(s+1)+\langle J_{\rm packet}^2\rangle .
$$

Conservation forces the packet to have spin zero. Under the ordering and frame uncertainty of the packet theorem it carries only one perfectly readable symbol. More generally the same conclusion follows for any product return from an initially unpolarized source with its squared spin expectation restored.

For the three-qubit writer, the spin-one message restores the maximally mixed retained marginal exactly, yet the joint state has trace distance $2/3$ from the product of its marginals. It is uniform on a rank-two subspace of the six-dimensional triplet times qubit space. In repeated use the distinction is physical. A locally unchanged apparatus can leave information in correlations with matter already sent away.

Lossless return of a packet in [the collector protocol](Arrival.md) restores possession. Turning a returned packet into fresh singlets is a separate operation with its own environment or reversible uncomputation requirement. In particular, one cannot combine a charge-conserving closed writer, independent product reset and a free neutral resupply into a costless cycle.

[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Union.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# If different readers each see a few of the same crowd

Daniel John Murray · R308 · 27 December 2026 UTC · [Guide](README.md) · Local research edition

Reply to *Light that falls back* §10. The union counts if all the readers describe one state at the same time and each must find its partner in the **common** remaining body. They need not meet, test jointly or possess compatible decoders.

Let $X_1,\ldots,X_r$ be the disjoint up-going pieces to be covered, with dimensions $d_i=2^{x_i}$. Form the union once, omitting duplicates. Let $E$ be the rest. For a closed room of $N$ qubits with $S(X_1\cdots X_r E)=B$ and $\log_2\dim E\le N-\sum x_i$, use $F=N-B$ as free room. For each $i$ allow an arbitrary different decoder on $E$, even if the alternatives cannot all be run. Suppose the Bell probability with $X_i$ is at least $f_i\ge1/d_i^2$.

Then

$$
 \boxed{F\ge \sum_i \left[2x_i-h_2(f_i)-(1-f_i)\log_2(d_i^2-1)\right].}
$$

**Proof.** Discarding conditioning systems or applying a channel to them can only raise conditional entropy by strong subadditivity. Hence

$$
 B-S(E)=S(X_1\cdots X_r|E)
 \le \sum_i S(X_i|E)\le \sum_i S(X_i|D_i),
$$

where $D_i$ is that decoder's output on its own copy of the same preparation. A uniform coordinated Weyl twirl $W\otimes\overline W$ of $X_i D_i$ dephases in the generalized Bell basis, leaves the target probability fixed and cannot lower conditional entropy by concavity and local unitary invariance. The marginal on $D_i$ becomes uniform. The joint entropy is at most $h_2(f_i)+(1-f_i)\log_2(d_i^2-1)$ by distributing the other weights evenly and monotonicity above chance. Subtract $x_i$ and use the capacity of $E$.

For perfect tests, twice the size of the union is necessary. This cost is attainable with disjoint pairs and unused maximally mixed sites if there are enough sites, allowing arbitrary preparation at that entropy. For 90% on each qubit the necessary cost is about 1.3725 bits apiece. The approximate bound is necessary, with no claim of attainability. Exactly the same perfect conclusion follows from $I(X_i:E)=2x_i$ for each $i$ using $S(X_i)\le x_i$. At finite accuracy the test here is Bell probability. A specified thermal purification or a mutual information fraction requires its own conversion.

If each reader may count **other members of the union** as part of the body, the conclusion changes. Two visible qubits in one Bell pair, with nothing else, cost two free bits. Each can name the other as a perfect partner if the other is counted as behind. Charging four bits would count the pair twice. A single reader with access to just a predetermined patch may only require the cost for that patch. If a different preparation may be chosen for every reader, there is no common-state claim. If the pieces return before the next group rises, additivity across times needs a separate record or irreversibility argument.

These are statements about access to subsystems. Converting a free entropy budget into energy, dust mass, duration or safety of a physical crossing requires assumptions about the state, coupling and spatial distribution. The inequality alone cannot do that.

# Which parts does an operation touch?

[Clock theorem](Clocks.md) · [Code](sites.py) · [Results](sites.txt) · [Scalar inequalities](Sharp.lean)

Assume $n$ clock pairs on **one** full $H_d(\mathbb C)$, each satisfying the exact laws and $D=1/4$. Suppose each generator commutes as a record map with each generator of every other pair. No arrangement of the pairs in space is given.

## From commuting maps to distinct parts

For unitaries, commuting as conjugations means commuting up to a phase. Each ideal clock lift has nonzero trace. Conjugating it by any unitary leaves its trace unchanged, so that phase must be one. Each pair generates a full $M_2$ factor by the clock theorem. Upon separating the first, every other lift must act in its commutant. The same relations and normalized traces hold there. Induction gives

$$
\mathbb C^d \simeq (\mathbb C^2)^{\otimes n}\otimes K,\qquad 2^n\mid d .
$$

Each named part has an intrinsic observable algebra. The remaining factor $K$ need not be trivial. Distinct clock pairs on independent systems do not establish that they extend compatibly to one such carrier.

For a further **unitary** $G$ write $S(G)$ for the sites where its conjugation fails to commute with at least one local clock. The trace argument shows that $G$ is identity outside $S(G)$ up to the freely allowed remainder $K$ and overall phase. Conversely any representation as identity on some site makes both commutators trivial there. This is exactly the smallest support on the named parts. A test of commutation is a full return for the commutator, with inverse operations if available, or equality of the two transition tables with reversed order. The criterion fails for general channels. Replacing a site by a maximally mixed state commutes with both local rotations while destroying information.

## How much support can go undetected?

Fix a named site. Use $\tau=\mathrm{Tr}/d$, $`\|G\|_2^2=\tau(G^\dagger G)`$ and let $\Pi$ be the orthogonal projection onto matrices that are identity on the site times an arbitrary matrix elsewhere. It averages conjugation by identity and the three Pauli matrices. Define

```math
w=\|G-\Pi G\|_2^2,\quad
z_L=\tau(G^\dagger L G L^\dagger),\quad
s=\sum_{L=R,S}(1-|z_L|^2),
```

where $R,S=R^\dagger \sigma_x$ denote the two ideal lifts on the site, with $R$ as in the clock theorem. Here $s$ is a sum of two commutator losses, distinct from the single return mean $s(M)$. Each squared modulus is a measured $r$ of a word. The following constants are sharp.

$$
s/6\le w \le 7s/6 .
$$

**Proof.** Rephase either lift to write it as $`(I-i\sqrt3\, \sigma_n)/2`$ with a unit axis $n$. The axes may be taken as $(1,\pm1,1)/\sqrt3$ up to sign. Trace cancels the terms linear in $\sigma_n$. Hence $z_L=1/4+(3/4)\tau(G^\dagger \sigma_n G \sigma_n)$ is real and lies in $[-1/2,1]$.

Expand $G$ in identity and three Pauli components with matrix coefficients on the remaining system. Their squared normalized coefficient norms sum to one, with nonidentity sum $w$. Reflection by $\sigma_n$ fixes the component parallel to $n$ and negates the perpendicular components. Thus $1-z_L$ is $3/2$ times the perpendicular squared weight. Since $1-z_L^2\le 2(1-z_L)$, summing proves $s\le6w$. Infinitesimal rotations around the common normal approach equality in the ratio.

If $w>0$, divide the three nonidentity coefficients by $\sqrt w$. Along $P=(\sigma_x+\sigma_z)/\sqrt2$, $Q=\sigma_y$ and the remaining normal let their squared norms be $a,b,1-a-b$. Projecting onto the axes gives

$$
z_\pm=1-w+w h_\pm,\qquad h_\pm=-1/2+a+b/2\pm t,\qquad t^2\le 2ab
$$

by Cauchy–Schwarz on the cross term. In particular

$$
h_+^2+h_-^2\le 2(-1/2+a+b/2)^2+4ab
=\frac87-\frac{(7b-3)^2}{14}-(1-a-b)(2a+4b).
$$

Concavity of $1-z^2$ gives $s\ge w(2-8/7)=6w/7$. At $w=0$ both losses vanish. The unitary $`\sqrt{4/7}\,P+\sqrt{3/7}\,Q`$ realizes equality in the upper weight bound.

**Many sites.** Project off every site outside a chosen set $S$. The squared weight lost is at most the sum of the individual $w_i$ by the Pauli expansion. The retained matrix has operator norm at most one as an average of unitaries. In a singular value decomposition replace each singular value $x$ of its retained block by one. The result is a unitary supported on $S$ and the remainder. The squared normalized error of this last step is at most the weight already lost since $(1-x)^2\le1-x^2$. Orthogonality then gives

```math
\min_{V\ {\rm supported\ on}\ S\ {\rm and}\ K}\|G-V\|_2^2
\le \frac73\sum_{i\notin S}s_i
```

over unitaries $V$. The same single-site example has zero identity coefficient and squared distance two to the omitted-site unitaries. Thus the constant cannot decrease.

A small average does not imply a small worst-case error. On $n$ qubits flip the phase of the single all-zero vector. Squared normalized distance to identity is $4/2^n$, and total loss is $8n(2^n-1)/4^n$ by substitution. Yet the equal superposition of that vector with another basis vector becomes orthogonal to its input.

## Propagation without coordinates

With trivial remainder, apply a specified schedule of unitary steps to an observable supported on a known subset. For each step with disjoint support leave the subset unchanged. For each step meeting it take the union. Conjugation keeps the observable inside the resulting subset by the tensor product rules. If a remainder exists include it explicitly as a possible shared part. With simultaneous disjoint layers this gives a path bound of one interaction per layer. A SWAP chain attains it. Two overlapping controlled phase gates can commute, so a graph of commuting gates alone misses interactions.

This is a bound conditional on the measured operations and their ordering. It gives no reason for a particular graph, short links, an invariant speed or a space dimension. A single step touching all sites is compatible with these premises.

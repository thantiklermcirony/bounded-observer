# How a local crossing can update a shared winding record

**Bounded Observer · R338 · Conditional theorem on paper, with finite checks**

[Guide](README.md) · [Exact check](seam.py) · [Results](seam.txt)

A traveller can cross a periodic boundary at any of $n$ sites. Can one local touch record the winding without recording where the traveller crossed?

**Yes, if the memory is prepared in advance.** On a ring of $n\ge3$ sites the shortest preparation from independent sites takes $\lceil n/2\rceil$ layers of disjoint nearest-neighbour gates. Reading the result back into one site costs the same again. Recording $q\ge2$ distinguishable windings requires at least $q$ levels at **every** site and at least $\log_2 q$ bits of entanglement of formation across **every** cut of the ring into two nonempty sets. One construction attains all the bounds.

A preset boundary phase is cheaper. R337's phase tests can use identical calibrated phase factors throughout a seam, with no entangled memory. The costs here concern a **changing, coherently shared record**.

## What counts as the same crossing?

The seam consists of disjoint finite memories, initially in state $\rho$. A positive crossing at site $i$ applies a unitary $U_i$ on that memory alone, a negative crossing its adjoint. There is no other memory evolution between crossings. The path controls the update coherently. This presupposes access to the crossing before paths fold into a common matrix element.

For a purification $|\Psi\rangle$ we require

$$
U_i|\Psi\rangle=U_j|\Psi\rangle\quad\text{for all }i,j .
$$

Known local path phases can be compensated first. Equality of the final density matrices alone would allow relative phases hidden in correlations with the environment. Our equality preserves the interference between the crossing alternatives. It is equivalent to $U_i v=U_j v$ for every vector $v$ in the support of $\rho$, by expanding the purification in a Schmidt basis.

This is the discrete, many-site form of the strong anonymity condition in [Paige, Yadin and Kim, equation 3](https://arxiv.org/pdf/1812.04374). The use of a local phase flip on a shared two-level state to transmit a bit anonymously, including addition by parity, appears in [Christandl and Wehner, section 3.2](https://arxiv.org/pdf/quant-ph/0409201). We use that mechanism for signed windings and derive the resource bounds below. No claim of priority is made.

## An attainable register

Let $\omega=e^{2\pi i/q}$. At every site supply $q$ levels. Start in the shared Greenberger–Horne–Zeilinger state

$$
|G_0\rangle=q^{-1/2}\sum_{a=0}^{q-1}|a\rangle^{\otimes n},
\qquad U_i|a\rangle_i=\omega^a|a\rangle_i.
$$

Any sequence of signed crossings of total winding $w$ gives

$$
|G_w\rangle=q^{-1/2}\sum_{a=0}^{q-1}\omega^{aw}|a\rangle^{\otimes n}.
$$

Crossings can occur in any order and at different sites. The states for $w\bmod q$ are orthonormal by the finite geometric sum. The update extends linearly to coherent paths. A directed hop dressed with $U_i$ and its reverse with $U_i^\dagger$ preserve Hermiticity. For two primitive seams one may use independent copies with separate factors at an intersection. This implements a modular counter on each axis, without asserting optimal joint cost for other sets of phase pairs.

A seed site starts in the uniform superposition. Its neighbour starts at zero. Apply controlled modular addition, $(a,b)\mapsto(a,b+a\bmod q)$, then extend the labelled interval at both ends in parallel. Leave one end idle on the last layer if needed. This takes $\lceil n/2\rceil$ two-site layers. Single-site rotations are free in this count. The circuit distributes a basis label coherently and is reversible on all inputs. Reverse the additions and apply the inverse Fourier transform to the seed to read $w\bmod q$.

## Why each cut carries at least $\log_2 q$ bits

The local unitaries commute. Resolve each site into its eigenspaces. A joint sector on which two eigenvalues differ cannot occur in an allowed support vector, by the same-crossing condition. Consequently

```math
\mathrm{supp}\,\rho \ \subseteq\
\bigoplus_{\lambda}\bigotimes_{i=1}^n\ker(U_i-\lambda I).
```

Here the kernel uses the local matrix. In each surviving sector every signed crossing multiplies by the same $\lambda^{\pm1}$. This proves the net-winding property for arbitrary histories and arbitrary degeneracies.

Suppose windings $0,\ldots,q-1$ are perfectly distinguishable on the seam itself. Their output supports are orthogonal. For **every** unit vector $v$ in the initial support, decompose $v=\sum_\lambda v_\lambda$ into these sectors and write $`p_\lambda=\|v_\lambda\|^2`$. The $q$ vectors $U_1^w v$ are orthonormal. Projecting the unit vector $v_\lambda/\sqrt{p_\lambda}$ onto that family gives

$$
q p_\lambda\le1\qquad(p_\lambda>0).
$$

There must therefore be at least $q$ distinct local eigenvalues at every site. Across any nonempty bipartition both sides distinguish the sector labels. The reduced state of $v$ is block diagonal with weights $p_\lambda$, so its entropy is at least $H(p)\ge\log_2 q$. Every pure-state decomposition of $\rho$ uses vectors in its support. Taking the infimum of the average cut entropy gives the stated entanglement-of-formation bound, including for mixed preparations. A classical mixture of the identical basis strings has no readable change under the phase gates.

**Rigidity at minimum local dimension.** If every site has dimension exactly $q$, each joint sector is one-dimensional and there are exactly $q$ of them. The support of $\rho$ has dimension one since $q$ orthogonal translates must fit in that $q$-dimensional sum. All weights are $1/q$. Orthogonality makes the square matrix $`(\lambda^w/\sqrt q)_{w,\lambda}`$ unitary. Its column inner products force any two distinct eigenvalues to have ratio a nontrivial $`q`$th root of unity. Up to local bases and one common phase per crossing, the register above is forced.

## Why a common source must reach every site

Let a preparation circuit $C$ start with independent pure inputs $|\Omega\rangle$. Independent mixed inputs may be purified locally. Keep unused environments, with updates acting trivially on them. An input can influence a site when a directed sequence through the circuit connects the two. Let $b$ be the largest number of crossing sites reachable from **one** input. The inputs can also be independent sources distributing many subsystems, provided each entire source counts as one input.

Pull a possible update back through the preparation,

$$
v_i=C^\dagger U_i C|\Omega\rangle,\qquad
a_i=\langle\Omega|v_i\rangle,\qquad
w_i=v_i-a_i|\Omega\rangle .
$$

Define a mean difference between crossing alternatives and a mean strength of the update,

```math
E=\frac1{2n^2}\sum_{i,j}\|v_i-v_j\|^2,\qquad
V=\frac1n\sum_i(1-|a_i|^2).
```

Then the following bound holds even for imperfect agreement,

$$
\boxed{E\ \ge\ (1-b/n)V .}
$$

**Proof.** Decompose the input Hilbert space into orthogonal sectors indexed by subsets $S$ of inputs. A factor in $S$ is orthogonal to its starting vector and every other factor is in its starting line. Each $w_i$ has zero component in the empty sector. It is unchanged from the product input outside the backward influence region of site $i$, in the sense that every factor there stays in its starting line. Hence a nonempty sector $S$ contributes only for sites reachable from every input in $S$, at most $b$ sites. Applying Cauchy–Schwarz in each sector and adding gives

```math
\left\|\sum_i w_i\right\|^2\le b\sum_i\|w_i\|^2 .
```

Now $`E=1-\|\sum_i v_i/n\|^2`$, and $|\sum_i a_i/n|^2\le\sum_i|a_i|^2/n$. Substitution proves the bound.

In particular, exact agreement with **any** nonscalar action on the prepared purification requires $b=n$. Pairwise shared independent entangled sources alone with purely local processing cannot do this for three or more sites. Pairwise overlap of the backward regions is insufficient. One input must reach them all.

For product sites and depth $d\ge1$ of disjoint nearest-neighbour gates on a ring, the forward region of any input spans at most two sites after one layer and grows by at most two per layer. Thus $b\le\min(n,2d)$, and $b=1$ at depth zero. The same bound applies to a straight column of seam sites in a square torus even with bulk gates of this type, by projecting the forward region onto the coordinate along the seam. Exact agreement and a real change require $d\ge\lceil n/2\rceil$. The converse construction was given above. On any connected graph of crossing sites the same argument identifies the exact minimum with the fewest matching layers in which one source can reach every site. Use modular additions along the first arrivals.

For a quantitative check, divide the ring into independent contiguous blocks of size $2d$ when $2d$ divides $n$. Prepare the shared register separately in each block. A single update gives an orthogonal record, but reveals the block. Here $V=1$ and $E=1-2d/n$, attaining the bound. For example, on twelve sites at depth three the mean difference is at least $1/2$ for unit strength.

## Where the record can be read

Every proper subset of sites has exactly the same reduced state for every winding. Indeed one can implement the whole update on an omitted site and then trace that site out. Even an arbitrarily large subset missing one site obtains no winding information by itself. A decoder reporting at one site must therefore have every seam site in its backward region. Reversing the same layer count gives the readout lower bound. Distributed local measurements followed by classical communication are another way to read the total, with the communication cost counted separately.

These depth claims concern preparation and collection by unitary circuits with fixed local connections. They exclude free global control conditioned on measurements, postselection, or a travelling memory that can carry the record between crossings. Circuit architecture matters for fanout, as in [Rosenbaum's comparison of nearest-neighbour models](https://arxiv.org/abs/1205.0036). The bound does not price a fixed classical twist, pulse tomography, or the physical ability to access a winding hidden inside a folded coupling.

Run `python seam.py` with standard Python 3. The check enumerates attainable influence regions through ring size 11, tests reversible addition on every basis input of four small registers, checks signed crossing words and record orthogonality by integer residues, and verifies the block examples. The general bounds are proved above, without a formal proof assistant.

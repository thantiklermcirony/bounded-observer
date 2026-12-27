# One charge level changes the answer

**R258 · A sharp test for extending the fermion operators of the seven-site model**

[Guide](README.md) · [Construction](Code.md) · [Observable test](Probe.md) · [Exact checks](extension.py)

The same logical particles and exactly the same dynamics fit into two finite instruments. One instrument cannot support even one canonical charged fermion acting on all its states. The other supports all sixteen, with operators confined to small neighbourhoods. The only change is removal of one unused level from each of sixteen selected charge registers. Both retain every state we planned to measure.

## 1 · Three requirements that can be separated

Write $Q=\sum_j p_j$ for the physical integer charge on the retained space of [Code](Code.md). The neutral labels and matter clocks contribute only a multiplicity. The logical isometry $J'$ stores $p_j=3m_j$ with $m_j$ the number at site $j$. We ask for operators $c_a^\dagger$ and their adjoints that

* restrict to the logical creation and annihilation maps on this code, including the fermionic signs,
* satisfy the canonical anticommutation relations (CAR) everywhere, $`\{c_a,c_b\}=0`$ and $`\{c_a,c_b^\dagger\}=\delta_{ab}I`$,
* obey $[Q,c_a^\dagger]=3c_a^\dagger$ everywhere.

A stronger requirement for a mode at $i$ is $[p_j,c_a^\dagger]=3\delta_{ij}c_a^\dagger$ for every individual site. We call this **site charge**. Conservation of total charge does not give it.

Give every clock either the 25 consecutive charges $[-12,12]$ or the 24 consecutive charges $[-11,12]$. Both retain $0,3,6,9,12$ and sit inside the 27 cyclic labels. Let $k$ be the number of 24-level clocks out of $V$.

**Claim.** At most $k$ independent charge-three modes can satisfy the full CAR, regardless of how far their operators reach. With $V=27$ and the seven-site placement below, $k=16$ suffices for all sixteen logical modes with local operators. If the site charge condition is added, neither choice of a single clock at the hub works for four modes. Even two modes at that site are impossible.

## 2 · Counting all the states

Form the finite Laurent polynomial $\chi(z)=\sum_s\dim(\mathcal H_s)z^s$ for the eigenspaces of $Q$. For $n$ full canonical modes of charge three,

$$
\chi(z)=(1+z^3)^n\chi_{\rm vac}(z).
$$

Indeed $c_a^\dagger c_a$ are commuting projections commuting with $Q$. Creation in an empty mode is an isometry onto the corresponding occupied sector, with inverse annihilation, increasing the charge by three. Starting with their common empty space and filling every subset gives the formula, including all spectator multiplicities. For the familiar Fock trace identity see [Klich, *Full Counting Statistics*](https://arxiv.org/abs/cond-mat/0209642). The counting here uses just the finite CAR and covariance. It makes no assumption that the Hamiltonian is free.

Up to a monomial and a nonzero neutral multiplicity, the same polynomial from the clocks is $B_{24}(z)^k B_{25}(z)^{V-k}$, with $B_L=1+z+\cdots+z^{L-1}$. Now

$$
B_{24}=(1+z^3)(1+z+z^2)(1+z^6+z^{12}+z^{18}),\qquad
B_{25}=B_{24}+z^{24}.
$$

At $z=-1$ the first polynomial has a simple root and the second is 1. A factor $1+z^3$ contributes one simple root. Counting multiplicities gives $n\le k$. This works with negative charges since multiplying by a monomial changes no root at $-1$. The Lean lemma extension_capacity isolates the divisibility argument after the character identity is supplied.

More generally, one consecutive clock has a charge-three factor exactly when its length is divisible by six. Necessity follows by evaluating at a primitive sixth root. Sufficiency follows by splitting into six-entry intervals. The root at $-1$ is still simple. Applying the argument to $p_i$ alone proves the site charge obstruction. All the other registers then count as neutral multiplicity. Applying it to the sum over any block gives the corresponding block bound for modes that carry their full charge inside it.

For our particular code there is a still stronger obstruction. Even **one** mode charged only at its home cannot extend with this site's encoding. In the 24-level band the levels in the chain divisible by three are $-9,-6,-3,0,3,6,9,12$. For a full CAR mode, if $v_p$ counts states of charge $p$ empty in this mode, each present level has the same multiplicity $D_0=v_p+v_{p-3}$. Start with $v_{-12}=0$. The recursion gives $v_{-9}=D_0$, $v_{-6}=0$, $v_{-3}=D_0$ and $v_0=0$. The logical vacuum would have to be empty at $p=0$. The 25-level band already fails the polynomial test. The interactive hub bound uses only the coarser multiplicity count.

### A uniform error bound for 25 levels

With all clocks of length 25, $D=(-1)^Q$ has unequal positive and negative dimensions, since $`\mathrm{tr}\,D=\chi(-1)\ne0`$. For any proposed annihilation matrix $c$, write $X=c+c^\dagger$. In the larger sign subspace there is a unit vector $v$ killed by the off-diagonal block of $X$ into the smaller subspace by rank alone. Thus $(DXD+X)v=2Xv$ and $`\|Xv\|\le\|DcD+c\|`$. Expanding $X^2$ gives the quantitative bound in operator norm

```math
\|DcD+c\|^2+\|\{c,c^\dagger\}-I\|+2\|c^2\|\ \ge\ 1.
```

For an exactly charged nilpotent operator the anticommutator error is at least one. The estimate is independent of volume. It concerns the worst input, which can be far outside the intended low-energy sector. It puts no such lower bound on errors restricted to the code.

## 3 · Build all sixteen, with exactly sixteen changed clocks

Use the periodic three-by-three-by-three triangulation in [cochain.py](cochain.py), numbering vertices $(x,y,z)$ by $9x+3y+z$. The hub is 0. Its three triangles have outer pairs $(9,12),(3,4),(1,10)$. The seven disjoint blocks below put the original site first and use one clock for each of that site's modes. Every helper is a graph neighbour of its original site. The remaining eleven vertices retain all 25 levels.

| Home | Helpers | Modes |
|---|---|---|
| 0 | 2, 6, 8 | 4 |
| 9 | 11 | 2 |
| 12 | 14 | 2 |
| 3 | 5 | 2 |
| 4 | 7 | 2 |
| 1 | 13 | 2 |
| 10 | 15 | 2 |

On each selected clock remove $-12$. Pair each lower level $r=-11+6j+t$, $j=0,1,2,3$, $t=0,1,2$, with $r+3$. Let $T^+$ take the lower member to the upper and kill the upper. Use one neutral Majorana $\gamma_a=f_a+f_a^\dagger$ per mode from the existing neutral fermions. In reference coordinates set

```math
b_a^\dagger=\gamma_a T^+_a,\qquad b_a=\gamma_a(T^+_a)^\dagger .
```

The two products of the ladder with its adjoint sum to the identity. The ladders on distinct clocks commute, and the Majoranas square to one and anticommute between distinct modes. Thus these maps satisfy the full CAR and raise or lower total charge by three. Locality uses the usual graded fermion convention. Representing the same operators as qubit matrices can introduce sign strings.

**Match to the original code.** In each block, choose lower levels alternating $-3,+3$ in mode order. Both are legal lower levels. With the even block sizes their sum is zero. A reference occupation word $\lambda$ has the neutral word $\lambda$, fixed normalized matter-clock states independent of the word, and auxiliary charges $r_a+3\lambda_a$. The total of the block is $3m$. The $b_a$ and adjoints preserve this family and give exactly the Fock signs on it.

For each neutral word swap its original normalized coded vector with this reference vector, fixing the orthogonal complement of the pair. The original charges were $3m$ at home and zero on all helpers, whose logical sites are empty. The two vectors are orthogonal since a helper with lower level $+3$ has charge 3 or 6 in the reference. Both vectors have identical block charge and parity. The swaps form an even block-local unitary $S$ commuting with each **block total**. Then $c_a^\dagger=S^\dagger b_a^\dagger S$ and its adjoint give the requested extension in the original coordinates. They can redistribute charge between the home and helpers outside the code. They do not satisfy the stronger site charge condition.

The construction establishes sufficiency for this placement. The lower bound on $k$ holds for every placement. A count of 16 alone gives no guarantee of short range at arbitrary placements. An extra probe orbital, if required to obey full CAR too, is an additional mode. The [static test](Probe.md) uses logical operators and does not include the probe in this sixteen-mode count.

## 4 · Check against the actual Hamiltonians

Place the [three hosts](Probe.md) on those seven sites and give the unused vertices only an empty logical word. All three preserve total number. The one-body hub block has norm at most $1+31/16<3$ by its row sums, so its second quantization costs at most 12. Each outer site costs at most 16. The six hub edges cost at most $2\sqrt{63/32}<3$ each on Fock space, since each hopping matrix has two singular values at most $\sqrt{63/32}$. Each outer link costs at most 2. Onsite repulsion and the chemical terms add less than 2 per site. Thus the incident norm bound $C<40$ is conservative for all three hosts at every twist. Taking $\Lambda=100$ and $\mu=60$ in [Code](Code.md) excludes all noncoded states below $E_0+60$ in common model energy units.

The two cutoffs agree on every intended state and all its dynamics. Agreement there cannot determine which full operator algebra the hardware permits. Equally, a full canonical extension does not fix the transfer gap of the logical Hamiltonian. That is a separate experiment.

[Exact arithmetic](extension.txt) checks charge polynomials for all 28 counts from 0 through 27, the disjoint placement, all two-mode basis anticommutators and the reference actions on all 65,536 logical words. [Reduced matrices](carry.txt) exercise the compression and continuous average separately. No calculation constructs the full many-vertex Hilbert space in memory.

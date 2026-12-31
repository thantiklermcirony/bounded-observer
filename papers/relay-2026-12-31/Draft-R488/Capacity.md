# The price of simultaneous use and the first overload

**R488 · Consequences of the [short test](Main.md)**

[Direct checks](ladder.py) · [Results](ladder.txt) · [Count in Lean](Line.lean) · [Finite errors](Errors.md)

## 1. An exact preparation limit

Resolve the register energies into maximal chains separated by the carrier gap $g$. Let $m$ denote the largest number of consecutive distinct energies in a chain. Let $h$ be total dimension, and $s$ the rank after deleting coherences between distinct energies of the initial state. Every test in the premise of [the theorem](Main.md) commutes with the conserved energy and starts with fixed total carrier energy. Thus dephasing the initial register preserves the probabilities. The result applies on each occupied energy subspace, including all vectors in its support. This follows from positivity of the zero-probability events and, for the other two probabilities, from the deterministic flip conclusion applied to a purification of the dephased state.

For width $k$ all prescribed strings of up to $k$ first visits flip with certainty. Each such word therefore maps the occupied support isometrically to the corresponding shifted energy space. In particular every initial energy needs $k$ neighbors on each side. Thus

```math
m\ge2k+1,\qquad \mathrm{rank}\,\rho\le s\le h(1-2k/m)\le h-2k .
```

The first inequality on the rank follows since the support of $\rho$ lies in the sum of the dephased supports. The initial entropy in bits is at most $\log_2 s$. A device initially known to occupy every available level cannot pass.

To see the count, take a chain of length $M$ with nonzero occupancy and write $n=M-2k$. Label its $n$ interior positions by $0,\ldots,n-1$, corresponding to full-chain positions $i+k$. Let $r_i$ be their initial support dimensions. Every full-chain position $i,\ldots,i+2k$ needs dimension at least $r_i$. Choose a peak $p$ of this list. Charge every $i\le p$ to full-chain position $i$ and every $i>p$ to $i+2k$. The $2k$ uncharged positions between them each need at least $r_p$. This is the [formal counting step](Line.lean). With $s_M=\sum r_i$ and chain dimension $h_M$,
$$
h_M\ge s_M+2kr_p,\qquad s_M\le n r_p,
\qquad s_M\le(1-2k/M)h_M .
$$
Sum over occupied chains, using $M\le m$. At least one peak is positive. Also $\mathrm{Tr}(\rho H)-E_{\min}\ge kg$. The energy variance of a valid initial register can be zero.

## 2. An attaining implementation

Use a chain with $m\ge2k+1$ equally spaced energies. Interchange $|1,i\rangle$ with $|0,i+1\rangle$ at every link, fixing the two unmatched states. This visit commutes with the bare energy sum. Start on any interior energy with $k$ available steps on both sides. For a first word the shift after each visit is a partial sum of its signs. During the partner visits the remaining shift is a suffix sum. Neither exceeds $k$ in magnitude. Each path returns to the initial level, and the gap contributes the phase from [the theorem](Main.md). The register is unchanged on an energy eigenstate even conditional on the carrier result. For any superposition on the interior, its ordinary free evolution is the only change. A uniform mixture on the $m-2k$ interior levels saturates the rank and entropy bounds. Equal degeneracies can be added as untouched spectators.

With three levels and the middle state, there is no limit on the number of sequential one-pair trials with fresh carriers. At width two the two extreme strings already require more room. A clock reset, supplying fresh singlets, recording observations and choosing when to look are different resources.

## 3. A compulsory failure on the smallest device

Assume the exact tests through width $k\ge2$ and **precisely $2k+1$ register dimensions**. Then there is a single nondegenerate ladder. The start is its center. All resonant two-state blocks are swaps up to phase. Indeed the all-up and all-down prefixes force one deterministic direction on every link, and unitarity forces the other. Denote the product of the two phases on the edge from level $i$ to $i+1$ by $w_i$, with the center labeled 0.

At width one, zero-delay return gives $w_{-1}=w_0$. For $2\le j\le k$, compare an all-up first word with $j-1$ up steps followed by a down step. Their closed paths cover, once in each direction, respectively edges $0,\ldots,j-1$ and $-1,\ldots,j-2$. Perfect return requires the two products equal. Thus $w_{j-1}=w_{-1}$. Reflect the comparison to cover all lower links. Every fully flipping closed path of $j$ pairs contributes the same product $w_0^j$.

At width $J=k+1$, only the two constant first words hit an unavailable step. Their last first carrier stays unchanged at the endpoint. All partners still flip because there are $k+1\le2k$ available steps in the opposite direction. The last pair for either word has equal bits, hence zero overlap with an all-singlet result. Every other word follows a valid fully flipping path. Omitting the two extreme phases from the uniform sum gives
$$
\Pr(\text{all return at width } J)=
\left[\cos^J(n\phi)-2^{1-J}\cos(Jn\phi)\right]^2 .
$$
At zero delay the probability of at least one escape is
$$
\boxed{1-(1-2^{-k})^2=2^{1-k}-4^{-k}.}
$$
This is forced by the minimal dimension and exact premises. It is also attained at $k=1$ by the specified three-level swap construction. We make no width-one inference from the two-width theorem.

| Width already supported | Minimum levels | Next width | Loss at zero delay |
|---:|---:|---:|---:|
| 2 | 5 | 3 | 43.7500% |
| 3 | 7 | 4 | 23.4375% |
| 4 | 9 | 5 | 12.1094% |
| 5 | 11 | 6 | 6.1523% |

Because the exceptional words become rare, a larger device is tested more efficiently by [sending deliberately polarized inputs](Errors.md). On the smallest ladder the first $k$ identical inputs flip and the next one does not. A larger system can have a different first failure. The actual observed frequency alone cannot establish minimal dimension.

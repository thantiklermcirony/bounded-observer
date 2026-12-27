# The cost of asking for the entire measurement

[Guide](README.md) · [Detection theorem](Reader.md) · [Full proof](exact.py) · [Thresholds](band.txt) · [Hardware](hardware.py)

## 1. Exact probabilities on all inputs

Let $P_N$ be the sum of the projectors on the equal-amplitude Dicke rays, one per total charge of the $2N$ paired bits. Extend by zero off-code. Any positive flag effect with exactly zero ideal flags must annihilate all these rays. Thus $I-P_N$ is the largest such effect. Suppose the reader must implement the binary effect $P_N$ on **all inputs**. It need not return a projected state.

At a cut after $`r<N`$ contacts the sharp coherent dimension is $2r+1$ and the sharp conserving charge width is $2r$. Peak costs between contacts are $2N-1$ and $2N-2$. For $N=1$ count one trivial state. Arbitrarily long classical records are allowed.

For necessity let $K$ be any refined prefix Kraus map for a classical transcript and $E$ the subsequent accept effect on memory plus untouched suffix. Write $R=K\otimes I$. Exactness gives $ER=RP_N$ because every component must accept the range and reject the kernel without error. Thus $`K^*K\otimes I`$ commutes with $P_N$. For a continuous transcript use a common dominating measure and a finite basis to take the identities simultaneously almost everywhere.

Set $m=2r$, $n=2(N-r)$. In prefix Dicke coordinates the vacuum-vacuum suffix slice of $P_N$ has diagonal $\binom m j/\binom{m+n}j$ and vanishes on the complement. The positive values strictly decrease by the ratio $(m-j)/(m+n-j)$. Thus $`K^*K`$ preserves the prefix Dicke subspace and is diagonal on it. The vacuum-one slice has all adjacent links nonzero, forcing a constant diagonal. Every nonzero restriction is a scaled isometry on all $m+1$ rays. Some restriction is nonzero by trace preservation.

For charge, the target is invariant so dephasing an independent initial reference still implements the same measurement. Resolve fresh and discarded charges in the refinement. Each prefix charge goes to that charge plus a common offset. A nonzero restriction must carry all $m+1$ levels. See [exact.py](exact.py) for the reference argument.

## 2. A smaller measurement suffices for detection

The reader can retain cumulative excess inside $[-H,H]$ with $H\ge D$. At every level retain the normalized equal sum of prefixes that have stayed inside. Let $b_j(s)$ count such prefixes at excess $s$. Starting at zero, merge pairs of old level and incoming microletter with new excess $s'$ into the surviving direction with coefficients $\sqrt{b_j(s)/b_{j+1}(s')}$. Each populated row has norm one. Map it coherently to level $s'$, releasing a fixed unit, and flag orthogonal directions. Off-code releases flag separately. An exit from the band is **inconclusive**. On a closed source no paired history can exit. On the ideal all allowed paths at a given charge have equal amplitudes, so the flag never appears. Removing the band restriction gives the full measurement and attains both peak costs above.

For a source with initial charge $a$ and terminal charge $b$, at most $`(A_D^N)_{ab}`$ paired histories are available. Every one lies inside the reader band. Projecting onto the corresponding uniform ray gives by Cauchy the worst-case miss

```math
 M_{D,H}(N)=\max_{a,b}\frac{(A_D^N)_{ab}}{(A_{2H}^N)_{H,H+a-b}} .
```

Take only positive numerators. Initial sectors may be dephased because the effect is invariant. End sectors are traced. Equality is achieved by the uniform vector of legal histories for the maximizing endpoints. At each step use amplitudes equal to square roots of the fractions of legal completions to the chosen endpoint. They telescope and charge conservation makes different input levels orthogonal. This permits a programmed start and deadline. The unrestricted denominator is $\binom{2N}{N+a-b}$. Taking the full projector proves the unrestricted optimum.

| Source width | First possible 95% deadline | Smallest centered width reaching it | Exact projector width |
|---:|---:|---:|---:|
| 1 | 15 | 8 | 28 |
| 4 | 66 | 18 | 130 |
| 8 | 185 | 30 | 368 |
| 12 | 363 | 44 | 724 |

The third column minimizes only within the centered family at the given deadline. The width 18 example carries 19 coherent levels. The one-unit construction in [Construction](Construction.md) carries three levels and has a longer certified deadline. Both avoid the 131 levels required to reproduce every outcome probability at 66 contacts.

## 3. Implementation and context

[hardware.py](hardware.py) specifies a destructive prefix merge with a store of pair cells, one moving clock fermion and a programmed two-body Hamiltonian for each contact. The clock uses at most $43W+18$ links for store width $W$. [Checks](hardware.txt) include signs, raw columns and clock arrival. For a centered test, distinguish underflow and overflow from other failures by the extreme empty-store plus 00 and full-store plus 11 configurations on the failure branch. These lie in separate total-charge sectors. Do not measure surviving heights. The script tests the merge itself. It does not implement the entire adaptive reader of the other paper. No hardware was built.

Sequential preparation of a specified Dicke state has established matrix product constructions. [Raveh and Nepomechie](https://arxiv.org/abs/2408.04729) give minimal representations and preparation circuits. Here the observable spans **all** charge sectors and the reader must operate in input order. Conservation constraints on measurement have an extensive literature, including [Ozawa](https://arxiv.org/abs/quant-ph/0112154). Here the global target commutes with total charge. The constraint arises when the reader has already released part of the record. These references give context only. Priority has not been established.

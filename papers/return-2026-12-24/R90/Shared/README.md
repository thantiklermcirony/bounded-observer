# Same two local states, different power to report what happened

[Overview](../README.md) · [Independent comparison](../Reference/README.md) · [Flow certificate](check.py) · [Results](results.txt)

Prepare a 17-energy clock and a two-energy reference. Neither local state contains the hidden setting after averaging over common time. We can keep **both local density matrices identical** between two apparatus designs while nearly doubling the best guaranteed acceptance on the R89 two-setting task. What changes is the joint preparation.

| Preparation | Reference energies | Exact target | TV tolerance 0.001 |
|---|---|---:|---:|
| Independent before common time average | 0, 5 | 14.57% approximately | 15.60% |
| Correlated before the read | 0, 5 | 28.88% | 30.92% |

These are optimal for two reference energies in their respective preparation classes. The clock marginal is diagonal with probabilities $b_j=2^{-16}\binom{16}j$. The reference marginal is an equal mixture at energies zero and five. Relative evolution changes only the joint state. This comparison is separate from the full recovery test.

## 1 · Give the two reference energies a gap $d$

Allow any joint preparation with the specified clock probabilities. The hidden choice acts only by multiplying the clock energy $k$ by $z^k$, for $z=(63+16i)/65$ at setting one and 1 at setting zero. Restrict measurements to commute with total energy. The [sector argument](../Reference/README.md) bounds acceptance by $(1-F)/(1-G_e)$ where $F$ is the sum of magnitudes of the joint phase sums. Purifying a mixed preparation within sectors preserves the joint energy probabilities and only gives the detector extra information. It suffices to find the smallest $F$ and then test attainability for the pure blocks.

Interference requires an integer gap $1\le d\le16$. Partition clock energies into paths $j,j+d,j+2d,\ldots$ for residues $`0\le j<d`$. In each path let $A_j$ and $B_j$ sum the probabilities on alternating sites, starting with $A_j$. The exact minimum is

$$
\boxed{\displaystyle F_d=\sum_{j=0}^{d-1}|A_j+z^dB_j|.}
$$

The argument below also works at other depths for the same paths with positive binomial weights.

## 2 · Why the path formula holds

A total energy block can join only consecutive sites on its path. The lower clock site uses the higher reference energy. The higher clock site uses the lower reference energy. After removing a common phase, the magnitude of its phase sum is $|a+z^d b|$ for the two assigned masses. Interchanging their order leaves this magnitude unchanged. Thus always put the even-site contribution first, also for a single unmatched mass. The triangle inequality on each path gives the displayed lower bound.

To attain it, normalize even sites by $A_j$ and odd sites by $B_j$. Send unit total normalized mass along nearest-neighbor edges so the sums at the incident sites equal the respective normalized weights. For edge flow $t$, assign $A_jt$ from its even site and $B_jt$ from its odd site into their shared total-energy block. All contributions on this path now have the same ratio. The triangle inequality becomes an equality. For an isolated site one may split its mass equally between both reference levels.

**Existence of the flow.** Write $e_i,o_i$ for the normalized masses at sites $2i,2i+1$ along a path and $E_i,O_i$ for their cumulative sums, extending with zero masses outside the path. The required inequalities are $O_{i-1}\le E_i\le O_i$. The binomial weights sampled every $d$ steps are log-concave since the consecutive binomial ratios decrease. Thus the ratio $o_i/e_i$ is nonincreasing, allowing zero at a trailing unpaired even site. The differences $o_i-e_i$ change sign at most once from positive to negative and sum to zero, giving $E_i\le O_i$. Likewise the ratio $e_i/o_{i-1}$ decreases, beginning with an unmatched $e_0$ and possibly ending with an unmatched shifted odd site. This gives $O_{i-1}\le E_i$. The edge flows from even $2i$ to the right and from the next odd site to its right are respectively $E_i-O_{i-1}$ and $O_i-E_i$. They are nonnegative and meet all demands.

Assign positive square-root amplitudes to each block according to these masses. After common time averaging the local marginals are diagonal. The construction gives balanced reference probabilities by reflection of the binomial weights and uniqueness of the normalized path flows. The [replay](results.txt) independently checks both marginals and every flow using fractions.

## 3 · What the optimum means

At gap five, $F_5\simeq0.8890195861$. Each occupied normalized overlap is at least 0.8305, above either required output overlap. The isometric construction from [the two-setting theorem](../Reference/README.md) therefore attains both maxima in the table. For every other integer gap the TV upper bound lies below 0.282, and the exact upper bound below 0.263. For gaps eight, ten and twelve, the replay explicitly marks upper bounds for which this sector construction need not attain equality. These gaps cannot affect the optimum.

Even two energies at gap three suffice to beat the counted benchmark in the correlated model. A smaller span cannot do so with any number of levels. Each total-energy phase sum would then cover an arc of at most $2\arg z$, and projection onto the midpoint direction gives normalized magnitude at least $\cos(\arg z)=63/65$. This implies TV acceptance below 0.086. The minimum span is therefore three here, compared with six under independent preparation.

The reference carries no local setting message. Its correlations with the clock are a supplied resource. No inference about nonlocal signalling, subjective awareness or universal physics follows from improved performance. A full accounting must include a source of those correlations. [The finite apparatus](../Inside/README.md) gives a fixed-energy construction with a larger reference.

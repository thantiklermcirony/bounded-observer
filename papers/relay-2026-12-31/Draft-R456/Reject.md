# A count that a local store cannot easily produce

**Daniel John Murray · Bounded Observer R456 · 30 December 2026 · Written result for review**

[Assumptions](Main.md) · [Calculation](reject.py) · [Transcript](reject.txt)

## 1 · The finite inequality

Choose the sign of the energies so that $a>0$ in Main. For $a<0$ the same argument applies to the negatives of both free Hamiltonians. Take a set $T$ of output words with energy at least $y$. Let $\pi_x$ be the chance that the uniform input energy exceeds $x$. Suppose the distance from the mean of the free source spectrum to its upper end is at most $(1-c)w$. Define $g=y-x-(1-c)w$. For $g>0$,

```math
 \boxed{\Pr_{\rm device}(T)\le\pi_x+
 \frac{m|T|}{d^N}\exp\!\left(-\frac{g^2}{2B_2}\right).}
```

With $B_2=0$ take the last term to be zero. No independence of the output letters is assumed.

**Proof.** Restrict the incoming mixture to words with energy at most $x$, without renormalizing. Its density on the joint space is bounded above by $I/d^N$. It has total energy at most $x+\lambda_{\max}$ in the sense of spectral support, even for a coherent initial source. Exact conservation preserves the bound and support. On the event $T$ the final source therefore lies at or below $\lambda_{\max}+x-y\le\mu-g$.

If $P$ is the projector onto that lower tail with positive rank $r$, its normalized state has entropy $\log r$ and mean at most $\mu-g$. [The transport bound](Main.md) gives $g\le\sqrt{2B_2\log(m/r)}$. Counting the $|T|r$ possible directions proves the claim. The remaining initial mass contributes at most $\pi_x$.

## 2 · Strong failure at a fixed shortfall

Suppose $B_2\le BN$ for a positive constant $B$, $w/N\le w_0$ and $a>(1-c)w_0$. Choose $x$ just above the incoming mean and $y$ just below the target mean, with deviations $\delta N$ each. Restrict $T$ also to target words with information at most $N(H(p)+\delta)$. It has at most $\exp(N(H(p)+\delta))$ words. The target mass tends to one and $\pi_x$ tends to zero. All variables have finite support on the corresponding probability laws.

For $u=\limsup N^{-1}\log m$, the upper bound tends to zero if

```math
 u<D+\frac{(a-(1-c)w_0)^2}{2B}.
```

Choose $\delta$ small enough to retain strict slack in the exponent. Thus the joint total variation tends to **one**. A constant deficit in width at minimum memory cannot be saved by accepting a small fixed error. The proof also gives a quantitative extra-memory requirement under the specified contact budget.

## 3 · An event with integer checks

Use 10,000 independent fair qubits at the input, levels 0 and 1, and ask whether at least 7,470 outputs are high. The proposed independent target has high probability $3/4$ per qubit. Consider a free source with at most 1,900 two-level sites on a bipartite graph, using single-site and pair terms, width at most 2,500 and $b_i\le1$ at each site. All internal storage counts. Take $x=5150$, $c=1/4$. Then $g\ge445$ and $B_2\le1900$.

| Quantity | Value |
|---|---:|
| Independent target probability | 0.7596990457 |
| Uniform input above 5,150 | 0.001305368953 |
| Additional rank allowance | less than 0.000000370 |
| Device event probability | less than 0.001306 |
| Total variation from the target | greater than 0.75839 |

The script evaluates binomial tails by integer arithmetic and bounds the exponential above by the reciprocal of the first 201 nonnegative terms of its positive-argument series. The table rounds for display. This is a finite inequality with a prospective measurement, without hardware data.

## 4 · Change only the permitted interaction graph

Keep 10,000 ports, unit gap and width 2,500. For this comparison take $n=1896$ private qubits, threshold 7,500 and per-site bound $b=2w(n-1)/n^2$. A bipartite store has probability less than 0.002465 by the same test at $x=5150$.

Now allow all pairs and take the diagonal spectrum
$$
 H_B=\frac w{n^2}\left(\sum_{i=1}^n Z_i\right)^2
$$
with $Z_i$ taking values $\pm1$. It has exactly this width and contact bound. For a diagonal function of a bit the contact cost is half the largest change under flipping that bit, by compressing to each fixed remaining word for the lower bound and subtracting the pointwise midpoint for the upper bound. Launch at all zeros. For each input count $k=5000,5001,5002$ map all words to distinct words of count $k+2500$ paired with private words of weight $n/2$. There is space since
$$
 \binom{10000}{k}\le\binom{10000}{k+2500}\binom{1896}{948}.
$$
Swap the paired basis states and leave others unchanged. These disjoint transpositions conserve energy. The event probability is at least 0.02392796. This finite separation uses the same input, port energies, private dimensions, width, contact ceiling and allowed global conversion. The storage graph changes. It compares events and does not implement the full target law.

## 5 · A single count can be imitated

For another control take $n=1912$, $b_i\le1.5$, threshold 7,504 and the same width. The bipartite probability is below 0.001306. Allow a many-body energy depending on private Hamming weight $j$,
$$
 H_B(j)=\max(2500-3j,\ 2(j-930),\ 0).
$$
Its width is 2,500, contact at most 1.5 and the initial all-zero word is at its maximum. For $k=5004,\ldots,5150$, write $k-5004=2l+s$ with $s=0,1$. Send input count $k$ to output count $7504+s$ and private count $930+l$. Energies match and [the script](reject.py) verifies the binomial capacities for every count. Different $k$ have disjoint output classes.

Replace each transposition by the same rotation angle in the corresponding equal-energy plane. This changes the event probability continuously from the untouched fair tail to that tail plus 0.47079169, rounded. The target 0.46854971 lies strictly in this interval. Matching this one statistic is possible. Matching the whole law does not follow.

## What would be tested?

The stated probability bounds apply to any implementation meeting the complete contract, even if its unitary can access all sites at once. An experiment would need independent evidence on the source size, its energy range, its contacts, the launch and energy conservation. Uncounted preparation records, a work supply or feedback can invalidate the comparison. A failure challenges the combination of assumptions. It does not by itself locate an unseen interaction.

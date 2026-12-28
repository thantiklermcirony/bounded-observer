# Is independence of the other two readings enough?

**Supplement to [Six comparisons](README.md) · 28 December 2026 · Mathematical example**

There are two different requirements on the three dials.

1. Each reading is a function of the local setting and a random seed chosen independently of **all** settings.
2. Changing any one setting never changes the joint distribution of the other two raw readings.

The first implies the second. The converse fails in precisely the six-comparison experiment. Here is a finite gap. Under the first requirement the best win rate is $5/6$. Under the second it is **one**, and the smallest common ordered alphabet that attains one with three distinct scores on every trial has **seven** labels. The second requirement is the no-signalling condition for these probability tables. It does not guarantee realization by separated physical instruments.

## Seven suffice

Call the large setting L and the small setting S. Each entry below is a sorted list of the labels sent by the L sites and a sorted list for the S sites. For example, 13/2 means the L sites get 1 and 3 in random order and the S site gets 2. Choose an entry with probability equal to its weight divided by twelve. Randomize assignments uniformly within each group, independently for the two groups. A dash is an empty list.

| Number of S sites | L / S pattern, followed in parentheses by its weight |
|---|---|
| 0 | 136/– (3), 035/– (3), 036/– (6) |
| 1 | 13/2 (1), 35/4 (1), 36/4 (1), 03/2 (1), 03/1 (2), 36/5 (2), 16/3 (1), 05/3 (1), 06/3 (2) |
| 2 | 3/12 (2), 3/45 (2), 1/23 (1), 5/34 (1), 6/34 (1), 0/23 (1), 0/13 (2), 6/35 (2) |
| 3 | –/123 (6), –/345 (6) |

Every lone S is the middle and every lone L is an extreme. [The rational enumeration](marginals.py) checks normalization, all twelve single-setting changes and the full six-order distributions for all eight settings. [Output](marginals.txt). Each comparison of probabilities is exact. A numerical linear feasibility search supplied a candidate. Its rational symmetrization above is sufficient to verify the claim independently of that search.

The equal-setting rankings are uniform. Each lone S has the two allowed rankings equally often. Each lone L has the four allowed rankings equally often. Thus this table can supply the arbitrary replacement component used in the preceding paper without changing a remote pair marginal when one setting changes. The separate-dial component in that proof uses six labels, so both components can share the seven-label alphabet. Consequently **every** two-setting angular rank table in that paper has a no-signalling extension to raw scalar readings on at most seven labels. The extension may depend on the public scale pair. This does not produce one joint law for a continuum of settings.

## Why six cannot suffice

Suppose scores are strictly distinct in every supported triple. Number the available labels from zero to $n-1$. Since an S site must be strictly middle when the others use L, no S score can ever be zero or $n-1$. The single-site marginal is unchanged by changing either other setting.

Choose any positive-probability LLL triple. List its scores as $`x<m<y`$, keeping track of which site has which value. Retain the pair $x,m$ and switch the third site to S. That pair still has positive probability, so there is some $s$ with $`x<s<m`$. Retain the pair $s,m$ and switch the remaining L to S. This pair again has positive probability. The lone L at $m$ must be extreme. Since $`s<m`$, the other S is some different interior label below $m$. Thus two distinct interior labels below $m$ are required.

Starting over with the original pair $m,y$ gives two distinct interior labels above $m$. The two endpoint labels, these four interior labels and $m$ require at least seven labels. We have used only positive pair support, never a joint assignment of the six scores. [Labels.lean](Labels.lean) checks the arithmetic and pair-witness implication. [Axiom log](Labels-log.txt). The support argument is on paper.

## Interpretation

The table is a mathematical object. Its description uses the number of S settings, which would be extra information for a central generator. It provides no physical protocol for isolated sites. In particular neither a violation of the separate-dial bound nor an observed absence of remote marginal changes would prove superluminal signalling. Determining which of these scores are realizable by quantum states with separate measurements needs a further argument. No physical measurement is claimed.

Run **python -B marginals.py** with assertions enabled. Compile **Labels.lean** with the same pinned environment as [Local.lean](Local.lean).

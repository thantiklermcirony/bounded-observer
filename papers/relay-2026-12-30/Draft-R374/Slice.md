# R374 · How many counts suffice when columns appear late?

[Lean proof](Slice.lean) · [Axiom report](Slice-log.txt)

Let $p\ge 1$ be the body order. Column $i$ is available at integer counts $\ell_i\le k\le n-\ell_i$, where $1\le\ell_i\le p$. It has degree bound $b_i\le p-\ell_i$. Assume that each scalar Gram entry $M_{ij}(k)$ is polynomial in the count with degree at most $b_i+b_j$.

## Same-count data

**If $n\ge 3p-1$, the first $2p-1$ counts determine every Gram-entry polynomial.** Compare the entries only where both columns are active. With $L=\max(\ell_i,\ell_j)$, the whole interval from $L$ to $2p-1$ is available. It supplies

$$
2p-L \ \ge\ 2p-\ell_i-\ell_j+1 \ \ge\ b_i+b_j+1
$$

distinct counts. A nonzero difference of the allowed degree cannot vanish there. The result holds entry by entry, even with an arbitrary label set.

## Mixed data

**If $n\ge 2p$, counts 1 through $p$ suffice for an entire mixed grid.** A fixed coordinate of column $i$ is determined by its values from $\ell_i$ through $p$. For a mixed entry $M_{ij}(k,m)$, use the rectangular grid $k=\ell_i,\ldots,p$ and $m=\ell_j,\ldots,p$. First interpolate in $m$, then in $k$ with polynomial coefficients. The proof assumes degree at most $b_i$ in $k$ and degree at most $b_j$ for each sampled section in $m$. A bidegree bound implies these assumptions.

## What fewer counts can miss

* **Any fixed set of at most $2p-2$ same-count samples.** Split the sample set into two parts of size at most $p-1$. Let $A,B$ be the monic products of the corresponding linear factors, taking an empty product to be 1. The level-1 scalar columns $A+B$ and $A-B$ have squared norms that agree exactly on the chosen natural counts, since the difference is $4AB$.
* **Any fixed set of fewer than $p$ mixed counts.** The column $1+\prod_{a\in S}(X-a)$ agrees with the constant 1 on the complete sampled grid and exceeds 1 at every count larger than all samples.
* **One fewer site, $n=3p-2$.** Pair the constant level-$`p`$ column 1 with either sign of the level-1 polynomial $f=\prod_{a=p}^{2p-2}(X-a)$. Both diagonals agree identically. The cross entries $f,-f$ agree over the entire common active interval and differ at $2p-1$, outside that interval. This obstructs recovering the polynomial itself even when every physically shared count is measured.

## Scope

These are worst-case claims for the stated polynomial model and fixed sample sets. They do not show that every polynomial example arises from a specified microscopic Hamiltonian. Recovering the same-count polynomial still leaves the ambiguity in [the affine example](Pencil.md). A mixed grid requires actual access to comparisons across counts.

All 11 theorems in `Slice374` were checked from the pinned formal project using `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Slice.lean`. The log lists each theorem's dependencies.

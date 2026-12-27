# One coordinate system per observer from finitely many returns

[Guide](README.md) · [Lean](Record.lean) · [Controlled version](Test.md) · [Numerical example](calibrate.txt)

The public [RecordWeb.unique](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Web.lean) takes agreement on every closed path. How much of that infinite statement can be checked with finite data? The following reduction works inside its hypotheses.

## A finite test

Use finitely many sites with known equal **corresponding** dimensions in both realizations. Different sites may have different dimensions. Take a finite generating list of directed steps, with access to the echoes needed for taking adjoints. Every path under discussion has to be generated. Fix a candidate $P$. For each source and destination keep a dictionary of paths $B_{xy}$ whose images span all its path matrices. Include the empty path for each site.

For positive dimensions, start with identities and extend retained paths by one step. Keep a path if its matrix adds a dimension to the relevant span. There are at most $n_x n_y$ independent matrices at a pair. When all such extensions reduce, induction covers every word. An empty sector can instead keep a redundant identity. This construction uses the candidate alone.

For each generator $g:y\to z$ and dictionary entry $b:x\to y$ store coefficients satisfying

$$
P(gb)=\sum_{k\in B_{xz}}r_{gb,k}P(k).
$$

There are two tests on the proposed second realization $Q$.

1. For each stored rule set $D=Q(gb)-\sum_k r_{gb,k}Q(k)$ and test $\mathrm{tr}(D^\dagger D)=0$. This is one real scalar per relation. A sum of the nonnegative scalars works too. If $D=\sum_i c_i Q(u_i)$, its squared norm is $\sum_{ij}\overline c_i c_j W_x(u_i^\dagger u_j)$ in the loop accounts. These are weighted readings. Individual amplitudes cannot be rescaled independently.
2. Match the complex traces of the dictionary loops at each site.

**Claim.** These conditions are necessary and sufficient for a family of unitary matrices $U_x$ with $Q(g)=U_y^\dagger P(g)U_x$ for every path $g:x\to y$.

**Proof.** The first test forces every matrix difference to vanish. Identities have common expansions. At the next step multiply the old coefficients into the common rule table. Thus both realizations have the same expansion for each word. The second test extends to all loop traces by linearity. Apply the cited theorem. Conversely the site unitaries cancel along paths and preserve traces and zero defects. The implication to the unitaries is the first four results in [the formal file](Record.lean). Its quantifiers also allow infinitely many sites, where the family of checks need no longer be finite.

## Why the second reading matters

Take two sites of dimension three, with identity transport and one loop squaring to identity, transported between sites. Compare the diagonal sign patterns $(+,+,-)$ and $(+,-,-)$. Either pattern gives exactly the same multiplication, including the echoes. The traces are $+1$ and $-1$. No private change of coordinates removes the difference. [The calculation](calibrate.py) also conjugates the two sites independently. A relation can say what an operation does next while leaving out how much of each sector is present.

This reduces the *information required* under the public theorem. It supplies neither the generators of our universe nor a physical apparatus for reading every complex loop. [The next argument](Test.md) changes the experiment to a fixed source and a repeatable instrument. Its measurements and its remaining freedoms are different.

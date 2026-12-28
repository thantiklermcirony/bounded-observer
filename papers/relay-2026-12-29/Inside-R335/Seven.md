# The seven-label example fails a quantum test on pairs alone

**R335 · Exact obstruction for the explicit table in R334, Six comparisons, Pairs.md**

[Exact enumeration](seven.py) · [Output](seven.txt) · [Lean certificate](Seven.lean) · [Axioms](Seven-log.txt)

Three sites choose L or S independently. The R334 construction preserves the full distribution of any two labels when the remaining setting changes. **Even its pair marginals cannot come from separated quantum measurements.** One proof uses only forbidden pairs. A second uses only averages and gives an inequality with a nonzero margin. Both concern this table. Other tables with the same ranking frequencies require their own analysis.

## One label acts as a flag

Give a reading below 3 sign $-1$, a reading of 3 sign 0, and a reading above 3 sign $+1$. The weighted patterns give two facts for every pair.

* Both sites never report 3 together.
* If neither reports 3, their signs are opposite for LL and equal for LS, SL and SS.

Some site must have positive probability of reporting 3 on L. Otherwise LLL would require three binary signs all pairwise opposite. Fix that site to L and condition on its reporting 3. For the actual table this event has probability $1/3$. The other two outputs now have binary signs with correlations

$$
(E_{LL},E_{LS},E_{SL},E_{SS})=(-1,1,1,1).
$$

In a quantum model the flag prepares one conditional state for the other sites, independent of their settings. Indeed its effect $F$ commutes with remote measurements. Applying $\sqrt F$ to a state vector and normalizing gives the required state, with purification allowed. This uses a single fixed local event, without filtering on either remaining setting or answer.

On that state let $b_L,b_S,c_L,c_S$ be the four sign observables applied to the state vector. Their norms are at most one. Pair expectations are real inner products because of commutation across sites. The CHSH combination therefore satisfies

```math
-E_{LL}+E_{LS}+E_{SL}+E_{SS}
\le \|c_S-c_L\|+\|c_S+c_L\|
\le 2\sqrt2
```

by Cauchy–Schwarz and the parallelogram identity. Here it equals 4. Thus even the two exclusions alone suffice. The enumeration additionally verifies the unbiased conditional signs for each choice of flag site and setting.

## A test without conditioning

Write $L_i,S_i$ for the signs at site $i$ under the two settings. Use only moments from a single site or two distinct sites. Put

```math
D_L=\sum_i\mathbb E L_i^2,\quad D_S=\sum_i\mathbb E S_i^2,\quad
C_{LL}=\sum_{i<j}\mathbb E L_iL_j,\quad
C_{SS}=\sum_{i<j}\mathbb E S_iS_j,\quad
C_{LS}=\sum_{i\ne j}\mathbb E L_iS_j .
```

The last sum counts six ordered pairs. All separated quantum measurements satisfy

$$
20D_L+5D_S+28C_{LL}-2C_{SS}-12C_{LS}\ge 0.
$$

For general measurements with positive effects $E_a$ summing to identity, the sign observable is $M=\sum_a s_a E_a$. Its vector $M\psi$ has squared norm at most the observed second moment, since

$$
\sum_a s_a^2 E_a-M^2=\sum_a(s_a\mathbf 1-M)E_a(s_a\mathbf 1-M)\succeq0 .
$$

Use the real part of the inner product. Let $x_i,y_i$ be the L and S vectors, $X=\sum_i x_i$, $Y=\sum_i y_i$. Replacing the second moments on the left by their vector lower bounds gives exactly

```math
2\sum_{i<j}\|(x_i+y_i)-(x_j+y_j)\|^2+\|4X-Y\|^2.
```

All unmeasured inner products between different settings of the same site cancel. The exact table has $D_L=D_S=2$ and $(C_{LL},C_{SS},C_{LS})=(-1,1,2)$. The left side is **−4**. A negative value excludes even limits of commuting-site quantum models. No dimension assumption is needed.

## Exact noise boundary for the six sign vectors

Mix the table, with weight $\nu\in[0,1]$, with the independent product of its own single-site marginals. The signs are centered, so all pair moments scale by $\nu$ while each second moment stays $2/3$. The following threshold concerns only the existence of a positive semidefinite Gram matrix for these six sign vectors.

If a Gram completion exists with smaller diagonal entries, pad to $2/3$ by adding independent orthogonal coordinates. Average over permutations of sites and multiply the Gram matrix by three. Its only unknown is the common same-site L,S inner product $k$ in these units. On the constant site direction and on each of the two orthogonal site directions the respective blocks are

```math
\begin{pmatrix}2-2\nu & k+2\nu\\ k+2\nu & 2+2\nu\end{pmatrix},
\qquad
\begin{pmatrix}2+\nu & k-\nu\\ k-\nu & 2-\nu\end{pmatrix}.
```

Both determinants must be nonnegative, so

$$
3\nu\le |k+2\nu|+|k-\nu|\le 2\sqrt{1-\nu^2}+\sqrt{4-\nu^2}.
$$

The left side increases and the right side decreases. They meet at $\nu=2/\sqrt5$. Conversely $k=-\nu$ makes both determinants $4-5\nu^2$, so the six-vector test passes exactly for $\nu\le2/\sqrt5$. Passing this test alone supplies no quantum realization of the noisy distribution.

## Scope and replay

Run `python -B seven.py` to enumerate the weighted table using exact fractions. The Python test checks the forbidden pairs and computes the witness inputs. In the pinned Mathlib environment run `lake env lean -j3 -DwarningAsError=true Seven.lean`. Lean checks the sum-of-squares identity as an inequality and the contradiction from the five aggregate moment constraints. The measurement argument, conditional proof and noise threshold are written proofs. No physical data enter this example.

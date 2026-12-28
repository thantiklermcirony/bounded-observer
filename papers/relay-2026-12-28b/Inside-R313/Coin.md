# How much of a record does one future question need?

**Daniel John Murray · Bounded Observer · R313 · Mathematical construction for review**

[Guide](README.md) · [Calculation](coin.py) · [Output](coin.txt) · [Repeated use](Repeat.md)

Take sixteen cells. A balanced pair has lengths $3/4,5/4$, the remaining cells have length one, and every clock rate is one. The count $j$ of pairs ranges from zero through eight. The arithmetic mean length and the inverse-cube weighted clock rate are both exactly one for every case. The hidden weight per cell is

$$
 W_j=1+j\alpha,\qquad
 \alpha=\frac{(3/4)^{-3}+(5/4)^{-3}-2}{16}=\frac{1489}{27000}.
$$

A later neighbour has a clock rate of two and total weight $q>0$ in units of the original cell count. The combined weighted rate is $1+q/(W_j+q)$.

To return that exact number from a single specimen, a memory must distinguish all nine cases, even if $q=1$ is fixed. The question changes if the caller merely wants a sample. Let a binary output choose the neighbour with probability $q/(W_j+q)$. Reading two on that outcome and one otherwise produces the correct expectation.

**Result.** For one such sample with the neighbour chosen after storage, the minimum classical alphabet has nine labels. The minimum complex quantum dimension is three. This also holds per block when *both* blocks are unknown and passed separately to one joint reader. A single three-level system cannot reliably reveal which of nine histories occurred.

## 1. Resources and lower bounds

The encoder sees the block and sends a single message. The reader has no shared random seed, entanglement, side channel, or continuing access to that preparation. Independent local randomness is free. In the two-input problem the senders prepare independent messages, the second block has weight $W_l$ and uniform clock rate two, and the reader receives both messages. A joint quantum measurement is allowed. Outcomes are binary, with no postselection. The cost counts message alphabet size or complex Hilbert dimension, without charging for the circuitry or the accuracy of setting real parameters.

For $M$ different positive weights and $M$ different positive queries, including the option $q_l=W_l$, the table

$$
 P_{jl}=\frac{q_l}{W_j+q_l}
$$

has rank $M$. Indeed a vanishing linear combination of rows, after division by $q_l$ and multiplication by $\prod_i(W_i+q_l)$, gives a polynomial of degree at most $M-1$ vanishing at $M$ distinct points. Evaluating that zero polynomial at $-W_j$ forces the coefficient of row $j$ to vanish. No experiment uses negative weights. [Formal rank result](Query.lean)

For a classical encoding with $K$ labels the table factors through the $M$ by $K$ matrix of message probabilities, so $K\ge M$. Storing the index attains equality. A $D$-level quantum system gives a factorization through the real vector space of Hermitian matrices, so $D^2\ge M$. In the two-input problem, averaging over the other sender gives a linear functional on the first message. The bounds hold on each side. Shared randomness across encoding and reading could change this factorization.

One fixed query known in advance needs at most two classical labels. One could sample its result while encoding. The lower bound above uses the ability to choose the later question.

## 2. A quantum encoding for every positive query

Choose one of the weights $C$ as a reference and define

$$
 z_j=\frac{W_j-C}{W_j+C},\qquad
 r=\max_j |z_j|,\qquad p=\frac{q}{q+C}.
$$

Assume $M>1$, so $`0<r<1`$. In a real sequence space with coordinates $a=1,2,\ldots$ put

$$
 v_j(a)=z_j^a/r^{a/2},\qquad b_q(a)=r^{a/2}(2p-1)^{a-1}.
$$

Their norms are bounded by $h=\sqrt{r/(1-r)}$. A geometric series gives

$$
 \frac{q}{q+W_j}=p-2p(1-p)\langle v_j,b_q\rangle .
$$

One vector $v_j$ vanishes, so their span has dimension at most $M-1$. Project onto that span, then embed it isometrically into traceless Hermitian matrices with inner product $\mathrm{tr}(AB)$. This is possible whenever $D^2\ge M$. Denote this composite map by $G$. Only finite matrices are transmitted.

Use the state and binary effect

$$
 \rho_j=I/D+\kappa G(v_j),\qquad
 E_q=pI-\frac{2p(1-p)}{\kappa} G(b_q),\qquad
 \kappa=\sqrt{2/D}.
$$

The trace rule gives the desired probability exactly. To check positivity set $c=\sqrt{(D-1)/D}$. The operator norm of a traceless Hermitian matrix is at most $c$ times its Hilbert–Schmidt norm. Indeed the other eigenvalues sum to the negative of the extremal one, so the sum of their squares is at least its square divided by $D-1$. Thus $\rho_j\ge0$ and $0\le E_q\le I$ follow from $\kappa c h\le1/D$ and $2ch/\kappa\le1$. Both reduce to

$$
 2(D-1)r/(1-r)\le1 .
$$

This is a sufficient range condition. For sixteen cells take $C=W_4=8239/6750$. Then $r=1489/14989$ and $D=3$ gives $1489/3375<1$ on the left. The upper and lower bounds agree.

## 3. When neither block reveals its weight

Send the same encoding independently for blocks $j,l$. Write $G_a=G(e_a)$ for each sequence basis vector. Then $\mathrm{tr}(\rho_jG_a)=\kappa v_j(a)$. A *fixed* effect on the two messages is

```math
 \begin{aligned}
 F={}&I\otimes I/2+
 \frac{\sqrt r}{2\kappa}(I\otimes G_1-G_1\otimes I)\\
 &+\frac1{2\kappa^2}\sum_{a\ge1}r^{a+1/2}
 (G_a\otimes G_{a+1}-G_{a+1}\otimes G_a).
 \end{aligned}
```

This series converges in operator norm to a single finite matrix. For independent inputs its expectation is

$$
 \frac12+\frac{z_l-z_j}{2(1-z_j z_l)}
 =\frac{W_l}{W_j+W_l}.
$$

The operator norm of the departure from $I\otimes I/2$ is bounded by

```math
 \sqrt r\, c/\kappa+\frac{r^{3/2}c^2}{(1-r)\kappa^2}.
```

In the example $c=\kappa$ and this bound is below $0.350$. Thus $F$ and $I-F$ are positive. Both unknown blocks can use three levels. A mathematical reader operating on the two messages together can return one appropriately weighted clock sample without knowing the two original weights.

This construction does not produce a fresh state encoding the entire combined block. It makes one binary decision. Treating the reader as a freely reusable device for successive mergers would exceed the result.

## 4. Finite coordinates for checking the example

The [code](coin.py) avoids diagonalizing a nearly singular matrix of probabilities. Let $t_j=z_j/\sqrt r$. List the nonzero $t_j$ in any order as $a_i$. For $|u|<1$ use

```math
 b_a(u)=\frac{u-a}{1-au},\qquad
 g_i(u)=\frac{\sqrt{1-a_i^2}}{1-a_i u}\prod_{h<i}b_{a_h}(u).
```

The identity

$$
 \frac{1}{1-uv}=\frac{1-a^2}{(1-au)(1-av)}
 +\frac{b_a(u)b_a(v)}{1-uv}
$$

telescopes. Whenever one argument is a knot the tail vanishes. The coordinates for $v_j$ and the projection of $b_q$ are respectively $t_j g_i(t_j)$ and $`\sqrt r\,g_i(\sqrt r(2p-1))`$. This follows by taking inner products with all $v_j$ and using the identity. The nonzero inputs span these coordinates because the knot evaluation matrix is triangular with nonzero diagonal. The embedding uses an orthonormal basis of traceless Hermitian matrices. Coefficients of $u^{a-1}$ in $g_i$ give the coordinates for $G_a$ by expanding the query formula in powers of $\sqrt r(2p-1)$.

The check uses the first 64 power coefficients for the joint effect. The omitted operator norm is at most $r^{64+1/2}c^2/[(1-r)\kappa^2]$. All 81 ordered pairs are compared with the exact rational targets in double precision. A separate sweep tests one-sided effects on 257 logarithmically spaced queries. The construction and the norm bound supply the proof. Floating-point agreement alone would be insufficient to certify the exact rank.

## 5. Exactness matters

An invertible square subtable $A$ of size $m$ stays invertible under entrywise errors smaller than $`1/(m\|A^{-1}\|_\infty)`$, where the norm is maximum absolute row sum. Indeed the product of the inverse and the error has norm less than one. The [replay](coin.txt) uses rational elimination. With all nine queries chosen from the nine weights, this sufficient threshold is only about $2.32\times10^{-23}$. Choosing nine different freely adjustable queries gives a threshold around $8.65\times10^{-16}$ for the displayed design. Neither value is a necessary precision or an optimal bound.

Conversely an approximate classical scheme uses just $K$ labels for the one-sided question. Generate $K-1$ independent signs of mean $z_j/r$, transmit their positive count, and let the receiver choose a uniformly random ordering compatible with the count. Let $S_l$ be the product of the first $l$ signs. Output success with conditional probability

$$
 p-2p(1-p)\sum_{l=1}^{K-1}(2p-1)^{l-1}r^l S_l .
$$

This is in $[0,1]$ whenever $2r/(1-r)\le1$. The regenerated sequence has the original distribution. Taking its expectation truncates the geometric series, giving uniform absolute error at most $r^K/[2(1-r)]$. For this example two classical labels suffice for error below 0.00548 and eight for error below $5.27\times10^{-9}$. These upper bounds need not be optimal. A comparison of actual instruments would need error budgets and an independently justified resource model.

## 6. Which question changed?

To output the exact merged rate on one trial, even a quantum carrier needs nine perfectly distinguishable preparations. Take one fixed $q$. The nine rates are distinct. Group the outputs into their nine possible answers. If the effect $A_j$ for answer $j$ has probability one on state $j$ and zero on every other state, it acts as the identity on the support of state $j$ and as zero on the other supports, by positivity of $A_j$ and $I-A_j$. The supports are orthogonal.

A one-sample reader can use a smaller carrier because the possible outputs overlap. [Repeated access](Repeat.md) asks how long that saving can last if there is only one original message. The distinction is operational. It makes no claim about the precision or the dimension of an actual instrument.

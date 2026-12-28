# The cost of another digit

**Daniel John Murray · Bounded Observer · R313 · Precision theorem for review**

[Guide](README.md) · [Nine inputs](Coin.md) · [Calculation](scale.py) · [Output](scale.txt)

A continuous version of the clock experiment has no exact finite message, even if each original block has just two cells. Yet any requested positive accuracy has a finite solution. How expensive is another digit of probability?

## 1. Statement

Let the two cell lengths be $1-x,1+x$ with $0\le x\le1/4$ and both clocks read one. Their arithmetic mean length is one and so is their weighted clock. The inverse-cube weight per cell is

$$
 w(x)=\tfrac12[(1-x)^{-3}+(1+x)^{-3}].
$$

It ranges continuously over the entire interval $[1,R]$ with $R=4864/3375$. Its derivative is strictly positive for $x>0$. Prepare a second such block independently, with weight $q$ and clocks reading two. A binary decision must choose the second block with probability $q/(q+w)$ to within uniform absolute error $\epsilon$.

Under the [one-use communication assumptions](Coin.md), as $\epsilon\downarrow0$ the minimum classical alphabet size and minimum complex quantum dimension **per message** satisfy

$$
 K_{\rm classical}=\Theta(\log(1/\epsilon)),\qquad
 D_{\rm quantum}=\Theta(\sqrt{\log(1/\epsilon)}).
$$

This holds for two independent messages with a joint measurement. It also holds for one unknown message with a later known positive query, even if the query can be any $q>0$. At zero error no finite dimension works.

The result counts distinguishable classical labels and Hilbert dimension. To express either cost in bits or qubits take a base-two logarithm and round up. The asymptotic saving is a factor of two in the leading logarithm of the digit count. Preparation, input measurement, controlled randomness, computation and access to a calibrated joint measurement have their own costs. Here they are outside the comparison.

## 2. Lower bound from finite questions

Choose $m\ge2$ equally spaced numbers $x_i$ from 1 to $R$ including both endpoints. Here $x_i$ denotes a weight. Take the same set on both sides. The exact table is $A_{ij}=x_j/(x_i+x_j)$. For any maximal entry error satisfying

```math
 \epsilon < \frac{1}{2R\,m^2\,L^{2(m-1)}},\qquad
 L=\frac{4\mathrm e R}{R-1},
```

every admissible output table still has rank $m$. Thus each sender must have at least $m$ classical labels or quantum dimension at least $\sqrt m$.

**Proof.** Remove the right diagonal factor $x_j$ from $A$ to obtain the symmetric matrix $C_{ij}=1/(x_i+x_j)$. To solve $Cb=e_j$, multiply $\sum_i b_i/(t+x_i)$ by $H(t)=\prod_i(t+x_i)$. The polynomial of degree at most $m-1$ with values $H(x_j)$ at $x_j$ and zero at all other nodes is

$$
 H(x_j)\prod_{l\ne j}\frac{t-x_l}{x_j-x_l}.
$$

At $t=-x_i$ this equals $b_i H'(-x_i)$. Hence the inverse entries are bounded by $(2R)^{2m-1}/(d_i d_j)$ where $d_i=\prod_{l\ne i}|x_i-x_l|$. Number the nodes from zero. With $s=m-1$,

$$
 d_i=((R-1)/s)^s i!(s-i)!\ \ge\ ((R-1)/(2\mathrm e))^s.
$$

Use $\binom{s}{i}\le2^s$ and $`\log(s!)\ge\int_1^s\log t\,dt`$. Undoing the diagonal multiplies each row of the inverse by at most one. Therefore $`\|A^{-1}\|_\infty\le m\,2R\,L^{2(m-1)}`$ in the maximum absolute row sum norm. The error matrix has norm at most $m\epsilon$. Their product has norm below one, which preserves invertibility. Taking $m=\lfloor\log(1/\epsilon)/(4\log L)\rfloor$ satisfies the strict threshold for sufficiently small $\epsilon$. Apply the [factorization bound](Query.lean). For zero error use arbitrarily many nodes.

## 3. Encoding many small moments in a finite system

Take $C=\sqrt R$, $z=(w-C)/(w+C)$, $r=(C-1)/(C+1)<1/10$. Then $|z|\le r$. Choose any integer $k\ge1$. We will store $k$ moments. Write $u=z/r$ and $b_a=r^{a/2}/\sqrt2$ for $1\le a\le k$. The budget satisfies $2\sum_a b_a\le\sqrt{2r}/(1-\sqrt r)<1$.

Choose $D$ with $D(D-1)\ge k$. Each unordered pair of basis vectors $i,j$ supplies two Hermitian matrices supported on that pair. One has off-diagonal entries $1,1$ and the other $i_{\rm complex},-i_{\rm complex}$, with zero diagonals. Choose any $k$ of these matrices $H_a$. They have operator norm one, trace zero and $\mathrm{tr}(H_aH_b)=2\delta_{ab}$. Write $P_a$ for the two-coordinate projection of that pair.

The message is the density matrix

$$
 \rho(u)=(1-2\sum_a b_a)I/D+
 \sum_{a=1}^k b_a(P_a+u^a H_a).
$$

Each parenthesis is positive because $|u|\le1$. The trace is one. The diagonal terms have zero pairing with every $H_a$, so $\mathrm{tr}(\rho(u)H_a)=2b_a u^a$.

There is a classical realization of the same moment identities. With probability $2b_a$ send the index $a$ and a sign of mean $u^a$. Send a blank with the remaining probability. Read $H_a$ as the sign if the index matches, and zero otherwise. The absolute value is at most one. This uses $2k+1$ labels. The next two measurement formulas apply to this realization as ordinary probabilities for the received labels.

## 4. A single fixed joint question

On two independent messages measure the effect

```math
 \begin{aligned}
 F_k={}&I\otimes I/2+\frac{r}{4b_1}(I\otimes H_1-H_1\otimes I)\\
 &+\sum_{a=1}^{k-1}\frac{r^{2a+1}}{8 b_a b_{a+1}}
 (H_a\otimes H_{a+1}-H_{a+1}\otimes H_a).
 \end{aligned}
```

The norm of the departure from $I\otimes I/2$ is bounded by $\sqrt{r/2}+r^{3/2}/[2(1-r)]<1/2$. Thus both outcomes have nonnegative probabilities. For inputs with coordinates $z_1,z_2$ its expectation is

$$
 \frac12+\frac{z_2-z_1}{2}\sum_{a=0}^{k-1}(z_1z_2)^a .
$$

The full infinite series equals the required weight fraction. The absolute truncation error is exactly $`|z_2-z_1|\,|z_1z_2|^k/[2(1-z_1z_2)]`$. The contrast $(z_2-z_1)/(1-z_1 z_2)$ increases in $z_2$ and decreases in $z_1$. Both the absolute contrast and the product magnitude attain their maxima at $(-r,r)$, the two endpoint weights under the chosen reference. Thus the sharp error of this particular truncation is $r^{2k+1}/(1+r^2)$. [Formal bound and equality](Precision.lean)

## 5. A query known only after storage

If the reader knows the actual positive query $q$ when measuring, set $p=q/(q+C)$. One copy of the same message suffices. Take

$$
 E_q=pI-p(1-p)\sum_{a=1}^k \frac{r^a}{b_a}(2p-1)^{a-1}H_a .
$$

Because $\sum_a r^a/b_a=2\sum_a b_a<1$, the effect lies between zero and identity for all $q>0$. Its expectation truncates the geometric series in [Coin §2](Coin.md) after $k$ powers of $z$. The error is at most $r^{k+1}/[2(1-r)]$.

In either case $k=O(\log(1/\epsilon))$ suffices. The smallest integer $D$ with $D(D-1)\ge k$ is $O(\sqrt k)$. This proves the two asymptotic upper bounds with finite constructions at every positive tolerance.

## 6. If the same record has to keep answering

For comparison, require [the conditional accuracy promise](Repeat.md) on one initial record for arbitrarily many questions. The reader can use any fixed $q>0$ repeatedly. The preparation must be the same for every choice of query. For $0<\epsilon<1/2$ the minimum classical alphabet and the minimum quantum dimension now **coincide** and are exactly

```math
 M_{\rm reuse}=
 \left\lceil\frac{\log R}{4\,\mathrm{artanh}(2\epsilon)}\right\rceil .
```

Indeed, for weights $`0<u<v`$ the maximum over queries of the difference in target probabilities occurs at $q=\sqrt{uv}$. Its value is

$$
 \frac{\sqrt v-\sqrt u}{\sqrt v+\sqrt u}
 =\tanh((\log v-\log u)/4).
$$

Put $L_\epsilon=4\mathrm{artanh}(2\epsilon)$. For sufficiency, partition $[0,\log R]$ into the displayed number of intervals of width at most $L_\epsilon$. Store the interval index. At each query sample afresh using the arithmetic midpoint of the two endpoint probabilities. Monotonicity gives the required error even conditional on the full history. Classical labels can also be stored in orthogonal states.

For necessity, if the ceiling is $m\ge2$, take $m$ equally spaced log weights including the endpoints. Their spacing is strictly greater than $L_\epsilon$ because $m-1<\log R/L_\epsilon$. For every pair there is a query whose two allowed probability intervals are disjoint. Repeat it and threshold the empirical frequency between the intervals. The conditional bounds imply that both classification errors tend to zero, by the binomial comparison in [Repeat §3](Repeat.md). This even allows correlated answers. Each binary decision is a single effect on the initial message. In a finite dimension the closed set of effects $0\le E\le I$ is compact, so some subsequence converges to an effect separating that pair perfectly. Their supports must be orthogonal. The separating effects may differ between pairs. All $m$ preparations are pairwise orthogonal, forcing dimension at least $m$. If $m=1$ the lower bound is immediate.

This argument works because the same stored preparation supports any of the later questions. It never asks to reprepare the hidden block. A promise about marginal frequencies alone would not suffice. For small errors the exact cost grows as $(\log R)/(8\epsilon)$ in either kind of dimension, much faster than for a single sample.

## 7. An exact comparison at a finite tolerance

Take $\epsilon=10^{-7}$ and allow any later positive query.

* **One sample.** Six moments fit in $D=3$. Even the loose bound $r<1/10$ gives error below $10^{-7}/1.8$. The interval of weights contains all nine weights of the [finite example](Coin.md). For the same fixed visible reports, every target in the [four-query obstruction](Approx.md) is therefore present here. Its lower bound exceeds $3.31\times10^{-7}$ for a qubit. The minimum quantum dimension is **exactly three**. The same obstruction excludes four classical labels. The explicit classical construction above uses thirteen. This leaves the exact one-sample classical optimum for this continuum and tolerance between five and thirteen.
* **Unlimited reuse of one preparation.** The minimum dimension is **456,833**, for both forms of message. That is a dimension, equivalent to 19 bits of fixed-length classical address space or 19 qubits of dimension capacity if rounded up to full binary registers. Those messages are permitted arbitrary independent scratch space at the reader. The difference measures what information must arrive from the original source.

The [integer check](scale.py) brackets both sides of the ceiling by evaluating $\log R$ and the log of $[(1+2\epsilon)/(1-2\epsilon)]^2$ with 18 terms of the inverse hyperbolic tangent series and an explicit geometric bound on the positive tail. A decimal approximation only proposes the integer. The final inequalities are rational. The same [table](scale.txt) gives reuse costs of 46 at error 0.001 and 457 at error 0.0001.

For a finite menu of weights, start at the smallest uncovered log weight and group all points within $L_\epsilon$ above it. Repeat. The starting points are mutually separated by more than $L_\epsilon$ and each group has diameter at most $L_\epsilon$. The same two proofs certify the greedy count. This explains why nine discrete weights and a continuous interval can have very different reuse costs.

A bound on the error of a probability is not a bound on the observed fluctuation of a single outcome. None of these comparisons gives an observer seven digits of reliable information in one binary answer. Both sample and reuse statements assume a specified clock rule. No claim about the physical origin of that rule follows from the memory theorem.

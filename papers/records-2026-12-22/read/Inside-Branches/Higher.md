[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Higher.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many fresh bits buy a common redraw on a graph?

[Three neighbours](Supply.md) · [Local algebra](../../collection/Inside-Branches/Supply.lean) · [Integer certificates](../../collection/Inside-Branches/higher.py) · [Checked budgets](../../collection/Inside-Branches/higher.txt)

**Four neighbours require ten biased bits in the worst case. Five require fifteen. Six require twenty, saving the first bit over separate unanimous groups.** One construction attains the minimum for every maximum degree through 19. At 20 it misses the optimum by one bit. The exact minimum through 25 is certified below, together with a finite decision procedure and quadratic bounds for all degrees.

The optimization is over the number of fresh biased inputs per attempt. It permits an arbitrarily slow positive clock. Faster clocks give a different problem.

## 1. What the clock must accomplish

Consider a zero-field equal-bond binary model. Put $a=1-b$ and, for the comparator, $b=(1-v)/2$. At a site whose neighbour sum has magnitude $j$, the two central signs differ by $j$ incident walls. Call the states with fewer and more walls low and high. A redraw chooses low and high with weights $a^j,b^j$. Require the same probability $c(b)>0$ of redraw for every $j=1,\dots,d$, with identity otherwise. A tie uses the same clock and an independent fair choice. The common factor can vary with the source bias.

Assume at most $N$ independent classical Bernoulli$`(b)`$ inputs and arbitrary controls independent of the unknown bias. Require the identities on an interval of biases, or even on an infinite set. An adaptive protocol with a hard cap can be padded with unused bits. Initial states, auxiliary randomness and the controller carry no additional information about $b$. We count biased samples only. The result concerns the whole family of degrees up to $d$. A regular graph permitting fewer imbalances can cost less. For example, a degree-two ring needs only a unanimous pair and a tie coin. Including degree-one endpoints under that same clock raises the minimum to three biased bits.

### Exact criterion

Set $t=b/a$ and $C(t)=(1+t)^N c(t/(1+t))$. The minimum $N$ is the smallest degree of a nonzero polynomial $C$ for which

$$
P_j(t)=\frac{C(t)}{1+t^j}
\quad\text{is a polynomial with nonnegative coefficients for every }1\le j\le d.
\tag{1}
$$

The normalization of $C$ is free in this test.

**Necessity.** Condition on the full input word. Multiplying any event probability by $(1+t)^N$ gives a polynomial whose coefficient at $t^k$ is the sum of the conditional event probabilities over the $\binom Nk$ words with $k$ ones. In particular the high-to-low and low-to-high transition numerators are $P_j$ and $t^jP_j$. Their sum is $C$. The identities hold as polynomials because they agree at infinitely many points. This also explains why $1+t$ occurs for $j=1$ even though $a+b=1$. Compare the Bernstein-polynomial approach to [simulation with unknown coins](https://arxiv.org/abs/0808.1936).

**Sufficiency, with a reversible gate.** The finite conditions are rational linear equalities and inequalities after normalization, for example $C(1)=1$. A feasible system has a rational point by elimination. Clear denominators to get nonnegative integer coefficients $C_k$ and $p_{jk}=[t^k]P_j$. Choose $w$ fair auxiliary bits so $C_k\le2^w\binom Nk$. In each layer $k$ accept exactly $C_k$ labelled words, including the fair labels, by a fixed order independent of $j$. This sets $c(b)=2^{-w}a^N C(t)$.

For a chosen $j$, split the accepted words in layer $k$ into $p_{jk}$ low labels and $p_{j,k-j}$ high labels, using zero for out-of-range indices. This is possible by (1). Match the low labels at $k$ bijectively with the high labels at $k+j$. Exchange

$$
(\text{high target},\text{ low label at }k)
\ \longleftrightarrow\
(\text{low target},\text{ high label at }k+j).
$$

Fix every other state. The permutation is an involution. It conserves the sum of incident wall count and biased-word weight, and preserves the acceptance event. It implements precisely the two required transition probabilities. At a tie, flip with a separate fair coin on acceptance. The fair labels are energetically degenerate in this counting convention. The construction can change their values. Word ranks and their inverses can be computed by binomial counts. Gate depth, workspace, preparation and eventual disposal of the outputs are additional costs.

Thus the same minimum holds even if one demands a single common acceptance event and this conservation law. A coherent oracle for $b$, persistent correlated samples or a prescribed finite list of possible biases lies outside the lower bound.

## 2. A short construction for every degree

Write $m=\lfloor d/3\rfloor$, $s=m+1$, and $K_s(t)=1+t+\dots+t^{s-1}$. Use

$$
C(t)=K_s(t)\prod_{i=s}^{d}(1+t^i),\qquad
U_d=\deg C=\frac{d(d+1)-m(m-1)}2.
$$

Accept when the first $m$ bits are sorted in one specified order, and each subsequent disjoint group of size $s,s+1,\dots,d$ is unanimous. This uses no auxiliary labels for acceptance. There is exactly one sorted prefix of each weight $0$ through $m$. This accounts for $K_s$ and proves the binomial capacity bound.

For $j\ge s$ just remove its factor. For $`j<s`$, choose the least odd $r$ with $rj\ge s$. Then $`rj<s+2j\le d+1`$. Dividing its factor by $1+t^j$ gives

$$
D=1-t^j+t^{2j}-\cdots+t^{(r-1)j}.
$$

Every prefix sum of $D$ is zero or one and the total is one. Thus $K_L D$ has nonnegative coefficients whenever $L>\deg D$. Each coefficient is a prefix, a suffix, or the full sum. If $rj=s$, $K_s$ suffices. Otherwise use the still available factor $1+t^s$ to turn $K_s$ into $K_{2s}$, and $`\deg D<s+j<2s`$. This proves (1) simultaneously for every $j$. The same sorted prefix supplies many different possible redraws on different attempts.

At $d=4$ the rule uses one free bit and groups of two, three and four. Its clock is $\prod_{i=2}^4(a^i+b^i)$. At $d=6$ it uses a sorted pair followed by groups of three through six. At $b=1/2$ its acceptance is $48/2^{20}$. The shorter construction can run very slowly.

## 3. Exact lower certificates

Every feasible $C$ contains

```math
L_d=\mathrm{lcm}_{1\le j\le d}(1+t^j)
=\prod_{i=1}^d\Phi_{2i}(t),\qquad D_d=\deg L_d=\sum_{i=1}^d\varphi(2i).
```

Indeed $1+t^j$ has the simple roots of orders $2i$ where $i$ divides $j$ and $j/i$ is odd. Here $\Phi$ denotes the cyclotomic polynomial and $\varphi$ counts primitive roots. Divisibility alone can underestimate the sample budget.

To test a proposed cap $N\ge D_d$, it suffices to try $C=L_d R$ with $R$ symmetric of degree $r=N-D_d$ and constant term one. Remove initial powers of $t$ from a feasible polynomial, pad to degree $N$ by factors $1+t$, then add the reversed polynomial and rescale. All quotients retain nonnegative coefficients. Since $L_d$ is symmetric, the multiplier is too. Its own coefficients can have either sign.

Each test $[t^k]\big((L_d/(1+t^j))R\big)\ge0$ is now linear in the first $\lfloor r/2\rfloor+1$ coefficients of $R$. Start at $D_d$, stop by $U_d$ and use rational linear feasibility. This is an exact algorithm for any finite $d$. To disprove a budget it suffices to sum selected inequalities with positive weights so all free coefficients cancel and a negative constant remains.

**Example with six neighbours.** $D_6=17$. At cap 19 take $R=1+ut+t^2$. The coefficients $[t^7]P_1$ and $[t^2]P_2$ are $5u-9$ and $1-u$. Adding five copies of the second to the first gives $-4$. Padding also excludes every lower cap. The construction at 20 is therefore optimal.

At $d=4$, $D_4=9$ and $[t]L_4/(1+t)=-1$ excludes nine. At ten, even without symmetrizing, write $R=u+wt$. The low and high end coefficients of $P_1$ one step from its ends require $w-u\ge0$ and $u-w\ge0$. Hence $u=w$ and the normalized endpoint capacity forces $u\le1$. The displayed ten-bit clock is pointwise fastest at that cap.

| Maximum degree $d$ | Exact minimum biased bits in increasing order |
|---|---|
| 1–5 | 1, 3, 6, 10, 15 |
| 6–10 | 20, 27, 35, 42, 52 |
| 11–15 | 63, 72, 85, 99, 110 |
| 16–20 | 126, 143, 156, 175, 194 |
| 21–25 | 209, 231, 254, 271, 295 |

The [integer verifier](../../collection/Inside-Branches/higher.py) checks feasible polynomials, layer capacities and the contradiction one bit below each minimum. Each lower certificate lists triples $(j,k,\text{weight})$. The examples at degrees 21–23 use 35, 39 and 33 extra fair bits respectively to label the bath words. These auxiliary counts are upper bounds. The other certificates need no such label bits. A fair tie coin is separate. Optimization helped locate the witnesses. Verification uses only integer arithmetic for the certificates and requires only the Python standard library. It also enumerates all bath words and reversible pairings at degrees three through six. See the [transcript](../../collection/Inside-Branches/higher.txt).

### Growth

Writing $\mu$ for the Möbius function, $\varphi(2i)=i\sum_{q\mid i,\ q\ {\rm odd}}\mu(q)/q$. Summing first over multiples of $q$ gives

$$
D_d=\frac12\sum_{q\le d,\ q\ {\rm odd}}\mu(q)
\lfloor d/q\rfloor(\lfloor d/q\rfloor+1)
=\frac4{\pi^2}d^2+O(d\log d).
$$

The main term uses $\sum_{q\ {\rm odd}}\mu(q)/q^2=8/\pi^2$. Consequently the minimum is quadratic. Its limiting lower and upper ratios to $d^2$ lie between $4/\pi^2$ and $4/9$ by the construction. Existence and value of a single limiting constant remain open here.

## 4. Faster clocks and the price of a hard cap

**A universal bound on speed.** At $b=1/2$, let $K$ count ones. For a genuine common acceptance event, the accepted distribution of $K$ is a mixture of equally weighted pairs $k,k+d$ by (1) at $j=d$. Its mean squared distance from $N/2$ is at least $d^2/4$. Since $E[(K-N/2)^2]=N/4$, one has $c(1/2)d^2\le N$. This argument uses the capacity bound for a common event.

**One clock with high acceptance.** Run independent simple walks in sequence, from zero to the first hit of either $-j$ or $+j$, for $j=1,\dots,d$. Each one-bit step is $+1$ with probability $b$. Reject the entire attempt if the total time exceeds a fixed cap. Otherwise use the sign of the walk for the required imbalance, with a positive hit choosing high. Reflecting a completed walk preserves its length and first-hit condition. Its two orientations have weight ratio $t^j$, even conditioned on every duration and on meeting the cap. This proves the exact common-clock law. Reflection changes the wall supply by $j$, so exchanging mismatched target and walk signs is again an involution.

For duration $T_j$, [the gambler's ruin calculation](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf) gives

$$
E T_j=j\frac{\tanh(jz)}{\tanh z}\le j^2,\qquad z=\tfrac12\log(a/b).
$$

Indeed the stopped mean displacement equals the drift times the mean duration, and the reflection ratio gives the displacement. Finite expectation follows from a geometric tail bound using blocks of $2j$ identical steps. At zero drift use the stopped squared displacement minus time. The inequality follows from the addition formula for $\tanh$. A cap $N=\lceil\sum_{j=1}^d j^2/\delta\rceil$ thus gives acceptance at least $1-\delta$ uniformly by Markov's inequality. With $d=4$, cap 60 gives $0.95919571$ at $b=1/2$ by exact path counting. This compares with $1/64$ at the optimal ten-bit cap. The cubic sufficient budget for fixed high acceptance may admit improvement.

**Dropping the cap.** Run only the needed walk and always redraw. The worst mean cost is then exactly $d^2$ when the unbiased point is included. To see optimality, compare fair input to bias $b$ on a stopped transcript for imbalance $d$. With finite fair mean duration, independence before each request gives relative entropy $`E_{1/2}T\,\log\cosh z`$ by summing the expected log likelihood increments. Any bias-independent controls cancel. Keeping only the redrawn sign can only reduce relative entropy, and that sign contributes $\log\cosh(dz)$. Dividing and sending $z$ to zero gives $E_{1/2}T\ge d^2$. This statement is about attempts. Real elapsed times can depend on the chosen imbalance. A universal exact heat-bath **per attempt** does not automatically provide a common physical tick.

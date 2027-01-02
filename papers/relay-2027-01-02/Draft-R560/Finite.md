# An action can reward the loss of exactly one distinction

**R560 · Finite record theorem · Written proof · Review pending**

Suppose we check every return up to yesterday's limit. Today we allow one longer trip. Can the proposed cost favour two different trips giving **the very same record**, even though every shorter test still agrees? For the five-door commuting pair model the answer is yes. No records in the construction have to coincide, and their minimum spacing can stay comparable to the grid spacing.

This result needs the effective potential in [Crossover](Crossover.md). The pair energy below omits self-pairs. It is a mathematical comparison in that model. The [microscopic calculation](Microscopic.md) justifies its local comparison in the ordered limit with record count fixed first. It also shows that both configurations become globally rare.

## The statement

Use price $5$, rest $1/2$ and the whole stack. Let $R$ be a positive integer, $j=2R$, $m=j+1$ and $q=2jm^3$. There exist two configurations of $q$ distinct phase records with the following properties for all sufficiently large $R$ at fixed finite height. The same conclusion holds as $L$ grows if $\liminf R/2^L>1.068321$.

* Their complete Gram matrices of distinct return tallies through radius $R-1$ are the identity.
* At radius $R$ the first still gives the identity. In the second, just two different tallies give identical vectors. Its rank drops by exactly one.
* The second has **strictly lower** mean pair cost. The advantage can be at least $c j^{-4}$ per ordered pair for a constant $c>0$ in the stated regime.
* In each configuration the minimum angular separation is at least $c'/j$ with $c'>0$ independent of $R$ in that regime.

The displayed bound $1.068321$ rounds the limiting sufficient threshold upward. [Integer midpoint bounds](bound.py) certify that the Bessel expression is already on the negative side there. See the [output](bound.txt). It gives no finite onset. A lower-cost competitor to a particular grid does not establish the global minimizer or its probability.

## 1. An exact comparison at each radius

A record is a point $\theta$ of the four-torus. A return through door $i$ and back through door $k$ multiplies by $z_i/z_k$ with $z_5=1$. Commutativity makes the net tally enough. For a list of $q$ records use the normalized vector with entries $q^{-1/2}e^{ia\cdot\theta}$ for each tally

```math
 \mathcal A_R=\{a\in\mathbb Z^4:\|a\|_1+|\sum a_i|\le 2R\}.
```

The bound counts positive entries after restoring the fifth component. Any such tally can be made by matching positive to negative entries. Two tallies are orthogonal if their difference has zero average character. A physical reader would need coherent access to these vectors. Here this is an explicit readout criterion.

Let $H$ be the rectangular subgroup with $j,m,m,m$ equally spaced points in the four coordinates. For $t\in[0,2\pi)^3$ form two equal-size unions

```math
 X_\alpha(t)=H\ \cup\ \bigl(H+(\alpha/j,t/m)\bigr),
 \qquad \alpha\in\{0,\pi\}.
```

Exclude $t=0$ modulo $2\pi$. Both unions have $q$ distinct records. The Fourier average on $H$ vanishes unless the frequency is $(jk,mh)$ for integer $k$ and $h\in\mathbb Z^3$. Each coordinate difference of two tallies in $\mathcal A_R$ has absolute value at most $j$. Thus the only possible nonzero surviving differences are $\pm(j,0,0,0)$. Equality requires the first coordinates to be $R$ and $-R$. All three other coordinates must agree and be both nonpositive and nonnegative, hence zero.

The coordinate argument is checked in [ReturnGrid.lean](ReturnGrid.lean) from one- and two-coordinate budgets. These budgets hold because a single return changes the sum on any subset by at most one. At this one pair, averaging the two cosets gives $(1+e^{i\alpha})/2$. The $\pi$ design separates the two returns and the zero design identifies them. All shorter tests agree. [Enumeration](words.py) and [results](words.txt) check the finite combinatorics. For instance at radius 10 the two ranks are 35,751 and 35,750. This radius is illustrative only.

## 2. Which design costs less?

Use $E(X)=q^{-2}\sum_{a\ne b} V_L(\theta_a-\theta_b)$. Within-coset costs cancel exactly. The two cross directions together contribute half the mean of the symmetrized potential on $H+(\alpha/j,t/m)$. Write $`v(n)=\mathrm{Re}\,\widehat V_L(n)`$ and $D(t)=E(X_0(t))-E(X_\pi(t))$. With normalized transverse measure,

$$
 \widehat D(h)=\sum_{k\text{ odd}}v(jk,mh),\qquad
 \mathbb E_t D=\sum_{k\text{ odd}} v(jk,0,0,0).
$$

The factor $1/2$ from cross pairs cancels the factor two for odd $k$. To justify restriction, integrate first against the transverse character. The resulting function of the first angle is continuous, since the logarithmic singularity is dominated locally by a constant times $1+|\log|\theta_\perp||$ under the transverse integral. Its one-dimensional Fourier series is absolutely summable by the high-frequency bound below. Averaging the first grid is then exact.

At fixed height the [fixed-height theorem](tail-review/TailReview.md) gives $`v(n)\sim-2\sqrt5/(\pi^2\|N\|^4)`$ uniformly in direction. The mean is therefore at most $-c_0j^{-4}$ for large $j$.

For growing height we need uniformity for all odd multiples. The proof in [section 5](Crossover.md#5-from-a-local-estimate-to-the-full-fourier-coefficient) extends to $`\|N\|2^{-L}\ge c_1>0`$ by choosing $`\rho=\|N\|^{-0.9}`$ since $`L=O(\log\|N\|)`$, the two error bounds still vanish after multiplying by $`\|N\|^4`$, and $F_4(x/(1-4^{-L}))-F_4(x)$ tends to zero uniformly by continuity and decay. The smallest norm in the mean is $\sqrt2 j=2\sqrt2 R$. The limiting sign is strictly negative with a uniform margin when

```math
 \liminf R/2^L >\frac{\sqrt{10}}{6}\,x_*,
 \qquad x_*^2 K_2(x_*)=1,\quad x_*\simeq2.026996390.
```

This proves the same negative mean estimate for that regime.

## 3. The gain need not come from almost coincident records

Both estimates imply $`|v(jk,mh)|\le C j^{-4}(k^2+\|h\|^2)^{-2}`$ for $k$ odd. Summing in $k$ bounds $|\widehat D(h)|$ by $`C' j^{-4}(1+\|h\|)^{-3}`$. The function has at worst a logarithmic singularity and is square integrable. By Parseval in three variables, $`\|D\|_2\le C''j^{-4}`$.

Choose a fixed small torus ball about $t=0$ with square root of normalized volume below $c_0/(2C'')$. Cauchy–Schwarz bounds its contribution to the mean in absolute value by $c_0 j^{-4}/2$. Outside that ball some shift has $D(t)\le-c_0 j^{-4}/2$. Its transverse distance from a grid coincidence is at least the chosen ball radius divided by $m$. Within each coset spacing is at least $2\pi/m$. This gives the claimed separation. The two sets can use the same transverse shift.

## 4. A test with a stopping condition

A candidate microscopic explanation must now distinguish three possibilities. The effective model may be accurate on this scale and really reward the merger. The noncommuting degrees of freedom may reverse the sign. Or the extra physics may be larger than the comparison altogether. To claim the effective prediction for actual links, bound the error **in the difference of the two costs** below its margin. A common offset cancels. Agreement on the much larger individual costs is insufficient.

This construction spends $q\sim32R^4$ records. It does not assert that this is the least possible memory. The power four comes from the stipulated four independent phases. It cannot by itself select those phases from the observer premise.

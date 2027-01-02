# One bit of hidden memory per independent setting

**R579 · A sharp capacity bound for the three-level exchange**  
[The one-bit example](../R578-Exchange/Exchange.md) · [Finite proof steps](Memory.lean) · [Compiler report](Memory-log.txt) · [Construction and checks](memory.py) · [Transcript](memory.txt)

An apparatus can return exactly the same local energy readings while changing the recorded distribution through correlations. How large must that apparatus be if we change the setting? Here an exact answer is possible.

## 1. Statement

At setting $j$ the record has energies $m+s_j e$ with $`e\in\{-1,0,1\}`$ and $s_j>0$. It arrives with probabilities one half at each endpoint and zero in the centre. A fixed apparatus of dimension $d$ has energy operator $K$ and the same initial energy distribution in each experiment, independent of the incoming record energy. The outgoing centre probability is $c_j$. The apparatus energy marginal is unchanged at that setting, but its correlations with the record are unrestricted. The full distribution of total energy is conserved. A joint unitary commuting with total energy suffices, and it can differ at every setting.

Require that for $k$ settings there is no nonzero integer relation

$$
 \sum_j v_j s_j=0,\qquad \sum_j |v_j|\le2d .
$$

Rational independence suffices. A finite version uses an a priori dimension ceiling $D$ and powers of an integer base greater than $2D$. Such settings can require a large dynamic range. The assumption concerns exact equalities, and does not by itself separate nearby readings at finite resolution.

**Bound.** Writing $\bar c$ for the mean centre probability,

$$
 d\ \ge\ \prod_{j=1}^k(1-c_j)^{-1}\ \ge\ (1-\bar c)^{-k}.
$$

In particular, a centre probability of one half at every setting costs at least $2^k$ levels. This is attained with $k$ independent fair reference bits. The conclusion also holds for a mean of at least one half as a lower bound. It is a statement about this transfer task and a common initial preparation. It does not count the size of every possible memory in a quantum device.

## 2. Where the integer coordinates come from

Make a graph on the distinct eigenvalues of $K$. Connect energies differing by $\pm s_j$ or $\pm 2s_j$, labeling the oriented edge by the corresponding signed step in coordinate $j$. Parallel labels can be retained. A simple cycle has at most $d$ edges, so the integer sum of its labels has norm at most $2d$. Its scalar energy change is zero. By hypothesis every coordinate sum vanishes. Integrating on a spanning tree therefore labels each vertex consistently by a component $C$ and integer vector $X$. Two vertices with the same labels have the same energy. Hence the joint label has at most $d$ possible values.

For setting $j$, the incoming and outgoing joint energy populations can be coupled at the same total energy. Draw that common total, then choose endpoints according to their respective conditional distributions. This is a mathematical coupling of populations. No intermediate measurement, absence of quantum coherence, or assumption of a classical trajectory is required.

In the coupling write $X,Y$ for the apparatus coordinates and $e,e'$ for record labels. A change in apparatus energy is $(e-e')s_j$. Thus component and other coordinates are fixed, and

$$
 X_j+e=Y_j+e'.
$$

This step fails when a short relation lets a cycle exchange one coordinate for another. It also explains why the differently tuned apparatus in [the moving-standard example](Slopes.md) requires separate treatment.

## 3. A local probability bound

Fix a fibre $F=(C,X_{-j})$ of positive probability. The conditional distributions of $X_j$ and $Y_j$ agree there. For integer $z$ put $f(x)=|x-z|$. The average of $f(x+1)$ and $f(x-1)$ is $f(x)$ plus one exactly at $x=z$. The fresh endpoint sign is independent of $X$. Consequently

$$
 \Pr(X_j=z\mid F)
 =\mathbb E[f(X_j+e)-f(X_j)\mid F]
 =\mathbb E[f(Y_j+e')-f(Y_j)\mid F]
 \le\Pr(e'\ne0\mid F).
$$

Choose a most probable $z$ on each fibre. Averaging gives

```math
 \mathbb E\,\max_z\Pr(X_j=z\mid C,X_{-j})\le1-c_j.
```

No finite apparatus gives $c_j=1$. The [Lean file](Memory.lean) checks the kink identity and the normalized fibre calculation for arbitrary finite weights.

## 4. Multiplying the costs

Conditioning reduces Shannon entropy. For each conditional distribution its entropy is at least minus the logarithm of its largest atom. Apply the chain rule and Jensen's inequality with natural logarithms.

$$
 \log d\ge H(C,X)\ge\sum_j H(X_j\mid C,X_{-j})
 \ge\sum_j-\log(1-c_j)\ge-k\log(1-\bar c).
$$

For a direct reading of the formal arithmetic, let $p_i$ be the positive probability of an occupied vertex and $g_{ji}$ the probability of that vertex's own $`j`$th coordinate given the component and the **preceding** coordinates. The chain rule gives $p_i\le\prod_j g_{ji}$, with the omitted factor the component probability. Given a prefix, the expected probability of the realized coordinate is a sum of squared conditional probabilities, bounded by their maximum. This maximum is at most the conditional average of the maxima given all other coordinates, by convexity. Thus $\sum_i p_i g_{ji}\le1-c_j$. The formal statements capacity and one_bit give the mean and half-centre bounds from these finite inequalities. The graph, conditional probabilities and product refinement above are written proofs.

## 5. Sharpness at one half

Use a uniform register of bit strings $x$ with energies $\sum_j s_j x_j$. At setting $j$, exchange only the following pairs of (record, selected bit) labels, fixing the rest.

$$
 (-1,1)\leftrightarrow(0,0),\qquad (0,1)\leftrightarrow(1,0).
$$

Each exchange preserves total energy. The selected bit returns fair, the other bits are untouched, and the outgoing record has probabilities $(1/4,1/2,1/4)$. This meets the bound and is a permutation unitary. The [script](memory.py) checks every basis input for one through eight bits, 108 relaxed optimization problems on integer fibres and 150 nonuniform distributions. A separate commensurate control illustrates a construction only.

## 6. Errors in probabilities

Keep the exact energy labels and independent incoming law. Suppose instead that the apparatus energy marginal changes by total variation at most $\epsilon_j$ and the total energy law by at most $\delta_j$. Build the graph on all its energy levels. Couple totals to agree except on mass at most $\delta_j$. Use the maximizing $z(F)$ of the incoming population in each fibre and any available coordinate on empty fibres. Every coordinate difference within a component is at most $2(d-1)$ by a simple path. Thus $f$ is bounded by $2(d-1)$ and its argument shifted by a record sign costs at most one more. On the good mass the shifted functions agree, and on the bad mass their difference is bounded by $2d-1$. Applying the two total variation bounds gives the replacement

```math
 1-c_j\ \longrightarrow\
 \min\{1,\ 1-c_j+2(d-1)\epsilon_j+(2d-1)\delta_j\}.
```

The product bound uses those replacements. An upper ceiling $D$ can replace $d$ on the right. This stability statement is about errors in probability laws on **resolved** energies. Binning nearby lines into the same reading can invalidate the graph argument. Unknown gaps, a changed preparation, outside stores and adaptive selection of favourable trials remain separate issues.

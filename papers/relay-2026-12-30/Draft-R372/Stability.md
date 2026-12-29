# How far can one charge sector constrain a local operator?

**R372 · Written proof · Two quantitative bounds for finite qubit systems**

An observer can sometimes compare clock rates only among arrangements with the same total charge. Suppose a discrepancy looks like a scalar on that entire sector. How large could its nonuniform part be elsewhere?

With suitable filling and limited interaction size, the discrepancy on the full register is close to a constant plus a common charge offset. The bounds below grow linearly in the number of sites at fixed interaction width or degree. They also apply when the discrepancy has off-diagonal terms. The size and filling thresholds are sharp as uniform guarantees over the stated classes. The numerical factors in the error bounds are upper estimates.

## 1. Set-up and conclusions

There are $n\ge2$ sites, each with basis $|0\rangle,|1\rangle$. Write $`n_i=|1\rangle\langle1|_i`$, $Q=\sum_i n_i$ and $\Pi_k$ for the projection onto exactly $k$ occupied sites. A string $x$ has bits $x_i$ and weight $|x|=\sum_i x_i$. Let $D$ be a sum of Hermitian terms on specified subsets of sites. A term acts as identity off its subset and conserves the total occupancy on that subset. In fact it is enough to require $[D,Q]=0$, since averaging each term under $e^{itQ}$ over a full period leaves its support unchanged or smaller, and leaves the sum fixed.

All norms on matrices are operator norms. Assume a real number $c$ and an error $\epsilon\ge0$ satisfy

```math
\|\Pi_k(D-cI)\Pi_k\|\le\epsilon .
\tag{1}
```

This controls all states in the sector. Checking diagonal entries alone cannot exclude coherent transitions. The conclusions below bound the distance to $cI+\mu(Q-kI)$ for a single real $\mu$. Its value is unconstrained by (1) alone.

**Interval theorem.** Number sites from left to right. Suppose every term fits in an interval of at most $r$ sites, counting both endpoints. For $r\ge2$ assume

$$
n\ge2r+1,\qquad \min(k,n-k)\ge r .
$$

Then some $\mu$ satisfies

```math
\boxed{\|D-cI-\mu(Q-kI)\|\le [n(r^2+2)-1]\epsilon .}
\tag{2}
```

**Degree theorem.** Join two sites by an edge if they lie in a common allowed support. This graph includes every pair within a many-site term. Its maximum degree is at most $\Delta$. For $\Delta\ge1$ assume

$$
n\ge2\Delta+3,\qquad \min(k,n-k)\ge\Delta+1 .
$$

Then some $\mu$ satisfies

```math
\boxed{\|D-cI-\mu(Q-kI)\|\le n[1+2(2\Delta+1)^2]\epsilon .}
\tag{3}
```

The degree counts distinct neighbours, including all sites affected by a term. A physical graph of bounded degree need not meet this condition for arbitrary long-range terms. Section 6 covers the single-site case. Neither theorem assumes that the system is translation invariant.

## 2. Two elementary estimates

### Comparing separated occupations

Let $f(x)=\langle x|(D-cI)|x\rangle$ and let $B_i(x)=f(x_{i\gets1})-f(x_{i\gets0})$, holding the other bits fixed. Thus $B_i$ ignores bit $i$. By (1), $|f|\le\epsilon$ on layer $k$.

If no term contains both $i$ and $j$, compare the two strings with those bits set to $10$ and $01$ and the same remaining $k-1$ ones. Their difference in $f$ is $B_i-B_j$, of magnitude at most $2\epsilon$.

Suppose the variables of $B_i$ and $B_j$ shared in common have been fixed. Let their exclusive sets have sizes $a,b$ and let $s\ge1$ other bits outside those sets be free as fillers. With $h$ ones left to place on these $a+b+s$ bits, suppose

$$
h\ge\max(a,b),\qquad a+b+s-h\ge\max(a,b).
\tag{4}
$$

The allowed pairs of exclusive weights $p,q$ satisfy $h-s\le p+q\le h$. Make a bipartite graph with the $a+1$ left weights and $b+1$ right weights, joining allowed pairs. Every weight has a neighbour by (4). Two consecutive left weights $p,p+1$ share a right neighbour, since

$$
\max(0,h-s-p)\le\min(b,h-p-1).
$$

The same holds on the right. The graph is connected with diameter at most $a+b+1$. Within a weight every bit pattern is allowed against every pattern of a neighbouring weight. Replacing weight vertices by their individual patterns therefore preserves the distance bound between different weights or sides. Two patterns of the same weight on the same side are at distance at most two. If $a+b=0$ there are no such distinct patterns.

Along each edge the corresponding derivative values differ by at most $2\epsilon$. Thus the entire combined list of values at the fixed shared bits has diameter at most $2(a+b+1)\epsilon$.

### Extending two adjacent layers on an interval

Let $F$ on $m$ ordered bits take values in a normed vector space. Suppose it is a sum of functions of intervals of at most $w\ge1$ bits. Assume $`\|F\|\le\delta`$ on weights $h-1$ and $h$, where

$$
\min(h,m-h+1)\ge w .
$$

Then

```math
\|F(x)\|\le
[1+2\,\mathrm{dist}(|x|,\{h-1,h\})]\delta .
\tag{5}
```

For a string below weight $h-1$, take its leftmost vacant bit $i$. Changing $i$ only tests bits within $w-1$ positions of it. There are at least $m-w-|x|$ vacancies at positions $i+w$ or later, since the first $i-1$ bits are occupied. This number is at least $h-1-|x|$. Temporarily fill enough of these remote vacancies to reach weight $h-1$. The difference on changing bit $i$ is unchanged and now has norm at most $2\delta$ by the two known layers. In the original string fill just bit $i$ and repeat. For strings above weight $h$ use the same argument on complemented bits with $h$ replaced by $m-h+1$. This proves (5), also for matrix-valued functions of a classical exterior pattern.

## 3. The interval theorem, diagonal entries

The left and right endpoint differences $B_1,B_n$ use disjoint neighbourhoods of size at most $r-1$. Enlarge these neighbourhoods to the first and last $r-1$ nonendpoint positions. In the comparison above, $a=b=r-1$, $s=n-2r\ge1$ and $h=k-1$ satisfy (4). The endpoint derivative values therefore lie in one interval of diameter at most $2(2r-1)\epsilon$. Choose its midpoint $\mu$.

Subtract $\mu(|x|-k)$ from $f(x)$. The resulting function $g$ still obeys $|g|\le\epsilon$ on the observed layer. Its derivative in the first bit has magnitude at most $(2r-1)\epsilon$ on every string. Average over that bit, and denote the resulting function of the last $n-1$ bits by $\bar g$. Then

$$
|g-\bar g|\le(r-1/2)\epsilon,\qquad
|\bar g|\le(r+1/2)\epsilon
\quad\text{on the last } n-1\text{ bits at weights }k-1,k .
$$

The first bound holds everywhere. The second uses the value of the first bit that makes the original total $k$. Averaging preserves the interval width. Apply (5) with $m=n-1$, $w=r$, $h=k$ and use the coarse distance bound $n-1$. On every string,

$$
|g(x)|\le\big[(r-1/2)+(2n-1)(r+1/2)\big]\epsilon
=(2nr+n-1)\epsilon .
\tag{6}
$$

Only the first endpoint was averaged. Repeatedly peeling sites and multiplying the previous error at each step would lose the polynomial dependence on width.

## 4. The interval theorem, coherent transitions

Group off-diagonal entries by the first and last sites $`i<j`$ at which their two strings differ. One differing site is impossible by number conservation. Write $s=j-i+1$. A contribution requires a term containing both endpoints, so $2\le s\le r$.

The operator $D_{ij}$ for this group is obtained by dephasing every site outside $[i,j]$ in its occupation basis and keeping only entries off-diagonal at both $i$ and $j$. The latter operation applies the two factors $`(\mathrm{id}-\mathrm{Ad}_{Z_i})/2`$ and $`(\mathrm{id}-\mathrm{Ad}_{Z_j})/2`$, where $Z_i=I-2n_i$. Dephasing instead uses the plus sign. All factors are contractions for the operator norm and commute with restriction to the sector. Hence $`\|\Pi_k D_{ij}\Pi_k\|\le\epsilon`$.

Fix the exterior string and the number $t$ of ones inside $[i,j]$. These are blocks of $D_{ij}$ because the exterior is diagonal and the total is conserved. For a nonzero block $1\le t\le s-1$. As a function of the exterior string the block is a matrix-valued sum of interval functions of width at most $w=r-s$ on the string with $[i,j]$ deleted. Indeed every surviving term fits in an interval containing $[i,j]$, and deleting these $s$ sites leaves at most $w$ consecutive positions. Only the nearest $w$ exterior sites on either side can enter.

For $w=0$ the block is independent of the exterior and can be read on the given sector. Otherwise keep the at most $2w$ relevant exterior sites, padding with unused exterior bits to exactly $2w$ and preserving order. There is room because $n-s\ge2w+1$. The function still has interval width at most $w$ after deletion of irrelevant bits. On the exterior the required counts of ones and zeros satisfy

$$
k-t\ge w+1,\qquad n-s-k+t\ge w+1.
$$

Thus every pattern of the retained $2w$ bits of weight $w-1$ or $w$ can be extended to total charge $k$. Its block norm is at most $\epsilon$. Applying (5) with $m=2w$, $h=w$ gives a bound $(2w+1)\epsilon$ for all exterior patterns. Taking the maximum over blocks gives this same bound for $`\|D_{ij}\|`$.

For each span there are at most $n$ endpoint pairs. Summing the norms gives

```math
\|D-\mathrm{diag}\,D\|
\le n\epsilon\sum_{s=2}^r[2(r-s)+1]
=n(r-1)^2\epsilon .
```

Together with (6) this proves (2).

## 5. The degree theorem

The part of $D$ off-diagonal at a given site $i$ is supported on $i$ and its neighbours, at most $\Delta+1$ sites. Every charge block on these sites can be extended to total charge $k$, because both the number of ones and the number of vacancies are at least $\Delta+1$. Its full norm is therefore bounded by its norm in the observed sector, at most $\epsilon$ by the contractive off-diagonal projection of Section 4. Dephase one site at a time. Earlier dephasings are contractions commuting with the later off-diagonal projections, so

```math
\|D-\mathrm{diag}\,D\|\le n\epsilon .
```

For the diagonal part, take any two nonadjacent sites $i,j$. Fix the bits at the $`c_*`$ common neighbours with $u$ of them occupied. There are $`a,b\le\Delta-c_*`$ exclusive neighbours on each side, at least $n-2-2\Delta\ge1$ free fillers and $h=k-1-u$ ones left to place. Each of the remaining counts of ones and zeros is at least $`\Delta-c_*`$. Thus (4) applies, and on every full string

$$
|B_i(x)-B_j(x)|\le(4\Delta+2)\epsilon .
$$

For an adjacent pair there is a third site adjacent to neither, since $n>2+2\Delta$. Hence all derivative values at the same string differ by at most $L=(8\Delta+4)\epsilon$.

Changing one bit $j$ changes $B_i$ by at most $2L$, by comparing it before and after to $B_j$, which ignores its own bit. Since $B_i$ depends on at most $\Delta$ bits, all values $B_i(x),B_j(y)$ for arbitrary sites and strings differ by at most $(2\Delta+1)L$. Choose the midpoint $\mu$ of the entire range. Then

$$
|B_i(x)-\mu|\le 2(2\Delta+1)^2\epsilon .
$$

From any string at most $n-1$ bit changes are needed to reach layer $k$, since $`0<k<n`$. Telescoping $f(x)-\mu(|x|-k)$ along these changes bounds its magnitude by $\epsilon+2(n-1)(2\Delta+1)^2\epsilon$. Adding the off-diagonal bound and rounding up proves (3).

## 6. Sharp size and filling obstructions

These examples are diagonal and conserve the occupancy of each term. They also work at $\epsilon=0$.

**Insufficient filling.** If $k$ is the smaller count and $k+1$ sites fit into one allowed term, take $D=\prod_{i\in S} n_i$ on such a set of size $k+1$. The observed layer never occupies the whole set. If $n-k$ is smaller use the product of vacancy projections on $n-k+1$ sites. Neither operator is affine in $Q$. For example, when the set is a proper subset, swapping a tested site with an untested one can change the answer at fixed total charge. These examples use an interval of at most $r$ or a clique of degree at most $\Delta$ whenever the corresponding filling bound fails.

**Insufficient length at the first allowed filling.** Let $n=2r$, $k=r$, and take consecutive halves $A,B$ each of size $r\ge2$. At charge $r$ the numbers $Q_A$ and $r-Q_B$ agree. Consequently

$$
D=Q_A^2-(rI-Q_B)^2
$$

vanishes on the observed layer and fails to be affine in $Q$ on the full register. At total charge one, moving the particle between the two halves changes the answer. The expansion uses only one- and two-site terms within each half. It is allowed both for interval width $r$ and for maximum degree $\Delta=r-1$ on the union of two cliques. This degree example does not require the graph to be connected. The uniform theorem allows disconnected graphs.

**The first nontrivial degree.** For $\Delta=1$, $n=4$, $k=2$, the two-edge matching explicitly permits
$D=n_1 n_2-(I-n_3)(I-n_4)$. It vanishes at charge two. At total charge one its value is $-1$ on $1000$ and zero on $0010$. At charge one the simpler product $n_1 n_2$ is already invisible, and at charge three the analogous vacancy product is invisible. Thus for degree one the uniform threshold starts at five sites with at least two ones and two zeros.

**Only single-site terms.** For $r=1$ or $\Delta=0$, the operator is a scalar plus $\sum_i a_i n_i$. For $1\le k\le n-1$ any two sites can be exchanged on layer $k$, giving $|a_i-a_j|\le2\epsilon$. Take the midpoint of the $a_i$ and telescope as before for a bound $n\epsilon$. At either endpoint of the charge range a single site can distinguish configurations off that layer.

The thresholds concern all allowed supports of a given width or degree. A particular sparser family can require fewer tests. The estimates quantify extension from a known sector norm. Obtaining that norm from a finite set of measurements, and establishing the local form of the discrepancy, require separate evidence.

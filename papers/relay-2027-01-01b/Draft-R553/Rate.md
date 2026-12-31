# The square-root threshold is sharp

Suppose two lists of journeys on $k$ slots can be joined. Write $C_k$ for the least number such that
$$
 Q_k(U+V)\le C_k[Q_k(U)+Q_k(V)]
$$
for all ordinary lists at this order. The calibration argument after R552 recovers a common trace model if $\liminf C_k/\sqrt{k}=0$, given the other assumptions there. Can that condition be weakened to $C_k=O(\sqrt{k})$?

**No.** The following three-label table obeys all the other assumptions and has
$$
 1+\sqrt{2k}\ \le\ C_k\ \le\ 91+9\sqrt{2k} \qquad(k\ge1).
$$
The lower bound uses fixed endpoints. The upper bound allows every endpoint permutation, every list length and all nonnegative multiplicities. A small variant below even fixes the leading coefficient.

## The table

Use the commutative monoid $1,g,z$ with $g^2=gz=z^2=z$ and each label its own echo. This is addition on $`\{0,1,2\}`$ capped at two. Put $S(X)=3^{|X|}r(X)$. If $X$ contains $z$, set $r(X)=1$. Otherwise let $j$ count the copies of $g$ and set

```math
 r(X)=
 \begin{cases}
 -1/3 & j=1,\\
 1/9 & j=2,\\
 1/81 & j=4,\\
 1 & \text{otherwise}.
 \end{cases}
```

This gives normalization, whole reversal, idle scaling with $d=3$ and $|r|\le1$. For any packet $Y$ of at most two words, $r(Y+Y)=r(Y)^2$. Indeed $z$ persists if present, and otherwise the only counts to double are $0,1,2$. This is exactly the duplicate test since echo fixes every word. The negative reference is the one word $g$.

The failure of a trace model is visible at order one. In the order $1,g,z$ the normalized matrix is

```math
 \begin{pmatrix}1&-1/3&1\\-1/3&1&1\\1&1&1\end{pmatrix}.
```

The signed vector $(1,1,-1)$ scores $-5/3$. Such a score is impossible for a Gram matrix of operators. The calibration identity itself fails since $`r(\{g,z\})=1`$ while $`r(\{g\})r(\{z\})=-1/3`$.

## A pair which amplifies

Use $q=3^{-k}Q_k$ and write $b$ for its bilinear form. Allow nonnegative real weights for the calculation. Common denominators and continuity give the same optimal constant for ordinary lists. Fix all endpoints. Let $I$ be idle, $G_t$ carry one $g$ at source slot $t$ and $Z$ carry one $z$ anywhere. Take
$$
 U=\tfrac13 I+\tfrac1k\sum_{t=1}^k G_t,\qquad V=Z.
$$
The $G_t$ compare at $1$ on the diagonal and $1/9$ off it. Thus $q(U)=8/(9k)$, $q(V)=1$ and $b(U,V)=4/3$. Scale the two lists to equal scores. Their joining ratio becomes $1+b(U,V)/\sqrt{q(U)q(V)}=1+\sqrt{2k}$.

## Why every ordinary list passes

For journeys $i,j$ with endpoint permutations $\sigma_i,\sigma_j$, write

```math
 w_{ij}=3^{\#\mathrm{cycles}(\sigma_j\sigma_i^{-1})-k}.
```

Their normalized comparison is $w_{ij}r(B_{ij})$ under the R552 cycle rule. Here $w_{ij}$ is itself a Gram matrix. Let $P_i$ permute the basis of strings of $k$ colors from $`\{1,2,3\}`$ by moving slot $t$ to $\sigma_i(t)$. Use the inner product $3^{-k}\mathrm{Tr}(A^\top B)$. Then $\langle P_i,P_j\rangle=w_{ij}$ since a fixed coloring is constant on each relative cycle. Write $W(F)=\sum_{i\in F} c_i P_i$ with the list weights $c_i$.

Partition a list into $L_0$ with only idles, $L_1$ with exactly one $g$ and otherwise idles, and $H$ with everything else. Put $L=L_0+L_1$. Any comparison involving $H$ either contains a $z$ or retains at least two distinct cycles carrying $g$. Two $g$ labels meeting on one cycle would produce $z$. Consequently every such entry lies between $w_{ij}/81$ and $w_{ij}$.

On $L$ alone, use the same permutations with a diagonal sign attached to each journey in $L_1$. For a $g$ at source $t$, multiply the basis vector of a coloring by $+1$ if color $t$ is 1 and by $-1$ otherwise, then apply $P_i$. The inner product is $w_{ij}$ times the average product of the signs over colorings $x$ with $P_i x=P_j x$. An idle journey has sign one. The source cycles of $\sigma_i^{-1}\sigma_j$ correspond to the comparison cycles by $\sigma_i$. Their colors are independent and uniform. A single marked sign averages $-1/3$, the product on distinct cycles averages $1/9$, and two signs on the same cycle multiply to one. This realizes the entire $L$ matrix as a Gram matrix, so $q(L)\ge0$. No operator for $z$ is required for this step.

In particular

```math
 q(L+H)\ge q(L)+q(H),\qquad q(H)\ge \|W(H)\|^2/81.
```

Every ordinary list therefore passes at every order.

## The upper bound over all permutations

Write $W_0=W(L_0)$ and $W_1=W(L_1)$. The sign calculation gives

```math
 q(L)=\|W_0-W_1/3\|^2
   +\tfrac89\sum_{i,j\in L_1} c_i c_j w_{ij}
     \mathbf 1_{\text{the two marked sources share a relative cycle}} .
```

Matching source slots always share a cycle. Keeping just these nonnegative terms bounds the sum below by $`\sum_t\|W(L_{1,t})\|^2\ge\|W_1\|^2/k`$, grouping $L_1$ by marked slot. Hence

```math
 \|W(L)\|\le \|W_0-W_1/3\|+\tfrac43\|W_1\|
       \le(1+\sqrt{2k})\sqrt{q(L)} .
```

For lists $U,V$ denote their two parts by $L,H$ and $L',H'$. Set $x=\sqrt{q(L)}, y=\sqrt{q(H)}$ and use primes for the second list. On $L,L'$ use the sign Gram matrix. On all other pairs use the entrywise upper bound $w_{ij}$ and Cauchy–Schwarz for the permutation matrices. This gives
$$
 b(U,V)\le xx'+81yy'+9(1+\sqrt{2k})(xy'+yx').
$$
Both $xx'+yy'$ and $xy'+yx'$ are at most
$\sqrt{(x^2+y^2)(x'^2+y'^2)}\le\sqrt{q(U)q(V)}$.
Using $2\sqrt{q(U)q(V)}\le q(U)+q(V)$ now proves the upper bound.

## Optional refinement

Change just the $z$-free case $j=10$ from $1$ to $1/81$. All the previous bounds and checks still apply. For $k\ge5$ replace $V$ by the uniform list of $m=\lfloor k/5\rfloor$ disjoint placements of five $g$ labels each, with fixed endpoints. Different placements compare at $1/81$, equal placements at one. Against $I$ or any $G_t$ the entry is one. Thus $q(V)=(1+80/m)/81$ and $b(U,V)=4/3$. Balancing scores gives
$$
 1+\frac{9\sqrt{2k}}{\sqrt{1+80/m}}\le C_k\le91+9\sqrt{2k},
 \qquad \lim_{k\to\infty}\frac{C_k}{\sqrt{k}}=9\sqrt2.
$$

These are synthetic tables. The proof establishes the growth threshold for the stated record rules. It does not construct a passive device. The [exact checks](rate.py) and [transcript](rate.txt) cover finite examples of the two constructions. The all-order bounds are proved above.

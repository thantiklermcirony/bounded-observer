# Why the rebuilt states stay away from zero

**R167 · Uniform positivity without a returning seed**

[Overview](README.md) · [Equilibrium](Equilibrium.md) · [Checks](Checks.md)

An initially positive probability can shrink at every finite step and still tend to zero. The idle branch alone only gives a lower bound that decays with time. Here we prove a **time-independent** lower bound for the unassisted product reconstruction in [Equilibrium](Equilibrium.md). The argument works even if the collision changes from step to step. Convergence uses the additional fixed dynamics specified there.

The difficulty is visible on three bits. Suppose the probabilities of a one are $u,u,u^3$ independently, with $`0<u<1`$. The string $110$ is more probable than $001$. Mixing the identity with their transposition decreases the expected number of ones. Each net transfer removes two ones and adds one. Counting all missing outcomes equally can therefore point the wrong way arbitrarily close to the face where all three are absent.

We use several weighted counts at once. A count can decrease through a transfer only if the joint probabilities have the requisite order. The construction arranges that near a threatened bound either this order is impossible or the total possible decrease is smaller than the distance still available. The second alternative is important for a discrete step.

## 1. Statement and reduction to real probabilities

There are $s$ finite sites. Write $I$ for the disjoint union of their local outcome sets, $N=|I|$, and $\Omega$ for the joint outcomes. View $a\in\Omega$ as a subset of $I$ containing exactly one entry per site. Let $`x=(x_i)_{i\in I}`$ be a list of strictly positive local probability vectors, each summing to one, and put

$$
p_a=\prod_{i\in a} x_i .
$$

At a step choose any nonnegative matrix $M$ on $\Omega$ whose rows and columns each sum to one. Form

$$
q=Mp,\qquad y_i=\sum_{a\ni i}q_a .
$$

The next step starts with the product of the new marginals $y$. Assume a fixed $0<\beta\le1$ satisfies

$$
y_i\ge\beta x_i\qquad(i\in I)
\tag{1}
$$

at every step.

**Theorem.** For each strictly positive initial list there is $\epsilon>0$ such that every entry at every step is at least $\epsilon$. The bound can be chosen using only the initial minimum, the finite sizes and $\beta$. It is uniform over all admissible sequences of matrices.

**Quantum application.** Let $X$ be a product of positive definite local states. Set $Y=\Pi T(X)$ with the random unitary map and product of marginals from [Equilibrium](Equilibrium.md), without adding any fraction of $P$. Take $x_i,y_i$ to be the local eigenvalues in decreasing order within each site. Use corresponding product eigenbases $|a_x\rangle, |b_y\rangle$ for the two products. Then

$$
M_{ba}=\sum_\ell w_\ell|\langle b_y|U_\ell|a_x\rangle|^2
$$

has the required row and column sums. Its output $q$ is the diagonal of $T(X)$ in the second basis. Its marginals are precisely $y$. The idle term implies $Y_j\ge w_0 X_j$ as operators on every site $j$, hence (1) with $\beta=w_0$ by the variational characterization of ordered eigenvalues. No joint eigenbasis across steps or commutativity of the charges is assumed.

To prove the theorem we first record which transfers are possible. Order $\Omega$ by decreasing $p_a$, breaking ties arbitrarily. For the first $l$ indices in that order the sum of $q_a$ is a weighted sum of the $p_a$ with coefficients between zero and one adding to $l$. It cannot exceed the sum of the first $l$ entries of $p$. Thus all prefix sums of $p-q$ are nonnegative and the total is zero. Match each deficit to earlier surpluses, exhausting the surpluses as used. This gives nonnegative transfer amounts $f_{ab}$ with

$$
p-q=\sum_{a,b}f_{ab}(e_a-e_b),\qquad
f_{ab}>0\ \Longrightarrow\ p_a\ge p_b,\qquad
\sum_b f_{ab}\le p_a .
\tag{2}
$$

Here $e_a$ is a coordinate vector. We only need this decomposition of the net change. Its pairs need not be transitions of $M$.

## 2. A finite choice of weights

The following elementary construction handles the possibility that several small entries approach zero at very different rates. We give details because rounding their logarithms separately on a fixed grid can reverse a comparison between products.

**Lemma.** For each integer $k\ge1$ and each real $A\ge1$ there is a finite tree of paths

$$
1=w_1\le w_2\le\cdots\le w_k\le A .
$$

At each prefix ending at $r$, the next labels are

```math
r=r_0<r_1<\cdots<r_m=A
```

with cuts $`r_{j-1}<s_j<r_j`$ for $1\le j\le m$. If $r=A$ there is just one label and no cuts. Labels and cuts are local to each prefix. On a path put $L_1=R_1=1$. When the label chosen at position $i\ge2$ is $r_j$, put

```math
L_i=
\begin{cases}
L_{i-1}&j=0,\\
s_j&j>0,
\end{cases}
\qquad
R_i=
\begin{cases}
s_{j+1}&j<m,\\
A&j=m .
\end{cases}
```

The tree has both properties below.

1. Every cut in the subtree below the chosen label at $i$ is strictly greater than $R_i$ if $`j<m`$. If $j=m$ there are no further cuts.
2. For every path and disjoint subsets $C,B$ of its positions,

$$
\sum_{i\in C}w_i>\sum_{i\in B}w_i
\quad\Longrightarrow\quad
\sum_{i\in C}L_i>\sum_{i\in B}R_i .
\tag{3}
$$

**Proof.** Work backwards in the remaining depth. For any prescribed nondecreasing prefix $u$ starting at 1, construct a finite subtree and a tolerance $\eta_u>0$. At a leaf choose $\eta_u$ so that all strict comparisons between sums over disjoint subsets of its entries remain strict when each entry independently changes by at most $\eta_u$. There are only finitely many comparisons.

At an internal prefix ending at $r$, consider every possible next label $t\in[r,A]$. By induction it has a finite subtree with tolerance $\eta_{(u,t)}$. Choose a radius $0<\rho(t)<\eta_{(u,t)}$ so small that every cut anywhere in that subtree is greater than $t+\rho(t)$. This is possible because a future cut is strictly greater than its own preceding label, which is at least $t$, and the subtree is finite.

If $`r<A`$, the open intervals of radii $\rho(t)$ around $t$ cover $[r,A]$. Shrink the radii at interior centers to keep both endpoints out of their intervals, and at the endpoints to keep the opposite endpoint out. The intervals still cover because every point is a center. Extract a finite subcover and remove redundant members. It must include both endpoint centers. In order of increasing centers the left endpoints and the right endpoints each strictly increase, since otherwise one interval would contain another. Consecutive intervals overlap. Choose a cut in that overlap strictly between their centers, which is possible since each interval contains its own center. Each closed subinterval between successive cuts, using $r,A$ at the ends, lies inside its selected open interval. Keep only these centers and their subtrees. If $r=A$, retain the single child $A$.

Choose $\eta_u$ smaller than every retained radius. The strict inequality for cuts below a child now gives property 1. To see property 2, start at the root where $`[L_1,R_1]=\{1\}`$. Suppose the coordinate intervals at a prefix $u$ lie within $\eta_u$ of their labels. The next coordinate interval lies within the selected radius of its label by construction. For the first child, its lower endpoint is inherited from the previous coordinate, so its distance from $r$ is at most $\eta_u<\rho(r)$. All previously assigned intervals also lie within the child's tolerance since $\eta_u<\rho(t)<\eta_{(u,t)}$. Induction therefore puts the whole rectangle of independent intervals inside the leaf tolerance. Using the lower endpoints on $C$ and the upper endpoints on $B$ proves (3). $\square$

## 3. The inequalities to preserve

Choose $1=\alpha_1>\alpha_2>\cdots>\alpha_N>0$ successively. Once $\alpha_k$ is known construct the lemma's tree for $k$ with $A=1/\alpha_k$. Let $\gamma_k$ be the minimum of $\sum_{i\in C}L_i-\sum_{i\in B}R_i$ over the paths and strict comparisons in (3). It is positive by finiteness and there is at least the comparison of the first entry with the empty set. When $`k<N`$ choose $\alpha_{k+1}$ so that

$$
N\alpha_{k+1}/\alpha_k<\gamma_k/2 .
\tag{4}
$$

This finite construction is independent of $\epsilon$. For $0<\epsilon<1$ let $\delta_k=\epsilon^{\alpha_k}$. In the $`k`$th tree abbreviate $h=\delta_k$, so $h^A=\epsilon$. For a path $w$ set

$$
c_w=h+\sum_{i=2}^k\ \sum_{\ell=1}^{j_i}
(r_\ell-r_{\ell-1})h^{s_\ell}
\tag{5}
$$

where $j_i$ is the child selected at position $i$ and the corresponding labels and cuts are those of its own prefix. An empty sum is zero. Every cut is strictly greater than 1, so $c_w/h\to1$ as $\epsilon\downarrow0$. The all-ones path has $c_w=h$.

For **every ordered list of $k$ distinct entries from $I$** and every path in this tree impose

$$
w\cdot x=\sum_{i=1}^k w_i x_i\ \ge\ c_w .
\tag{6}
$$

Here and below we relabel the entries of the chosen list as $1,\ldots,k$ and assign weight zero to all other entries. Relabelling for a linear inequality does not change which entries belong to a given joint outcome. The inequalities include all permutations, without any assumption that entries from different sites can be physically exchanged.

All initial inequalities hold when $\epsilon$ is sufficiently small by strict positivity and finiteness. The singleton inequalities say exactly $x_i\ge\epsilon$. It remains to show that the full collection is invariant for sufficiently small $\epsilon$.

## 4. What a first contact forces

Suppose $x$ satisfies (6) but $y$ violates at least one such inequality. Move along the segment from $x$ to $y$ until the first contact with an inequality which will be violated, allowing contact at $x$ itself. At this point $z$ all inequalities hold, with equality for a selected list $S$ and path $w$ in the $`k`$th tree. Thus

$$
z\ge\beta x,\qquad w\cdot z=c_w,\qquad
H=w\cdot x-c_w\ge0,\qquad w\cdot(x-y)>H .
\tag{7}
$$

The segment is used only to locate a linear equality. We do not apply the dynamical rule at intermediate points. Within groups of equal positive weights order the indices by decreasing $x_i$. This changes none of (7).

In the following estimates $c,C$ denote strictly positive constants which can change between occurrences. They depend only on the finite choices already made and on $\beta$, independently of $\epsilon$, $x$, $y$ and $M$. All claims for sufficiently small $\epsilon$ can be enforced simultaneously because only finitely many paths, lists and pairs occur. We claim

$$
x_i\le C h^{L_i},\qquad x_i+H\ge c h^{R_i}\qquad(i\in S).
\tag{8}
$$

**Upper bounds.** All entries in $S$ satisfy $x_i\le C h$ by (7) and (5). At any rise $j_i=j>0$, choose the sibling $j-1$ and then repeat that label through the rest of the path. This produces $v\le w$, with $w_l-v_l\ge r_j-r_{j-1}>0$ for every $l\ge i$. By (5),

```math
0<c_w-c_v\le C h^{s_j}.
```

Indeed the removed increment at $i$ has exponent $s_j$, and all later increments have larger exponents by property 1 or are absent. Since $v\cdot z\ge c_v$, every $z_l$ for $l\ge i$ is at most $C h^{s_j}$. Now $x_l\le z_l/\beta$. Applying this at the most recent rise gives the claimed upper bound, including repeated labels.

**Lower bounds with slack.** For $l\ge i$ in $S$,

$$
x_l\le x_i+C H .
\tag{9}
$$

When weights coincide this follows from the chosen ordering. When $w_l>w_i$, use the inequality obtained by swapping the two entries in the ordered list. It gives $(w_l-w_i)(x_l-x_i)\le H$. For the root, (9) and $w\cdot x\ge h$ imply $x_1+H\ge c h$.

At a position $i\ge2$ with child $`j<m`$, replace that child by $j+1$ and thereafter repeat the new label. For the resulting path $v$ we have

$$
c_v-c_w\ge c h^{s_{j+1}} .
$$

The added increment at $i$ has strictly positive coefficient. All subsequent increments removed from $w$ have exponents strictly greater than $s_{j+1}$ by property 1. Thus the leading term dominates for sufficiently small $\epsilon$. Since $v\cdot x\ge c_v$,

$$
c h^{R_i}\le H+(v-w)\cdot x\le C(x_i+H)
$$

by (9), because the prefix before $i$ is unchanged. For the last child the singleton inequality gives $x_i\ge\epsilon=h^A=h^{R_i}$. This proves (8).

**Outside the list.** If $`k<N`$ apply the all-ones inequality of size $k+1$ to $S$ and any one additional entry $l$. The upper bounds just proved give

$$
x_l\ge\delta_{k+1}-C h\ge\tfrac12 h^{\alpha_{k+1}/\alpha_k}
\qquad(l\notin S)
\tag{10}
$$

for sufficiently small $\epsilon$. The exponent is less than one. When $k=N$ there are no outside entries.

## 5. A jump cannot cross a bound

For a joint outcome $a$ write $W_a=\sum_{i\in a}w_i$, including the zero weights outside $S$. The marginal identities and (2) give

$$
w\cdot(x-y)=\sum_{a,b} f_{ab}(W_a-W_b).
\tag{11}
$$

Consider a positive transfer with $W_a>W_b$, the only kind that could contribute to crossing the bound. Cancel entries common to $a$ and $b$ in $p_a\ge p_b$ and set

$$
C_0=(a\setminus b)\cap S,\qquad B=(b\setminus a)\cap S,\qquad
u=\sum_{i\in C_0}L_i,\qquad v=\sum_{i\in B}R_i.
$$

By (3) and the definition of $\gamma_k$, $u\ge v+\gamma_k$. Using (8) and that all entries are at most one gives

$$
\prod_{i\in a\setminus b}x_i\le C h^u .
$$

Take $c$ to be a common lower constant in (8). If every index $i\in B$ satisfied $x_i\ge(c/2)h^{R_i}$, then (10) and (4) would give

$$
\prod_{i\in b\setminus a}x_i\ge c' h^{v+\gamma_k/2}
$$

with $c'>0$, also valid when there are no outside entries. This contradicts the cancelled comparison for sufficiently small $\epsilon$. Thus $B$ contains an index $i$ with $x_i<(c/2)h^{R_i}$. By (8), $H\ge(c/2)h^{R_i}$. Since $u\ge R_i+\gamma_k$, the whole transfer satisfies

$$
f_{ab}\le p_a\le C h^u\le C' h^{\gamma_k}H .
$$

This also rules out any such transfer when $H=0$. Summing the positive contributions in (11) over finitely many pairs of bounded weights gives

$$
w\cdot(x-y)\le C''h^{\gamma_k}H\le H
$$

for sufficiently small $\epsilon$. This contradicts (7). Hence the inequalities hold after every allowed step. Induction and the singleton inequalities prove the theorem. $\square$

## 6. Consequence for equilibrium

For the fixed unassisted map of [Equilibrium](Equilibrium.md), start with any full-rank product. Every local eigenvalue is at least $\epsilon$, so $\lambda_{\min}(Y)\ge\epsilon^s$ at every step. With the notation of that paper, its interior estimates give

```math
G\ge\tfrac12\epsilon^s w_0\lambda r^2
\ge 2\epsilon^s w_0\lambda\, d(Y).
```

Using $d(X)-d(Y)=G$ at each step yields

$$
\boxed{\displaystyle
d(X_n)\le \frac{d(X_0)}{(1+2\epsilon^s w_0\lambda)^n}.}
$$

If every additive operator commutes, the product is already fixed and the gap is unnecessary. For singular preparations the support reduction and the possible new conserved quantities described in [Equilibrium](Equilibrium.md) still matter. Once the product has full rank on its stabilized sector, this theorem applies there directly.

The proof establishes existence of a uniform positive lower bound. The finite tree can be extremely large, and the rate obtained by inserting this bound can be very conservative. The assertion for variable matrices is positivity only. For example, alternating long stretches of the identity with other collisions need not have a uniform rate of entropy production. The convergence statement above uses a fixed positive commutator gap, product rebuilding and independent preparations as specified in the experiment. This is a written proof. The separate Lean and numerical checks have the scopes listed in [Checks](Checks.md).

**Related work.** For continuous reaction dynamics, the [OpenAI formalization of boundedness and persistence](https://github.com/openai/math/blob/main/lean/docs/149.md) addresses strictly positive trajectories of weakly reversible mass-action systems with fixed positive rates. The discrete theorem here permits a changing matrix at every step under (1). The estimate in Section 5 controls the full jump from the old probabilities evaluated at the beginning of that step.

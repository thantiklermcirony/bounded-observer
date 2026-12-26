# What if the two observers agree only on energy?

**Daniel John Murray · R193 · Conditional reconstruction from one scalar reading**

[Full transfer argument](Transfer.md) · [Synthetic replay](unidentified.py)

The first observer knows how a change of frame acts on energy and momentum. The second supplies just one signed number per frame change, the energy gained or lost in the same exchange. The two observers share no calibrated momentum coordinates. Can agreement on a finite list of energies determine how the second observer changes frames?

**Yes, up to a change of coordinates, given a bound on the dimension of the linear record.** In three spatial dimensions with a four-dimensional bound, 40 scalar comparisons suffice. The longest comparison needs four consecutive frame changes, or three when the original energy transfer is nonzero. A counterexample shows why one cannot generally shorten that maximum. Each additional allowed dimension can delay a detectable failure by one further change.

This applies finite Hankel realization to the specific short spanning lists in [the transfer lemma](Transfer.md). The general realization technique has established precedents, including [Balle, Quattoni and Carreras, Lemma 1](https://icml.cc/2012/papers/922.pdf). No priority claim is made.

## 1 · What is supplied

Use $d\ge2$ independent nontrivial boosts $T_i$ on $n=d+1$ components as in the transfer lemma. Denote the first observer's nonzero transfer by $q$ and the rest energy row by $l=(1,0,\ldots,0)$. Allow the second observer arbitrary real invertible linear maps $R_i$ acting on a record of dimension $m$, a transfer $q_B$ and an energy row $l_B$. Require the same named changes, in the same order, with inverse changes represented by the inverse matrices. The unknown maps need not preserve any assumed quadratic form. Their action on the record must be repeatable.

Write $r=-q_B$ to put the two energy readings on the same sign convention. For a word $w$ compare

$$
 f(w)=l T_w q,\qquad g(w)=l_B R_w r .
$$

Words multiply as matrices, so $uv$ acts first by $v$ and then by $u$. The empty word denotes the identity. The matching condition $f(w)=g(w)$ expresses scalar energy balance across the two records. It requires a common energy unit, a closed transfer or a separate account of all other participants, and matched frame labels. There is no assumption of a common spatial unit or of simultaneous momentum conservation in those coordinates.

## 2 · Choose the readings

Take row words $U$ consisting of the empty word and the $d$ single forward changes. The rows $l T_u$ form an invertible matrix $Y$, since subtracting a multiple of the rest row leaves the nonzero hyperbolic sine of each rapidity times an independent spatial direction.

Take $n$ column words $V$ beginning with the empty word, whose columns $T_v q$ form an invertible matrix $X$. By [the spanning lemma](Transfer.md) one can take maximum column length $k=2$ or, if $l q\ne0$, $k=1$. Use a rooted tree. Start from the empty word and keep each new independent column made by applying a generator or its inverse to an already retained column, proceeding breadth first. Discarded columns are combinations of the retained columns of that or smaller depth. By linearity their one-step extensions add nothing beyond the span of extensions of those retained columns.

For $u\in U$ and $v\in V$ compare the base table and a table per forward generator,

```math
 H_{u,v}=f(uv),\qquad (K_i)_{u,v}=f(u i v).
```

Build $H',K_i'$ from $g$ in the same way. Every reading uses at most $k+2$ changes. Suppose first that $m\le n$ and all the tables match.

## 3 · What is forced

The tables factor as $H=YX$ and $K_i=YT_i X$. For the second sector let $Y'$ have rows $l_B R_u$ and $X'$ have columns $R_v r$. Then $H'=Y'X'$ and $K_i'=Y'R_i X'$. The rank of $H$ is $n$, forcing $m=n$ and both factors invertible. Consequently

$$
 H^{-1}K_i=X^{-1}T_i X=(X')^{-1}R_i X' .
$$

With $S=X'X^{-1}$, one has

$$
 R_i=S T_i S^{-1},\qquad r=S q,\qquad l_B S=l .
$$

The last two identities use the empty column and empty row. Thus the energies agree on **every word**, including inverses. The map $S$ is unique given both internal realizations because its action is known on a basis. External scalar readings alone recover the canonical matrices $H^{-1}K_i$, initial column $e_0$ and output row $H_{0,:}$. They leave the second observer's private coordinates unidentified.

If $G$ is the first invariant quadratic form, $(S^{-1})^\top G S^{-1}$ is invariant in the second record. By the invariant-form argument in [Transfer](Transfer.md), any other invariant nondegenerate symmetric form there is proportional to it. **The cone is identified up to transport by $S$.** Even if both rest rows are $(1,0,\ldots,0)$, a spatial rescaling or a spatial shift proportional to energy can be hidden by $S$. This is weaker than equal limiting speeds in preassigned common coordinates.

### Why 40 readings suffice

Each tree edge gives an equation $T_i X_j=X_b$ in the forward orientation. For an inverse edge, swap parent and child to write it this way. There are $n-1$ distinct source pairs $(i,j)$. For both records the edge fixes $H_{i,j}=H_{0,b}$, and column $j$ of $K_i$ equals column $b$ of $H$. Also the initial row of $K_i$ is row $i$ of $H$. After removing these repetitions one needs at most

```math
 n^2-(n-1)+(n-1)\,[dn-(n-1)]=n^2-d+d^3
```

scalar comparisons. This gives 40 for $d=3$, instead of the 64 raw table entries. This count concerns ideal settings. It says nothing about how many trials are required to estimate each reading. Away from singular tables the retained entries are genuine free coordinates for unrestricted invertible linear models. Given any small perturbation of them, fill the dependent entries as above and take the matrices $H^{-1}K_i$, rest column $e_0$ and output $H_{0,:}$. The tree equalities reproduce each chosen basis column and the initial rows reproduce $Y=H$. Invertibility is open, so this realizes the perturbed tables. This observation does not assert minimality among all conceivable tests.

## 4 · What one more hidden component costs

Allow $m\le n+h$ for a known $h\ge0$. Compare all tables $f(u a v)$ and $g(u a v)$ where $a$ is any forward word of length at most $h+1$. This suffices for agreement on all words, with maximum tested length $k+h+2$. The larger model need only contain the common dynamics as a reachable, observable quotient. No inference about a cone for its hidden components follows.

**Proof.** The base table is invertible, so the state space of the second model is the direct sum of the image of $X'$ and the kernel of $Y'$. Indeed these subspaces intersect only at zero and their dimensions sum to $m$. Choose the columns of $X'$ as the first basis vectors and use any basis in the kernel. Now $X'$ is the inclusion of the first $n$ coordinates and $Y'=[H\ \ 0]$. In this splitting write

```math
 R_i=\begin{pmatrix} M_i & U_i\\ V_i & C_i\end{pmatrix},\qquad M_i=H^{-1}K_i .
```

For each tested insertion the upper left block of the product must equal the corresponding product of the $M_i$. At length two this gives $U_i V_j=0$. Induction on length then gives

$$
 U_i C_{a_1}\cdots C_{a_s} V_j=0,\qquad 0\le s\le h-1.
$$

Expand the upper left product as a sum over paths between the two blocks. Every path with a shorter visit to the hidden block vanishes by induction. The only new path spends every intermediate step there.

Let $W$ be the span of the images of $V_j$ and their products by at most $h-1$ matrices $C_i$. For $h=0$ take $W=0$. In a space of dimension at most $h$ these spans stabilize by that step. If the initial span is nonzero it already has dimension at least one, and one step of no growth gives invariance. Thus $C_i W\subseteq W$ and $U_i W=0$. The first $n$ coordinates together with $W$ form an invariant space, and $W$ alone is invariant. In finite dimensions invertibility preserves both subspaces under inverses as well. The initial column lies in the first space, the output row annihilates $W$, and the induced maps on the quotient are the $M_i$. This proves the assertion.

For $h=1$ the additional check is especially simple. Every two-letter insertion tests $U_i V_j=0$. All the columns $U_i$ vanish or all the rows $V_j$ vanish. In three spatial dimensions the two-letter tables add at most 81 new readings. Indeed one may skip the initial row of each table by the one-letter results, and for every known tree edge on the right skip its column by substitution. This leaves $d^2[dn-(n-1)]=d^4$ entries across all two-letter tables. Together that makes at most 121 comparisons at depth five or less.

## 5 · Why the maximum depth can be necessary

In three dimensions take orthogonal boosts $T_x,T_y,T_z$ of equal rapidity $\log 2$, with $\sinh(\log 2)=3/4$. Let $e_0,e_x,e_y,e_z$ be the coordinate columns. Read the time component in both systems. Start with $q=e_x$ in the sign-adjusted convention.

**Even at the stated dimension.** Replace $T_x$ by $T_x+e_z e_y^\top$. Its inverse is $T_x^{-1}-e_z e_y^\top$ because the boost fixes both transverse axes. All words of length at most three, including inverse letters, give identical energies. Reaching $y$ from $x$ takes two changes, the extra term takes one, and moving $z$ into the count takes one more. The chronological sequence $x,y,x,z$ gives a difference $(3/4)^3=0.421875$. Starting at $q=e_0$ removes the first change, so depth three can be necessary for a transfer with nonzero initial energy.

**One hidden dimension.** Extend the boosts by identity on an extra coordinate $b$. Add $e_b e_y^\top$ to the $x$ change and $e_z e_b^\top$ to the $y$ change. These additions again just reverse sign in the inverses. Every word through depth four passes. The chronological sequence $x,y,x,y,z$ now gives a difference of $0.421875$.

More generally join $y$ to $z$ through $h$ extra coordinates in a directed chain of $h+1$ unit additions. Assign the successive edges alternately to $x$ and $y$, starting with $x$. Each generator's additions have zero products with one another and are fixed on both sides by its original boost, including when the first and last edges have the same label. Consequently an inverse step also crosses at most one extra edge. The earliest discrepancy occurs at depth $h+4$ for $q=e_x$ and $h+3$ for $q=e_0$. Thus **without a bound on dimension, no finite word depth suffices** in this class. These counterexamples use ordinary invertible matrices. They need not obey any additional assumed relations of a spacetime symmetry group.

## 6 · Finite precision

For $m\le n$, take $`\|H'-H\|\le\delta<\sigma_{\min}(H)=s`$ and $`\|K'_i-K_i\|\le\eta_i`$ in operator norm. Then $H'$ is invertible and

```math
 \|(H')^{-1}K'_i-H^{-1}K_i\|
 \le\frac{\eta_i+\delta\|H^{-1}K_i\|}{s-\delta}.
```

Multiply the difference by $H'$ and use the triangle inequality. A uniform scalar error $\epsilon$ per completed entry gives $\delta,\eta_i\le n\epsilon$ by the Frobenius bound. Include errors from both records and the calibration. Small transfers or nearly dependent rows can make this estimate useless. It controls the recovered matrices in the common table coordinates. It does not control arbitrary long products uniformly or guarantee an exact symmetry from noisy data.

Run **python -B unidentified.py** with NumPy and assertions enabled. It checks oblique boosts and changes of coordinates on synthetic records, predicts unused words of length nine, tests the error inequality and exhausts all words through the stated depths for the counterexamples. No physical measurements enter this calculation.

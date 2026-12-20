# The exact boundary of a square-lattice signal

At 3, 7 and 15 ticks the cheapest boundary made from whole sites costs **12, 28 and 60 bits**. There is exactly one way to reach each minimum. Fill all the holes behind the front and leave its outer rim outside. This works at every time one tick short of a power of two.

The starting example is the `holes()` experiment in `drafts/join-scout/check_kinds.py`. The signal determines the region. A separate state with a sign on each link determines the cost. The proof below uses this particular update, lattice and state. It makes no assumption about a physical clock.

## 1. The rule and the result

Each site in the square lattice has four neighbours. Begin with one bit at the origin and zero everywhere else. The bit at the next tick is the sum, modulo two, of the four neighbouring bits now and the site's own bit one tick ago. All bits before the start are zero.

Write $n=2^j$, $t=n-1$ and $j\ge 1$. Use a square torus of side $P>2(n+1)$ so that even the neighbours just beyond the rim have distinct planar coordinates. The same local ranks apply on the infinite lattice.

* $A=A_j$ consists of all sites that have held a one by time $t$, including the origin.
* $S$ consists of sites outside $A$ one link away from it.
* $B$ consists of all remaining sites.

Let $\Gamma_A,\Gamma_B$ be adjacency matrices with columns indexed by $S$ and rows indexed by $A,B$ respectively. Let $\Gamma_{AB}$ be their vertical stack. Ranks are over $\mathbb F_2$. Then

```math
\begin{aligned}
 |A|&=(4n^2-1)/3, &
 |S|&=(n+1)^2-(n^2-1)/3,\\
 r_A&=|S|-j-3, &
 r_B&=4n, &
 r_{AB}&=|S|.
\end{aligned}
```

For the link state in §4, these ranks give the entropies of $A$, $B$ and $A\cup B$ in bits. The least entropy of $A\cup T$ over all choices $T\subseteq S$ is $4t$. The mutual information $I(A:B)=r_A+r_B-r_{AB}$ equals $4t-(j-1)$. The difference grows by one bit each time $n$ doubles.

## 2. From the signal to a square

Represent the sites carrying a one at tick $m$ by a Laurent polynomial $U_m$ with a term $x^a y^b$ for site $(a,b)$. Addition cancels pairs of equal terms. With $U_{-1}=0$ and $U_0=1$ the rule says

$$
 U_{m+1}=\chi U_m+U_{m-1},
 \qquad \chi=x+x^{-1}+y+y^{-1}=(x+y)(1+(xy)^{-1}).
$$

Squaring doubles coordinates in this field. The two identities

$$
 U_{2m}=U_m^2+U_{m-1}^2,
 \qquad U_{2m+1}=\chi U_m^2
$$

hold at $m=0$. Substituting both into the rule gives $U_{2m+2}=(\chi U_m+U_{m-1})^2+U_m^2$ and then $U_{2m+3}=\chi U_{m+1}^2$, proving the induction.

Consequently $U_{n-1}=\chi^{n-1}$. All terms in each binomial factor of this power occur once, since $n-1$ has $j$ binary digits all equal to one and $(1+z)^{n-1}=\prod_{i=0}^{j-1}(1+z^{2^i})$. The resulting sites have coordinates

```math
 (a,b)=(k-\ell,n-1-k-\ell),\qquad 0\le k,\ell<n.
```

Their sum and difference run independently through the odd integers from $-(n-1)$ to $n-1$. Thus all $n^2$ sites of odd parity in the diamond $|a|+|b|\le n-1$ occur at the last tick. No earlier odd tick reaches beyond them, by the one-link speed bound and parity of the rule.

The even ticks supply precisely $2A_{j-1}$, where $`A_0=\{(0,0)\}`$ and $2$ doubles each coordinate. Indeed $U_{2m}$ is supported on the union of the two doubled supports above. Conversely $\sum_{k=0}^m U_{2k}=U_m^2$, so every point of each doubled support occurs by tick $2m$. Taking $0\le m\le n/2-1$ proves the claim even when some terms cancel. Hence $|A_j|=n^2+|A_{j-1}|$, giving the first count in §1.

Set $L=n/2$ and change coordinates by

$$
 (u,v)=((a+b)/2,(a-b)/2).
$$

Even sites are integer vertices. The visited odd sites are exactly the centres of the $n^2$ unit cells of the square $[-L,L]^2$. Each centre touches the four corners of its cell. The visited even vertices form the set

```math
 D_j=\{(a+b,a-b)\mid(a,b)\in A_{j-1}\}.
```

They are strictly interior. Every vertex touches a visited centre and every neighbour of a visited even vertex is already a visited centre. Thus $S$ is the entire vertex set of the square except $D_j$. This gives the count of $S$ in §1. Write $O$ for the $4n$ vertices on the outer rim and $H=S\setminus O$ for the holes.

## 3. All invisible patterns on the strip

A binary pattern $f$ on the strip is invisible from $A$ when $\Gamma_A f=0$. Extend $f$ by zero at the visited vertices $D_j$. At each cell centre the equation says that the four corner values sum to zero. Therefore each horizontal difference is the same at every height. Summing those differences from a fixed column gives

$$
 f(u,v)=g(u)+h(v).
$$

Conversely this form satisfies every cell equation. Adding one to all $g$ and all $h$ simultaneously is the only redundancy.

To impose the zeros, make a bipartite graph with one label for each column $u$ and one for each row $v$. A zero imposed at $(u,v)$ joins the two labels and forces $g(u)=h(v)$. Write $c(D)$ for the number of connected components when the imposed zeros are $D$, counting isolated labels. There is one free bit per component and one redundant bit. Thus

$$
 \dim\ker\Gamma_A=c(D_j)-1.
$$

At $j=1$, the single imposed zero is the origin. There are six labels and five components. For $j\ge 2$ the odd sites of $A_{j-1}$ give all pairs of odd labels in the square. These form one connected component. The even sites give $2D_{j-1}$ on the even labels, a copy of the entire preceding graph including its isolated labels. Hence $c(D_j)=j+4$.

An explicit basis helps identify what changes with size. Fix the redundant bit by $g(0)=h(0)=0$. Four patterns are the indicators of the four whole sides of the square, including their corners. For $0\le d\le j-2$ the remaining patterns are

$$
 f_d(u,v)=
 [\nu_2(u)=d]+[\nu_2(v)=d]\pmod 2,
$$

where $\nu_2$ counts factors of two and $\nu_2(0)=\infty$. These are the individual component choices from the induction. Each doubling introduces a mode on another set of rows and columns.

Only the rim columns of $\Gamma_B$ are nonzero. They are independent. An exterior cell meeting just one corner forces its value to zero in any kernel pattern. The next exterior cells along each side meet adjacent pairs of rim vertices, propagating zero all the way around. This gives $r_B=4n$. A pattern in both kernels must therefore vanish on the rim. In the form $g(u)+h(v)$ even one full side and a perpendicular side of zeros force the entire square to vanish. Hence $r_{AB}=|S|$.

## 4. The exact cost of every site choice

Put a binary variable $z_p$ at each vertex of the original torus. With $N=P^2$ sites and link set $\mathcal L$, the normalized sign state is

```math
 |\Psi\rangle=2^{-N/2}\sum_{z\in\{0,1\}^N}
 (-1)^{\sum_{\{p,q\}\in\mathcal L}z_p z_q}|z\rangle .
```

Each undirected nearest-neighbour link occurs once. For any cut, signs wholly on either side can be removed by unitaries acting separately on the two sides. If the cross adjacency matrix is $M$, the remaining signs are $(-1)^{x^\top My}$. After tracing the $y$ side, entries on the $x$ side vanish unless $M^\top x=M^\top x'$, by cancellation of binary characters. The surviving entries are all equal. This gives $`2^{\mathrm{rank}\,M}`$ equal blocks of rank one, hence entropy $`\mathrm{rank}\,M`$ bits.

Place $T\subseteq S$ on the inside. There are no links from $A$ to $B$, or between two strip sites. The cross matrix splits into the columns $S\setminus T$ of $\Gamma_A$ and the transpose of the columns $T$ of $\Gamma_B$. The two ranks add. The first kernel is the one in §3 with additional zeros at $T$. The second rank is $|T\cap O|$. Thus the cost is exactly

```math
 \begin{aligned}
 E(T)
 &=|S\setminus T|-c(D_j\cup T)+1+|T\cap O|\\
 &=|S|-|T\cap H|+1-c(D_j\cup T).
 \end{aligned}
```

At $T=H$ all interior vertices are zeros. The row and column graph is complete bipartite on interior labels with four isolated endpoint labels. This gives five components, so $E(H)=4n-4=4t$.

**Uniqueness.** Starting from these zeros, remove the $m=|H\setminus T|$ missing interior zeros. If $m>0$ then $j\ge2$ and the complete interior graph has at least three labels on each side. The first edge removed lies on a four-cycle, so removing it leaves the graph connected on those labels. Each subsequent removal creates at most one extra component. Adding any rim zeros can only join components. Thus $c(D_j\cup T)\le 5+m-1$ and $E(T)\ge E(H)+1$. If $m=0$ and $T$ contains a rim vertex, its first rim edge joins an isolated endpoint to another component. Again $E(T)\ge E(H)+1$. This exhausts the other site choices.

## 5. Independent finite checks

The 64 by 64 torus in the original experiment gives the following values. The last column uses the same factor of one half as the original calculation.

| Ticks | Visited | Strip | $r_A$ | $r_B$ | $r_{AB}$ | Best site cut | $I(A:B)/2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 21 | 20 | 15 | 16 | 20 | 12 | 5.5 |
| 7 | 85 | 60 | 54 | 32 | 60 | 28 | 13 |
| 15 | 341 | 204 | 197 | 64 | 204 | 60 | 28.5 |

[The checker](square.py) runs the two-step update directly, builds the torus adjacency from its four neighbours and uses binary elimination for each rank. It verifies the basis patterns and independence of their restrictions to the rim. It also checks selected cuts against the full lattice and exhausts the 256 choices at one tick and the 1,048,576 choices at three ticks. In each enumeration exactly one choice attains the minimum. The larger cases reach 127 ticks using larger tori to avoid wraparound. The proof covers every $j\ge1$.

Run `python square.py` to compare with [the record](square.json) or `python square.py --record` to regenerate it. The checker uses only the Python standard library.

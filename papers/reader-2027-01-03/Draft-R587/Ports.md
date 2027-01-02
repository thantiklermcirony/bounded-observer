# Can two observers measure the same distance through hidden switches?

**Bounded Observer R587 · Written results for finite qubit registers**  
[Calculation](ports.py) · [Results](ports.txt)

Two laboratories can touch the same endpoints of a chain, but only one can turn a switch in the middle. When will they measure the same number of interaction steps?

**For arbitrary one-site fields and two-site interactions of rank at least two, the two endpoints suffice.** A rank-two example is exchange proportional to $X_iX_j+Y_iY_j$. The observers can have different full-rank preparations. They need no map of the intervening switches. Under a tree assumption the distances between all leaves recover even the hidden vertices of degree two.

The rank condition matters. We give two five-qubit systems with distances **four and three** and identical statistics under *every* endpoint protocol. Their interrupted returns are nonzero. Both first respond at power twelve. We first derive a test that explains when a return reports the actual distance.

## 1. Reading an order using only forward waits

Assume a fixed closed register of $n$ qubits, ideal instantaneous operations and repeatable preparation $\rho$. Exposed sites are called ports. Only the ports admit calibrated Pauli signs, with projective Lüders readings. Full rank of $\rho$ suffices here, allowing correlations with the hidden sites. We give a way to remove this promise for a class of trees below. The factorization of hidden sites and the form of the drift are model assumptions. The exposed algebra test of R586 by itself cannot establish them.

Choose $A$ at $x$ and $B$ at $y$. Measure $A$, wait $t$, either leave the system alone or measure $B$ and forget its result, wait $s$, then read $A$ again. Let $E(t,s)$ be the uninterrupted minus interrupted mean product of the outer readings. Write
$$
 LQ=-i[H,Q],\quad D_B Q=(Q-BQB)/2,\quad F(t)=e^{tL}A,\quad \rho_t=e^{tL}\rho .
$$
The signed state after the first reading is $`\{A,\rho\}/2`$. Thus

```math
 E(t,s)=\mathrm{tr}\left[F(-s)D_B\left(\{F(t),\rho_t\}/2\right)\right].
```

**The return at formal time $s=-t$ is positive.** Since $D_B$ is self-adjoint for the trace and $F(t)^2=(BF(t)B)^2=I$, we have

```math
 E(t,-t)=\mathrm{tr}\,\rho_t\, [D_B F(t)]^2 .
```

Indeed $`\{F,D_B F\}/2=(D_B F)^2`$. This is a squared commutator divided by four, evaluated in the transported state.

To read its coefficients through degree $k$ use only the following sum of forward data,
$$
 \widehat E_k(t)=\sum_{j=0}^k(-1)^j\binom{k+1}{j+1} E(t,jt)
               = E(t,-t)+O(t^{k+1}).
$$
At degree $r$ the coefficient of $E(t,jt)$ is a polynomial in $j$ of degree at most $r$. The displayed weights interpolate its value at $-1$ for $r\le k$. The zero-wait term is identically zero for distinct ports. The apparatus never reverses the drift.

Average over the nine independent pairs of Pauli axes. Let $r(x,y)$ be the least $r$ for which $D_B L^r A\ne0$ for some pair, with infinity if absent. For faithful $\rho$ and finite $r$ the first power of the averaged formal return is $2r$, with positive coefficient. The exponent is independent of the preparation. For a completely mixed input the simpler equal waits of R586 already give this exponent with sign $(-1)^r$, by pairing $D_B F(-t)$ with $D_B F(t)$.

The order is symmetric since $[B,e^{tL}A]=-e^{tL}[A,e^{-tL}B]$. With a size cap, testing the projected derivatives through order $4^n-1$ in principle suffices to distinguish finite order from silence. Higher powers of $L$ are linear combinations of those tested by Cayley–Hamilton. The data needed here are exact short-time coefficients, which can require arbitrarily precise means.

**Why vary the waits?** Use sites in written order, identities suppressed only in the prose. Take
$$
 H=ZZIII+IXZII+IIXZI+IIIXZ+IXIII,\qquad
 \rho=(I+IIYZI/2)/32 .
$$
Both end spins are maximally mixed and independent of the hidden preparation. With $X$ at both ends, ordinary equal waits begin at $-64t^7/15$. The interpolated return through degree eight begins at $4t^8/9$, correctly reporting four steps. The [calculation](ports.py) differentiates both arms before combining them.

## 2. Exact criterion for seeing a shortest path

Assume from here on that the drift has only one-site fields and two-site terms

```math
 H_{uv}=\sum_{a,b=1}^3 (J_{uv})_{ab}\,\sigma_u^a\sigma_v^b,\qquad
 J_{vu}=J_{uv}^{\mathsf T}.
```

Each nonzero real matrix $J_{uv}$ gives a unit edge. Write $d$ for graph distance. For a shortest path from $x$ to $y$ list the oriented matrices $J_1,\ldots,J_d$ and compute

```math
 R_1=J_1^{\mathsf T}J_1,\qquad
 R_{i+1}=J_{i+1}^{\mathsf T}\big((\mathrm{tr}\,R_i)I_3-R_i\big)J_{i+1},
 \qquad w=\mathrm{tr}\,R_d .
```

**Theorem.** For distinct connected sites $r(x,y)\ge d$, with equality exactly when at least one shortest path has $w>0$. For the completely mixed preparation the degree $2d$ coefficient of the averaged formal return is
$$
 \boxed{c_d=\frac{4^d}{(d!)^2}\frac49\sum_{\text{shortest paths}} w.}
$$
If $\rho\ge\kappa I/2^n$ the coefficient is at least $\kappa c_d$. Disconnected sites never respond. These are statements about the first possible order. A zero there can coexist with a later signal.

**Proof.** Each nonzero commutator must touch the current support. To reach $y$ in $d$ commutators, each must extend the greatest distance from $x$ by one. There is exactly one new site per step, and every step uses an edge from the site just added, starting at $x$. On the old end of the edge a Pauli commutator leaves a nonidentity Pauli. Thus each surviving word has support equal to the whole path. Distinct shortest paths give distinct supports because the distances from $x$ order their vertices uniquely. They are orthogonal in normalized trace. Fields cannot contribute at this order.

Suppress the factor 2 in each commutator. At the newest site keep a three-vector of Pauli coefficients for each word on the earlier sites. Sum the outer products of these vectors. For the first step this sum, averaged over the starting axis, is $2J_1^{\mathsf T}J_1/3$ since a fixed Pauli anticommutes with two of the three possible axes. For each incoming vector $v$ the next commutator uses cross products of the columns of $J_{i+1}$ with $v$. Their Gram matrix is

```math
 J_{i+1}^{\mathsf T}(\|v\|^2 I_3-vv^{\mathsf T})J_{i+1}.
```

Summing gives exactly the recursion, retaining the first factor $2/3$. The final projection averaged over $B$ retains another $2/3$ of the squared norm. Restore the factors 2 and the Taylor factorial. For a faithful preparation use the positive square in section 1. If the tracial coefficient vanishes then every relevant projected operator vanishes, so changing the state cannot restore it. This proves the criterion.

For singular values $s_1\ge s_2\ge s_3$ of the next matrix $J$, a useful lower bound is

```math
 \mathrm{tr}\,R_{\rm next}\ge
 (s_2^2+s_3^2)\mathrm{tr}\,R
```

since $`\mathrm{tr}(RJJ^{\mathsf T})\le s_1^2\mathrm{tr}\,R`$. Thus rank at least two on every edge suffices, including arbitrary local orientations. For each fixed graph this holds outside a proper algebraic exceptional set in unrestricted edge matrices. It need not hold in a physically restricted family. With rank-one edges $J_i=u_i v_i^{\mathsf T}$, a path survives precisely when $v_i$ and $u_{i+1}$ are nonparallel at each internal site.

## 3. Exactly when extra controls restore the first order

Allow R586 frame changes on a subset $S$ containing the two ends. In each interval of duration $a_i t$ use any product of local Clifford conjugations on $S$. The return uses the same framed drifts in reverse order with durations $a_i s$. For an outgoing unitary $U(t)$ the return at formal $s=-t$ is $U(t)^\dagger$. The positive-square identity and interpolation still hold with $F=UAU^\dagger$ and $\rho_t=U\rho U^\dagger$.

**Criterion.** Some such sequence has a nonzero degree $2d$ formal return if and only if there exists a shortest path which, cut at every interior port in $S$, has $w>0$ on *every* resulting segment.

To see necessity fix the intervals assigned to the $d$ path edges in a degree $d$ term. Inside a segment there are no controls. Before contraction with incoming and outgoing axes its coefficient array is the product of the edge matrices with a cross-product tensor at each interior vertex. Equivalently for specified interior output indices it is a matrix

```math
 J_1 C_{b_1}J_2\cdots C_{b_{q-1}}J_q ,
 \qquad (C_b)_{ij}=\epsilon_{ijb}
```

for a segment of length $q$. The sum of squared Frobenius norms of these matrices is $w$ by the recursion. End frames multiply the arrays on the left and right by rotations. A zero array remains zero under all assignments, killing that path.

For sufficiency choose one interval per segment, in path order. In the degree $d$ outgoing coefficient select the monomial whose exponent of each $a_i$ equals the corresponding segment length. For our chosen path this fixes the edge assignments uniquely. Select a nonzero matrix slice of each segment. Given a nonzero partial product $M$ and next slice $N$, some Clifford rotation $O$ and index $b$ give $M C_b O N\ne0$. A nonzero row of $M$ and a nonzero column of $N$ can be made nonparallel, so one cross-product component survives. Choose this rotation on the joining port during the new interval. Repeat and choose the outer readings to retain the product. Other shortest paths have orthogonal supports. The monomial therefore survives in the outgoing operator. A nonzero polynomial of degree $d$ cannot vanish on the whole positive grid $`\{1,\ldots,d+1\}^{\#\mathrm{segments}}`$. This gives a finite search given a distance cap. The proof uses no ability to change the hidden axes.

An equivalent formulation uses only the one-wait orders $r(i,j)$. Take the shortest sum $\delta_S(x,y)$ of these orders along chains of ports in $S$. Always $\delta_S\ge d$. Equality holds exactly under the criterion. Indeed a sum equal to $d$ must concatenate surviving shortest paths to form a shortest path. Cutting a surviving segment further cannot create a zero subarray. Conversely the surviving segments already give such a sum. Two laboratories can thus agree on $d$ despite different control sets. Without a drift promise, equality of their inferred sums alone cannot certify $d$. Even the raw orders need not satisfy the triangle inequality, as $Z_1Z_2+Z_2Z_3$ shows.

## 4. A tree from its boundary, and the limits of two tables

Suppose the graph is a tree and every leaf is exposed. Assume the rank-two-or-higher condition. The full leaf table determines the unit tree up to naming its hidden vertices. Choose a root leaf $o$. Draw one path of length $d(o,i)$ for every other leaf $i$. Identify the first
$$
 \frac{d(o,i)+d(o,j)-d(i,j)}2
$$
edges of paths $i,j$. This is their common prefix length in the actual tree. At each depth these identifications are equivalence classes, so the construction recovers all edges in the union of root paths. That union is the whole tree. The unit-edge assumption fixes the counts of degree-two sites. If leaves can be missing, only the minimal subtree spanning the measured labels is forced by the distances.

**Making a faithful input.** For this tree the observer with access to all leaves can start even with a pure preparation. In each round randomly choose, with positive probabilities, among idling, applying one of the individual port $X,Z$ pulses and waiting for one of two positive times of irrational ratio. Forget the choice. The support of the averaged state contains the previous support. Unless it increases, the old support is invariant under all choices, so its projector commutes with the port algebra and with $H$ by density of integer combinations of the times.

A commuting projector acts trivially on each reached site. At a reached vertex with just one unreached neighbor, projecting the commutation equation onto that vertex's Pauli axes forces commutation with the rows of the edge matrix acting on its neighbor. All other terms involving the vertex already commute. Two independent rows generate the full neighboring matrix algebra. All leaves together reach the whole tree by this rule. For example root at one leaf and proceed from the most distant leaves inward, each child able to add its parent once its descendants are reached. Only scalar projectors survive. Hence at most $2^n-1$ rounds give full rank. A known size cap suffices to schedule them. There is no uniform lower bound here on the smallest final population.

**Two incomplete distance tables.** Suppose instead that each laboratory measures all pairs within its own leaf set and they share at least two leaves. Assume compatible tables, no further size bound and no extra information beyond distances. Reconstruct both subtrees. Their common labelled leaves fix a unique common core, the subtree spanned by those leaves. For a private leaf $i$, its path to the core hits it at $p_i$ after $a_i$ edges. These quantities are determined within its table.

For private leaves $i,j$ in different laboratories with $p_i\ne p_j$, their distance must be $a_i+d(p_i,p_j)+a_j$. If $p_i=p_j$ the exact possible distances for this pair are
$$
 \boxed{a_i+a_j-2\ell,\qquad 0\le\ell\le\min(a_i,a_j)-1,\quad \ell\text{ integral}.}
$$
Their off-core paths share an initial segment and cannot share either final edge since the labels are distinct leaves. Conversely glue the two trees along the core and exactly that much initial segment, leaving all other branches separate. The intersection used in the gluing is connected, so the result is a tree preserving both tables. For lengths three and four this gives distances seven, five and three. These possibilities are pairwise, with no guarantee of independent choices for different pairs. All cross distances are unique precisely when every same-attachment cross pair has at least one unit arm.

## 5. Identical records with different distances

The following ambiguity survives much more than exchange of distances. Use five qubits in order $x,u,v,w,y$. Define
$$
 H_0=Z_x Z_u+Z_u X_v+Z_v X_w+X_w Z_y,\qquad
 H=H_0+X_u+Z_w,\qquad K=H_0+X_uX_w+Z_u Z_w .
$$
The first graph is a path of length four. The second has a shortcut from $u$ to $w$, giving distance three. The hidden controlled bit flip with control $u$ and target $w$ fixes $H_0$ and maps $H$ to $K$. It commutes with every operation on $x,y$ and laboratory memory. Start the hidden spins completely mixed and independent of the laboratory and ports. The intertwining holds along each branch of an arbitrary adaptive endpoint protocol, at every time. Thus every endpoint record agrees.

For $A=X_x$, $B=X_y$ the first projected derivative in the path model is the sixth, equal to $`64\,YXYZZ`$. Indeed one must use the first edge, turn $u$ with its field, traverse the two central edges, turn $w$ with its field and use the last edge. These steps exhaust all six commutators. The other model gives $`-64\,YYYYZ`$. The tracial equal-wait return begins at $16t^{12}/2025$ in both cases. Reading half the exponent as a distance would give six in both systems.

Even a tree promise with all leaves accessible cannot alone remove all ambiguity. Use three labelled leaves attached by $ZZ$ to distinct hidden sites $u,v,w$ and a fourth hidden site $z$. Take the hidden edges to be either $zu,zv,zw$ or $uv,uz,zw$, all $ZZ$. The leaf distance lists are $(4,4,4)$ and $(3,4,5)$. The hidden-only terms commute with all other terms and all port operations, so they can be moved to the end and discarded under the hidden trace. This works for every common initial state. This second example has no transfer between leaves.

## 6. Precision and context

For one outgoing wait, suppose $`\|H-cI\|\le L_0`$. At cutoff $k$ put $z=2(k+1)L_0|t|$. The difference between $\widehat E_k(t)$ and the degree $k$ Taylor polynomial of $E(t,-t)$ is bounded by
$$
 (2^{k+1}-1)e^z z^{k+1}/(k+1)! .
$$
Indeed the commutator has trace-norm bound $2L_0$, the signed initial state has trace norm at most one and $D_B$ is contractive. Apply the exponential majorant to each ray and sum absolute weights. For simultaneous errors $\eta$ per measured arm add $2(2^{k+1}-1)\eta$. For several framed intervals multiply $z$ by the sum of their duration factors.

With $\rho\ge\kappa I/2^n$ and every second singular value at least $g>0$, a distance $h$ gives coefficient at least $b_h=\kappa(4/9)4^h(2g^{2h})/(h!)^2$ by section 2. Test $h=1,2,\dots$ in order with $k=2h$. If the combined error is strictly below $b_h t^{2h}/2$, thresholding at that value separates $d=h$ from $d>h$ after shorter distances have been excluded. Certifying disconnection this way requires a finite cap on possible distances. The precision cost can be severe. The exact order results do not by themselves guarantee feasible sample counts.

For comparison see [Chen and Lucas on growth bounds from paths](https://arxiv.org/abs/1905.03682), [Burgarth and Maruyama on identification given a topology](https://arxiv.org/abs/0903.0612), [Burgarth and colleagues on local controllability](https://arxiv.org/abs/0805.3975) and [Dress, Huber and Steel on partial leaf distances](https://arxiv.org/abs/1102.0309). The earlier R143 access calculation used a known graph and a hopping matrix. Here the graph is unknown, the degrees of freedom are tensor factors and the inference concerns interaction steps. No spatial scale or dimension is inferred. The [checks](ports.txt) are deterministic synthetic calculations. The general arguments are written proofs without a claim of priority or formal verification.

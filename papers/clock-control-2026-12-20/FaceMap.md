# The null test for face registers

Technical proof for [What crosses a boundary](FACES.md). See also [Coarse](Coarse.md). A lower face carries one row. Rows at the same coarse index need not assemble into a symmetric table.

**Result.** One sufficiently large grouping factor and one grid origin suffice. Test whether perturbations cancelling on *every* coarse input face also cancel on every coarse output face. This uses only the fibre of the uniform reference. No function on coarse data, linear response or common law across resolutions is assumed.

## Convention and statement

Replace the physical fine table $T$ by $U=DTD$, $D=\mathrm{diag}(-1,1,1,1)$, and transform the output likewise. This commutes with the face registers and puts conservation in the form $`\sum_i\Delta_i U_{i*}=0`$, where $\Delta_i=E_i-1$ is forward. Use the **sum** $B=q^3 R_q$ to keep integer loads,

```math
(BU)_{i*}(y)=\sum_{\substack{h_i=0\\0\le h_k<q,\ k\ne i}} U_{i*}(qy+h).
```

A row at $y$ lies on the edge from cell $y-e_i$ to cell $y$. Coarse divergence of $BU$ equals the sum of fine divergences in the $q^4$ block, by telescoping.

Work with perturbations about a fixed uniform reference. Let $F$ be the same deterministic fine rule at every site, depending on the table in $[-R,R]^4$ about the site. Set $W(U)=F(U)-F(0)$. Assume symmetric conserved fine outputs on the symmetric conserved inputs used. Take $b=R+2$, $q=12b$. For compact symmetric conserved perturbations supported in any cluster of two neighbouring cells per coordinate require
$$
BU=0\quad\Longrightarrow\quad BW(U)=0 .
$$
Only the specific tests below are needed. Then $`W(U)_{ij}(x)=g(U_{ij}(x))`$ on arbitrary conserved inputs for one additive function $g$. For real inputs, boundedness on a nondegenerate interval of constant diagonal readings gives $g(t)=\kappa t$. For integer inputs the same scalar conclusion needs no regularity. Restoring the time signs preserves it. A finite bounded version and its error estimate appear below.

## Lifting a square

Let $\delta$ be the scalar unit pulse at the origin. Write $u_{ij}=e_i\Delta_j-e_j\Delta_i$ and $Q_{ij}=u_{ij}\delta$ on the coarse grid. The current $Q_{ij}v^{\mathsf T}$ has row $i$ equal to $-v^{\mathsf T}$ at $0$ and $+v^{\mathsf T}$ at $-e_j$, with opposite signs on row $j$ at $0,-e_i$. This is a circulation on a single square.

Use the same difference expressions on the fine grid. Products of operators below act on the **same** scalar pulse. The transpose only exchanges component indices. Put the active cuts at $x_i=x_j=0$ and the other coordinates of the pulse in the interior of their blocks. These symmetric conserved packets lift $Q_{ij}v^{\mathsf T}$.

| Fine operator | Pulse position $(x_i,x_j)$ | $v$ |
|---|---|---|
| $u_{ij}u_{ij}^{\mathsf T}$ | $(0,1)$ | $e_i$ |
| $-u_{ij}u_{ij}^{\mathsf T}$ | $(1,0)$ | $e_j$ |
| $-(u_{ij}u_{ik}^{\mathsf T}+u_{ik}u_{ij}^{\mathsf T})$ for $k\ne i,j$ | $(1,0)$ | $e_k$ |

Indeed summing $\Delta_j^2\phi$ over $x_j\ge0$ gives $-\Delta_j\phi$ at the cut. Summing $-\Delta_i\Delta_j\phi$ gives $\Delta_i\phi$ there. A transverse difference vanishes in the transverse sum. This determines row $i$ at the origin. Only the four edges are reached and conservation fixes the other values. Combine the four pulses linearly for a general load vector. Translate to any square.

**Image.** Every compact conserved coarse current is attainable on unrestricted symmetric fine data. A compact current splits into cycles by eliminating non-tree edges in a finite connected box. A closed path is a sum of elementary squares by exchanging successive coordinate steps and cancelling backtracks. On a periodic coarse grid of $P$ sites the real image has dimension $12(P-1)+10$. At each nonconstant frequency, square curls span the divergence kernel separately for each of the four columns. Indeed if $d_i=z_i-1\ne0$, the three vectors $e_i d_j-e_j d_i$ for $j\ne i$ span that kernel per column. Fold the fine packets periodically to lift these squares. The mean of $R_q U$ equals the fine mean since the transverse sum of a normal row is constant along its normal axis. The mean is therefore symmetric, and every symmetric constant is attained. This rank calculation needs only $q\ge3$.

## Why only zero tests suffice

**Separation.** Give each square three alternative pulse positions by setting both transverse coordinates to offsets $q/4,q/2,3q/4$ within their cells. Each packet's support lies in $[-2,1]$ about its active cuts and $[h-1,h]$ from its transverse cell starts at slot $h$. Enlarge by $R$ in every direction for the possible response. These three enlarged packets are disjoint. So are packets for distinct squares. For different orientations a coordinate near a cut for one packet is deep inside a cell for the other. For equal orientations different squares differ by at least a cell in some coordinate. Each enlarged packet touches only its own four coarse faces. For separated sums $W$ adds exactly, since no fine window meets two packets.

**One square.** The registered response of slot $h$ with load $v$ is a conserved current on the same square, hence $Q_{ij}f_h(v)^{\mathsf T}$. Two different slots with loads $v,-v$ are a null test. Thus $f_h(v)=-f_l(-v)$ for $h\ne l$. The three slots give a common odd map. Putting $v,w,-v-w$ into the three slots proves additivity.

**All squares.** Use the six oriented squares of a cube carrying one vector $v$ with the boundary signs. Their input registers cancel. The lifts are separated. At each edge cancellation of the two incident responses equates their additive maps. Planes sharing an axis lie in a cube. Translation covariance and connectivity of these planes give a common additive map $M$ on row vectors.

**Small patches.** Suppose $U$ has support in a box of side $L=2R+5$. Its register uses at most two cells per coordinate. Decompose $BU$ into squares in that cluster and combine coefficients on repeated squares. For each square choose a lift with the negative coefficient, disjoint even after enlargement from $U$ enlarged by $R$. This is always possible. In any one transverse coordinate the forbidden slot values form an interval of span at most $6R+5$ while the extreme slots differ by $6R+12$. The chosen lifts are mutually separated. Adding them to $U$ gives a null test. Consequently

```math
(BW(U))_{i*}(y)=M((BU)_{i*}(y)).
```

Translate the patch through all fine offsets. The same identity then holds at every possible face start. Thus every transverse sliding sum of $`W(U)_{i*}-M(U_{i*})`$ is zero. This field has support of side at most $`L+2R<q`$. Take differences of the sums in each transverse direction. The identity
$$
\prod_{k\ne i}(1-E_k)\prod_{k\ne i}(1+E_k+\cdots+E_k^{q-1})
=\prod_{k\ne i}(1-E_k^q)
$$
recovers each entry in the support, since the terms shifted by $q$ vanish there. This proves pointwise dependence. Only translations of the probes on one fixed grid were required.

## An integer extension of any fine window

An arbitrary conserved input can be matched on a radius-$`R`$ window by a compact symmetric conserved input supported in a box of side $L$. The following version of [open-box reconstruction](Box.md) uses a double curl directly. It preserves integer entries.

Translate the window to $[0,2R]^4$ and put $N=2R+2$. Use a symmetric spatial potential $H_{ij}$, $1\le i,j\le3$. Let $I_i$ denote summation from spatial coordinate $0$ through $x_i-1$, so $\Delta_i I_i=1$. At time zero set
$$
H_{11}=I_1^2 U_{00},\qquad
(\Delta_0 H_{ii})=-I_i U_{0i}.
$$
All unspecified values and first time differences start at zero. Advance by $\Delta_0^2 H_{ij}=U_{ij}$ for spatial entries. Retain $H$ on $[0,N]^4$ and set it to zero outside. Define
$$
V_{ij}=\Delta_0^2 H_{ij},\qquad
V_{0j}=V_{j0}=-\sum_i\Delta_0\Delta_i H_{ij},\qquad
V_{00}=\sum_{i,j}\Delta_i\Delta_j H_{ij}.
$$
All summed indices are spatial. Commutation of differences gives conservation. Before cutoff the spatial entries match by construction, the initial time row matches by summation, and conservation propagates the time row. The cutoff leaves all needed two-step stencils intact on the window. Its output is supported in $[-2,N]^4$. If the original maximum entry is $A$ on the enlarged box then $`\|H\|_\infty\le 2N^2A`$ by summing the initial values, linear term and second differences. Hence $`\|V\|_\infty\le 72N^2A`$.

The small-patch result now applies at every fine site. Symmetry on constants $tE_{ii}$ forces $M(te_i)$ to have only component $i$. A symmetric off-diagonal unit times $t$ equates those scalar functions for any two indices. Additivity gives one common $g$. It is odd, so the sign change back to physical coordinates cancels. Over the integers $g(t)=t g(1)$. Over the reals, boundedness on an interval implies continuity at zero and then linearity by rational approximation.

## Finite integer loads and a stability guarantee

Fix an integer target bound $A\ge1$. Test only integer loads in the box of radius
$$
K=96L^3 C,\qquad C=72N^2 A.
$$
The corrected patches need only be translates of the finitely many compact integer extensions just described, or the larger finite set of conserved integer patches of side $L$ and bound $C$. A face sum of such a patch has maximum entry at most $L^3 C$. The cluster has at most 32 edges. Use increasing coordinate order for paths from the lowest vertex to each other vertex. An edge together with its two root paths is a sum of at most three squares by moving the appended axis into order. In the flow-weighted sum the root paths cancel by conservation. Thus the sum of the maximum norms of all square loads is at most $K$. Packet entries are bounded by $12K$ from the second differences. Separated tests do not add amplitudes at a site. This finite list can be large, and the admissibility of large signed loads is a serious premise.

**Fifteen alignments suffice per patch.** Only the centre $x$ of the original window needs to be recovered. For row $i$ its eight face starts are $x+\alpha$ with $`\alpha\in\{0,1\}^4`$ and $\alpha_i=0$. Across all rows this uses just the fifteen offsets other than $(1,1,1,1)$. Translate each required start to the origin. The patch and all its corrections now fit in the same cluster of cells indexed by $`\{-1,0\}^4`$. The auxiliary square and cube tests also fit there. The response window should be evaluated with the specified uniform exterior.

**Smaller alternative for the explicit extensions.** When correcting only the constructed $V$, it suffices to use $K=12L^2N^2 A$ instead. For $i$ spatial let $C_{i0}$ sum over the two transverse axes with coordinates $i,0$ fixed at their lower cuts. Then telescoping gives

```math
V=\sum_{i,j=1}^3u_{i0}u_{j0}^{\mathsf T}H_{ij},
\qquad
BV=\sum_{i=1}^3 u^{\rm coarse}_{i0}
         \left[\sum_{j=1}^3 C_{i0}(u_{j0}^{\mathsf T}H_{ij})\right].
```

Indeed row $i$ sums a time difference, and row 0 sums a negative difference in $i$. The bracket at each coarse index is the row load for that square. Each entry uses at most three sums of $L^2$ first differences bounded by $4N^2 A$ apiece. Only time-space squares are needed to correct these extensions. The cube comparisons still use all orientations. Every square used lies in the same cell cluster since the cut coordinates are within the small support box.

Suppose each null test has $`\|BW(U)\|_\infty\le\delta`$ in face **sums**, with exact input cancellation and exact output conservation and symmetry. Then some scalar $\kappa$ satisfies

```math
\boxed{\|W(U)-\kappa U\|_\infty\le 12736\,\delta}
```

for all symmetric conserved integer inputs bounded by $A$. For errors measured in *averages*, replace $\delta$ by $q^3$ times that tolerance. This sufficient constant has not been optimized.

1. On a fixed plane the two-slot tests give $`\|f_h(v)+f_l(-v)\|_\infty\le\delta`$ for $h\ne l$. Comparing via a third slot gives slot differences at most $2\delta$, and oddness error at most $3\delta$. Let $m$ be slot one. Subtract the two-slot test $(v+w,0,-v-w)$ from the three-slot test $(v,w,-v-w)$. Replacing slot two by slot one gives additivity error at most $4\delta$ whenever the three vectors are in the load box.
2. Use slot one for the six cube faces. Orient the cube so the first of two chosen incident squares carries $v$. The second carries $v$ or $-v$. Comparing at their common edge costs at most $\delta$ plus one oddness error. Any two coordinate planes are linked by at most two such comparisons. Thus every slot on every plane differs by at most $10\delta$ from a fixed slot-one map $m$.
3. Define the real linear map $M$ by $M(e_j)=m(K e_j)/K$. For one component direction put $h(n)=m(ne_j)-nM(e_j)$, so $h(0)=h(K)=0$. For $`0\le n,x<K`$, cyclic addition gives

```math
\|h(n)+h(x)-h((n+x)\bmod K)\|_\infty\le8\delta .
```

Without wrap this uses one additivity test. With wrap split $x=(K-n)+(x+n-K)$ and also use $n+(K-n)=K$. Average over $x$ to cancel the two translated sums. Thus $`\|h(n)\|_\infty\le8\delta`$ for nonnegative $n$, and at most $11\delta$ for negative $n$ by oddness. Combining four coordinates takes at most three additivity tests. Consequently $`\|m(v)-M(v)\|_\infty\le56\delta`$, and the bound for every slot is $66\delta$.
4. At most three squares in the cluster touch any one edge. The corrected-patch null test therefore gives an error at most $(1+3\cdot66)\delta=199\delta$ per face. Recovering a site uses eight translated sums, so the pointwise row error is at most $E=1592\delta$. The integer extension transfers this estimate to the target windows.
5. Let $M_{ij}$ denote component $j$ of $M(e_i)$. Symmetry applied to constants $A E_{ii}$ implies $A|M_{ij}|\le2E$ for $j\ne i$. Testing symmetric off-diagonal units times $A$ gives $A|M_{ii}-M_{jj}|\le2E$. Take $\kappa$ midway between the extreme diagonal entries. Each output component then costs at most $E$ from the diagonal, $6E$ from the other three coefficients and $E$ from the row estimate. This is $8E=12736\delta$.

In particular exact integer null tests need no response continuity. A shift by a whole coarse cell can pass the null test, illustrating why a scale large compared with the response radius matters. The result assumes access to the stated fine probes and a response determined by the local table. Adding recorded amounts does not itself force the null test. [Controlled preparations](FACES.md) implement finite sets of integer inputs. Uncontrolled dynamics and the physical response remain separate questions.

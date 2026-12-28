# Which finite motions can make a choice?

**R353 · A counting obstruction and a smallest unweighted construction**

[The two-reading test](Inside.md) · [Incidence wave](Book.md) · [Exact enumeration](networks.py) · [Results](networks.txt)

The same test has opposite outcomes for two familiar ways of moving a wave on a finite graph. We ask for the maximum increase in switching, which guarantees a fair middle reading **for every input** with every final result kept. We allow an arbitrary partition into two sides. The partition cannot mix the site and bond spaces in the first result. The second result asks which layer contains a particle. All calculations concern finite quantum models.

## 1. One predictable direction is enough

Let the finite generator $H$ have only off-diagonal blocks between two grades of dimensions $n,b$. Let $\Gamma$ be the sign of the grade and $U=\exp(-itH)$. Choose any side observable $`A=A^*=A^{-1}`$ commuting with $\Gamma$. This includes all partitions of individual ports in the incidence motion of [R351](../Inside-R351/Read.md).

**Theorem.** At every time there is an orthonormal family of at least $|n-b|$ starting directions for which the middle reading is certain and agrees with the initial reading. On the uniform mixture, the increase $\Delta$ in the probability of a change after two ticks due to a middle reading satisfies

$$
\Delta\le\frac12-\frac{|n-b|}{2(n+b)}.
$$

Indeed $\Gamma H\Gamma=-H$ gives $`\Gamma U\Gamma=U^*`$. Thus $T=\Gamma U$ is a Hermitian involution. Its trace is integer valued and continuous in time, hence constantly $n-b$. The larger eigenspace has dimension $k=\max(n,b)$. Intersect it with each of the two eigenspaces of $A$. If the latter have dimensions $r,d-r$ with $d=n+b$, the two intersections have total dimension at least

$$
(k+r-d)+(k+d-r-d)=2k-d=|n-b|.
$$

For any such unit vector $x$, $Ux=\pm\Gamma x$ is still on its initial side. Recording the middle cannot change what happens next. Complete these vectors to a basis adapted to $A$. Every other direction contributes at most one half by the two-path inequality. Averaging proves the bound. The bad directions may depend on time. This is a statement for each fixed time.

For a connected simple incidence graph the site and bond counts must therefore agree. Trees miss by one. Adding a second independent cycle also fails. Equal counts are only necessary. For example a side test which reads the grade itself has $A=\Gamma$. If the unread square commutes with $A$, chirality implies $U^2=U^{-2}$ and the signed path is $U\Gamma U=\Gamma$, so the signed return is certain. In fact the last identity holds at every time.

The obstruction leaves open the use of a restricted launch space, postselection or an operation mixing the two grades. The [book](Book.md) uses the first option. This distinction prevents a successful launch calculation from turning into a claim about every possible preparation.

## 2. Two layers, no programmed amplitudes

Use a different, explicitly specified motion. Join two simple undirected graphs on $l$ vertices by a perfect matching. Use the adjacency matrix of the combined graph as the continuous generator. Read which layer is occupied. Relabel along the matching so the off-diagonal block is $I$. Assume the within-layer adjacency matrices $R,S$ commute. Put $C=(R+S)/2$ and $L=(R-S)/2$. In the layer coordinate let $Z=\mathrm{diag}(1,-1)$ and let $X$ interchange the two layers. Then

$$
H=I\otimes C+Z\otimes L+X\otimes I,\qquad A=Z\otimes I.
$$

**Classification.** The maximum increase $\Delta=1/2$ on the uniform mixture occurs precisely when

```math
(R-S)^2=4I,\qquad \sqrt2\,t=\pi/2\pmod\pi.
```

Take a common eigenvector of $C,L$ with eigenvalues $c,z$. Apart from a phase, the tick is

$$
\cos(rt) I-i\sin(rt)(X+z Z)/r,\qquad r=\sqrt{1+z^2}.
$$

An unread change is impossible only if $\sin(2rt)=0$. The option $\sin(rt)=0$ leaves the signed return certain. In the other case the signed diagonal amplitude has magnitude $|z^2-1|/(1+z^2)$ by direct multiplication. It vanishes exactly at $z=\pm1$. Every eigenvector must work. Conversely those conditions give both zeros.

At the first working time the tick is

$$
-i(I\otimes e^{-it C})(Z\otimes L+X\otimes I)/\sqrt2 .
$$

Thus the layers are spatially distinguished and the remaining degrees of freedom can still move. A change of basis $\mathrm{diag}(I,L)$ exhibits the ordinary Hadamard tick times the residual unitary $-i e^{-itC}L$. No metric on an embedding enters. The generator, matching, clock and readout remain physical inputs.

## 3. Why the first example needs sixteen vertices

In a layer use two groups of four. The first layer is the complete bipartite graph minus its matching. The second contains only that matching. Join corresponding vertices across layers. The first layer is connected and each vertex of the second has a link to it. In bipartite blocks the upper right matrices of $R,S$ are $J_4-I_4,I_4$ respectively, where $J_4$ is all ones. They commute, and $(J_4-2I_4)^2=4I_4$. Each present link has the same strength.

No smaller positive layer size works in the stated class. The symmetric difference graph must be 4-regular by the diagonal of $(R-S)^2$. The trace of $R-S$ is zero and every eigenvalue is $2$ or $-2$, so $l$ is even. Below eight only six remains. A 4-regular graph on six vertices is the complement of a perfect matching. After relabeling there are twelve edges to assign one sign each. Of all $2^{12}$ assignments exactly 64 give square $4I$. Each missing matched pair may occur in both graphs or in neither. None of the $64\cdot 8$ choices commutes. The [integer enumeration](networks.py) is part of this finite proof. No minimality claim is made for noncommuting layers, arbitrary partitions or other generators.

## 4. The price of a clock error

In this example write $`\sqrt2\,t=\pi/2+e`$. For either starting side and every residual state the unread change probability is $u=\sin^2(2e)/2$. The signed return probability is $v=1-\cos^4 e$. The measured change probability is $2x(1-x)$ where $x=\cos^2 e/2$ is the one-tick change probability. These formulas follow by multiplying the two by two blocks. In particular

$$
1/2-\Delta=(u+v)/2\le 2e^2 .
$$

The worst of $u,v$ obeys the same upper bound. A phase offset of at most $1/100$ radians therefore puts each forbidden probability below $0.0004$. This concerns a common timing error in both ticks. A fluctuating clock coupled to the signal needs a separate model.

We exhibited a static motion for the selector between readouts. It does not force the graph, create the physical records, schedule their contact, or select this motion over alternatives. The size bound is an exact model distinction. Real devices would require [calibration](Calibration.md).

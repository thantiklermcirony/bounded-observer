[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Five.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Five records and an exact threshold

[Guide](README.md) · [General obstruction](Spectrum.md) · [Exact arithmetic](../../collection/Flat-Limit/five.py) · [Output](../../collection/Flat-Limit/five.txt) · [Lean algebra](../../collection/Flat-Limit/FiveReturns.lean)

Join two vertices on the left to three on the right, with one edge of weight $w>0$ for each cross pair and no edges within a group. Use the graph Laplacian $L$ and the same target as the cell model, $T=(I+L)^{-1}$. This is a mathematical control. It is not claimed to be an observed five-cell subgraph.

Assume a decoder of the form $P_{ij}\propto a_j\exp(-\gamma d_{ij})$ with arbitrary positive destination weights. If it is exact, multiplying the two directions and dividing by the self terms forces
$$\gamma d_{ij}=-\log[T_{ij}/\sqrt{T_{ii}T_{jj}}].$$
The scale here is twice the convention in [Spectrum](Spectrum.md). Conversely these distances with $a_j=\sqrt{T_{jj}}$ and $\gamma=1$ reproduce the target whenever the distances are realizable. The same statement applies to squared Euclidean logits by replacing $d$ with squared distance.

Write $u=(1+5w)/(6w^2)$. Direct block inversion gives within-left, within-right and cross log lengths respectively
$$x=\log(1+2u),\qquad y=\log(1+3u),\qquad z=\tfrac12[x+y-\log(1+u)].$$
To check this, put $A=1+3w,B=1+2w,F=1+5w$. The inverse has cross entry $w/F$. In the left block all entries are $3w^2/(AF)$ plus $1/A$ on the diagonal. On the right the corresponding terms are $2w^2/(BF)$ and $1/B$.

## Ordinary flat distances never fit at finite positive weight

Two elementary inequalities force $x>z$ and $y>3z/2$. They are
$$(1+2u)(1+u)>1+3u,\qquad (1+3u)(1+u)^3>(1+2u)^3.$$
Take the difference of the average of the two left points and the average of the three right points. Its Euclidean squared norm would be $z^2-x^2/4-y^2/3$, strictly negative by the two inequalities.

The optimal maximum relative error is exactly $(t-1)/(t+1)$ where $t=\sqrt{x^2/4+y^2/3}/z$. The lower bound follows from that same contrast. For equality put a two-point segment and a regular triangle in orthogonal subspaces with their centres coincident. Shrink both within lengths by $1-\epsilon$ and every cross length becomes $(1+\epsilon)z$. At unit weight this forces **4.0106%** error. At weight 0.01 it forces **16.1409%**.

## Real hyperbolic distances also never fit

For any positive inverse radius $k$, set $X=\cosh(kx)$, $Y=\cosh(ky)$ and $Z=\cosh(kz)$. A real hyperbolic realization in any dimension would have a cosh matrix with at most one positive eigenvalue, since its entries are Lorentz products of unit future vectors. On the orthonormal pair of normalized group indicators the matrix restricts to

```math
\begin{pmatrix}1+X&\sqrt6 Z\\ \sqrt6 Z&1+2Y\end{pmatrix}.
```

Its determinant is **strictly positive**. For $c=\cosh(kz/2)>1$ we have $X>Z=2c^2-1$ and $Y>4c^3-3c$. Replacing by these lower bounds gives a determinant
$$(c-1)^2[6+52(c-1)+56(c-1)^2+16(c-1)^3]>0.$$
Both directions would be positive, a contradiction. Eight [Lean checks](../../collection/Flat-Limit/FiveReturns-log.txt) verify the inequalities, the restricted-form calculation given the stated inputs and the transition bracket.

## Changing the decoder gives a sharp transition

If the exponent uses **squared** Euclidean distance, the two groups can be realized precisely when $z\ge x/4+y/3$. The same centroid argument proves necessity. For sufficiency use the orthogonal segment and triangle with sides $\sqrt x,\sqrt y$, then separate the centroids in a new orthogonal direction by $\sqrt{z-x/4-y/3}$.

After substitution and exponentiation the condition is
$$(1+2u)^3(1+3u)^2-(1+u)^6=u(6+42u+114u^2+141u^3+66u^4-u^5)\ge0.$$
Dividing the factor in parentheses by $u^5$ gives a strictly decreasing function from positive infinity to minus one. Since $u$ decreases strictly with $w$, there is exactly one transition. Exact rational evaluation gives

```math
0.05596853<w_*<0.05596855,\qquad w_*\simeq0.0559685377140.
```

At and above $`w_*`$ the squared-distance model **with destination weights** can fit exactly. Below it even that model fails. The threshold is in units where the stopping rate is one. With another rate, the ratio of edge weight to stopping rate matters. It is not a universal physical constant.

This example isolates three choices that often get merged. They are which returns are measured, how those returns are turned into distances, and which geometry is asked to carry those distances.

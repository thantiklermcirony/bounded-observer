# What can noisy rank-two tests guarantee?

**R152 · Finite stability result [D] · Written proof**

[Rational checks](noise.py) · [Output](noise.txt)

On at least six distinct ordered states, small three-by-three determinants of the gains **in both directions** force the four-point rule approximately on all but one state, provided the sites are adequately separated. At fixed geometry the sharp dependence is a cube root for determinant errors and a square root for uniform errors in normalized rank-two fits. One arbitrary bad state can escape even perfect tests. The statement does not extend a finite survey to unsampled states.

## 1. A six-state test

Rescale $x=X$ and $y=-Y$ separately by increasing affine changes so both span $[0,1]$. Both increase strictly. Write $h_x,h_y$ for their respective minimum spacings. Use physical gains $S_{ij}=(y_j-y_i)/(x_j-x_i)$ in these units. For four states put

```math
D_{ijkl}=|\det[(1,x,y,xy)]_{i,j,k,l}|.
```

Expansion gives $`D_{ijkl}=|\det S_{\{i,j\},\{k,l\}}|\prod_{r=i,j;\ s=k,l}|x_r-x_s|`$. For ordered $`i<j<k<l`$, dividing $D$ by the same product times $S_{il}S_{jk}$ gives the absolute departure of the four-point ratio from one. Thus very short baselines cost precision.

In each six-state subset use the first three as starts and the last three as finishes. Transpose the reverse table so the sites align. Normalize each table by its own first row and column. For the forward table write

```math
H_{ij}=S_{i1}S_{1j}/S_{11},\qquad
M_{ij}=S_{ij}/H_{ij},\qquad
M=\begin{pmatrix}1&1&1\\1&a&b\\1&c&d\end{pmatrix}.
```

Here subscripts index the block. Separate multiplicative row and column calibrations cancel. Under the reversal assumption the normalized reverse entries are $1/M_{ij}$. Write $F=\det M$ and $G=\det[1/M_{ij}]$. Use bounds $|F|\le e_f$, $|G|\le e_g$, $M_{ij}\le B$ with $B\ge1$, and put

$$
Z=2B^2e_f+B^4e_g,\qquad
\rho=\max((4Z)^{1/3},\sqrt{e_f}).
$$

**Two rows or two columns of $M$ differ entrywise by at most $2\rho$.** To prove this, permute the last two rows and columns to maximize $q=|a-1|$ among the four deviations from one. If $q\le\rho$, compare the first two rows. Otherwise write

$$
p=a-1,\quad b=1+pv,\quad c=1+pu,\quad
d=1+puv+F/p .
$$

Then $|u|,|v|\le1$. Expanding both determinants gives the exact identity

$$
p^3uv(1-u)(1-v)=(bc-apuv)F-abcdG .
$$

The right side is bounded by $Z$. Since $\min(|t|,|1-t|)\le2|t(1-t)|$, at least one of $u,v$ is within $2\sqrt{Z/q^3}$ of zero or one. If it is $u$, compare the last row with the first or second. If it is $v$, compare columns. The largest entry difference is at most $2\sqrt{Z/q}+e_f/q\le2\rho$. This proof does not divide by a supposedly well-resolved second singular value.

## 2. From two nearby rows to a single possible exception

For each block bound the quantity

$$
J=\max_{i\ne j,\ k\ne l} H_{ik} H_{jl}
\prod_{r=i,j;\ s=k,l}|x_r-x_s|
$$

over its row and column pairs. Use

$$
\tau=\max_{\rm blocks}\frac{12BJ\rho}{h_x}.
$$

For the nearby rows, subtract one from the other in each two-by-two minor. Its absolute value in $M$ is at most $4B\rho$. Removing the normalization multiplies it by $H_{ik}H_{jl}$. Thus the three four-point determinants on those rows and any two columns are at most $4BJ\rho$. The other two determinants on these five sites are bounded by $12BJ\rho/h_x$. Indeed the five signed four-row cofactors annihilate both the constant column and the $x$ column by determinant expansion with a repeated column. Subtract one selected row's $x$ times the first relation from the second. The coefficient of the other selected row's cofactor has magnitude at least $h_x$, leaving three terms with coefficients of magnitude at most one. The same proof applies to nearby columns. So every six states have five with all $D\le\tau$.

**Global conclusion.** One may delete a single state from the whole sample so that all surviving $D$ are at most $2\tau/(h_xh_y)$. The deletion may be unnecessary. It must be common to the entire sample.

Choose four anchor rows with largest determinant magnitude $\Delta$. If $\Delta\le2\tau/(h_xh_y)$ we are done. Otherwise express every lifted row in this anchor basis. Every coefficient has magnitude at most one by maximality and Cramer's rule. For any two nonanchors, apply the six-site result to them and the anchors. The discarded site must be an anchor, since $\Delta>\tau$. Both nonanchors therefore have coefficient at most $\tau/\Delta$ in magnitude at the same anchor index.

No nonanchor can have two such small coefficients. If the other two anchors are $i,j$, evaluate the linear functional $(x-x_i)(y-y_j)$ on the lifted rows. It vanishes on $i,j$, has magnitude at most one on the remaining anchors and at least $h_xh_y$ on the nonanchor, contradicting $`2\tau/\Delta<h_xh_y`$. Thus all nonanchors share one exceptional index. Delete it. In every remaining four-row coefficient matrix one column has magnitudes at most $\tau/\Delta$, giving $D\le24\tau$ by the determinant expansion. With six or more sites $h_xh_y\le1/25$, as required.

**Contrapositive for a test.** Let $`d_*`$ be the smallest, over all one-site deletions, of the largest remaining $D$. Take uniform upper bounds $B,J$ over the blocks. Then some normalized three-by-three determinant in at least one direction has magnitude at least

```math
\min\left(1,\frac{1}{4(2B^2+B^4)}
\left(\frac{d_* h_x^2 h_y}{24 B J}\right)^3\right).
```

Indeed if the maximum magnitude $\epsilon$ is below one, taking $e_f=e_g=\epsilon$ makes the cube root the larger term in $\rho$. Substitute and rearrange. An independently resolved failure that survives deletion of every single site thus gives a precision target.

## 3. Using noisy readings

Suppose each observed entry differs from the calibrated true entry by a factor in $[1/w,w]$, $w\ge1$. Each normalized reading has error factor at most $w^4$. For either observed normalized matrix $W$, a valid bound on its true absolute determinant is

$$
|\det W|+(w^8-1)\mathrm{per}(W).
$$

The permanent sums the six unsigned products. Each product contains at most two uncertain entries because the first row and column are exactly one by construction. Use $B=w^4\max W_{ij}$ for the forward table. If the normalized reverse and forward entry intervals cannot be reciprocal, investigate that failure first. Site uncertainties and state matching require independent bounds. For a crude estimate $H_{ij}\le1/(h_x^2h_y)$ follows from the gain inequalities. Direct calibrated bounds on $J$ can be much better. If this error allowance exceeds the measurable range it gives no discrimination.

**A sharper test for low-rank fits.** Suppose both true normalized tables are bounded above by $B$ and each lies entrywise within $\delta$ of some normalized rank-at-most-two table, also with first row and column one. No relationship between these two fitted tables is needed. If each raw table has a positive rank-at-most-two fit within factor $r$ of the readings, one may take $\delta=B((rw)^4-1)$ by normalizing the fits. A bound on an average residual does not give the same entrywise tolerance. Missing six-state tests cannot silently be assigned zero error.

In the global conclusion of Section 2 one may now replace $\rho$ by

$$
\rho_{\mathrm{fit}}=\sqrt{6(2B^2+B^5)\delta}+3\delta .
$$

To prove this, use the pivot from Section 1. If $q\le\delta$ the first two rows already work. Otherwise $F=(a-1)(d-1)-(b-1)(c-1)$, and the fitted expression vanishes. The two products together change by at most $4q\delta+2\delta^2\le6q\delta$. The reciprocal entries deviate from one by at most $Bq$, so $|G|\le6Bq\delta$ in the same way. Use the pivot identity directly with $Z=6(2B^2+B^5)q\delta$. The pair distance is at most $2\sqrt{Z/q}+6\delta$, as claimed.

## 4. Two limitations that remain even with precise instruments

* **One changed ordinate.** Start with any increasing fractional linear graph. Change one interior ordinate slightly, keeping monotonicity and, for a strictly concave starting graph, strict concavity of the sampled chords. Every split block changes in at most one row or one column in each direction. Both ranks stay at most two. A four-point rule using the changed site and three untouched sites fails. No number of additional clean sites removes this exception.
* **Sharp powers.** At fixed distinct $x$ use $y=x-t/(1+x)$ for $t>0$, affinely rescaling $y$ afterwards. Before rescaling the gains are $1+t z_i z_j$ with $z_i=1/(1+x_i)$. These have rank at most two. Their two-by-two determinants are $t(z_i-z_j)(z_k-z_l)$, so even after any one deletion some $D$ is of order $t$. The reciprocal entries have expansion $1-tz_i z_j+t^2z_i^2z_j^2+O(t^3)$. In a three-by-three determinant the first possible nonzero term has order three, using powers $0,1,2$ once each. Its coefficient is the negative product of the two Vandermonde determinants and is nonzero. The normalizing factors stay finite and nonzero. The reverse table also has the rank-two approximation $1-tz_i z_j$ with uniform error $O(t^2)$, an order preserved on normalization since the denominators approach one. Thus no power higher than one third for determinants or one half for uniform fit error works even with spacings bounded away from zero.

The [replay](noise.txt) checks exact identities, measurement intervals, finite gluing, the sparse exception and the limiting powers. The estimates are conservative written mathematics and the tests use synthetic data.

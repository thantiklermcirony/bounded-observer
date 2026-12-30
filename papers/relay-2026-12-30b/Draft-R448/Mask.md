# Keeping event locations away from large control changes

**Daniel John Murray · Bounded Observer R448 · Written lemma for review**

[Main result](Main.md)

Many small control changes can cluster near one event. The total budget limits how often that can happen. A smooth cutoff lets us estimate the cost of setting those locations aside while keeping the derivative bounds independent of the number of controls.

## 1 · Statement

Let $H\ge1$ be an integer, $w=1/H$ and $\eta>0$. Let $t_i\in[0,1]$ be control times with weights $\delta_i\ge0$ and $\sum_i\delta_i\le A$. On the circle of length four represented by $[-2,2)$ there is a smooth real function $0\le g\le1$, zero outside $(0,1)$ and on neighbourhoods of both endpoints, such that

```math
 x\in\mathrm{supp}\,g\quad\Longrightarrow\quad
 \sum_{i:\,|x-t_i|\le w}\delta_i\le\eta .
```

For each integer $r\ge0$ we have $`\|g^{(r)}\|_\infty\le C_r w^{-r}`$ with constants independent of $A,\eta,H$ and the control list.

Write $B$ for the number of cells of weight greater than $\eta/4$ in the partition below. Then $B\le4A/\eta$. The probability of $g(x)\ne1$ is at most

| Distribution of the location | Upper bound, capped at one |
|---|---:|
| Uniform on $[0,1)$ | $(7+9B)w/2$ |
| Uniform on the grid points in $[0,1)$ | $55(1+B)w/8$ |

Here the grid is $-2+4l/M$ for $`0\le l<M`$, with $M$ odd and $M\ge4H$. In particular both bounds are at most $28(1+A/\eta)w$. They also bound the loss of squared mass $1-\mathbb E g^2$ and the squared change $\mathbb E(1-g)^2$.

## 2 · Construction

Partition $[0,1)$ into $H$ half-open cells $[kw,(k+1)w)$, assigning a control at $1$ to the last cell. Call a cell heavy if the sum of its assigned weights exceeds $\eta/4$. The total budget gives the bound on $B$. Let $D$ consist of the two endpoints and the **closures** of the heavy cells.

Let $b$ be the indicator of the points of $[0,1]$ at distance at least $3w/2$ from $D$, extended by zero and then periodically. Choose once and for all a nonnegative smooth function $\kappa$ supported in $[-1,1]$ with integral one. For example normalize $\exp(-1/(1-u^2))$ on $|u|<1$ and put zero elsewhere. Set $a=w/4$ and

```math
 g(x)=\int_{-a}^{a}a^{-1}\kappa(y/a)b(x-y)\,dy .
```

The bounds on the values follow from averaging. Differentiating the convolution on its smooth factor gives $`C_r=4^r\|\kappa^{(r)}\|_1`$. This estimate uses only $`\|b\|_\infty\le1`$, regardless of how many pieces survive.

The support lies inside $[0,1]$ at distance at least $5w/4$ from $D$. The endpoint margin prevents any contribution from a neighbouring period. Hence the closed radius-$`w`$ window around a support point misses every heavy cell. Its length is $2w$, so even counting both endpoint contacts it meets at most four closed cells. Each contributes at most $\eta/4$. This proves the claimed local budget, including controls exactly on cell boundaries. If no points survive the cutoff, $g=0$ still satisfies the statement.

## 3 · Counting the discarded locations

For $x\in[0,1)$ at distance at least $7w/4$ from $D$ the convolution is one. The exceptional set is therefore covered by two endpoint intervals each of length at most $7w/4$, and one interval of length at most $9w/2$ per heavy cell. Adding lengths gives the continuous estimate.

For the grid let $s=4/M\le w$. The number of points in $[0,1)$ is
$$
 n_M=\lceil3M/4\rceil-\lceil M/2\rceil
     =\lfloor(M+1)/4\rfloor\ge M/5 .
$$
The equality follows by considering the two odd residues modulo four, and $M\ge5$. An interval of length $l$ contains at most $l/s+1$ points, even if closed. Its conditional fraction is thus at most $5(l+s)/4$. Applying this separately to the $2+B$ covering intervals gives
$$
 \frac54\left(\frac{7+9B}{2}w+(2+B)s\right)
 \le\frac{55}{8}(1+B)w .
$$
The grid estimate counts only the points from which a location is actually drawn. It requires no alignment of cell edges and grid points.

## 4 · Several events and removal of the cutoff

For $j$ independent locations use $G(x_1,\ldots,x_j)=\prod_{\nu=1}^j g(x_\nu)$, with empty product one. Every coordinate on its support satisfies the local budget. For a multi-index $\alpha$ of order $|\alpha|\le h$,

```math
 \|\partial^\alpha G\|_\infty
 \le w^{-|\alpha|}\prod_{\nu=1}^j C_{\alpha_\nu}
 \le w^{-|\alpha|}\max(1,C_0,\ldots,C_h)^h .
```

Here $C_0=1$. For the relevant one-coordinate bound $\beta$ capped at one, the chance that $G\ne1$ is at most $1-(1-\beta)^j\le j\beta$. The last union bound also works with dependent coordinates having the same marginal bounds. Each radius-$`w`$ window centred on a retained event costs at most $\eta$, and the union of these windows costs at most $j\eta$.

For a unit launch vector $\psi$ with this location distribution, multiplication gives $`\|\psi-G\psi\|\le\sqrt{\min(1,j\beta)}`$. This includes vector-valued amplitudes with extra registers. If $U,V$ are the two unitary evolutions being compared on a common space, then

```math
 \|(U-V)\psi\|\le\|(U-V)G\psi\|+2\sqrt{\min(1,j\beta)} .
```

The cutoff can depend on the control list because it appears only in this estimate. The launch stays unchanged. Neither device needs a control-dependent operation or a measurement selecting favourable locations.

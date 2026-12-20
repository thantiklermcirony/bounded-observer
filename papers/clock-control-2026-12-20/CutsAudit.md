# Five clock orders suffice on the staggered grid

[Wave model](WAVES.md) · [Clock convention](Movers.md) · [Exact check](CutsAudit.py)

**Conditional result.** With freely varied compact symmetric steps and gauge invariance, five common linear clock orders force each output to depend only on the curvature components available at its own position. Five is minimal for a common set of these orders. This statement does not assume linearity of the response. Determining which functions of curvature are conserved is a further step.

## The orders

Use doubled coordinates and the centred differences from the wave model. At the sample of $W^{ij}$ let $z$ denote the displacement from that sample in half steps. A value of $h_{ab}$ exists there just when
$$
z+e_i+e_j\equiv e_a+e_b\pmod 2
$$
coordinate by coordinate. Hence the sum of the four components of $z$ is even.

For each row $g$ of this matrix require that agreeing on all samples with $g\cdot z\le12$ settles the same reading.

```math
\begin{pmatrix}
 6&3&4&-5\\
 6&3&-5&4\\
 6&-5&4&3\\
-6&5&3&4\\
-6&-3&-4&-5
\end{pmatrix}
```

The three forward and two reverse orders increase strictly along a stay or one axial hop in the respective time orientation. No norm assumption is needed. Each order permits all samples of the coincident loops, since two centred differences displace the sample by at most two signed half steps. For a time-space entry the largest required rank is 11, so the common deadline of 12 gives one unit of slack. Independent variation of one record at a time restricts dependence to the intersection, as in the forward clock argument.

These are proposed access conditions. Reversibility on its own does not force the reading to settle by any such deadline.

## Exact gauge calculation

At an integer site the coincident loops are the six $K_{ab,ab}$ with $`a<b`$. At an off-diagonal site there are two $K_{ik,jk}$ with $k\ne i,j$, equivalent up to signs and relabelling to the two $H_{ia,ja}$. Write $L$ for their coefficient matrix on the surviving step entries. Form a matrix $A$ with one row for each step $h_{ab}(z)$ giving its variation
$$
\alpha_a\big(\xi_b(z+e_a)-\xi_b(z-e_a)\big)
+\alpha_b\big(\xi_a(z+e_b)-\xi_a(z-e_b)\big),\qquad \alpha=(2,1,1,1).
$$
A column is one vector entry at one neighbouring position. All these entries can be prescribed with compact support. Commutation gives $LA=0$. The following triples are the number of step entries, the rank of $A$ and the rank of $L$.

| Centre | Actual loop inputs | All entries in their convex hull | Sixteen orders | Five orders |
| --- | --- | --- | --- | --- |
| Integer | 52, 46, 6 | 60, 54, 6 | 60, 54, 6 | 138, 132, 6 |
| 01 or 12 | 29, 27, 2 | 37, 35, 2 | 41, 39, 2 | 117, 115, 2 |
| 02 or 13 | 29, 27, 2 | 37, 35, 2 | 41, 39, 2 | 122, 120, 2 |
| 03 or 23 | 29, 27, 2 | 37, 35, 2 | 41, 39, 2 | 121, 119, 2 |

For the sixteen orders use all signs of $(3,2,2,2)$ with deadline 6. The intersection satisfies $3|z_0|+2\sum_{a=1}^3|z_a|\le6$. Parity leaves precisely the permitted samples of $\sum_a|z_a|\le2$. This is the full convex hull for the diagonal loops, whose extreme points are $\pm2e_a$. For the two off-diagonal loops the hull adds $|z_i|,|z_j|\le1$ as restrictions. The four extra $h_{ij}$ values at $\pm2e_i,\pm2e_j$ allowed by the sixteen orders add no invariant.

For the five orders the positive row weights $(28,35,45,45,63)$ sum the rows to zero. Any four rows have rank four, so the intersection is bounded. Solving the five systems of four tight equalities gives the bounding integer box
$$
[-3,2]\times[-4,4]\times[-3,5]\times[-2,6].
$$
There are 98 displacements with even sum satisfying the five inequalities. At each displacement retain only components of the correct parity. The [checker](CutsAudit.py) uses rational vertices and integer elimination, verifies $LA=0$, and counts all ten output entries.

In every case the two ranks add to the number of step variables. Thus $`\ker L=\mathrm{im}\,A`$. Any two local inputs with identical loops differ by the restriction of a compact gauge variation. Gauge invariance and the clock cuts identify their readings, even for nonlinear rules. No surplus gauge-invariant reading survives.

## Why four common orders cannot do this

Normalize each clock covector by the absolute time coefficient, so its largest spatial coefficient in absolute value is strictly below one. Allow a deadline of 2 or the last required coincident loop input for that component. Consider the partial contraction $V^{ij}=H_{i0,j0}$ for spatial $i,j$, with zero time row and column. This is symmetric, gauge invariant and conserved. It uses only spatial differences. Its largest input rank is strictly below 2 in every order. For every potentially nonzero component of $V$, the full set of coincident loops includes a second time difference, so that component's deadline is 2.

With at most four independent orders there are arbitrarily large even integer translations $u$ with all ranks negative. Indeed if the rows are independent, solve for a real direction with all ranks equal to $-1$, scale it and round to even coordinates. If the rows are dependent and there are at most four of them, choose a nonzero common null direction. Integer multiples of that direction come arbitrarily close to even lattice points. To see this, pigeonhole the multiples modulo 2 in successively smaller boxes and subtract two in one box. Bounded differences along a subsequence give an exact period, whose multiples work as well. Thus the ranks of arbitrarily large even translations can be made smaller in magnitude than the strict spatial slack.

Consequently $V^{ij}(x+u)$ passes every cut but can see curvature far from $x$. Translation preserves its symmetry, gauge invariance and conservation. A single compact step impulse there separates it from any coincident rule. Even adding the difference $V(x+u)-V(x)$ to a proposed rule preserves the response on constant curvature profiles covering both stencils. The lower bound concerns a common set of linear orders with these deadlines. It allows arbitrary compact step changes and excludes no long delay by another premise.

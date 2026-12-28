# Settling a finite geometry without deleting its past

[Guide](README.md) · [Law of the shares](Shares.md) · [Capacity bound](Ports.md) · [Local experiment](Lab.md)

## 1. What changes in the earlier construction

R331 started with Euclidean tangent triangles and a relaxation on continuous log radii. The [share classification](Shares.md) gives an independent conditional route to the same local angles. Here we supply **a simplicial torus**, one positive calibrated reading at each vertex and the triangle rule on each face. There are twice as many faces as vertices. If the unit shares are to be evenly balanced among the vertices, each site must receive two units. Equivalently its total angle is one full turn. Choosing to balance the shares at all is an extra law.

For calibrated readings $r_i=e^{u_i}$ use

$$
K_i=2\pi-\pi\sum_{f\ni i}p_i^f,\qquad
c_{ij}=(\rho_f+\rho_g)/(r_i+r_j)
$$

where $f,g$ meet at edge $ij$. Differentiating the shares gives $DK$ equal to the positive weighted graph Laplacian with weights $c$. The response coefficients of the reports determine these weights. For the wave prediction we additionally choose the two reciprocal stiffness laws, a common overall coefficient and equal total inertias as in R331. The squared acoustic speed ratio is then $D=\det G$ where $G$ is the minimum winding-energy matrix. At a balanced solution $D=1$. These deductions and the existence argument are included in [the background proof](R331/Flat.md) and [the winding theorem](R331/Winding.md).

## 2. A discrete local rule

Use one fixed spacing $h=\log q$ with rational $q>1$. Each site carries an integer $k_i$ within a finite box, $u_i=h k_i$. Fix a proper vertex coloring. One tick sweeps through the colors once in a fixed order. At one color every active site holds all its neighboring values fixed.

At vertex $i$ the deficit is strictly increasing as a function of its own log reading. If positive, decrease by as many whole bins as possible without passing the zero or leaving the box. If negative, do the opposite. An exact zero may be reached. At zero do nothing. This uses only the incident faces. Independent sites in the same color do not interact. A binary search or finite table suffices to determine a move.

For rational geometric steps an exact sign test is available in principle. For each incident face the half-angle is the argument of $r_i+\mathrm i\rho_f$, strictly between zero and $\pi/2$. Multiply these factors one at a time. At the first nonpositive imaginary part the accumulated argument has reached or passed $\pi$, having been below it at the preceding step. Equality occurs only if the imaginary part is zero at this first crossing and no factor remains. Otherwise the sum is too large. With no crossing it is too small. This is a finite real-algebraic comparison for each bounded configuration. The [numerical implementation](relax.py) uses a conservative floating-point tolerance instead, withholding a step that lands within $10^{-12}$ of zero.

**Termination.** The symmetric derivative makes $K$ the gradient of a potential. A nonzero move strictly decreases that potential by integrating the partial derivative along the step. A color update is a sequence of such moves. The finite box excludes infinitely many strict decreases. The first sweep with no changes certifies a fixed point. With $N$ allowed label configurations at most $N$ sweeps including the first unchanged sweep suffice. This is a loose bound.

### Avoiding false stops at a wall

Let $`u_*`$ be the continuous equilibrium up to overall shift. The range of $`u_i-u_{*,i}`$ cannot expand during any update. If every neighbor's error lies between the old global minimum and maximum, monotonicity in the neighbors and invariance under a common shift put the coordinate root in the same error interval. The new reading lies between its old value and that root.

A conservative box can be chosen **before** solving for $`u_*`$. Let $n$ be the number of vertices and $F$ the number of faces. At any consecutive gap $g$ in the sorted equilibrium log readings, take the upper set $S$. At least $\pi$ of its total angle must come from mixed faces since $2|S|-f(S)\ge1$ with $f(S)$ the number of faces entirely in $S$, as in [R331](R331/Flat.md). Each upper corner of a mixed face contributes at most $2e^{-g/2}$ by the half-angle formula. There are at most $2F$ such corners. Hence

```math
\mathrm{osc}(u_*)\le 2(n-1)\log(4F/\pi).
```

For initial $|u_i|\le A$, it suffices to extend each wall beyond $A+2(n-1)\log(4F/\pi)+h$. The error interval bound then keeps the sweep away from the walls. This estimate is for an unperturbed run. Interventions can require a larger box.

### Accuracy at a fixed point

Since $\rho_f<\sqrt{r_i r_j}\le(r_i+r_j)/2$, each weight $c_{ij}<1$. At an unblocked fixed point a coordinate root is within one bin, so $|K_i|\le\deg(i)h$. The continuous solution is unique modulo shifts. On the bounded error range above, the Hessian has a uniform positive gap $\lambda$ on mean-zero vectors, independent of sufficiently small $h$. Indeed the edge weights stay bounded below there and the graph is fixed and connected. After removing a shared mean, integrating the Hessian gives

```math
\|u-u_*\|_2\le h\sqrt{\sum_i\deg(i)^2}/\lambda .
```

If the right side is $\eta$, then $e^{-4\eta}\le D\le e^{4\eta}$ by the weight and minimum-energy estimate in [R331](R331/Flat.md). No Euclidean embedding of the residual curved configuration is needed to calculate $D$. One can instead use the a posteriori residual test in that paper. Neither estimate promises an efficient relaxation for all graphs.

## 3. Where did the information go?

At any fixed box and spacing one sweep defines a finite function $f$. The [capacity theorem](Ports.md) gives the sharp reversible room sizes for its finite histories without imposing a local gate set. A less compact local design stores the modular displacement of each site in one fresh slot per sweep. For a single site with neighbors fixed and target value $y=f_i(x)$, a blank slot can be filled by the reversible operations

$$
(x,0)\mapsto(x,y)\mapsto(y,x)\mapsto(y,y-x)
$$

with addition modulo the alphabet size. The first operation adds the computed target into the slot. The last subtracts the old value from the new value into the second register, which includes a sign reversal. All three extend to permutations. The old value is recovered by subtraction. Use the same schedule and a cyclic bank of $T$ arrays to achieve $T$ sweeps. Rotate the bank after every sweep. A fixed tick implements the sequence with no new external supply during the horizon, given the prepared banks. This design has $N^T$ hidden positions before any control source or readout. It does not achieve the general passive minimum and it cannot promise fresh slots after the horizon.

Thus a visible potential can strictly decrease for a finite interval inside a reversible world. The global state never merges. This is a construction with a supply of initial order. It gives no thermodynamic mechanism for supplying that order indefinitely.

## 4. Numerical audit and a physical handle

The [nine runs](relax.txt) used two scattered tori and one subdivided regular torus. At spacings $\log(1+2^{-14})$ the results were as follows.

| Sites | Sweeps including final check | Initial $D$ | Final $D$ |
|---:|---:|---:|---:|
| 48 | 15 | 2.09073180 | 0.99999955 |
| 64 | 36 | 0.92685018 | 1.00000617 |
| 100 | 49 | 0.99321231 | 0.99999923 |

These runs used a tighter box and explicitly checked that no wall was reached. Powers of two control the spacing, not the full bit width of the site memory. The code stores each displacement and exactly reconstructs the initial integer vector in reverse order. It checks the determinant and the two winding matrices by separate solves. This is numerical evidence of the finite approximation. The exact algebraic comparison was not implemented for the random examples.

For an exact binary comparison use a regular $3$ by $3$ periodic triangular net, one site first in the update order and all other readings one. Its reading may be one or two. With six equal neighbors the coordinate root is exactly one. Choose bins with $q=2$. Both inputs are at uniform readings after the first update. All other sites then stay put. This is the binary reset on an invariant input set. A local reversible interchange of those two readings between sweeps suffices to force the exponential cost in [Ports](Ports.md). If other sites, waves or a control system also retain history, count them among the hidden resources or isolate them during the challenge. [The wave detector](Lab.md) shows how to ask for the answer.

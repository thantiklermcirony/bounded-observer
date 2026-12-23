# Which momentum can a closed universe carry?

**R73 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [R72 lattice](../../R72/Cone/README.md) · [Previous obstruction](../../R72/Cone/Gravity.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Audit.lean) · [Compiler](Lean-log.txt)

A periodic world gives a simple test. Walk once around it adding the changes in gravitational length inferred from the motion of the fields. On returning to the starting point the total change must vanish. On an allowed R72 launch the usual centered prescription fails this test **after one tick**, even allowing a separate gravitational variable everywhere.

A different classical update repairs the problem. Its three internal symmetry currents, evaluated on the edges that actually carry the signal, select the update up to a target intersection. They also imply that two ways of transporting the gravitational reading across each cell agree. This result depends on the current law and choice of edges. We do not transfer the R72 quantum error bound to the new dynamics.

## 1. A failed test on the original system

Use the [wave map constraints](../../R72/Launch/README.md) in area time. Remove the common clock term and scale out the coupling by setting $H=(\sigma-\frac14\log t)/r_0^2$. Then

$$
H_x=t\langle U_t,U_x\rangle,\qquad H_t=\frac t2(|U_t|^2+|U_x|^2).
$$

For radial and angular momenta $p,\ell$ the corresponding centered lattice period is
$$
M=\sum_i(p_i D u_i+\ell_i D\phi_i),\quad D f_i=(f_{i+1}-f_{i-1})/2.
$$
The cell width is included in this difference. If these terms give changes of a periodic $H$, their sum must be zero. Adding a periodic spatial difference to the density leaves this obstruction intact.

Use 64 sites, $h=1/64$, $u=0.15$, $p=6$, $\ell=0$ and $b=1$. Take three successive link increments $a,2a,-3a$ starting at link 1, with $a=h$, zero elsewhere. This is a compact continuation of the first allowed turn in [R72](../../R72/Cone/README.md). It has zero twist. The second and third turns cannot affect the first arrival. With $s=S_q(u)$, $B=z/(2h)$ and increments $a_i$, the first kick gives
$$
\ell_i'=Bs^2(\sin a_i-\sin a_{i-1}),\qquad
M'=\frac{Bs^2}{2}\sum_i(a_i\sin a_{i+1}-a_{i+1}\sin a_i)
=2Bs^2a\sin(2a)(1-\cos a)>0 .
$$

The sum of the angular momenta is still zero. This is a separate charge. The [interval calculation](check.py) performs the remaining three shears of that tick and checks the chart and action limits. On the whole R72 band $1\le z\le1+2^{-136}$ and for each of the four targets,

```math
1.1\cdot 10^{-7}<M_{\rm after\ drift}<1.2\cdot 10^{-7}.
```

The symmetric control $a,-a$ has zero period by reflection. The failure concerns the classical center dynamics at the stated tick boundaries. It rules out a periodic gravitational lift with this source, independently of the proposed time flux. Other momentum definitions, compensating fields and quantum constraints require their own tests.

**Changing the linear difference cannot cure the split on general data.** Let $D$ be any nonzero skew matrix annihilating constants. Start with constant $u,\phi$, choose a nearly uniform $p$ with $`(Dp)_j\ne0`$, and give only site $j$ a small nonzero angular momentum $l$. The kick vanishes. In the angular shear write $w=u+rp/2$ and $`g=S'_q/S_q^3`$. The final radial half drift contributes zero by skew symmetry. The angular term vanishes since only $\phi_j$ changed and $D_{jj}=0$. The full period becomes

```math
M_{\rm new}=r^2 l^2 g(w_j)(Dp)_j/2 .
```

Indeed $p^TDw=0$ and the radial momentum change at $j$ is $r l^2 g(w_j)$. One can keep every action below clipping with $g(w_j)\ne0$. This last argument uses data beyond the R72 launch family.

## 2. Let the internal symmetries determine a different rule

Take $z=1$. Embed the chart as

```math
Q=(S_q(u)\cos\phi,S_q(u)\sin\phi,S'_q(u)).
```

For $q\ne0$ use the ambient product with weights $(1,1,1/q)$, so $Q^2=1/q$. Take the upper sheet for $q<0$. For $q=0$ use weights $(1,1,0)$ and the affine plane $Q_3=1$. The induced metric is the given $du^2+S_q^2d\phi^2$. Write $d^2(X,Y)=(X-Y)^2$ for **squared chord**, nonnegative in each case. On the upper hyperboloid the spatial gradient of $Q_3/\sqrt{-q}$ has norm below one, so every distinct chord is spacelike.

**Control for coordinate effects.** Apply this embedding to the original R72 solution itself. Replace the polar period by
$
M_{\rm emb}=\sum_i P_i\cdot D Q_i,\qquad
P_i=p_i\,\partial_u Q_i+\frac{\ell_i}{S_q(u_i)^2}\partial_\phi Q_i .
$
After the first kick this period still vanishes. Indeed the radial terms telescope as first and second powers of $1-\cos a_i$, and the angular terms as squares of $\sin a_i$. After the original drift, however, the three-link launch gives $`2.3\cdot10^{-8}<M_{\rm emb}<3.3\cdot10^{-8}`$ on the whole band. Changing to chord comparisons alone postpones the first failure.

On a cell denote the earlier field by $S$, its two descendants by $L,R$ and their common descendant by $N$. Put $T_\pm=(t\pm h/2)/h$ for the two steps around the middle row. On an oriented edge $X\to Y$ assign the three components of the antisymmetric product $T X\wedge Y/2$ with $T$ the corresponding midpoint factor. These approximate the target rotation currents, including boosts in hyperbolic signature. In the affine plane two components describe translations. Their common scale is conventional.

**Assume all three currents balance locally.** Incoming and outgoing sums give
$$
T_-(S\wedge L+S\wedge R)=T_+(L\wedge N+R\wedge N).
$$
Equivalently $(L+R)\wedge (T_+N+T_-S)=0$. Whenever $L+R\ne0$, this holds exactly when
$$
\boxed{T_+N+T_-S=a(L+R)}
$$
for one scalar $a$. To see necessity, choose any nonzero coordinate of $L+R$ and use its wedge components to fix the ratio in every coordinate. In the plane $a=(T_++T_-)/2$. On the quadrics the target equation and a choice of branch are still needed. The balance of only the first two coordinates' angular current would be insufficient. Summing the local laws across a periodic staggered row conserves the sum over all its outgoing diagonal edges.

The gravity increment on each diagonal is $T d^2(X,Y)/2$. This tends to $h(H_t\pm H_x)$ to leading order on smooth data. Expanding the left path minus the right gives twice that difference as
$$
T_-[d^2(S,L)-d^2(S,R)]+T_+[d^2(N,L)-d^2(N,R)]
=(2a-T_--T_+)(R^2-L^2)=0 .
$$
For the quadrics the norms agree. In the plane the coefficient vanishes. Thus **local balance of these internal currents implies gravitational path independence** once the chord law is supplied. The reverse need not hold. For example $L=R$ makes the gravity test automatic.

**Can we keep the original R72 update with these same edge laws?** On the diamond from site zero at tick 0 to site zero at tick 2, use the original split dynamics at $z=1$. For the launch in section 1 and also its symmetric control the left path minus the right is below $-1.6\cdot10^{-6}$ in $H$ units. The incoming minus outgoing angular current exceeds $0.00036$ for all four targets. The first quiet tick and this arrival depend only on sites $-2$ through 2, so changes elsewhere cannot fix the disagreement. The symmetric control shows why merely checking the global period can miss a local inconsistency.

If the initial zigzag has consistent periodic lengths, each next row inherits them. In the [calculation](results.txt), use $i+n$ even, all $u=0.15,\phi=0,H=0$ at $n=0$. On row 1 set $u=0.15+6/(64+1/2)$ and turn only site 15 by $h$. Its two possible incoming lengths agree since the entire first row was constant. Through tick 16 the largest local and summed current defects and the largest disagreement of the two paths are each below $10^{-45}$ in ball arithmetic for every target. The exact reason for equality is the cell identity.

## 3. Return to full rows and the R72 initial positions

Here is a second implementation that starts from the same compact initial positions and tangent velocities as section 1. It replaces both the R72 potential and the split drift. All sites advance, with the two parities defining separate diamond lattices after the start.

At row $n$ let $Q_i$ be the field, $P_i$ the arriving chord velocity, $A_i=(Q_{i-1}+Q_{i+1})/2$, $r=1/T_+$ and $B=t/h$ except for $B=1/(2h)$ at tick zero. Start with $P_i=6\partial_uQ_i$. Compute
$$
Y_i=Q_i+r[P_i+2B(A_i-Q_i)],\quad
Q_i'=Y_i+\mu_i A_i,\qquad P_i'=(Q_i'-Q_i)/r .
$$

Set $\mu=0$ for the plane. Otherwise write $d=qA^2,\ \beta=qA\cdot Y,\ e=qY^2-1,\ \mathcal D=\beta^2-de$. In the tested region $d,\beta,\mathcal D>0$. Take
$$
\mu=-e/(\beta+\sqrt{\mathcal D}).
$$
This solves $e+2\beta\mu+d\mu^2=0$ and $qA\cdot Q'=\sqrt{\mathcal D}$, uniquely selecting this orientation. The code also checks the hyperbolic sheet. At $n\ge1$, substituting $P_i=T_-(Q_i-Q_i^{\rm old})$ eliminates $Q_i$ because $T_-+T_+=2B$. This leaves the cell equation of section 2 with $a=B+T_+\mu_i/2$. Its smooth tangent expansion gives $t(\nabla_t U_t-\nabla_x U_x)+U_t=0$ at leading order. Indeed before tangential projection the difference of the weighted time sum and the spatial sum with $a=t/h$ is $h(tQ_{tt}+Q_t-tQ_{xx})+O(h^3)$, and the smooth branch adjusts $a$ by $O(h)$ in a direction parallel to $Q+O(h^2)$. This is a consistency check, without a convergence claim.

### Two local constraints on the full rows

Define $\Delta_i=Q_{i+1}-Q_i$, $D Q_i=(Q_{i+1}-Q_{i-1})/2$ and $F_i=\Delta_i^2-\Delta_{i-1}^2$. Store $H_i$ on edge $(i,i+1)$ and require
$$
H_i-H_{i-1}=m_i=P_i\cdot DQ_i+c_n F_i,\quad
c_0=-1/8,\quad c_n=T_-/4\ \ (n\ge1).
$$
For constant radius and radial speed $v=6$ the initial choice
$$
H_i=-\left(\frac{vS_q'(u)}{4S_q(u)}+\frac18\right)\Delta_i^2
$$
satisfies the equation by direct substitution. This local initial correction is part of the new discretization. It vanishes on every quiet link.

Update $H_i'=H_i+E_i$ with
$$
E_i=\frac{d^2(Q_i',Q_{i+1})+d^2(Q_i,Q_{i+1}')}{4r}\ge0 .
$$
This is the **average of the two diagonal costs**, accounting for the factor of four. The following identities give exact propagation.

1. $P_i'\cdot DQ_i=P_i\cdot DQ_i+B F_i/2$. The projection term vanishes since $A_i\cdot DQ_i=0$ on the quadrics.
2. Expand $m_i'=P_i'\cdot DQ_i'+F_i'/(4r)$. It equals $[d^2(Q_i,Q_{i+1}')-d^2(Q_i,Q_{i-1}')]/(4r)$.
3. Subtract $E_i-E_{i-1}$. The remaining two squares expand to $P_i'\cdot DQ_i-F_i/(4r)$.

Because $B/2-1/(4r)=c_n$ even on the initial half step, it follows that $m_i'-m_i=E_i-E_{i-1}$. The momentum equation propagates with the positive time equation and the total period stays zero. This proves compatibility of both discrete first-order constraints. It does not assert conservation of the total matter energy in the expanding geometry.

### What still fails

On the full rows one might measure the angular charge by $`\sum_i(Q_i\wedge P_i)_{12}`$. It starts at zero. The radial force and the symmetric nearest-neighbour force contribute zero to its change after summing, but the projection contributes

```math
\sum_i\frac{\mu_i-\mu_{i+1}}{2r}(Q_i\wedge Q_{i+1})_{12}.
```

This can be nonzero. The [replay](results.txt) finds a magnitude above $10^{-6}$ for each curved target. The diagonal current in section 2 compares different edges. Its conservation begins after the two starting rows are supplied. No action principle, symplectic structure or quantum realization follows just from that conservation law.

## 4. Reproduction and scope

Run **python check.py** with python-flint installed. The 288-bit checks use two profiles, $h,-h$ and $h,2h,-3h$, beginning at each $b=1,\ldots,15$ for all four targets, nominal $v=6$. All 120 repaired runs reach tick 16. The curved projection discriminants exceed 0.99, each $E_i$ exceeds 0.225 and the maximum absolute local constraint and summed period residuals are below $10^{-36}$. The transverse component at site zero stays quiet through tick $b$ and becomes positive at $b+1$. Printed values are rounded diagnostics. Assertions use the balls. The staggered test uses a separate initialization and tracks all three current components.

The [22 Lean statements](Audit.lean) check the period argument, kick algebra, scalar components of momentum transport, root selection, wedge equivalence and path identities. The embeddings, summation over the lattice, initial states and continuum interpretation are written arguments. The [old quantum instrument](../../R72/Cone/Quantum.md) uses different gates and an averaged constraint. A quantum dynamics carrying these local currents, gravitational lengths and physical memories together remains open.

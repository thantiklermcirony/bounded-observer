# R371 · What an interior source requires from a finite network

[Lean proof](Capacity.lean) · [Axiom report](Capacity-log.txt)

Give every edge a reference direction, positive conductance $c_e$ and an arbitrary signed current $J_e$. Write $g_e u=u_{\rm tail}-u_{\rm head}$ and count divergence as outgoing minus incoming. Multiple edges and loops are allowed. Each edge is listed once. The tested interior $A$ contains the source $o$. A test $u$ is nonnegative, has $u(o)=1$ and vanishes off $A$. There is no restriction on the exterior divergence.

Finite summation by parts gives $`\sum_e(g_e u)J_e=\sum_v u_v\mathrm{div}\,J_v`$. If $m\ge0$ and the divergence on $A$ is at least $m\mathbf1_o$ plus any nonnegative cost, Cauchy–Schwarz gives

$$
m^2\le\left(\sum_e J_e^2/c_e\right)\left(\sum_e c_e(g_e u)^2\right).
$$

The theorem `resistance_capacity` also takes the infimum of the second factor over all tests. This infimum defines the finite Dirichlet capacity used here. The statement still holds when the current energy is zero.

## A stronger bound from a specific cost rule

Charge $J_e^2/(2c_e)$ to **each** endpoint and require the divergence on $A$ to cover these costs in addition to the source. A loop contributes twice at its only endpoint. Completing the square on each edge proves

$$
m\le \sum_e\frac{c_e(g_e u)^2}{2(u_{\rm tail}+u_{\rm head})}
\le\sum_e c_e(g_e\sqrt u)^2 .
$$

An edge with two zero endpoints contributes zero. The proof treats that case explicitly. Taking the infimum of the middle expression gives a sharper bound. Testing with squares shows that this infimum is at most the Dirichlet capacity.

This is a conditional obstruction to screening. If the required capacity is too small, currents satisfying the specified local rule cannot hide the source. The half-cost rule is an additional hypothesis. The total energy minimum in R365 alone does not supply it. The proof assumes no spatial dimension or infinite network.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Capacity.lean` in the pinned environment.

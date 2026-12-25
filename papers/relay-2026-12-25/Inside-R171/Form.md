# Reconstructing the surviving law from the device

**R171 · A local normal form** · [Exchange](Exchange.md) · [Exact examples](transfer.py) · [Results](transfer.txt) · [Prior classification](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Together.md)

A surprise in the exchange argument is that the controlled operation itself identifies the nonlinear coefficients. The vacuum response of the gate is fixed. We need only its next two orders for the comparison below. The transfer is assumed to act pointwise on canonical field variables. These are classical statements.

## 1. From a local wave result to a local energy formula

Use the assumptions of [Exchange](Exchange.md) about the single-copy matter energy $H$. In a neighborhood the active Hessian is independent of the active entries, $A^2=I$ and $G(x)=Ax$ there at fixed passive data. Hence each active restriction of $H$ consists of a constant plus a homogeneous quadratic. All arguments can be confined to a small box around vacuum. Work after one fixed vacuum normalization $H''(0)=I$. This is the positive normalization for which the spatial momentum polynomials have the stated form.

In three spatial dimensions partition the variables into $(q,k_1,V_2)$, $(k_2,V_3)$ and $(k_3,V_1)$. Each group is contained in one active slice. Quadratic interpolation in each group gives a polynomial of degree at most six. For each monomial let $a,b_i,d_i$ count its scalar momentum, scalar gradient and gauge variables, with $d=\sum d_i$. Counting active entries gives

```math
 a+b_i+d-d_i\in\{0,2\}\quad\text{for each }i.
```

For $a=2$ nothing else fits. For $a=1$, $2d+\sum b_i=3$. Rotations then allow only $q_A k_i^B R_{AB}^T V_i$ and $q_A$ times a scalar triple product. Comparing $q^2 V$ terms in flux makes $R_{AB}$ skew in the two scalar labels. Define the following quantities with the gauge matrix $J$ of [Exchange](Exchange.md).

$$
 L_{AB}=J R_{AB},\quad
 \Omega_i=\tfrac12\epsilon_{ijk} L_{AB} k_j^A k_k^B,\quad
 b_A=\tfrac1{3!}\mathcal B_{ABCD}\epsilon_{ijk}k_i^B k_j^C k_k^D.
$$

For brevity write $`(RkV)_A=k_i^B R_{AB}^TV_i`$ and $C=Rk\Omega$. For a fully alternating four-form $\mathcal B$ introduce

$$
 W(q,k,V)=(q+RkV+\tfrac12 C+b,\ k,\ V+\Omega).
$$

The flow $\dot V=\Omega,\ \dot q=RkV+b$ with fixed $k$ gives this map at time one. The gauge contribution to $\dot j_i$ is $k_i^A k_j^B V_j^T J L_{AB}$, cancelling the scalar contribution since $J L=-R$. Also $k_i^A b_A=0$ by alternation. The map preserves momentum, is triangular and acts linearly on active variables at fixed passive values. It therefore preserves the flux identity under composition, as in [the earlier calculation](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Together.md).

First compose the energy with the inverse shear with $b=0$. After completing the square in $q$, only a triple product can remain as a coefficient of $q$. The $q^2$ terms in flux now force its derivative in $k_i^B$ to be skew in $A,B$. Alternation of its three gradient entries gives full four-label alternation, so the residual is exactly $b$. Remove it too. The resulting energy is $|q|^2/2+U(k,V)$. Comparing the linear $q$ term in flux gives $U_{k_i}=k_i$. The pure gauge polynomial that remains has degree at most three by the counts.

**Local issue.** R170 could use positivity at arbitrarily large passive loads to rule out a gauge cubic. Here there is a simpler local argument. After the shifts restrict to the pure gauge energy $|V|^2/2+C_3(V)$. Along each active plane the Hessian is $P=I+D$ with $D$ linear in the passive entries. The equation $PKP=K$ holds on an open set. Comparing linear and quadratic parts gives $DK=-KD$ and $DKD=0$. Hence $D^2=0$. Since $D$ is symmetric it is zero. Each pair of vector entries is transverse to at least one common coordinate axis, so the cubic Hessian vanishes. This argument also covers a pure gauge theory. We have derived

$$
 H=H(0)+\tfrac12|W(q,k,V)|^2 .
$$

There is a useful simplification of the older all-load proof here. The gauge cubic needs no positivity beyond the initial normalization once the exact active quadratic property has been established.

## 2. Only one compatible transfer for these small signals

Consider the local homogeneous result of [Exchange](Exchange.md) with exact pointwise energy equality. Apply $W$ to each copy and conjugate $T$ into these new coordinates,

$$
 U=W^{\times3}\circ T\circ(W^{-1})^{\times3}.
$$

The entries of $T$ are polynomial in a neighborhood. Indeed, the affine property on the three groups used above allows successive linear interpolation. The inverse of $W$ is the reverse flow, also polynomial. Hence $U$ is polynomial. Energy equality yields $|U(z)|^2=|z|^2$ on an open set. A highest-degree part of degree greater than one would have identically zero squared norm by comparison of top coefficients. Therefore $U$ is linear and its derivative at zero is $M\otimes I$. This proves

$$
 \boxed{T=(W^{-1})^{\times3}\circ(M\otimes I)\circ W^{\times3}.}
$$

Conversely this expression is an involution. It preserves summed momentum, the active bracket, and the sum of the indicated energies. Thus it is a consistent kinematic model. The [packet version](Packets.md) need not give pointwise energy equality for a general transfer. The uniqueness claim uses that equality.

## 3. Two direct readings

For input $(x,0,0)$ and any output with coefficient $a=M_{i1}$ the map predicts

$$
 k_{\rm out}=ak,\qquad V_{\rm out}=aV+a(1-a)\Omega,
$$

$$
 q_{\rm out}=aq+a(1-a)RkV+\tfrac12a(1-a)^2 C+a(1-a^2)b.
$$

Use an output with $a=2/3$. At $q=V=0$ turn on two scalar gradients along two coordinate axes. The excess vector output divided by $2/9$ reads the corresponding $L$ times the gradient product. Then use three gradients on three axes. Subtract the known $C$ term. Dividing the residual by $10/27$ reads $b$. These two input types are at rest. They determine all $L$ and $\mathcal B$ entries by varying the labels. They identify the coefficients **conditional on** the law, without validating its universal premises.

## 4. Does the apparatus preserve bare charges?

The dressed linear totals are conserved. The sum of raw $k$ is conserved and so is the sum of raw $V$ since $\Omega$ is a quadratic expression preserved in the sum by port orthogonality. For the raw scalar momenta, the inverse shear gives a leftover cubic sum of $C/2-b$. Indeed the mixed product $RkV'$ of dressed entries is conserved in the sum. Testing a single loaded port multiplies this cubic by $5/9$. Thus exact raw $q$ conservation for all inputs is equivalent to $C/2=b$ as polynomials.

The fully alternating part of $C$ is zero. Its coefficient contains $L_{AB}^T J L_{CD}$, skew under interchanging pairs whereas full alternation is even under that interchange. So raw conservation requires $b=0$ and $C=0$ separately. A nonzero four-form needs another account if bare scalar total is a physical charge. This is why the three-copy controller for free signals cannot simply be asserted to handle arbitrary matter. [Exact tests](transfer.txt) include both outcomes.

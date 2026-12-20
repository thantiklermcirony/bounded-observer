# What changes if a carrier can hand over a charge?

[Guide](What-the-Split-Reveals.pdf) · [Neutral comparison](FourWays.md) · [Timed motion](Inertial.md) · [Lean](RouteLaw.lean) · [Checks](ChargeRoutes.py) · [Output](ChargeRoutes.txt)

If every local exchange balances, what can the leading phase depend on? Allow a second conserved quantity which can change hands even when a carrier's path and transport label stay fixed. The answer includes two familiar couplings, with different size dependence.

**[P] Within the specified class, the absence of a term linear in apparatus size for every closed comparison is equivalent to**

$$
 \boxed{ L(X,u,c)=\tfrac12 h_X(u,u)+A_X(u,c) .} \tag{1}
$$

Here $h$ is symmetric and additive in both transport arguments. The second term is additive separately in transport $u$ and charge $c$. With real labels and regularity these are a symmetric covariant tensor and one covector per independent charge coordinate. The test needs only three families of exchanges. It applies to the local contribution to phase. It does not specify the action for the fields.

## 1. The admissible operations are essential

Use the paths of [FourWays](FourWays.md). A leg labelled $(u,c)$ has displacement $du$ and carries both a vector $u$ and an additive internal amount $c$. It accumulates phase at rate $L(X,u,c)$ per unit parameter. Simultaneous legs contribute by addition. At each event the vector and internal totals must balance separately. The phases at a switch must be common or calibrated out. The fields, labels and terminal records are compared to first order about a fixed preparation. For a finite network shrink every displacement by the same factor $d$ while keeping labels fixed.

Assume that the internal charge can be transferred independently of the vector carried, using the following three families. Internal labels form a commutative monoid with zero. Signed integers are one example. We do not impose a geometry on this label set. At a single event abbreviate $L(X,u,c)$ by $f(u,c)$.

1. **Neutral routes.** Use [the two diagonal paths against the four sides](FourWays.md) with every charge zero. The coefficient of $d$ vanishes if and only if $f(u,0)=h(u,u)/2$ by the neutral theorem.
2. **Two carriers travelling together.** Two distinguishable legs have the same start, end and vector $u$. Compare $(c,c')$ to $(c+c',0)$, recombining to a common output. The coefficient of $d$ vanishes precisely if
   $f(u,c)+f(u,c')=f(u,c+c')+f(u,0)$.
   Thus the excess $A(u,c)=f(u,c)-f(u,0)$ adds in its second slot.
3. **Charge around a triangle.** In both histories send a direct carrier $u+v$ and two consecutive carriers $u,v$. The first goes from O straight to D. The others go from O to B and B to D. The internal mark takes either the direct or the broken path. At B a common input with vector $v$ departs along $v$ and the carrier $u$ continues along $u$ as a common output. In one history they transfer the mark there. In the other both are neutral at B. Thus the apparent turn costs no missing impulse. The phase difference divided by $d$ tends to $A(u,c)+A(v,c)-A(u+v,c)$. Setting it to zero forces addition in the first slot.

These statements use all permitted labels, including the ability to change charge without changing the energy carried. A device whose rest energy is determined by its charge may forbid some of these particular swaps. A separate reservoir that compensates the energy needs its own complete history.

Conversely take (1) and any fixed finite comparison. Signed occupancies $n_e$ include the orientation of the subtraction and edge parameter lengths are $d l_e$. Multiply each vertex balance by its position, sum over the vertices and divide by $d$. The two identities are

```math
 \sum n_e l_e\,u_e\otimes u_e=0,\qquad
 \sum n_e l_e\,u_e\otimes c_e=0 . \tag{2}
```

For this converse use real vector labels and continuous extensions, or integer labels and integer subdivisions in their additive coordinates. For instance a real-linear functional on the transport cone extends by differences, and an integer charge can be used directly. In the real case take the charge space to be a real vector space with locally bounded dependence. No tensor product of arbitrary monoids is needed. Contract (2) with the frozen forms in (1) to remove the entire first-order coefficient. The proof is indifferent to any field equation. [RouteLaw.charged_form](RouteLaw.lean) checks the selection of the two additive parts using the three families, on the abstract positive semigroup with internal monoid.

## 2. A comparison fixed by a two-form

For one signed charge unit write $A(u,c)=c A_i u^i$ in a coordinate chart, with $A_i$ continuously differentiable. The common carrier paths make the neutral effects cancel exactly from the triangle. Its broken-minus-direct phase is a line integral around that triangle. With $X=O+d(su+tv)$ and $0\le t\le s\le1$, integrating the two coordinate derivatives gives

```math
 \Phi_c=c d^2\int_0^1 ds\int_0^s dt\,
         \mathcal F_X(u,v),\qquad
 \mathcal F_{ij}=\partial_i A_j-\partial_j A_i . \tag{3}
```

The minus sign is a subtraction of two forward histories. No charge is physically transported backwards in time. Replacing $A$ by $A+d\chi$ only changes endpoint terms. Charge conservation cancels them. Conversely on a convex patch if all the small triangle phases vanish, (3) first gives zero $\mathcal F$ on the open cone and then on all directions by bilinearity. Integration from a fixed point gives $A=d\chi$. The same argument applies to each generator of a free charge lattice. The exterior identity $d\mathcal F=0$ follows by commuting derivatives for smooth $A$. No sourced field equation has been derived.

Together with [the neutral kernel](FourWays.md), this classifies which **local rates** have zero phase in all these comparisons on a convex domain, with the stated access, smoothness and real or free integer charge. They are the symmetric derivative in the neutral term and a gradient for each charge. The fact that only a bounded set of comparisons is available to an actual observer is an additional limitation.

## 3. Where ordinary mechanics can enter

Suppose independently that the total free motion is governed by the regular action

$$
 \int\left[\tfrac12 g_{ij}\dot X^i\dot X^j+c A_i\dot X^i\right] ds
$$

with constant charge on a leg. This adds dynamics and a nonsingular clock tensor. Equation (1) for a variation alone does not imply that action. The Euler equation is

```math
 g_{ij}(\ddot X^j+\Gamma^j_{kl}\dot X^k\dot X^l)
       =c\,\mathcal F_{ij}\dot X^j .
```

Differentiate $g_{ij}\dot X^j+c A_i$ and subtract the position derivative of the integrand. The antisymmetry of $\mathcal F$ preserves the squared speed in this parametrization. At an unforced vertex the $c A_i$ terms in the canonical momenta cancel by charge balance. With the same invertible $g$ for every leg, the remaining condition is precisely additive tangent balance. This is a consistency check between the two assumptions, not an independent derivation of universality. [Inertial](Inertial.md) asks which observations constrain such a common clock tensor.

## 4. Three leading powers and three possible mistakes

| What is compared | Leading order for smooth fields | What can mimic or remove it |
|---|---|---|
| General uncalibrated local phase | $d$ times a possible nonzero frozen difference | A device phase or unavailable transfer can spoil the proposed test |
| Charge on a triangle | $c d^2 \mathcal F_O(u,v)/2$ | Zero field projection or neutral carriers |
| Neutral four-direction experiment | $d^3 R_O(p,q,p,q)/6$ | Zero curvature projection or a change of reference |

These are expansions for fixed labels and path shapes, with higher orders understood. No effect is guaranteed nonzero. If the apparatus cannot shrink at fixed labels, size dependence alone cannot identify a power. For a finite comparison, bound the variation of each integrand on its patch in addition to readout and control errors.

**Two explicit losses.** If the paired transfer is absent, $c^2 a(u)$ for any additive covector $a$ passes the single-charge triangle test for each fixed charge, but the coincident comparison with unit charges yields $-2a(u)$. If the triangle is absent, $`c\,u_1^2/u_0`$ on $u_0>0$ passes the neutral and paired tests. At $u=(1,-1),v=(1,1)$ it gives triangle defect two for unit charge. These examples respect the additive labels, while assigning different rates to their transport.

[ChargeRoutes.py](ChargeRoutes.py) checks both vertex balances, the triangle moments, coefficients and two losses exactly. The result assumes independent charge transfer. It supplies no particle spectrum, charge quantization, noncommuting gauge group, quantum preparation, measured electromagnetism or equation governing the fields.

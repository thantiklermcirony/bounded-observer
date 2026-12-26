# How much energy and time does amplification cost?

[Guide](README.md) · [Pulse trains](Exchange.md) · [Two-way records](Record.md) · [Formal inequalities](Cost.lean)

**Result.** In three space dimensions, a cap on total energy alone still allows arbitrarily large gain in the receiver's free energy. Bounding the product of energy and duration gives a uniform upper bound, including when the two fields have different cones. Conversely, allowing arbitrary drives can give unlimited gain even with identical cones. The geometry test depends on the particular drive and the order of quantifiers.

## 1 · A bound for the full nonlinear dynamics

Use the two real fields of [Pulse](Pulse.md) on a lab slice $\mathbb R^3$ with fixed coordinate volume and compact smooth Cauchy data. Define the free energy of either field by

```math
 F_Z=\tfrac12\int [(\partial_t Z)^2+B_Z(\nabla Z,\nabla Z)]\,d^3x .
```

Here $B_Z$ is the positive spatial coefficient from [Alignment](Alignment.md). Put $F=F_Y$ and $E=F_X+F_Y+(\lambda/2)\int X^2Y^2$. The mixed space-time terms in each equation give integrals of spatial derivatives of squared velocities. Thus $E$ is constant and

```math
 F'=-\lambda\int X^2Y\,\partial_tY,\qquad
 |F'|\le\lambda\|X\|_6^2\|Y\|_6\|\partial_tY\|_2 .
```

Choose any convenient spatial coordinate norm for estimation. Let both $B_Z\ge b I$ for some $b>0$ in these coordinates. This number and the energy convention must be kept fixed across the comparison. The norm does not set either field's propagation law.

Here is an elementary bound with an explicit loose constant. For compactly supported $w$ put $`A_i=\int|\partial_i w|\,dx_i`$, a function of the other two variables. By integration on each coordinate line, $|w|^{3/2}\le(A_1 A_2 A_3)^{1/2}$. Integrate in the first variable using Cauchy–Schwarz on $\sqrt{A_2 A_3}$, then use Cauchy–Schwarz in the remaining two variables against $\sqrt{A_1}$. The resulting bound is $`\int |w|^{3/2}\le\prod_i\|\partial_i w\|_1^{1/2}`$. Take $w=Z^4$. Each factor before taking square roots obeys $`\|\partial_i w\|_1\le4\|Z\|_6^3\|\nabla Z\|_2`$. Consequently

```math
 \|Z\|_6\le4\|\nabla Z\|_2\le4\sqrt{2F_Z/b}.
```

This argument uses decay at infinity. On a torus a nonzero spatial constant already defeats that inequality. The planar numerical example of [Exchange](Exchange.md) is a different boundary problem.

The resulting bound, with $K=256\lambda E/(b\sqrt b)$, is

$$
 |F'|\le KF,\qquad F(T)\le e^{KT} F(0).
$$

A gain $G\ge1$ relative to a positive initial free energy requires

$$
 \boxed{b\sqrt b\log G\le256\lambda ET.}
$$

[Lean](Cost.lean) checks these last inferences given the norm inequalities. The constant can be improved on paper. Use $F_X\le E-F$ and $`\|\nabla Y\|_2\|\partial_tY\|_2\le F/\sqrt b`$ to get $|F'|\le128\lambda (E-F)F/(b\sqrt b)$. Neither constant is claimed optimal.

These finite-time estimates extend from smooth compact solutions by the energy norm. For the existence argument, the cubic maps from triples of $H^1$ functions to $L^2$ are locally Lipschitz by the same product bound. Free propagation is isometric in the free energy norm and the field's $L^2$ norm grows at most by the integral of the velocity norm. The Duhamel map is contractive for a sufficiently short interval on bounded $H^1\times L^2$ balls. The conserved energy and the velocity estimate bound those norms on each finite interval, allowing iteration. Smooth solutions can also be continued by differentiating the equation. At first spatial derivative order, two factors in $L^6$ times the differentiated field in $L^6$ give a linear bound in its energy norm. At higher orders the same top term occurs, with all other products bounded from earlier orders.

## 2 · Why energy alone does not suffice

For unequal fronts, select the faster order. Fix a requested energy gain $G$. Choose a finite train from [Exchange §3](Exchange.md) whose linear packet gain exceeds $4G$. Smooth compact truncation and finite propagation as in §2 there preserve a gain above $2G$ for a sufficiently good approximation. For this fixed finite experiment the full nonlinear receiver divided by the initial amplitude tends to the linear solution in the free energy norm. Thus a sufficiently small nonzero input gives an actual free energy ratio above $G$. The input amplitude and spatial cutoff can depend on the requested gain.

Now dilate both full solutions by

$$
 Z_L(t,x)=L^{-1} Z(t/L,x/L).
$$

Every term in the equations scales by $L^{-3}$. In three spatial dimensions all three energies scale by $L^{-1}$, whereas the duration and length scale by $L$. The gain and $ET$ are unchanged. Choose $L$ large enough to meet any positive energy cap. This changes the physical wavelengths, pulse spacing and extent. The resulting detected energy can be arbitrarily small. A minimum resolvable input would give the additional trivial ceiling $E/F(0)$.

## 3 · Why restricting the drive matters

Even with both speeds equal to one, choose $X(0)=0$ and $\partial_t X(0)=a>0$ on a ball of radius $3R$, smoothly cut off beyond. Take $Y(0)=\epsilon\chi(x/R)$, $\partial_t Y(0)=0$ with a smooth cutoff equal to one on the unit ball and zero outside radius two. Initial interaction energy vanishes. Initial $F$ is $`\epsilon^2 R\|\nabla\chi\|_2^2/2`$.

In the ball of radius $R-t$ the solution is exactly spatially homogeneous by finite propagation. There $X(t)=at+O(t^3)$ and $\partial_tY(t)=-\lambda a^2\epsilon t^3/3+O(t^5)$ for fixed nonzero $\epsilon$. Choose a small fixed positive time at which this velocity is nonzero. Final $F$ is at least a positive constant times $(R-t)^3$. The gain is unbounded as $R$ grows. The dilation above applies here too. This is a freely prepared broad field with nonzero velocity, outside the single travelling profile class. It refutes a proposed test based on *all* compact drives.

## 4 · A bit that survives bounded disturbances

Let $U(t)$ be free $Y$ evolution in the norm $`\|S\|=\sqrt{2F_Y}`$ of its Cauchy data. Duhamel's formula uses the source $-\lambda X^2Y$. Its $L^2$ norm is at most $`(K/2)\|S(t)\|`$ by the estimates above. Consequently, for $0\le t\le T$,

```math
 \|S(t)-U(t)S(0)\|\le (e^{Kt/2}-1)\|S(0)\|.
```

Choose a smooth compactly supported velocity template $\chi$ of unit $L^2$ norm and $W=(0,\chi)$. Dilate the template to $\chi_L(x)=L^{-3/2}\chi(x/L)$. With $W_L=(0,\chi_L)$ the free correlation $\langle W_L,U(t)W_L\rangle$ equals $\langle W,U(t/L)W\rangle$ by free wave scaling. For any finite $T$, strong continuity gives a finite $L$ with correlation at least $9/10$ for the entire interval.

Encode a sign as $\pm A W_L$ with preparation error at most $A/10$ in norm. Read $\int\chi_L\partial_tY$ with absolute error at most $A/10$. Suppose the actual total energy satisfies $e^{KT/2}\le3/2$. The score times the correct sign is at least

$$
 0.9A-0.1A-0.5(1.1A)-0.1A=0.15A.
$$

The bounds apply to all smooth compact initial data satisfying the two budgets, including perturbations in the other field. For any prescribed finite duration one can meet them by taking small enough nonzero initial amplitudes. Readout precision scales with the bit amplitude, and the support can grow with the duration. This is a distributed observable with an assumed readout. [The local exchange construction](Record.md) instead puts information about each field into the other field itself.

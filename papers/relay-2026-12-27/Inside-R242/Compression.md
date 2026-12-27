# How much of a signal can belong to the material?

**Daniel John Murray · The Bounded Observer · R242 · Main obstruction and constitutive bound**

[Guide](README.md) · [Lean](Record.lean) · [Stable alternative](Mixture.md) · [Calculations](mixture.py)

Imagine stretching a recording grid. Can it keep every signal calibrated without adjustment while allowing disturbances to travel across the grid at a positive speed, for arbitrarily large stretches and tilts?

**These requirements conflict in the model studied here.** A weaker version has a sharp quantitative answer. If the grid is to remain stable, a measurable part of the signal response must persist as the material is diluted. There is a cost to that persistence. The signal calibration now changes as the grid expands.

## 1 · A general obstruction without a determinant ansatz

Consider a local first-gradient action in three spatial dimensions, with time-reflection symmetry at static fields. In particular an action of spacetime gradient contractions has this property. Assume positive kinetic energy. At a static state the principal symbol is a time kinetic matrix times frequency squared minus the second variation of the static energy in the chosen spatial wave direction. There are no terms mixing space and time derivatives at such a state. A negative direction of the spatial energy therefore gives a negative squared frequency. Nonnegative second variation along every common spatial wave direction is necessary for stability. It implies convexity of the static energy on each such straight segment lying in the domain.

Take orthonormal **physical** axes $e_1,e_2,e_3$ at an event. Their use does not assume global flat space. Hold the second material gradient at $u e_2$, $u>0$, and put a signal of fixed internal polarization along $q e_1$. Write $F(l,q)$ for the static energy with the first material gradient $l e_1$, $l>0$. Let $G(e,s,q)$ be the mean energy with that first gradient $e e_1+s e_3$ and $e e_1-s e_3$, holding everything else fixed.

Assume all these static configurations are available for finite positive rod lengths and all real signal slopes. Suppose the aligned energy has a common finite dilution limit

$$
 \lim_{s\downarrow0}G(0,s,q)=B\quad\hbox{for each fixed }q.
$$

At $e=0,s>0$ the two material gradients are independent. The signal is then orthogonal to both. The usual aligned calibration $a(l^2+u^2)/2+lu V(-q^2 nn^{\mathsf T})$ gives $B=au^2/2$ whenever $V$ is finite at finite spatial slope. We impose **no** direct limit on the energy of signals pointing along a disappearing rod. The aligned calibration is a stronger premise than its infinitesimal version.

### Proof

For $`0<r<1`$ use two spatial convexity tests. Mixing along $e_1$ and then tilting along $e_3$ gives the finite inequality

$$
 F((1-r)l+r e,r y)
 \le (1-r)F(l,0)+r F(e,y)
 \le (1-r)F(l,0)+r G(e,s,y) .
$$

Continuity suffices to pass first to $e=0$ at **fixed** $s>0$. Every configuration in this limiting inequality still has two independent rods. Now let $s$ decrease to zero at fixed $y=q/r$. This bounds $F((1-r)l,q)$ by $(1-r)F(l,0)+r B$. Finally let $r$ decrease to zero. This proves $F(l,q)\le F(l,0)$. Apply it also to $-q$ and use convexity between $q$ and $-q$. Consequently

$$
 \boxed{F(l,q)=F(l,0)\qquad(l>0,\ q\in\mathbb R).}
$$

The signal has zero restoring force along this transverse axis. Strict transverse propagation fails. The axes and the signal polarization here can be chosen anew for each test. The result is stronger than the limit argument in [Tilt §6](Tilt.md) because the only dilution data now concern aligned fields. It neither assumes isotropy of untested interactions nor continuity of the full action at a rank-deficient material state.

The theorem **compression_forces_flat** in [Record.lean](Record.lean) proves the ordered limits and equality from precisely the continuity, tilt, mixing, midpoint and calibration hypotheses. Its finite inequality also identifies an escape route. A maximum admissible tilt, a minimum density or a change of the high-gradient theory can interrupt the argument. It cannot decide the fate of a theory that never permits the stated configurations.

## 2 · A speed bound from weak fields, with extra symmetry

The following independent theorem avoids large signal gradients. Its added assumptions are a simple strain dependence and the availability of arbitrarily unequal positive stretches at each density. Normalize the area of the material cell in the reference state to one. In signature $+---$ set

$$
 M_{ij}=-\partial X_i\cdot\partial X_j,\quad b=\sqrt{\det M},\quad
 C_{ij}=\partial\psi_i\cdot\partial\psi_j,\quad
 J_{ij}=\partial X_i\cdot\partial\psi_j,\quad P=J^{\mathsf T}M^{-1}J .
$$

Take two material labels and two signal fields. Assume

```math
 \mathcal L=-a\,{\rm tr}M/2 + f(b,C,P),\qquad f(b,0,0)=-Tb,\qquad a,T>0.
```

The term outside $f$ supplies shear stiffness. We assume $C^2$ regularity and isotropic **quadratic** signal calibration

```math
 f=-Tb+\tfrac12 h(b)\,{\rm tr}C +\tfrac12 k(b)\,{\rm tr}P+o(\|C\|+\|P\|),
 \quad h(1)=1 .
```

Define $g=h-k$. The spatial signal stiffness transverse to the rods' common normal is $g$, the time kinetic coefficient is $h$, and the squared transverse signal speed is $g/h$. Require $0\le g\le h$ and $h>0$. Use the following specific wave tests.

* For weak purely temporal or purely axial signals perpendicular to the rods, vary the length $l$ of the first rod along its own spatial direction. Require the spatial energy test for this pure rod perturbation. At nonzero time bias we explicitly require this sign test. Inferring it solely from real frequencies could fail when principal terms mix time and space.
* At weak static transverse slopes vary $l$ and $q$ jointly along the first axis. Require the static sign test of §1.
* Use these tests on every compact interval of $b>0$, for sufficiently small signals with an available range uniform as $u$, the second rod length, goes to infinity at fixed $b=lu$. The intervals in $b$ and the size of the signals need not be uniform in each other.

### First, the aligned normalization is affine

At fixed signed contraction $s$ in one signal direction $n$ the energy for the spatial variation of $l$ is $a(l^2+u^2)/2-f(lu,snn^{\mathsf T},0)$. Here we use minus the Lagrangian at fixed signal velocity, even for the time bias. Convexity in $l$ is equivalent to convexity in $b$ for fixed $u$. Subtract the constant and let $u$ increase. The residual quadratic $ab^2/(2u^2)$ tends to zero. Hence $f$ is concave in $b$ at each of the tested biases. At $s=0$ every chord is exact. The difference from a chord is nonnegative at both signs and vanishes at zero. Its derivative there is zero. Thus $h$ preserves every chord. Positivity for all $b>0$ and the reference normalization give

$$
 h(b)=\alpha+(1-\alpha)b,\qquad 0\le\alpha\le1 .
$$

A longitudinal wave in a cell of area $A=1/b$ therefore has kinetic weight

$$
 \boxed{\mu(A)=A h(1/A)=1-\alpha+\alpha A.}
$$

This is a consequence of spatial stability, the assumed dependence on strain and the vacuum law. Choosing the weight proportional to material density at the outset would set $\alpha=0$.

### Second, the transverse stiffness cannot increase with density

At static transverse slope $q$, $C=-q^2nn^{\mathsf T}$ and $P=q^2nn^{\mathsf T}$, independent of the rod lengths. As before, pass to the limit $u\to\infty$ in the simultaneous spatial test along $e_1$. After subtracting the affine vacuum contribution, the function

$$
 D(b,q)=-f(b,-q^2nn^{\mathsf T},q^2nn^{\mathsf T})-Tb
       =\tfrac12 g(b)q^2+o(q^2)
$$

is jointly convex on each tested weak strip. For any $`0<b_1<b_2`$, choose $`0<r<1`$ and $b_3=b_1+(b_2-b_1)/r$. For each fixed $r$ and sufficiently small $q$,

$$
 D(b_2,q)\le (1-r)D(b_1,q/(1-r))+rD(b_3,0)=(1-r)D(b_1,q/(1-r)).
$$

Divide by $q^2/2$ and take the weak-signal limit **before** decreasing $r$. Thus $g(b_2)\le g(b_1)/(1-r)$ and then $g(b_2)\le g(b_1)$. Equivalently apply the joint inequalities to the globally rescaled tangent function $D_2(b,q)=g(b)q^2/2$ by taking the common small-slope limit on each finite segment. The Lean results **density_monotone** and **speed_bound** can be applied to this latter function.

Since $g(b)\le h(b)$ at arbitrarily small positive $b$, the reference reading obeys

$$
 \boxed{\quad 0\le c_\perp^2=g(1)\le\alpha=\frac{d\mu}{dA}\le1 .\quad}
$$

The weaker finite-range inequality $g(1)\le h(b_1)/(1-r)$ already follows whenever the normalized chord test holds up to $b_3$. In a finite-strain apparatus the discarded canonical contribution is not automatically negligible. One must justify the normalized chord approximation or retain the positive $ab^2/(2u^2)$ term in the inequalities.

The [stable construction](Mixture.md) attains equality for **every** $0<\alpha<1$. [A stronger shape test](Return.md) shows that attaining this bound at even one area fixes the weak response globally. Its existence matters. Consistency does not determine one numerical value.

## 3 · The same bound in the quantum test

Take the flat unit-cell zero modes under [the matching assumptions](Production.md) with $H=a+T$ and canonical rod $`r=\sqrt H\,\delta X`$. For one rod and signal polarization write $x=(\partial r)^2$, $y=(\partial\psi)^2$, $w=\partial r\cdot\partial\psi$. The mixed fourth-order term is now

```math
 -\frac{1-\alpha}{4H}\,xy+\frac{1-c_\perp^2}{2H}\,w^2 .
```

The first coefficient changed because $h'(1)=1-\alpha$. For invariant energy squared $s$, write the forward and exchange amplitudes as $1+i\xi s+o(s)$ and $i\sigma s+o(s)$ in the real calibrated basis. The two pairings give

$$
 4H\xi=1-c_\perp^2,\qquad
 8H\sigma=\alpha-c_\perp^2\ge0 .
$$

The earlier calibration gives a **negative** swap coefficient whenever transverse speed is positive, precisely outside this unlimited stability class. In the saturating family there is no leading two-body swap. It does not follow that multiparticle processes vanish. Both the [conversion test](Conversion.md) and [production analysis](Production.md) must be read with their actual calibrations. The gravitational calculation in [Rods](Rods.md) further qualifies when asymptotic rods can be used at all.

[Reproduction guide](Checks.md)

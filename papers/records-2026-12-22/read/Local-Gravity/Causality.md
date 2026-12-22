[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Causality.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the retarded contribution alone be a local quantum clock?

[Guide](README.md) · [Linear response](Linear.md) · [Ramsey measurement](Ramsey.md) · [Quadratic field record](Record.md)

**In general, no.** A retarded integral of a quantum source can have a nonzero commutator at spacelike separated readouts. This happens even for two smooth, finite pulses in flat spacetime. In the first example the complete coupled quantum field is exactly microcausal. We can identify the term that cancels the offending commutator. A second example uses a product of two free quantum fields as the source.

These are counterexamples to a general inference from retarded support to microcausality. The calculation does not test the particular switch functions of the earlier clock experiment.

## 1. Arrange the two pulses

Work in Minkowski space in $3+1$ dimensions with propagation speed one. Use $D=\partial_t^2-\Delta$, and let $R_m$ be the retarded inverse of $D+m^2$. For a free canonical field $B$ of mass $m$ use
$$
 [B(u),B(v)]=i\hbar E_m(u,v)\mathbf1,\qquad E_m=R_m^{\mathsf T}-R_m .
$$
This sign gives $[B(t,\mathbf x),\partial_tB(t,\mathbf y)]=i\hbar\delta^3(\mathbf x-\mathbf y)$. The massless retarded kernel is $\delta(t-r)/(4\pi r)$ for time difference $t$ and spatial distance $r$. For mass one the kernel in the strict future interior is
$$
 R_1(t,r)=-\frac{J_1(\sqrt{\tau})}{4\pi\sqrt{\tau}},\qquad \tau=t^2-r^2>0 .
$$
For a direct check, add $\theta(t)\theta(\tau)F(\tau)$ to the massless kernel, with $F=-J_1(\sqrt\tau)/(4\pi\sqrt\tau)$. The Bessel series gives $4\tau F''+8F'+F=0$ and $4F(0)=-1/(2\pi)$. The cone term $4F(0)\theta(t)\delta(\tau)$ cancels the massless kernel added by the unit mass term. The bounded interior correction has vanishing distributional Cauchy data at the tip because its spatial support has volume of order $t^3$.

Choose nonnegative smooth bumps $g_1,g_2$ for the source gates and $f_X,f_Y$ for the readouts, each strictly positive at its centre. Their supports have time half-width and spatial radius at most $1/40$. In the table only one spatial coordinate is shown. The other two are zero.

| Bump | Centre $(t,x)$ | Role |
|---|---|---|
| $g_1$ | $(1,0)$ | Earlier pulse |
| $g_2$ | $(2,0)$ | Later pulse |
| $f_X$ | $(4,3)$ | Right readout |
| $f_Y$ | $(4,-2)$ | Left readout |

The two readout supports are strictly spacelike separated. Set $g=g_1+g_2$ and $K_i=R_0^{\mathsf T}f_i$. The massless cone from pulse one meets $X$, and the cone from pulse two meets $Y$. The other two centre pairs miss their respective cones by one time unit, far more than the maximum perturbation $1/10$ in time difference minus spatial distance. Consequently
$$
 g K_X=g_1 K_X=:a,\qquad g K_Y=g_2 K_Y=:b .
$$
Both $a,b$ are smooth, nonnegative and compactly supported, with strictly positive spacetime integrals $M_X,M_Y$. Positivity at each pulse centre follows by integrating the corresponding positive readout against the cone there. Here $K_i$ is an advanced kernel only because we have transferred retarded propagation to the test function.

Every $u$ in the first pulse precedes every $v$ in the second by a strictly timelike separation with $0.90\le\tau\le1.1025$. Hence $E_1(u,v)=R_1(v,u)$ and
$$
 E_1(u,v)\le-\frac{0.86}{8\pi}.
 \tag{1}
$$
Indeed the alternating series gives $2J_1(\sqrt\tau)/\sqrt\tau\ge1-\tau/8>0.86$ on this interval.

## 2. A noncommuting response inside an exactly local theory

Use a massless field $A$ as the clock perturbation and a unit-mass field $B$ as the source. At the initial time take independent free fields $A_0,B_0$. Couple the two canonical fields with the nonnegative local potential
$$
 V=\tfrac12(B-\lambda g A)^2 .
$$
The gate is prescribed here. Its energy supply is outside this example. The exact equations with unchanged incoming data are

```math
 \begin{aligned}
 A_\lambda&=A_0+\lambda R_0(g B_\lambda)-\lambda^2 R_0(g^2 A_\lambda),\\
 B_\lambda&=B_0+\lambda R_1(g A_\lambda).
 \end{aligned}
```

The joint wave operator is formally self-adjoint with a smooth symmetric matrix potential. The canonical commutator is $i\hbar$ times its advanced minus retarded propagator. This follows by uniqueness of the Cauchy problem in both variables with the canonical equal-time commutators, or by conservation of the joint symplectic form. Finite propagation gives
$$
 [A_\lambda(f_X),A_\lambda(f_Y)]=0
$$
for every $\lambda$. There is no spatial mode truncation or point source.

Write $A_\lambda=A_0+\lambda A_1+\lambda^2 A_2+\cdots$. The first term driven by the source is $A_1=R_0(gB_0)$. Therefore

```math
 \boxed{\displaystyle
 \frac{[A_1(f_X),A_1(f_Y)]}{i\hbar}
 =\left(\int a(u)E_1(u,v)b(v)\,d^4u\,d^4v\right)\mathbf1
 \ \le\ -\frac{0.86 M_X M_Y}{8\pi}\mathbf1 .}
 \tag{2}
```

The two smears are ordinary linear fields. Their exponentials also fail to commute for sufficiently small nonzero phase parameters by the Weyl relations. This avoids relying on products of unbounded operators to diagnose the failure.

Even subtracting the incoming clock from the **exact** solution gives a nonlocal assignment to the readout regions. Define $C_\lambda=A_\lambda-A_0$ in the common incoming algebra. Its commutator at $X,Y$ starts with $\lambda^2$ times (2), with remainder $O(\lambda^4)$ after dividing by $i\hbar$. On a finite slab the smooth bounded potential permits successive parameter derivatives by the linear wave energy estimate on propagated tests. Equivalently iterate the retarded equations with a bounded remainder. Odd orders in $A_\lambda$ involve only $B_0$, even orders only $A_0$, so the cubic cross terms vanish. In particular the exact sourced difference has nonzero commutator for all sufficiently small nonzero couplings.

### Locate the cancellation

The second-order correction is
$$
 A_2=R_0\big(g R_1(g A_0)\big)-R_0(g^2 A_0).
$$
The direct $g^2$ term makes zero mixed commutator with the other readout's free field. It would require a single pulse point on both backward cones. For the term with two gates, the commutator $[A_0(f_X),A_0(u)]/(i\hbar)=-K_X(u)$ on either pulse. Thus

```math
 \frac{[A_0(f_X),A_2(f_Y)]}{i\hbar}
 =-\int b(v)R_1(v,u)a(u)\,d^4u\,d^4v\;\mathbf1 .
```

This cancels (2) exactly. The reverse mixed term $[A_2(f_X),A_0(f_Y)]$ vanishes because it would require retarded propagation from pulse two to pulse one. The first-order cross terms vanish by independence of the incoming fields.

An order-$`\lambda^2`$ feedback correction to the clock therefore matters at the **same order in the commutator** as the square of the order-$`\lambda`$ source response. Keeping only the free clock and the first response still misses the cancellation.

## 3. The same obstruction for a quadratic source

Take independent free scalar fields $U_0,B_0$ with masses zero and one in their product Minkowski vacuum. Use the local Wick product $J={:U_0 B_0:}$ and define the candidate retarded field $S=R_0(gJ)$. Its two readouts are the smeared Wick products $J(a)$ and $J(b)$. These are well-defined on the finite-particle test domain. Normal ordering has no cross contraction for independent species. In vacuum two-point calculations the two smears are separated from one another's null cones and from coincidence.

For $u,v$ in the two respective pulses, $[U_0(u),U_0(v)]=0$ by the massless cone support in this dimension. The other species has the strictly interior commutator (1). Thus in matrix elements

```math
 [J(u),J(v)]=i\hbar E_1(u,v)\,U_0(u)U_0(v)
```

on this product of regions. The massless vacuum correlation there is $-\hbar/(4\pi^2\tau)$. For example angular integration of the positive-frequency momentum integral with regulator $e^{-\epsilon|\mathbf k|}$ gives $\hbar/[4\pi^2(r^2-(t-i\epsilon)^2)]$ before taking $\epsilon\downarrow0$. Hence
$$
 \boxed{\displaystyle
 \frac{\langle[S(f_X),S(f_Y)]\rangle}{i\hbar^2}
 \ \ge\ \frac{0.86 M_X M_Y}{32\pi^3(1.1025)}>0 .}
$$
The obstruction survives with zero vacuum mean for the source. Subtracting a scalar expectation cannot change a commutator.

There is also a check on the feedback needed for this product. Formally expand the local interaction $\tfrac12(B-\lambda g A U)^2$. The first clock response is $S$. At second order the path through $B$ contributes to the $Y$ reading a term with integrand

```math
 b(v)\,U_0(v)\,R_1(v,u)\,g(u)A_0(u)U_0(u).
```

Commuting with $A_0(f_X)$ selects $u$ in pulse one and contributes exactly the negative of the product commutator above. The path through $U$ would contain $R_0(v,u)$, which vanishes for these timelike pairs. Local terms involving the clock at a single gate miss the joint cone intersection. This last check concerns only the separated-pulse contribution. An interacting continuum construction would also have to define products at coincident vertices. The exact linear example in section 2 needs no such perturbative assumption.

## 4. Implication for a proposed record

The source integral is an observable of fields in the **past** of its designated readout. Two such past regions can contain timelike related operators even when their readouts are spacelike. The integral may still be useful for calculating an expectation, a response coefficient or the spectral statistics of a past-region observable. Declaring it to be the complete local quantum field at the endpoint requires a further argument.

For example, write $c$ for the nonzero real coefficient on the right of (2), so $[A_1(f_X),A_1(f_Y)]=i\hbar c\mathbf1$. Let $P_X,P_Y$ project onto the excited arms of two separate two-level registers. If one postulates effective controlled pulses $U_i=\exp(i\theta_iP_i A_1(f_i))$, the Weyl relations give

```math
 U_XU_Y=\exp(-i\hbar c\,\theta_X\theta_Y P_XP_Y)\,U_YU_X .
```

The order changes a relative phase on the joint excited arm. Such gates cannot both be localized solely in the two spacelike readout supports. A mathematical unitary on earlier field data can have a perfectly definite action and still fail this localization test. This two-register example concerns the linear pulses above. The [single-register protocol](Ramsey.md) specifies a different effective coupling and requires its own analysis.

For a proposed clock or Ramsey protocol the relevant locality test uses the full physical observables, including the incoming degrees of freedom, their response to the source and the measurement interactions. Equation (2) alone supplies no faster-than-light communication protocol. In the exact coupled example the complete spacelike clock commutator vanishes.

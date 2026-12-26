# When do the records of gravitating matter identify Einstein's equation?

**Daniel John Murray · The Bounded Observer · R231 · Mathematical research draft for review**

[Overview](README.md) · [Matter construction](Streams.md) · [Worked metric](Witness.md) · [Finite observations](Windows.md) · [Checks](Checks.md)

## Abstract

A gravitating apparatus measures wave phases on its own material lines. Its conservation law and its response to the waves fix the scale left undetermined by wave ratios alone. We ask which local metric equations could give exactly the same possible phase histories if all matter outside the apparatus were unobserved and could be reassigned.

For a specified classical matter library, every finite metric jet at which the Einstein tensor is strictly inside the dominant energy cone occurs at an event of an analytic Einstein solution containing such a recorder. The construction uses density derivatives of individually conserved, freely falling streams. For equations of order at most four, fourteen fixed stream directions suffice.

Within smooth natural symmetric metric equations of finite order with an off-shell divergence identity, admitting every such Einstein record forces the equation on that sector to have the form $aG+b g=T$, where $a\ge1$, $b\ge0$ in the common units. Equality of the two sets of records forces $a=1$, $b=0$. The alternative may change the unobserved matter. The forward implication uses only a lower energy condition on it. The reverse implication uses a specified class of small positive matter preparations. Independently, a condition on attainable higher derivatives suffices to reduce the equation to Einstein form without naming Einstein records as data.

These are local statements comparing sets of possible histories. The assumed matter library, the metric, four spacetime dimensions and the freedom to prepare fine structure carry physical content. This is not a derivation of those inputs.

## 1 · Definitions and precise claims

Work in four spacetime dimensions, signature $+---$, with the metric connection. Use $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$ and write $`G_{ab}=\mathrm{Ric}_{ab}-Rg_{ab}/2`$. In this paper $G$ denotes the Einstein tensor. The action notes use $G$ for the Euler scalar. Fix an orientation using the order of the physical labels, or use laws natural under both choices. No length, angle or spatial metric is supplied with a label.

A *jet of order $`r`$&#8203;* at an event consists of the values of a field and all its partial derivatives up to that order in one local chart. Equality of jets is independent of a common change of chart. Let $\mathcal D$ be the open set of metric two-jets at which

$$
 G(v,w)>0
$$

for every pair of nonzero future causal vectors. This is the strict dominant energy condition on the reference tensor. At fixed metric and first derivatives it defines a convex open subset of the second derivatives. The word *strict* includes testing null vectors. The weak energy condition on a tensor $S$ means only $S(v,v)\ge0$ for timelike $v$, which extends to null vectors by continuity.

A competitor is $E[g]=T^r+S$. Here $E$ is a single smooth symmetric tensorial function of the metric and finitely many derivatives, with $\nabla^a E_{ab}=0$ for every metric. Equivalently one may use its twice raised components. It has no independent gravitational or background fields. $T^r$ is the stress of the fixed recorder below. The remaining source $S$ is separately conserved and must obey the weak energy condition. Even a source inferred by a competitor with completely different hidden matter must obey that condition for the theorem to apply.

The Einstein reference uses $G=T^r+S$ with $S$ drawn from the [explicit library](Streams.md). A record is a local history of the thirteen pointer phases as functions of the material time and three line labels, up to consistent phase branches and common relabelling. We restrict to the regular histories in section 2. Matching histories uses the same recorder equations, units and stress normalization. No extra stress of the apparatus can be hidden in an arbitrary change of these equations. We allow the patch to shrink about a marked event.

**Theorem 1 · Inclusion.** If each reference record is admitted by the competitor, then throughout $\mathcal D$ and for arbitrary higher jets over it,

$$
 E=aG+b g,\qquad a\ge1,\qquad b\ge0 .
$$

The conclusion extends continuously to the closure where the law is smooth. A local record can have different hidden matter and different initial data in the two theories. No matching of hidden states is assumed.

**Theorem 2 · Equality.** In addition, allow the competitor at least the recorder and the independently moving small positive dust populations of section 5. Include all local regular solutions made with these sources. If every one of those records is also admitted by the reference, then $E=G$ on the same sector. In particular, if $E$ is real analytic on the connected space of metric jets of the specified signature and orientation, it agrees there everywhere by analytic continuation. Smoothness alone does not give that extension.

**Related condition without a named reference law.** Consider any open, coordinate-invariant domain of two-jets with convex nonempty fibres at fixed zeroth and first data. Suppose that for each of those two-jets, the higher jets attained by positive-energy regular records are dense among all its finite extensions through the order of $E$. Then $E=aG+bg$ on the domain. The proof is in section 4. This condition does not prescribe a value of $G$ or the record set of a particular theory. It is a strong hypothesis on what matter can do. [Streams](Streams.md) verifies it on $\mathcal D$ for one concrete reference dynamics. No implication from finite observer memory to this freedom is assumed.

## 2 · A recorder that gravitates and fixes the scale

Let $U$ be a unit matter velocity, $n>0$ its conserved number density, $W=\sum_{i=0}^{13}\Phi_i^2$ for real scalar waves, $B=5n^{4/3}/4$. Fix the units of the mass term and couplings as follows,

```math
 \begin{aligned}
 (\Box_g+1+n)\Phi_i&=0,\qquad \nabla_a(n U^a)=0,\\
 \rho_f&=n+B+nW/2,\quad p_f=B/3,\quad
 T^f=(\rho_f+p_f)U^\flat\otimes U^\flat-p_f g,\\
 \nabla^a T^f_{ab}&=n\sum_i\Phi_i\partial_b\Phi_i,\\
 T^r&=T^f+\sum_i d\Phi_i\otimes d\Phi_i
      -\tfrac12g\left(\sum_i|d\Phi_i|_g^2-W\right).
 \end{aligned}
```

The exchange terms cancel, so $T^r$ is conserved. Its fluid part obeys the strict dominant energy condition. Each canonical scalar with nonnegative potential obeys the dominant energy condition. In a local rest frame its energy flux has spatial magnitude at most the sum of the kinetic and gradient energy, by $2|ab|\le a^2+b^2$. Thus $T^r$ is strict.

The time counter and pointers have rates $U(t)=\Phi_0^2$, $U(\theta_i)=\Phi_i^2$ for $1\le i\le13$. One effective model has internal energy per particle $\Phi_0^2(p_t^2+1/4)+\sum_{i>0}\Phi_i^2q_i$ with conjugate momenta $p_t=q_i=1/2$. Hamilton's equations give the displayed phase rates and the energy is $W/2$ per particle. This is an ideal continuum model of mean phases. It supplies neither noiseless single-particle readout nor unlimited real storage.

In comoving coordinates $(t,y^1,y^2,y^3)$, $r_i=\Phi_i/\Phi_0$ satisfies $r_i^2=\partial_t\theta_i$. Work where all fields are nonzero. Individual signs are irrelevant. The wave equations and counter give

$$
 \partial_a(M^{ab}\partial_b r_i)=0,\qquad
 M^{ab}=\frac{\sqrt{|\det g|}}{\sqrt{g_{tt}}}g^{ab},\qquad
 \sqrt{g_{tt}}=\Phi_0^{-2}.
$$

Subtract the reference equation multiplied by $\Phi_i$ from the other equation multiplied by $\Phi_0$ to see the common potential cancel. Assume the thirteen rows of symmetric second derivatives and first derivatives of the ratios have rank thirteen. They determine the ten symmetric entries of $M$ and four entries of its divergence jointly up to a multiplier. Comparing two fits gives $\widetilde M=fM$ and $`\mathrm{div}\widetilde M=f\,\mathrm{div}M`$. Hence $`M\,df=0`$. The nonzero smooth multiplier is constant. With $D=M^{-1}$ one has $g=D_{tt}D/|\det D|$. Thus $\widetilde g=s^2 g$ for one positive constant $s$.

**The additional information is number conservation during expansion.** The counter implies $\widetilde\Phi_i=\pm s^{-1/2}\Phi_i$. The wave equation implies $1+\widetilde n=s^{-2}(1+n)$, while $\widetilde U=s^{-1}U$. Both number laws now give

$$
 0=\nabla_a(\widetilde n U^a)=(s^{-2}-1)\nabla_a U^a .
$$

Require a nonzero expansion somewhere on the patch. Then $s=1$. Thus both $g$ and $T^r$ are functions of the ideal record. An equivalent test compares two different density values on a single line because $\widetilde n/n$ must be constant there. The latter cancellation is checked in [Lean](Record.lean). A freely fitted mass term or a permanently incompressible device can lose this calibration.

## 3 · Which recorded geometries actually exist?

The [realization theorem](Streams.md) proves the following. For every integer $r\ge2$, prescribe any metric jet through order $r$ over $\mathcal D$. There exists a local analytic solution of the Einstein, recorder and auxiliary matter equations that has this jet, with the required rank and expansion. Coordinate changes can be used in prescribing the jet. Gaussian coordinates are a tool in the existence proof. The comparison uses quantities determined in the material coordinates.

The mechanism is that the first four constraints fix only part of the matter data. Independently moving streams carry their densities in different directions. In their initial spatial distributions there are enough independent derivatives to adjust **every** further stress derivative compatible with conservation. The constant densities are positive. Large derivatives can be used by shrinking the region while keeping the densities positive. No sequence with a common lower bound on the size of the region is promised.

This is the sole input here requiring Einstein solutions for the forward test. In particular, the alternate theory is never asked to assign an energy to a record with an impossible reference source. Conversely, the construction would not make a different theory accept the same data. It gives a set of possible records on which to compare them.

## 4 · Removing all higher derivatives

Fix arbitrary lower jets through order $r-1$ over $\mathcal D$, where $r\ge3$ is the true order of the candidate. By inclusion and section 2, the competitor evaluates at the very same reconstructed metric. Both its recorder and hidden matter obey the weak energy condition. Section 3 therefore implies

$$
 E^{ab}v_a v_b\ge0
$$

for every timelike covector $v$ and **every** value $z$ of the highest metric derivatives. If only density of attainable extensions is assumed, continuity gives the same conclusion. The total energy bound alone is used at this step. We will need the separate lower bound on $S$ in section 5.

For a symmetric matrix $H$ and covector $p$, put $X=H\otimes p^{\otimes r}$. Let $D$ differentiate with respect to $z$. In $\nabla_a E^{ab}=0$, the coefficient of varying the order $r+1$ derivatives by $H\otimes p^{\otimes(r+1)}$ gives $p_aDE^{ab}[X]=0$. Differentiating this with respect to $p$ in direction $q$ gives

```math
 q_aDE^{ab}[X]+p_aDE^{ab}[Y]=0,\quad
 Y=H\otimes\left.\frac{d}{ds}(p+sq)^{\otimes r}\right|_{s=0}.
```

Differentiate the new equation in $z$ along $X$. Its second term vanishes by differentiating the original identity in $z$ along $Y$ and commuting the derivatives. As $q$ is arbitrary, $D^2E[X,X]=0$. This proves exact affinity on each pure line,

```math
 E(z+tX)=E(z)+tDE(z)[X],\qquad -\infty<t<\infty .
```

A real affine function bounded below on the whole line has zero slope. Apply this to the energy of every timelike covector. The vanishing quadratic form on an open cone gives $DE[X]=0$. Since pure powers span the symmetric derivative tensors by polarization, $DE=0$. Repeat at each order to reach at most two. No assumption about the degree of a curvature polynomial enters. See [Anderson and Pohjanpelto](https://arxiv.org/abs/1202.5811) for the metric divergence identities. This argument uses only the identity and ordinary differentiation.

**Second-order step on an open sector.** The relevant classification is Lovelock's. Compare [Navarro and Navarro](https://arxiv.org/abs/1005.2386). We detail why restriction of the domain is harmless here, including for oriented laws. Now $D$ differentiates in the second metric derivatives. For $m=1,2$ examine

$$
 T_m(u,v_1,p_1,\ldots,v_m,p_m)=
 u_a u_b D^m E^{ab}[v_1^2\otimes p_1^2,\ldots,v_m^2\otimes p_m^2],
$$

where all arguments are covectors and squares are tensor squares. This polynomial is homogeneous of degree two in each argument. By the highest derivative identity and its derivatives, adding a multiple of $p_i$ to $u$ leaves it unchanged. The same applies to adding a multiple of $p_i$ to $v_i$. Indeed, a coordinate change with identity first derivative, zero second derivative and third derivative proportional to $V\otimes p_i^3$ changes the second metric derivatives by a multiple of $(v\otimes p_i+p_i\otimes v)\otimes p_i^2$, where $v=g(V,\cdot)$. This does not change the lower jets or the tensor components. Differentiate in that direction and in the other slots. Taking $v=p_i$ also supplies the pure square term in the addition.

For any pair $a,b$ with these addition and degree properties, suppress the other variables. For $t\ne0$,

$$
 T(a,b+ta)=T(-b/t,b+ta)=T(-b,a+b/t).
$$

The left side is polynomial in $t$ with a finite limit at infinity. Hence it is constant, showing $T(a,b)=T(b,a)$. The allowed transpositions through $u,p_i,v_i$ connect all slots. Thus all permutations and additions are allowed. For $m=2$ five covectors in dimension four are dependent, and additions reduce one argument to zero. This forces $T_2=0$ and by polarization $D^2E=0$ at every allowed jet.

The fibres of $\mathcal D$ are convex because $G$ is affine in the second derivatives at fixed lower data and the positivity inequalities are linear in $G$. Thus the resulting coefficient of the second derivatives is constant throughout a fibre. In a normal frame it is Lorentz invariant. For triples spanning a spacelike three-plane, orthogonalize by the allowed additions, rescale and use oriented frame changes, with sign flips of individual arguments harmless. It follows that $T_1$ is a constant times the Gram determinant there and hence everywhere by polynomiality. There is at most one independent coefficient. The Einstein tensor realizes a nonzero one. Subtract its constant multiple. In normal coordinates the remaining tensor of order at most one is a constant times the metric by Lorentz invariance. This proves $E=aG+bg$ on the domain. The proof used no values assigned to a disconnected component of excluded jets.

## 5 · Why the two constants are identifiable

Use the regular initial recorder of [Streams §1](Streams.md), with amplitude $\epsilon>0$ and number density $n>0$. In its initial rest frame $T^r$ is isotropic with

$$
 \rho_r=9\epsilon^2+n+5n^{4/3}/4+7n\epsilon^2,\qquad
 p_r=-7\epsilon^2+5n^{4/3}/12.
$$

Choose additional streams of arbitrarily small positive density at the centre. These are genuine solutions as explained below. On reference records the alternative hidden source is

$$
 S_{\rm alt}=(a-1)T^r+aS_{\rm ref}+b g .
$$

Contract on a null direction, let the stream densities tend to zero, and use $\rho_r+p_r>0$. Nonnegativity forces $a\ge1$. Next take both $\epsilon,n$ and the extra stream densities to zero while retaining a regular recorder at every positive setting. Testing the rest timelike direction gives $b\ge0$. These limits need no common patch size.

For equality of the sets of records, take a fixed sufficiently dense strict recorder so $T^r-bg$ remains strict. For example take $n=1$ and increase $\epsilon$. Then with arbitrarily small positive dust stress $`S_*`$,

```math
 G=\frac{T^r+S_*-b g}{a}
```

lies in the strict sector. Solve this shifted Einstein equation locally with those matter fields. This is a competitor solution because $E=aG+bg$ throughout that open sector, regardless of the higher jets. By the reverse record requirement some reference solution gives the same history. Its hidden energy at rest must therefore obey

```math
 0\le G(U,U)-\rho_r=\frac{(1-a)\rho_r+S_*(U,U)-b}{a}.
```

Letting the dust densities go to zero gives $a\rho_r+b\le\rho_r$. Together the inequalities force $a=1,b=0$. [Lean](Record.lean) checks the scalar inference. In the broader version where absolutely any separately conserved weak-energy hidden stress is admitted, $a\ge1,b\ge0$ is also sufficient for forward inclusion for the globally affine law, by the displayed formula for $S_{\rm alt}$. We do not assume that a prescribed list of matter species realizes every such hidden stress.

**Existence for these limiting families.** At the central event prescribe the metric and first derivatives in a normal frame and a two-jet realizing the desired Einstein tensor. Every symmetric target $C$ is possible. For example $g=e^{2\sigma}\eta$ with $\sigma=d\sigma=0$ there has $G=-2\partial^2\sigma+2\eta\Box_\eta\sigma$. Set $`\partial^2\sigma=(\eta\,\mathrm{tr}_\eta C/3-C)/2`$. Transfer to Gaussian initial data with the prescribed normal. Choose the recorder and four independent stream velocities, each with positive density at the event. Solve the four constraint equations nearby for the four densities as in [Streams §3](Streams.md), now with the same constant shift and nonzero coupling as the evolution. The fixed central values solve the constraints there. Analytic evolution gives a short solution, and strictness persists. This argument uses only a two-jet. No auxiliary scalar or electromagnetic fields are required for these families.

## 6 · Consequences for curvature actions and a blind region

Consider the inverse-metric bulk variation of $\sqrt{|\det g|}F(R,P,\mathcal G,Q)$, where $`Q=\mathrm{Ric}_{ab}\mathrm{Ric}^{ab}`$, $\mathcal G=R_{abcd}R^{abcd}-4Q+R^2$, and $P=\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}/2$. Choose $\varepsilon^{0123}=1$ in an oriented orthonormal frame. Denote the Euler scalar here by $\mathcal G$ to distinguish it from the Einstein tensor.

On $\mathcal D$ a rest frame gives $G=\mathrm{diag}(\rho,p_1,p_2,p_3)$ with $\rho>|p_i|$. Indeed one can minimize $G(u,u)$ on the unit future hyperboloid. Strict null positivity and compactness of the normalized null directions make the function grow at infinity. At a minimum the flux vanishes, and a spatial rotation diagonalizes the stresses. Then

$$
 R=\sum_i p_i-\rho,\qquad Q=G_{ab}G^{ab}=\rho^2+\sum_i p_i^2 .
$$

The exact open image of this sector in the four arguments is the connected domain

```math
 \Omega=\{(R,P,\mathcal G,Q):\quad Q>q_*(R)\},\qquad
 q_*(R)=\begin{cases}R^2/4 & R<0,\\ R^2 & R\ge0.\end{cases}
```

To check the inequality use $\rho>\max(R/2,-R/4)$ and $Q\ge\rho^2+(\rho+R)^2/3$. The right side increases strictly above that endpoint. Conversely isotropic pressures $(\rho+R)/3$ attain every allowed $Q$. Add a small nonzero traceless diagonal anisotropy and decrease $\rho$ slightly to keep $Q$ fixed. Strict inequalities persist.

**Supply both remaining invariants and four independent acceleration directions.** Use the bivector order $(01,02,03,23,31,12)$ and all-lowered curvature blocks

```math
 \begin{pmatrix} A&B\\ B^T&C\end{pmatrix},\qquad
 A=A^T,\ C=C^T,\quad \mathrm{tr}\,B=0.
```

The trace condition is the algebraic Bianchi identity. Any such tensor occurs at a metric jet by the normal-coordinate quadratic term $-R_{acbd}x^cx^d/3$. Choose $B$ symmetric. Write $D=C-A$, $L=C+A$, $`d=\mathrm{tr}\,D=R/2`$. Direct contraction gives

```math
 \begin{aligned}
 G_{00}&=-\mathrm{tr}\,C,\quad G_{0i}=0,\quad G_{ij}=L_{ij}-\delta_{ij}\mathrm{tr}\,A,\\
 P&=8D:B,\qquad Q=|L|^2+d^2,\\
 \mathcal G&=2|D|^2-8|B|^2-2Q+2d^2 .
 \end{aligned}
```

The inner products in these formulas are on spatial blocks in this frame. Take $L=\mathrm{diag}(p_i)-(\rho+d)I$ and any two orthonormal off-diagonal symmetric blocks $E_1,E_2$. Put

$$
 B=tE_1,\quad D=dI/3+\frac{P}{8t}E_1+vE_2,\quad
 v^2=\frac{\mathcal G+2Q-2R^2/3}{2}+4t^2-\left(\frac{P}{8t}\right)^2 .
$$

Large $t>0$ permits $v>0$. This realizes the prescribed tuple. With $B,C$ held fixed, the derivative $J=D_A(R,P,\mathcal G,Q)$ has rows $-2I,-8B,-8C,2(L-dI)$. They are independent by the two different off-diagonal directions and the anisotropic diagonal. [The exact example](sector.py) checks the contractions and ranks without assuming the block formulas in the tensor sums.

Varying $g_{ij,00}$ at a normal event changes $A_{ij}$ by $-\delta g_{ij,00}/2$. Only the twice-time-differentiated derivative of the density with respect to those accelerations contributes to the pure fourth time symbol in the spatial Euler equations. Since the response on this open sector is second order, the acceleration Hessian must vanish. Thus

```math
 0=J^TF''J+F_Q D_A^2 Q,\qquad
 D_A^2Q[H,H]=2|H|^2+2(\mathrm{tr}\,H)^2.
```

A nonzero kernel direction forces $F_Q=0$, and surjectivity forces $F''=0$. This holds at every tuple in $\Omega$. Integrating and matching the bulk response gives

$$
 F=aR+cP+e\mathcal G-2b\quad\text{on }\Omega .
$$

The constant-coefficient Pontryagin and Euler terms have zero bulk variation. The variation of each characteristic curvature product is an exterior derivative by the connection Bianchi identity. Boundaries and topology can still matter. Under equality of the record sets, $a=1,b=0$.

**Limit of forward comparisons.** Put $H(Q)=\exp(-1/Q^2)$ for $Q<0$ and zero otherwise. The smooth action $R+H(Q)$ has exactly the Einstein bulk response on every dominant-energy Einstein record, since $Q\ge0$ and the extra term is flat at zero. Its action is different on other algebraic curvature data. This illustrates the reach of the forward tests. It does not establish equality of the two complete record sets beyond the sampled region. Likewise a restriction to analytic actions or an assumption about additional accessible sectors would change the inference.

## 7 · What has and has not been selected

* Earning the conclusion from a comparison of records requires access to a whole class of preparations. A single finite measurement cannot certify that inclusion. [Windows](Windows.md) explains how a specific strict failure can instead give a finite exclusion with regularity bounds.
* The rank construction is local and allows arbitrarily fine initial structure. The alternative law is assumed purely metric and identically conserved, with no extra long-range fields or memory of earlier data in its gravitational response. Negative renormalized quantum stresses may violate the classical bound used here.
* Constant calibration, orientable label matching, common apparatus dynamics and separately nonnegative hidden matter are substantive inputs. A theory may change those assumptions. Some theories agree on this sector and differ outside it.
* The forward theorem starts from the Einstein record set. The independent condition in section 1 starts from freedom of recorded derivatives. Neither argument proves from abstract bounded observation that nature must supply this entire set or this freedom. [Falling dust](Fall.md) and [charged dust](Dust.md) are narrower tests on explicit matter solutions with fixed integration regions.

The result gives an exact comparison criterion inside a specified classical setting. Deriving the recorder, the matter content and that setting itself remains a separate physical question.

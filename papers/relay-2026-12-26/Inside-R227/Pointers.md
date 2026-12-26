# A later record of the waves can determine the geometry during the recording

**Daniel John Murray · The Bounded Observer · R227 · Main synthesis for independent review**

[Guide](README.md) · [Wave construction](Probes.md) · [Stored data](Windows.md) · [Computation](pointers.py)

Which clock supplied the time coordinate? Why should a probe reveal the geometry if it contributes to gravity? When did the experimenter read the detector?

Here is a local model in which the waves operate the recorder, the recorder changes their equation, and both contribute to the geometry. One wave advances the instrument's counter. The other thirteen write ratios into separate pointers. Finished entries can be inspected later. This paper gives the continuum inverse and the existence of the coupled example. [Windows](Windows.md) gives a finite approximation with explicit losses. No externally timed switching or direct measurement of the fields is needed in the inverse.

## 1 · The claim and the inputs

Use four spacetime dimensions with signature $(+---)$. Let fourteen real fields $\Phi_i$, $0\le i\le13$, obey a common scalar equation
$$
 \Box_g\Phi_i+\mathcal V\Phi_i=0 .
$$
The potential $\mathcal V$ need not be known. It may vary with the material. No extra vector drift or mixing terms are allowed. A smooth comoving fluid has unit future velocity $U$. Assume identifiable nearby material lines with smooth labels $y^1,y^2,y^3$, constant along the flow. They supply neighbourhoods and differentiable coordinates, not distances. Work before any crossing or loss of labels.

A counter $t$ advances according to $U(t)=\lambda\Phi_0^2$, $\lambda>0$ an unknown constant. Require $\Phi_0\ne0$ on the patch. Initialize the counter on a transverse initial slice. On a sufficiently short interval $(t,\mathbf y)$ give event coordinates. They need not be orthogonal. At fixed labels
$$
 W=\partial_t=U/(\lambda\Phi_0^2),\qquad
 \sqrt{g_{tt}}=1/(\lambda\Phi_0^2).
$$
The counter measures accumulated field intensity. Neither its rate in proper time nor a spacelike simultaneity convention is given to the inverse.

The ideal records determine the thirteen ratios
$$
 r_i=|\Phi_i/\Phi_0|,\qquad 1\le i\le13,
$$
as functions of the counter and material labels. For the local argument assume no component crosses zero. Then the signs can be chosen independently once on the patch. The construction below realizes this condition. A common constant normalization per channel is harmless. Arbitrary unknown time-dependent gains between channels are not.

**Result.** Wherever the rank condition below holds on a connected patch, the ideal records determine the spacetime metric on that patch up to one global positive factor. The result compares fits in this material chart, equivalently up to common relabelling. It presupposes a metric scalar wave operator. It does not assume Einstein's equation for the inverse or need the particle density, wave masses, absolute intensity, a second wave species or advance information about the cone.

## 2 · First recover directions, then the scale

Subtract $\Phi_i$ times the equation for $\Phi_0$ from $\Phi_0$ times the equation for $\Phi_i$. Both the potential and its source drop out. In the material coordinates,

```math
 \partial_a\!\left(\sqrt{|\det g|}\,\Phi_0^2 g^{ab}\partial_b r_i\right)=0 .
```

An overall sign on a row is irrelevant. The counter law now eliminates the unknown field amplitude. Define the symmetric coefficient density

```math
 M^{ab}=\frac{\sqrt{|\det g|}}{\sqrt{g_{tt}}}\,g^{ab}.
```

Thus every record obeys
$$
 M^{ab}\partial_{ab}r_i+L^b\partial_b r_i=0,\qquad
 L^b=\partial_a M^{ab}. \tag{1}
$$
The constant $1/\lambda$ has cancelled.

At each event put the ten independent symmetric second derivatives and four first derivatives of each $r_i$ in a row, doubling the mixed second derivatives to match the symmetric coefficients. Require rank thirteen. This is precisely the pointwise rank needed to give a one-dimensional kernel in this unconstrained solve. It is no lower bound for every possible reconstruction method. A candidate kernel must have invertible Lorentzian principal part and make the counter tangent timelike. Choose a smooth local signed normalization $(Q^{ab},l^b)$ on the line, with signature $(+---)$.

Even though the homogeneous system permits a different factor at every point, the divergence in (1) does not. Write $M=f Q$, $L=f l$, $f>0$. Then

```math
 \boxed{\quad \partial_j\log f=(Q^{-1})_{jb}
              (l^b-\partial_a Q^{ab}).\quad} \tag{2}
```

Test closedness and vanishing periods, or compare integrals along different routes. The right side uses third derivatives of the ratio data. Its integral fixes $f$ up to one constant. A change of normalization of the kernel only adds the compensating exact derivative. For example in a fixed chart choose $`(Q^{-1})_{tt}=1`$ whenever $W$ is timelike.

Finally setting $D=M^{-1}$ as a matrix in this chart gives
$$
 \boxed{\quad g_{ab}=\frac{D_{tt}}{|\det D|}D_{ab} .\quad} \tag{3}
$$
Indeed $g=\gamma D$ with $\gamma>0$. Substitution in the definition of $M$ gives $1=\sqrt\gamma\sqrt{|\det D|}/\sqrt{D_{tt}}$. Thus multiplying $M$ by a constant multiplies $g$ by its square. In particular any two admissible fits give the same proper-time ratios. This is an existence and uniqueness test for the stated divergence data. A proposed dynamical fit still needs the remaining wave and source equations.

The dimension matters to this particular inverse. In $N$ spacetime dimensions the multiplier $\ell$ in $g=\ell^2 h$ contributes $\ell^{N-3}$ to $M$. In three spacetime dimensions this procedure leaves an arbitrary conformal factor. This is different from the five-dimensional ambiguity of the counted dust experiment, which used other records.

**Prior work.** The algebraic idea of using solution ratios and their derivatives, including the count $N(N+3)/2$ for a general second-order scalar reconstruction, has a close predecessor in [Bal and Uhlmann, §§3–4](https://arxiv.org/pdf/1111.5051). Their setting is elliptic. Here the extra work is to realize the ratio records in a Lorentzian matter model, remove the unknown amplitude by using the counter law and test the resulting inverse on the same evolving system. No novelty claim is made for the number fourteen or for the ratio method.

## 3 · A cheaper version, and a failure

If a previous signal experiment supplied the conformal class, choose a representative $h$ and put $g=\ell^2 h$, $`M_h=\sqrt{|\det h|}\,h^{-1}/\sqrt{h_{tt}}`$. Four ratios with independent first derivatives then suffice, using five wave components including the counter. Solve the four linear equations
$$
 (M_h^{ab}\partial_b r_i)\partial_a\log\ell
   =-\partial_a(M_h^{ab}\partial_b r_i).
$$
In the ratio chart itself these simplify to the divergence of a known matrix density. Without the earlier cone, those four coordinates by themselves are insufficient for the unconstrained solve (1).

A critical assumption is that the rate of the writing interaction is identical across events. Replace the constant $\lambda$ by an arbitrary positive factor $\lambda(x)$ common to the counter and pointers. The ratio equations now involve $M/\lambda$. A change $g\mapsto e^{2\sigma}g$, $\lambda\mapsto e^\sigma\lambda$, $\Phi_i\mapsto e^{-\sigma}\Phi_i$ leaves all material phase histories unchanged in the same coordinates. The new fields still admit a common wave potential if it is free to change. For example write the old equation as $(\Box_g-R_g/6)\Phi_i+(\mathcal V+R_g/6)\Phi_i=0$ and use [conformal covariance](Scale.md). This is an exact failure for the wave and record inverse alone. It is not a construction of two Einstein solutions with the same specified material constants. Any unknown drift in the interaction needs a second test.

## 4 · A physical source of the record

Here is a joint effective model that produces the required data. It has one number-conserving perfect fluid with positive proper number density $n$, internal classical and quantum variables per element, and the fourteen classical waves. Use the [internal fluid conventions](Trace.md). Let the counter have canonical variables $(t,p)$ with $G(p)=p^2+1/4$. Start at $p=1/2$. For each $i>0$ use a two-level pointer initially in $(|0\rangle+|1\rangle)/\sqrt2$ with $q_i$ the population of $|1\rangle$. Take energy per particle
$$
 e=m+b n^{1/3}
   +\lambda\left[\Phi_0^2 G(p)+\sum_{i=1}^{13}\Phi_i^2 q_i\right],
 \qquad m,b,\lambda>0 .
$$
The quantum terms are expectation values of diagonal Hamiltonians. The continuum uses classical gravity with that mean source. All operators on different pointer tags commute. The prepared $q_i=1/2$ are conserved. The canonical equations give $U(p)=0$, $U(t)=\lambda\Phi_0^2$. The pointer state is proportional to $|0\rangle+e^{-i\theta_i}|1\rangle$ with $U(\theta_i)=\lambda\Phi_i^2$, hence
$$
 \partial_t\theta_i=r_i^2 .
$$
A maximally mixed state would have the same energy and no readable phase. Coherent preparation and a basis transported with the material are required. [Windows](Windows.md) replaces each tag by a finite set of gated tags to keep earlier readings.

At the prepared occupations,
$$
 \rho=mn+b n^{4/3}+\tfrac{\lambda n}{2}|\Phi|^2,\qquad
 P=\tfrac b3 n^{4/3}.
$$
The rest energy of the apparatus is included in $m$. The coupling is part of the local energy and contributes to inertia even with fixed populations. The spatially varying force must be included. With bare wave mass square $\mu^2$ take

```math
 \begin{aligned}
 (\Box_g+\mu^2+\lambda n)\Phi_i&=0,\qquad \nabla_a(nU^a)=0,\\
 \nabla^aT^{\rm fluid}_{ab}&=\lambda n\,\Phi\cdot\partial_b\Phi,\\
 G_{ab}+\Lambda g_{ab}&=\kappa(T^{\rm fluid}_{ab}+T^{\rm wave}_{ab}) .
 \end{aligned} \tag{4}
```

Here $T^{\rm fluid}=(\rho+P)U^\flat\otimes U^\flat-Pg$ and $T^{\rm wave}$ is the canonical scalar tensor with **bare** mass as in [Probes §1](Probes.md). The scalar potential shift is $\partial_\Phi(ne)$ in the wave equation, divided componentwise by $\Phi_i$ where nonzero. It is included once in the energy. Contracting the fluid equation with $U$ gives the energy equation by the number and internal equations. The spatial projection gives its forced Euler equation. The scalar divergence is $`-\lambda n\,\Phi\cdot\partial_b\Phi`$, so total stress is conserved.

This is a reciprocal interaction. Changing pointer populations changes the local scalar equation. The chosen population and plane of phase rotation enable measurement without varying that population in time. Fields nevertheless exchange energy and momentum with the fluid. For example the fluid contribution to the material trace is $mn+\lambda n|\Phi|^2/2$, with the pressure term cancelling the $b$ contribution. Varying a pointer occupation changes the trace by $n\lambda\Phi_i^2$ per unit occupation at fixed density and fields. That coefficient divided by $n$ is precisely its proper-time write rate. This is [Trace §2](Trace.md) with the field values held fixed. When those values vary across events the chain rule there must include their derivatives. The divergence argument here eliminates their common potential independently.

## 5 · The rank and the matter can coexist

Use the first species alone in the fourteen-component construction of [Probes §§2–5](Probes.md), with minimal curvature coupling. Here are the essential checks, including the modifications for a pressure-carrying recorder.

In Gaussian normal coordinates $(T,x,y,z)$ start on a spatial three-torus with flat initial metric, expansion $H=1/\sqrt3$ and $\Lambda=\kappa=1$. Take $\mu^2=m=b=1$, $\lambda=1/2$. These are initial data. The subsequent spacetime need not be spatially flat. Use the first five profiles $f$ and initial velocities $P_0 n_0$ of Probes §3, where $P_0=1+\sin x\sin y/2$ and $n_0$ is the unit normal there in the **internal** five-dimensional space. The five columns $(f,P_0n_0,f_x,f_y,f_z)$ are orthogonal and nonzero. Include the following other nine components, writing $x_j=x,y,z$.

| Count | Initial value | Initial $T$ derivative |
| ---: | --- | --- |
| 3 | $1-\cos x_j$ | $0$ |
| 3 | $\sin x_j\sin x_k$, $`j<k`$ | $0$ |
| 3 | $0$ | $\sin x_j$ |

Multiply all data by $\epsilon>0$. Prepare a **constant orthogonal mixing** of the fourteen initial profiles taking the initial field vector at the origin to the positive equal-component direction. This is a choice of preparation in the pointer basis. It preserves the sums of squares and rank properties. Every component now stays positive on a neighbourhood of the origin for short time.

There is exactly zero initial wave momentum since $\dot\Phi\cdot\partial_j\Phi=0$. Take $U=\partial_T$ initially, constant initial counter $t=0$ and the stated internal states. Let $E_{\rm w}=(|\dot\Phi|^2+|\nabla_{\rm space}\Phi|^2+\mu^2|\Phi|^2)/2$ on the slice. The only remaining constraint is
$$
 n+b n^{4/3}+\tfrac{\lambda n}{2}|\Phi|^2=2-E_{\rm w} .
$$
The right side is uniformly positive for sufficiently small nonzero $\epsilon$. The left side increases from zero to infinity with strictly positive derivative. Its positive root is analytic in the spatial coordinates. The whole compact slice has finite energy integral. No global energy conservation law in an expanding geometry is assumed.

For short-time existence use the analytic initial-value argument of [Probes §2](Probes.md). The spatial Einstein acceleration block is invertible in Gaussian coordinates and the scalar equations have unit acceleration coefficients. There are no metric or scalar second derivatives in the fluid equations. At rest the continuity equation determines the density time derivative. The spatial Euler time block for the three independent velocity entries is invertible since $\rho+P>0$, with the temporal velocity fixed by normalization. All coefficients are analytic near positive density. Introducing first derivatives of the wave and metric fields as variables therefore gives a first-order analytic system in normal form. The remaining constraints propagate by total stress conservation and contracted Bianchi as in Probes. This supplies a local solution, with a common short time by compactness. The gated phases of Windows can then be integrated on this solution because their summed source is exactly the same. They need not be analytic.

To see the rank directly in the original chart, form the fourteen wave rows with ten Hessian, four first derivative and one value columns. Omit the $TT$ column. Before the constant mixing the nine extra rows vanish in value and first derivatives at the origin, and give independent columns for the six spatial and three mixed second derivatives. The original five lower columns have full rank. Thus the fourteen-by-fifteen system has rank fourteen. Multiplication of all fields by a common nowhere-zero scalar and a coordinate change act on these columns by invertible triangular transformations. After dividing by $\Phi_0$, the first row is constant 1 with no derivatives. Deleting it and the value column gives exactly rank thirteen for (1). This condition persists on an open region. The first four independent ratios also exist because the original value and first derivative columns have rank five. Consequently the smaller construction works with just the original five fields if a cone is supplied.

## 6 · Checks and access limits

[The initial data calculation](pointers.py) checks the constraints and an equivalent route using instantaneous phase rates. For any given future tangent $X$ to the material lines, the square roots of $X\theta_i$ have common gain $\sqrt{\lambda\sqrt{g(X,X)}}$ on the chosen positive patch, treating the counter as channel zero. If $g=\ell^2 h$, normalization to the $h$-unit material tangent makes the gain $\sqrt{\lambda\ell}$. The [wave drift](Scale.md) is then $B^\flat=\tfrac12 d\log\ell$. The check supplies local derivatives of a trial representative separately. The original wave rows at a single point alone do not contain all these derivatives. Equations (1)–(3) explain how a neighbourhood supplies them without a preassigned representative.

[The window calculation](windows.py) tests the ratio inverse and error propagation on an independent exactly soluble wave family. The proof of existence above is local and analytical. [Evolution](Evolution.md) runs a separate fully coupled, spatially homogeneous geometry with structured waves. No numerical evolution of general inhomogeneous geometry is claimed.

The construction assumes a differentiable material atlas, the preparation and comparison of equivalent pointers, a finite but adjustable internal state space, a common scalar principal law and a constant coupling. It gives no derivation of these resources from boundedness alone. No finite history establishes a continuum at unlimited resolution. The operational question is how the cost of approximating this inverse grows.

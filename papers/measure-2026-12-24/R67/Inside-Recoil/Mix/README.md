# An angular shift with equal gravitational backreaction

**R67 · Daniel John Murray · Bounded Observer research programme**  
[Guide](../README.md) · [Price and finite pulse](Price.md) · [Locality and failure tests](Local.md) · [Projective reconstruction](../Ratio/README.md) · [Lean](Mix.lean) · [Calculation](check.py) · [Output](results.txt)

When a quantum memory is in a superposition, the device can move its surroundings differently for each alternative. An unobserved wave or an altered clock can then carry away the distinction needed for interference. [R65](../../../R65/Coupled/Threshold.md) gives an example. In [R66](../Exposure/README.md) a detector could read a nonlinear ratio directly, and the classical source saw only its mean action.

Here we let the memory change the kinetic energy of the system. It has **the same gravitational cost in every memory alternative**, while its alternatives retain different phases. This holds separately on each of three candidate matter laws. Gravity can evolve differently between laws.

We obtain a finite example with a gravitational degree of freedom, a clock, two charges and a record. The quantum result uses a spatially homogeneous truncation. We also give a classical field identity and a [regulated extension with a boundary obstruction](Local.md). We assume a particular controllable interaction. No reasoning here deduces it, the Einstein equations or the existence of the fields from boundedness.

## 1. Choose an interaction without supplying the desired answer

Use $8\pi G=\hbar=c=1$, metric signature $(-+++)$, and matter coordinates $\sigma,\chi$ with a positive kinetic metric $d\sigma^2+f(\sigma)^2d\chi^2$. Fix the normalization of the clock field $\sigma$ **before** coupling the device. The angle $\chi$ has period $2\pi$. Within the sampled interval consider
$$
 f_{-1}(s)=\cosh s,\quad f_0(s)=1,\quad f_{+1}(s)=\cos s .
$$
For a general profile $K=-f''/f$ is the Gaussian curvature of this kinetic metric. The spatial sections below are flat in every example. Add a cyclic coordinate $\xi$ of unit kinetic coefficient. Its conserved momentum $R$ is an optional energy load. The memory is a separate degenerate three-state system with commuting control projectors. $R$ does not price its engineering.

In a fixed memory alternative $j$, take the matter action

```math
 -\tfrac12\int\sqrt{-g}\,
 [(\nabla\sigma)^2+2 b_j(\sigma)\nabla\sigma\cdot\nabla\chi
       + f^2(\nabla\chi)^2+(\nabla\xi)^2]\,d^4x .
```

The apparatus sets **only the signed coefficient** $b_j(s)$. It supplies no $1/f^2$ factor and never divides two measured velocities. Choose $b_j(s)^2=B(s)^2$ for all $j$, with $`|B|<f`$. The pulse is supported in $[-2h,2h]$. Piecewise settings mean a composition of specified evolutions on clock subintervals. A smooth realization can pass through zero at each sign change, with the same magnitude schedule for all alternatives.

Write $F=f^2$ and change variables for the calculation,

```math
 L_j(s)=\int_{-2h}^s b_j(r)/F(r)\,dr,\qquad
 \vartheta_j=\chi+L_j(\sigma),\qquad D=1-B^2/F.
```

Then exactly

```math
 d\sigma^2+2b_j\,d\sigma d\chi+F\,d\chi^2
              =D\,d\sigma^2+F\,d\vartheta_j^2 . \tag{1}
```

Every stress tensor component follows by the same bilinear identity. At a fixed law, the transformed equations, initial data before the pulse and metric sources agree. $D$ generally differs from one. Ignoring the coupling cost gives the wrong clock history. The change of variable solves the dynamics given a law. The device never performs it as a control.

This matters for calibration. Coupling instead to the orthonormal angular derivative would introduce a factor $f$ in the cross term. The measured primitive would then involve $1/f$. The present primitive depends on the coordinate coupling and a field-distance clock.

## 2. A dynamical clock and scale factor

Take an expanding spatially flat three-torus of unit coordinate volume, scale factor $e^\alpha$, volume $V=e^{3\alpha}$, lapse $N$ and zero cosmological constant. Use homogeneous fields without winding. The reduced Lagrangian after removal of the gravitational boundary term is
$$
 \mathcal L_j=\frac V N\left[-3\dot\alpha^2+
 \tfrac12(\dot\sigma^2+2b_j\dot\sigma\dot\chi+F\dot\chi^2+\dot\xi^2)\right].
$$
This is a new launch, distinct from a passive test of [R66's spatial winding](../../../R66/Constraint/README.md). The spatial momentum constraints vanish. The conserved momenta are $p=-6V\dot\alpha/N$, $Q=V(F\dot\chi+b_j\dot\sigma)/N$, $R=V\dot\xi/N$. The first is conserved on the constraint surface because the Hamiltonian is $N/V$ times
$$
 C_j=-p^2/12+\tfrac12\left[(p_s-Qb_j/F)^2/D+Q^2/F+R^2\right]=0 . \tag{2}
$$
Here $p_s=V(\dot\sigma+b_j\dot\chi)/N$. Take $p<0$ and $p_s-Qb_j/F>0$. Require $W(s)=p^2/6-Q^2/F(s)-R^2>0$ over the full interval for all candidate laws. For $h\le1/8$, $|B|\le1/4$, $Q>0$, $|R|\le Q/2$, $-5Q\le p\le -4Q$, one has $F\ge\cos^2(1/4)>0.93$, $D>0.93$ and $W>Q^2$.

Equation (2) gives $p_s=Qb_j/F+\sqrt{DW}$. In proper time the volume rate is $-p/2$, and the clock rate is $\sqrt{W/D}/V$. Thus
$$
 \frac{d\alpha}{ds}=-\frac{p}{6}\sqrt{D/W},\qquad
 \frac{d\chi}{ds}=\frac{Q}{F}\sqrt{D/W}-\frac{b_j}{F}. \tag{3}
$$
The angular motion really changes. The geometry versus clock time changes from its uncoupled behavior through $D$ equally in each memory alternative. Energy density is $p^2/(12 V^2)$ by (2). An initial classical density cap $`\rho_*`$ requires $`V_{\rm in}\ge |p|/\sqrt{12\rho_*}`$. This is a classical initial volume bound. A hard volume bound on the quantum packet does not follow.

## 3. Quantum evolution without replacing stress by its mean

Choose $\sigma$ as internal time **before quantization** and work on a common expanding spectral sector of $(p,Q,R)$ strictly inside that domain. One may fix integer $Q,R$ by taking both angles compact and use a normalizable wave packet in $p$ with compact support. The reduced Hamiltonian is $-p_s$. All functions of the three conserved commuting momenta act by multiplication. There is no square-root ordering ambiguity for this particular reduction. Quantizing the unreduced constraint or choosing another clock is a separate question.

The exact conditional evolution over $[-2h,2h]$ is

```math
 U_j=\exp\!\left(i\int_{-2h}^{2h}\sqrt{D W}\,ds\right)
                 \exp\!\left(iQ\int_{-2h}^{2h} b_j/F\,ds\right). \tag{4}
```

Both factors have unit modulus. The first can move the background packet substantially. At fixed $Q$ the second is scalar on the remaining background. Every initially independent memory therefore factors out at the end, for arbitrary mixed states of the permitted background at that charge. This is exact in the reduced quantum model. No overlap of distinct metric packets was assumed. The [numerical check](results.txt) includes a common action change of about 36 radians for an illustrative packet and unit final purity of the initially pure memory, to numerical precision.

**Why a removable term can be observed.** The common readout basis is prepared and compared at the entrance and exit of the clock interval. An angular translation by $L_j$ multiplies a charge eigenstate by a phase. Redefining the angle separately in each branch also transforms an operator mixing branches. For instance the off-diagonal matrix unit acquires the relative angular translation between its two labels. Keeping the original physical measurement means keeping this endpoint rotation in the new variables. Dropping the rotation changes the experiment. Without interbranch preparation and readout, all that is left is a coordinate change. The protocol uses a phase reference for its degenerate memory, held fixed across laws.

**Fluctuating charge.** Define $I_j=\int b_j/F$. The factor multiplying each memory coherence $jl$ is

```math
             \sum_q \Pr(Q=q)\,\exp[iq(I_j-I_l)] .
```

This follows by tracing the common commuting evolution in (4). Its magnitude is one precisely when all occupied phases agree modulo $2\pi$. Exact protection can fail solely through charge preparation. With zero charge, the interaction changes the clock and gives no relative phase.

## 4. What has been joined?

The [finite construction and price](Price.md) give three orthogonal memory outputs with one common setting, and a separate asymptotically optimal design. [Locality](Local.md) asks what happens when only part of space is covered. [Projective reconstruction](../Ratio/README.md) asks what the phase integral tells us about a profile beyond the three candidates. The [angular current approach](../Angles/README.md) spends different resources. Its readout cannot be substituted into equation (4).

The equality of backgrounds is a symmetry of this particular interaction. Backreaction and loss of interference are logically distinct. An unmodeled environment measuring $\chi$ itself during the pulse would break the shift equivalence. Preparation, collection of a delocalized logical memory, and fabrication of the required cross coupling remain separate physical problems.

**Context.** Removing a derivative coupling by a local rotation and transforming the readout has precedents in other systems. Compare [spin-orbit control of a quantum dot](https://arxiv.org/abs/1312.7254) for a different closed protocol. No priority or physical equivalence to that system is claimed.

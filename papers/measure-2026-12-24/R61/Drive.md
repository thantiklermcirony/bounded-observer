# A gravitational readout from fields released at rest

**R61 · A finite-time result for Einstein gravity and a family of matter laws**  
[Guide](README.md) · [How to recover the sign with a reference](UHL.md) · [Switch equations](Exchange/README.md) · [Receiving ball](Ball.md) · [Reproduction](Checks.md)

Can a spatially bounded recorder react to information carried by distant fields while its energy supply, the response of the supply and the spacetime all obey a single initial-value problem?

This paper gives one classical construction in three spatial dimensions with no translational symmetry. The two initial states agree in their metric, extrinsic curvature and complete stress tensor. All normal velocities vanish. The receiving pair has zero initial derivative energy, including at the distant sources. A change in the *relative sign* of two remote preparations is the only difference. No external clock or spacetime-dependent coupling is switched on.

We work at small but nonzero strength $\epsilon$. In a fixed ball over a fixed time interval, freely falling observers distinguish the two preparations by an invariant curvature reading. We derive the leading response for an entire class of field metrics. A second preparation in the same theory, using an uncoupled field, accounts for where the receiver energy comes from.

## 1. Result and its limits

Use signature $(-+++)$, $8\pi G=1$, vanishing cosmological constant and the smooth target metric

```math
 dC^2+dK^2+dS^2+|dF-JF\,A|^2,\qquad
 F=(M,B),\qquad J(M,B)=(-B,M).
```

$A$ is a smooth real one-form on a patch of the **two-dimensional space of possible values of the controls** $(C,K)$. It pulls back along the fields to spacetime. The scalar $S$ is a spare. The action adds the matter Lagrangian $`-\tfrac12 g^{\mu\nu}(X^*G)_{\mu\nu}`$ to $R/2$, integrated with spacetime volume. Here $G$ is the target metric. This positive target makes the kinetic energy positive. Gravity, the kinetic law, the initial preparation and the existence of these species are assumptions.

Choose any base point of the controls as $(0,0)$. Let $dA=f(C,K)dK\wedge dC$ and $\lambda=f(0,0)$. With the launch specified below, let $u$ be the unit velocity of an observer released along the initial normal, let $s$ denote elapsed proper time, and put
$$
 \mathcal R=R_{\mu\nu}u^\mu u^\nu .
$$
It is the trace of the tidal tensor in the observer's rest frame. This defines a local observable. The observer trajectories are test geodesics, with no model of the electronics needed to estimate this trace.

**Center.** Uniformly on $11/4\le s\le13/4$, for the two signs of the second port,
$$
 \mathcal R_+(s)=\epsilon^4\lambda^2(s\beta/3)^2+O(\epsilon^5),\qquad
 \mathcal R_-(s)=O(\epsilon^6),\qquad 3/8\le\beta\le1 .
$$
In particular the normalized contrast at $s=3$ tends to $\lambda^2\beta^2$. This tests the magnitude of an internal curvature. It does not identify its orientation.

**Finite aperture.** For $`A=K\,dC`$, for every sufficiently small positive $\epsilon$, throughout the same proper-time interval and for every release point of reference radius at most $1/5$,

```math
 \boxed{\quad \mathcal R_+>0.11\,\epsilon^4,\qquad
           0\le\mathcal R_-<10^{-6}\epsilon^4.\quad}
```

An instrument with absolute error below $0.05\epsilon^4$ can use threshold $0.055\epsilon^4$. The threshold uses the known launch scale. The proof gives existence of a small-strength range, without an explicit upper endpoint or achievable instrumental precision.

**History.** For this linear connection the gravitational fields agree on an initial open interval across space. The two classical evolutions subsequently differ. The energy deposited in $F$ in the adding trial is of order $\epsilon^4$, and the controls supply this energy to leading order. The common initial matter energy is of order $\epsilon^2$.

**Interpretation.** A local spatially Euclidean approximation is accurate to the order used to calculate the signal. It is flattening the *internal connection* everywhere that would lose the response. The calculation distinguishes these two operations. It supplies no inference that physical space has a preferred curvature sign.

## 2. A preparation that costs no initial energy in the output pair

Changing field coordinates $F\mapsto e^{J\chi(C,K)}F$ replaces $A$ by $A+d\chi$. In a rectangle choose the frame
$$
 A=a(C,K)dC,\qquad a(C,K)=\int_0^K f(C,q)dq .
$$
Indeed the difference from any other potential with the same curvature is closed and hence exact there. This fixes how a constant initial $F$ is to be compared between frames. In particular it is parallel along $K=0$ and along every line of fixed $C$. Choosing $F$ constant in a different arbitrary frame without transforming the preparation could load energy in advance.

Let $r=|x|$, $\omega=x/r$ on the initial $\mathbb R^3$. All coordinates are reference labels for constructing data. Use the smooth step

```math
 L(z)=\frac{\ell(z)}{\ell(z)+\ell(1-z)},\qquad
 \ell(z)=\begin{cases}\exp(-1/z)&z>0,\\0&z\le0.\end{cases}
```

Write $b_{p,q}(u)=L((|u|-p)/(q-p))$, and set

```math
 \begin{aligned}
 d_\pm&=(\omega_1\pm\omega_2)/\sqrt2,\quad
 \sigma=\mathrm{sgn}(\omega_1\omega_2\omega_3),\\
 h&=\prod_{v\in\{\omega_1,\omega_2,\omega_3,d_+,d_-\}}b_{1/16,1/8}(v),\qquad
 \beta=\frac1{4\pi}\int_{S^2}h\,d\Omega ,\\
 P_+&=1,\qquad P_-=\mathrm{sgn}(\omega_1^2-\omega_2^2).
 \end{aligned}
```

The product has five indexed factors including at coincident values. The nonzero regions with $|\omega_1|>|\omega_2|$ and $|\omega_1|<|\omega_2|$ are the two ports. Put

```math
 \begin{aligned}
 c(x)&=L(2(r-1))L(2(5-r))\,\sigma\prod_{i=1}^3 b_{1/64,1/32}(\omega_i),\\
 k_\pm(x)&=L(2(r-2))L(2(4-r))\,(r^2/9)\,\sigma h P_\pm .
 \end{aligned}
```

The signs are multiplied by functions zero on neighborhoods of their jumps. Set the profiles to zero near the origin. On each component of the support of $k$ the field $c$ is constant $+1$ or $-1$ with a buffer. Thus $`k\,dc=0`$. Each of the five axial coordinates of a uniform sphere point has uniform distribution on $[-1,1]$. The union bound on the five bands where the step may be below one proves $\beta\ge3/8$, without an independence assumption.

Launch at rest,
$$
 C=\epsilon c,\quad K=\epsilon k_\pm,\quad S=0,\quad F=(1,0),\quad
 nC=nK=nS=nF=0 .
$$
Here $n$ is the future unit normal. There is no initial covariant derivative of $F$ since $a(C,0)=0$ and $`K\,dC=0`$. This statement includes both the ordinary first derivatives and the connection in the specified frame. All initial stress entries agree between trials. Flipping the sign of the second port preserves even the gradient products of $K$. There is no copy of the bit in the local initial data of the receiver.

For a control trial in this same theory launch $S=\epsilon k_\pm$, $K=0$ instead. Now $F=(1,0)$ and $K=0$ remain exact solutions since their current vanishes. $S,C$ gravitate as ordinary free scalars. The inactive preparation has the identical initial geometry, total energy and stress.

## 3. The Einstein initial data and development

Choose zero extrinsic curvature and spatial metric $\gamma=\psi^4\delta$. This is an asymptotically Euclidean boundary condition and a restricted choice of geometry. The sources have no initial normal momentum. With $H=|\nabla c|^2+|\nabla k|^2$ in the reference metric, the energy constraint reduces to

```math
 -8\Delta\psi=\epsilon^2 H\psi,\qquad
 \psi(x)=1+\frac{\epsilon^2}{32\pi}
           \int \frac{H(y)\psi(y)}{|x-y|}\,d^3y .
```

The integral operator without $\epsilon^2$ has finite supremum norm since $H$ is smooth and compactly supported. At small strength the Neumann series gives a unique bounded solution, $\psi\ge1$ and $\psi-1=O(\epsilon^2)$. Elliptic regularity, or local derivative estimates applied successively to this equation, give smoothness and the same order in each fixed derivative norm. The complete data solve both constraints exactly. The common initial proper matter energy is $\tfrac12\epsilon^2\int H\psi^2d^3x$. The geometric ADM mass parameter, twice the $1/r$ coefficient in $\psi$, is $\epsilon^2\int H\psi/(16\pi)$. We do not equate this length with the matter energy in the chosen units.

Use wave coordinates with initial lapse one and zero shift. Set the first time derivatives of the spatial metric from the zero extrinsic curvature and the remaining derivatives from the four wave coordinate conditions. They are $O(\epsilon^2)$. The wave-map equation and trace-reversed Einstein equation are

```math
 \square_g X^a=-\Gamma^a_{bc}(X)\,\partial X^b\cdot\partial X^c,\qquad
 R_{\mu\nu}=\partial_\mu C\,\partial_\nu C+
 \partial_\mu K\,\partial_\nu K+\partial_\mu S\,\partial_\nu S+
 D_\mu F\cdot D_\nu F ,
```

where $X=(C,K,S,F)$ and $\Gamma$ is for the target. The equations give a diagonal quasilinear wave principal part in reduced form. Their nonlinearities are smooth near the initial constant solution and quadratic in first derivatives. Conservation follows from the matter equations, so the contracted Bianchi identity propagates wave gauge from the constrained data.

Here is the finite slab estimate used below. Work up to coordinate time 4. On a ball large enough for the backward cones, extend the small perturbation smoothly to compact support in a larger ball for estimates on the reduced system. Localize on translated balls of fixed size to cover the asymptotic end. This avoids an unweighted global square-integrability assumption on a $1/r$ tail. The bound on the initial norms is uniform over the centers. Use, for example, 16 spatial Sobolev derivatives for the unknowns and 15 for their first derivatives. The commuted energy inequality for the wave system bounds the norm $Y$ by

```math
 Y(t)\le C Y(0)+C\int_0^t (Y+Y^2)\,dq
```

while the metric stays close to Minkowski and $Y\le1$. The linear term permits inclusion of undifferentiated fields relative to their constant values. This follows by differentiating the principal coefficients once in the energy identity and using the product and commutator bounds at this regularity. Small data, continuation and finite propagation therefore give a common smooth slab with $Y=O(\epsilon)$ and coordinate speeds below $11/10$. Localized extensions only need to solve the reduced equations outside the relevant cones. On overlaps uniqueness identifies the developments. Gauge propagation holds on the original domains.

For the wave reduction and propagation of gauge see [Choquet-Bruhat, §§VIII.3–4](https://academic.oup.com/book/56195/chapter/443488559). For the energy method see [Ifrim and Tataru, Theorems 1–4](https://arxiv.org/pdf/2008.05684#page=3). The latter present a first-order model. Here the first-order wave reduction uses the positive normal time and spatial gradient energy as symmetrizer. Smooth quadratic lower-order terms obey the same product bounds. The coupled estimates and launch conditions here are our application.

### An interval with identical gravitational histories

For the linear law $`A=\lambda K\,dC`$, sending $K\mapsto-K$ and $B\mapsto-B$ is a global target isometry. In the first port the two launches agree. In the second they are related by this isometry. Wherever $K=0$ both descriptions agree on the initial data. Opposite ports are separated in physical reference coordinates by at least $1/4$, since a separating plane $(x_1\pm x_2)/\sqrt2=0$ lies at least $2/16$ from each support on its side. For $0\le t\le1/10$ no backward ball of radius $1.1t$ sees both. By uniqueness and causal dependence the metric and the complete stress agree **everywhere** in that interval. All local time derivatives of the initial geometry consequently agree. This does not prevent an observer with access to the field values on both ports from distinguishing the preparations.

## 4. Derivation of the measured limit

The [exchange equations](Exchange/README.md) extend from $`A=K\,dC`$ by multiplying both driver sources by $f(C,K)$. With $j=(JF)\cdot DF$ they give

```math
 \square_g C=f\,j\cdot dK,\qquad \square_g K=-f\,j\cdot dC,\qquad
 \square_g F=(\nabla^\mu A_\mu)JF+2A^\mu J\partial_\mu F+A^\mu A_\mu F .
```

This includes the reaction on the controls. Let $U_p$ denote the three-dimensional free wave with initial displacement $p$ and zero initial speed in the reference coordinates. The slab estimates give

```math
 \begin{aligned}
 g&=\eta+O(\epsilon^2),\\
 C&=\epsilon U_c+O(\epsilon^3),\qquad K=\epsilon U_k+O(\epsilon^3),\\
 M&=1+O(\epsilon^4),\qquad B=\lambda\epsilon^2 b+O(\epsilon^3),\\
 b&=\tfrac12(U_c U_k-U_{ck}).
 \end{aligned} \tag{1}
```

Here $\eta$ denotes the Minkowski metric. Errors hold uniformly with at least two derivatives on the fixed domains. These are estimates for the coupled solution.

Apply the finite-time wave energy estimate successively. The metric perturbation has initial size $O(\epsilon^2)$ and quadratic source of that order. The potential $A$ and its first derivatives are $O(\epsilon^2)$. Hence $F-(1,0)$ starts zero and is $O(\epsilon^2)$, so $j=O(\epsilon^2)$. Both driver sources and the metric corrections to their flat equations are now $O(\epsilon^3)$. In the real component of $F$ the source is $O(\epsilon^4)$. In the other,

```math
 \square_\eta B=\lambda\epsilon^2\,dU_k\cdot_\eta dU_c+O(\epsilon^3).
```

The $`a\,\square_g C`$ term in $\nabla^\mu A_\mu$ is higher order. The main source is half $\lambda\epsilon^2\square_\eta(U_c U_k)$, and the initial derivative of this product vanishes. Subtraction of $U_{ck}$ imposes the blank initial state. Each comparison costs at most one Sobolev order through second derivatives of previously controlled fields. Starting at 16 leaves more than the required embedding margin. In the linear law $a=\lambda K$ the remainder in $B$ improves to $O(\epsilon^4)$.

This subtraction exposes a failed design. For disjoint profiles $ck=0$ the leading response vanishes wherever the freely propagated controls no longer overlap. Here we separate initial **gradients** while allowing a nonzero product of field values.

The [spherical calculation](Ball.md) proves that near the receiving window both free controls vanish, together with their derivatives. At the center $\partial_t b_+=-t\beta/3$ and $\partial_t b_-=0$. A normal geodesic initially at $x$ has position $x+O(\epsilon^2)$, time $s+O(\epsilon^2)$ and velocity $\partial_t+O(\epsilon^2)$ by integration of the geodesic equation. Thus
$$
 \mathcal R=(uC)^2+(uK)^2+|D_uF|^2
     =\lambda^2\epsilon^4(\partial_t b(s,x))^2+O(\epsilon^5).
$$
For the cancelling center the squared quantities are each $O(\epsilon^6)$ or smaller. The finite-ball claims follow from the uniform strict margins in Ball. The observer needs a known release time and a launch calibration. No simultaneous operation at the two ports is required at the read.

For $a=\lambda K$ the central result is sharper. Reflecting any spatial axis and changing both control signs fixes the initial data and the equations. The central geodesic therefore has $C=K=0$. In the minus trial the exchange of axes one and two together with $K,B\mapsto -K,-B$ also preserves the data. Hence $B=0$ along the center and $\mathcal R_-=(uM)^2=O(\epsilon^8)$. The adding trial has error $O(\epsilon^6)$ about its leading curvature.

## 5. The energy supply in the same evolution

Use normal energy on wave-coordinate slices, $E_Z(t)=\int T_Z(n,n)dV_\gamma$, and compare the adding trial to its inactive spare trial. Throughout the slab all matter derivatives have bounded common support by finite propagation. At $t=3$ in the adding trial the output pair has

```math
 E_F(3)=\frac{\lambda^2\epsilon^4}{2}
 \int_{\mathbb R^3}|db-U_k\,dU_c|_{\rm E}^2(3,x)d^3x+O(\epsilon^5).
```

The subscript E is a sum of squares over time and spatial components in the limiting orthonormal frame, as appropriate for energy. The coefficient of $\lambda^2\epsilon^4$ exceeds $0.0018$ by integrating the time component over radius $1/5$, using [Ball](Ball.md). The entire integral is finite. Initially $E_F=0$ and in the spare trial it stays zero. The deposited energy requires a real change in the controls.

To quantify this, compare geometries using the common initial wave coordinates. Initially they agree exactly. Identify the inactive $S$ with active $K$ for the comparison. The controls agree to order $\epsilon$ and differ by $O(\epsilon^3)$, including derivatives. Their quadratic source products differ by $O(\epsilon^4)$, and the output stress is itself $O(\epsilon^4)$. Subtracting the reduced metric equations and using the same finite-time estimates gives $g_{\rm active}-g_{\rm spare}=O(\epsilon^4)$ with first derivatives. The term from changing inverse metric in the principal part is a smooth small coefficient multiplying the metric difference, since the second derivatives of the spare metric are bounded.

For the total matter tensor use the identity
$$
 \nabla_\mu(T^{\mu\nu}n_\nu)=T^{\mu\nu}\nabla_{(\mu}n_{\nu)}.
$$
The normal deformation is $O(\epsilon^2)$ in each trial and its difference is $O(\epsilon^4)$. Total stresses are $O(\epsilon^2)$ with difference $O(\epsilon^4)$. Integrating and subtracting with the respective volume forms, the total matter energies differ by $O(\epsilon^6)$. There is no boundary flux at large spatial radius. Consequently
$$
 E_{C,K}^{\rm active}(3)-E_{C,S}^{\rm spare}(3)=-E_F(3)+O(\epsilon^6).
$$
The reaction is included without assigning a conserved absolute energy to a time-dependent local matter sector. This is a finite-time comparison with a particular physical control, on the stated slicing. The energy and stress of a subsequent measurement apparatus remain outside the model.

## 6. A test of the law, and a test it cannot pass

At any accessible base point $p$ of the control plane the same protocol gives
$$
 \lim_{\epsilon\downarrow0}
 \frac{\mathcal R_+(3)-\mathcal R_-(3)}{\epsilon^4\beta^2}
 = f(p)^2 .
$$
By shifting the common initial background and transporting the same calibration as in §2, vanishing of this response at **every** point of a patch is equivalent to vanishing curvature there. On a simply connected patch this is equivalent to a choice of axes in which the connection vanishes. A flat connection on a multiply connected domain can have global holonomy which these local trials do not test. The square cannot determine an orientation. For example $A$ and $-A$ are related by reversing $B$ and have identical stress in corresponding trials.

In the linear family, the whole set of initial geometric data and initial stress is independent of $\lambda$. The scaled response varies continuously as $\lambda^2$. Therefore requiring consistent initialization, dynamical operation, a local signal, a finite supply and gravitational backreaction does **not** select one interaction. Even fixing the weak coefficient leaves higher derivatives of the interaction undetermined. There is a concrete way of discriminating laws once the fields and calibration are supplied, and a counterexample to uniqueness from those requirements alone.

The model is not the late expanding experiment of [R60](../R60/README.md). Here the region is genuinely bounded in three directions, the initial data are asymptotically Euclidean, and the controlled evolution is classical for a finite time. The quantum [pump calculation](Quantum/README.md) uses a different encoding. Combining those two descriptions, fixing the physical law and connecting the fields to actual laboratory species remain open.

[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A quantum message carried by gravitating matter

**Daniel John Murray · Bounded Observer R123 · Research draft · 25 December 2026**

[Overview](../README.md) · [Two indistinguishable histories](History.md) · [Durable records](Pointer.md) · [Transfer theorem](Transfer.md) · [Detector and error bounds](Readout.md) · [Tests](../../../../papers/records-2026-12-25/Inside-R123/Crossing/check.py)

Take a patch of matter with a stationary internal register. Let a stream carrying another internal register cross it. A local interaction can transfer a quantum state between them. A second patch farther along the stream receives it. Here the clock that determines whether the stream gets that far contributes to the same gravitational constraint as the apparatus.

The construction has a strong restriction. Radiative energy travels on both message alternatives, including a blank run. The sign or qubit occupies **degenerate internal modes**. It has no extra mass and produces no extra delay. The carrier energy and pressure are real sources of the expansion. Changing them changes the transmission. This gives an exactly solvable sector for comparison with a dispersive channel in which different messages or settings change the stress.

## 1. A material chart

Use signature $(-,+,+,+)$, $\hbar=c=1$, Einstein term $\mathcal R/(2\kappa)$, vacuum energy density $\lambda>0$, and a three-torus of coordinate side one. Flat homogeneous geometry, expansion and the matter content are inputs. Introduce three circle-valued dust labels $X,Y,Z$ and a real material phase $T$. The choice of a real lift of this last variable is important. The tags can distinguish different passages of the same beam. A compact phase with winding boundary conditions would be another quantum problem.

Write the vector density

```math
 J^\mu[A,B,C]=\widetilde\epsilon^{\mu\nu\rho\sigma}
                    \partial_\nu A\,\partial_\rho B\,\partial_\sigma C ,
 \qquad \widetilde\epsilon^{0123}=1 .
```

It has zero ordinary divergence identically. Use $N=J[X,Y,Z]$. For the two beams along the first axis use $J_\pm=J[X\mp T,Y,Z]$, with the other four obtained by cyclic permutation. This is a collimated medium with shared material coordinates. The six beams do not have six independently variable clock origins. For the metric determinant use $g_{\rm met}$. Include the densities
$$
 \mathcal L_{\rm host}=-\lambda\sqrt{-g_{\rm met}}-m\sqrt{-g(N,N)}
       +\sum_{j=1}^6\frac{e_j}{2\sqrt{-g_{\rm met}}}g(J_j,J_j).
$$
The multipliers impose nullity. We use the branch $e_j>0$ with positive dust mass $m$. The use of conserved material-coordinate currents is related to [Brown's fluid action](https://arxiv.org/abs/gr-qc/9407008). See [Bičák and Kuchař](https://arxiv.org/abs/gr-qc/9704053) for a different canonical treatment of null dust. The shared labels, phase and gates here are choices of this model.

On $ds^2=-n^2dt^2+a^2d\mathbf x^2$ set $(X,Y,Z)=\mathbf x$, $T=T(t)$ and $\dot T=n/a$. Then $N=(1,0,0,0)$ and $J_\pm=(1,\pm\dot T,0,0)$. The clock measures conformal travel. The free homogeneous beam Lagrangian is
$$
 \sum_j\frac{e_j}{2na^3}(-n^2+a^2\dot T^2).
$$
Take $e_j=a^2P/6$. The momentum of $T$ in this free theory is $P=\sum_j e_j\dot T/(na)$. Solving on the positive branch gives the first-order term $P\dot T-nP/a$. Retain equal loads, an isotropic solution of the full equations. Each orthonormal beam energy density is $P/(6a^4)$. The six fluxes cancel in pairs and their combined principal pressures are $P/(3a^4)$ along all axes. The dust density is $m/a^3$. These follow by varying the spacetime metric before restricting it. In particular a beam contributes $e_j J_j^\mu J_j^\nu/(-g_{\rm met})$. Individual stresses are covariantly conserved on the homogeneous branch with constant $P$. The Einstein equation is
$$
 H^2=\frac{\kappa}{3}\left(\lambda+\frac{m}{a^3}+\frac{P}{a^4}\right).
$$
The material Euler equations hold as well. With the multipliers on shell, the covariant divergence of the total host stress vanishes. The coordinate variation identity equates this divergence, up to density and sign convention, to the four material variations times the independent gradients of $T,X,Y,Z$. Thus all four variations vanish. We do not assume arbitrary independent beam perturbations preserve this solution.

## 2. Interaction without an imposed switch in coordinate time

One pair of complex fields $A,B$ describes a stationary tag and a right-going tag. Duplicate the pair for two distinguishable modes called rails. Use the following first-order tag density per rail, with the symmetric first-order derivative $i\bar A\overleftrightarrow{\partial_\mu}A/2=i(\bar A\partial_\mu A-A\partial_\mu\bar A)/2$,

```math
 \mathcal L_{\rm tag}=
 N^\mu\frac i2\bar A\overleftrightarrow{\partial_\mu} A
 +J_+^\mu\frac i2\bar B\overleftrightarrow{\partial_\mu} B
 -(J_+^\mu\partial_\mu X)\,i\left(g\bar B A-\bar g\bar A B\right).
```

Here $g$ denotes the coupling, with arguments $X,W=T-X,Y,Z$ on the chosen material patch. Use a smooth bounded function or the piecewise limit in the examples, supported inside one passage. Select an ordinary lift of $X$ on each interaction patch. Periodic coordinates across the seam are defined by extending that patch, not by repeating the gate each lap. Material clocks identify which elements interact.

**Why the zero incremental stress is consistent.** This density has no metric dependence. More is required because it depends on the fields defining the host flow. Substitute material coordinates $(T,X,Y,Z)$ as integration variables on a patch with nonsingular Jacobian. The first current differentiates along $\partial_T$ at fixed $X,Y,Z$, the second along $\partial_T+\partial_X$. The factor $J_+^\mu\partial_\mu X$ is the oriented Jacobian. The action in the new variables has no dependence on the embedding. Equivalently the diffeomorphism identity of this sector alone gives
$$
 E_T dT+E_X dX+E_Y dY+E_Z dZ=0
$$
on the two tag equations and their conjugates. Independence of the four gradients forces all four variations to vanish. This works with transverse profiles in the shared-coordinate model. It would fail as an argument for independent unconstrained flow labels. The absence of a momentum kick is built into this matter action. The calculation checks that the assumed absence does not conflict with its equations.

In crossing coordinates $X,W$ on one ray, the amplitude equations reduce to
$$
 \partial_W A=-\bar g B,\qquad \partial_X B=g A.
$$
Their local conservation law is $\partial_W|A|^2+\partial_X|B|^2=0$. Characteristics travel along dust and beam trajectories. The [transfer theorem](Transfer.md) solves the boundary problem without replacing the crossing by a point gate.

## 3. Quantizing the clock with the interaction still present

Use the material interaction representation, with $A$ labeled by $X$ and $B$ by $W$ modulo one along each ray. For the free streams these amplitudes are constant. In the one-particle space the generator $h(T)$ sends $A(X)$ to $i g(X,T-X) A(X)$ on the ray $W=T-X$ and $B(W)$ to $-i\bar g(X,T-X)B(W)$ on $X$. Transverse coordinates are the same on each side. This bounded self-adjoint operator has norm at most $\sup |g|$ because the relabeling preserves measure. Use the number-conserving second quantization with zero vacuum energy, or work directly in the invariant one-excitation sector. This is an internal tag theory. Its vacuum is the empty tag state, not a filled sea of relativistic field modes. A host with no excited tags still has the full dust and radiation stress.

In the homogeneous reduction the tag term in the action includes $-\dot T h(T)$ in addition to the canonical kinetic term. This sign follows also by substituting $B(t,x)=b(t,T(t)-x)$, for which the convective derivative removes the shift term. Thus the canonical momentum of $T$ is shifted by $-h(T)$. It is the **kinetic** momentum $\Pi=p_T+h(T)$ that enters the radiation density. Using $p_T$ alone would change the gravitational constraint.

On $L^2(\mathbb R,dT)$ tensored with the tag space let $U$ solve
$$
 iU'(T)=h(T)U(T),\qquad U=I\ \text{before the first crossing}.
$$
As multiplication operators,
$$
 \Pi=-i\partial_T+h(T)=U(-i\partial_T)U^\dagger .
$$
This fixes the domain by unitary equivalence. The formula follows by differentiation, also for bounded piecewise profiles using weak derivatives. In particular the conjugation has no unaccounted vacuum phase in this quantization. Project onto $\Pi>0$. This subspace is the image under $U$ of the positive Fourier half-line. The kinetic energy is conserved in the reduced evolution. All moments of the homogeneous host stress at fixed volume depend on its spectral distribution. For a fixed distribution they are identical for every transmitted qubit. The gate changes the tag records at the expense of neither a different initial radiation load nor an extra vacuum pressure.

Take $u=3\log a$ with $a(0)=1$ and $C=\sqrt{2/(3\kappa)}$. Multiplying the flat lapse constraint by $2a^3$ gives
$$
 -p_u^2/C^2+2(\lambda a^6+ma^3+a^2\Pi)=0.
$$
Solve for negative $p_u$ and quantize the reduced root. On the positive kinetic subspace,

```math
 i\partial_u\Psi=C\sqrt{2(\lambda a^6+ma^3+a^2\Pi)}\,\Psi .
```

The sign choice, restriction to the homogeneous metric and reduced ordering are explicit assumptions. Only the tag fields can vary spatially on this branch. The operator is self-adjoint by spectral calculus at each volume and different volumes commute. The free conjugate momentum $p_T$ of a bare product state need not itself be positive on this subspace. One cannot freely prepare independent clock and tag wave functions in these coordinates and assume that constraint is respected.

For normalized spectral amplitude $f(P)$ on $P>0$ and a prepared internal state $\psi$, the solution is

```math
 \Psi(u,T)=U(T)\psi\,F_u(T),\quad
 F_u(T)=\frac1{\sqrt{2\pi}}\int_0^\infty f(P)
          e^{iPT-i\Phi(P,u)}dP,
```

```math
 \Phi(P,u)=C\int_0^u\sqrt{2(\lambda a^6+ma^3+a^2P)}\,dv,\qquad a=e^{v/3}
```

in the integral. This is a product in the transformed representation. The actual preparation has small early and late tails. A tag-only event at a fixed volume is represented by compression of its usual effect to the positive subspace. It has statistics

```math
 \Pr(E\mid u)=\int_{\mathbb R}|F_u(T)|^2
                  \langle\psi,U(T)^\dagger E U(T)\psi\rangle\,dT .
```

One can tensor an untouched reference system through this identity. Compression preserves positivity and the identity, but it need not preserve products of arbitrary effects. The readout below uses a single receiver measurement with a commuting inert reference. A physical implementation of every projected measurement is not derived.

The derivative that determines propagation is
$$
 \partial_P\Phi=\sqrt{3/\kappa}
 \int_{e^{-u/3}}^1\frac{ds}{\sqrt{\lambda+ms^3+Ps^4}} .
$$
This is the same conformal distance as the gravitational background at kinetic momentum $P$. It now appears as a phase derivative in a normalizable quantum state. The [readout calculation](Readout.md) keeps its dispersion and all clock tails.

## 4. What this joins and what it assumes

* Spatial propagation, finite local mixing, entangled state transfer, a matter clock with nonzero energy spread and a gravity-sensitive readout occur in one reduced solution. The dust is comoving and freely falling. The model has no fixed mechanical delay plate.
* Stress fluctuations of the homogeneous kinetic load are included in the spectral superposition. The solution makes no field-theoretic estimate of inhomogeneous metric fluctuations or a renormalized stress of dispersive particles. Vanishing incremental tag stress follows from the specified metric-independent action and the chosen quantization in material variables. It is not a general result for light, phonons or electronic memory.
* At specified material times the gates have strict characteristic support. The positive-energy clock cannot have sharp compact support in its conjugate time. The [finite error bounds](Readout.md) make the distinction quantitative. An exact eternal switch of a fixed projection under a time-independent positive Hamiltonian is not assumed.
* The spatial coordinate chart, the orthogonal beam configuration, valid matter labels, the lifted phase, the Einstein action, the degenerate tag algebra, a common gate calibration and the probability rule are supplied. The solution describes a special matter sector inside standard gravity. It neither selects general gravitational dynamics nor accounts for the creation of blank registers.

[Calculation map](../Checks.md) · [Separate mechanical study](../Recoil/README.md)

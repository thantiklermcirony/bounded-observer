[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When two conserved quantities make quantum clocks agree

**Bounded Observer · 21 December 2026 · Finite quantum theorem and failure case**  
[Guide](README.md) · [Quantum records](Pair.md) · [Classical charge test](Charge.md) · [Checks](../../collection/Record-Law/clock.py) · [Results](../../collection/Record-Law/clock.txt)

## 1. Why a second quantity matters

The classical calculation uses a rod shift charge to test local consistency on suitable initial slices. Does the same idea remove dependence on the clock schedule in a quantum system? In a finite system with a uniform clock reading and one spatial harmonic, **one conserved quantity is insufficient, and two specified ones suffice**. The sufficiency result allows any finite dimension for the system being observed. More harmonics create a new obstruction.

The finite conditional system uses the quantum dynamics permitted by [the paired-control argument](Pair.md). Clock settings here are parameters with controllable paths. A physical quantum system implementing the clock, including its energy cost and precision, has yet to be derived. This calculation does not quantize the metric in [Selection](Selection.md).

## 2. A quantum version of the charge calculation

On a simply connected open set of clock readings $T$ take a twice continuously differentiable Hermitian generator $H_f(T)$, linear in the prescribed clock velocity $f$. Let $i\dot\psi=H_{\dot T}(T)\psi$ with $\hbar=1$. Denote by $\partial_f$ an ordinary directional derivative at fixed direction, and define
$$K_T(f,g)=\partial_f H_g-\partial_g H_f+i[H_f,H_g].$$
This measures the generator of the difference between two orders of small updates, up to the orientation of the loop. Vanishing is the integrability condition for the unitary transport. For related multi-time consistency conditions with different clock variables, see [Petrat and Tumulka](https://arxiv.org/abs/1308.1065).

Give a continuous relabelling symmetry with vector field $b(T)$ on the clock parameter space, flow $S_\sigma$, and representation $U_\sigma=\exp(-i\sigma D)$ on the quantum system with fixed Hermitian $D$. Require covariance
$$H_{(dS_\sigma)f}(S_\sigma T)=U_\sigma H_f(T) U_\sigma^\dagger.$$
The charge that combines the compensating motion of the system and its reference is
$$Q_b=H_{b(T)}-D.$$
Direct differentiation gives
$$\boxed{\partial_f Q_b+i[H_f,Q_b]=K_T(f,b(T)).}\tag{1}$$
Indeed the covariance derivative is $\partial_b H_f+H_{(db)f}=-i[D,H_f]$. Insert it into the charge derivative. The left side of (1) is the operator whose expectation gives the rate of the charge. This is the finite quantum counterpart of the compensating charge in [the classical calculation](Charge.md). Neither calculation assumes a pre-existing metric on a space of all possible observations.

Assume the expectation is conserved on a set of states whose probabilities determine Hermitian operators, for every allowed update direction spanning the tangent space. Then $K_T(f,b)=0$ for every $f$. One may use a spanning open cone of forward clock motions. The statement concerns the full operator, including any scalar offsets to which an absolute charge meter responds. If only differences between expectation values on different states are observable, the same argument determines the operator up to a scalar. A scalar curvature leaves observable density matrices path independent on a simply connected domain but can leave phases detectable by extra coherent reference paths.

## 3. The one-harmonic theorem

Let $T=(s,a,b)$ denote the profile $s+a\cos x+b\sin x$ on a circle of material labels. For this section use $b$ also as a scalar coordinate. The two symmetry directions are
$$e_s=(1,0,0),\qquad A T=(0,-b,a).$$
The first translates the common time and the second rotates the pattern by shifting the material origin. Assume the covariance of section 2 for both, with fixed generators $D_s,D_x$. The corresponding conserved quantities are $Q_s=H_{e_s}-D_s$ and $Q_x=H_{AT}-D_x$.

At a nonconstant profile the two directions are independent. By (1) both are in the kernel of the alternating bilinear curvature. An alternating form on the one remaining direction vanishes. Hence $K=0$ for every such profile. Continuity covers the uniform profiles. Equivalently, an alternating operator-valued form whose kernel has codimension at most one is zero, regardless of the dimension of the quantum system.

To see global path independence, let $U(t,u)$ transport along a smooth family of paths $T(t,u)$ with common endpoints. Differentiate $U^\dagger(\partial_u U+iH_{\partial_u T}U)$ with respect to $t$. The result is $i U^\dagger K(\partial_t T,\partial_u T)U$, by the evolution equation and equality of the mixed derivatives of $T$. It vanishes. At the initial point the expression is zero, so the final unitary is constant across the homotopy. Simple connectivity supplies such homotopies for piecewise smooth paths. Noncontractible loops require their own global test.

## 4. Three two-qubit laws with identical initial infinitesimal dynamics

Use Pauli operators
$$X=\sigma_x\otimes\sigma_x,\quad Y=\sigma_y\otimes\sigma_x,\quad
Z=\sigma_z\otimes I,\quad G=\sigma_z\otimes\sigma_z.$$
They obey $[X,Y]=2iZ$ cyclically and $G$ commutes with all three. Take $D_x=Z/2$ and $D_s=0$. Define
$$W(T)=e^{-i(aX+bY)}e^{-isG},\qquad H^0_f=i(\partial_f W)W^\dagger.$$
The law $H^0$ gives exactly $W(T_{\rm end})W(T_{\rm start})^\dagger$. Both charges are conserved. In particular $Q_s=G$ and $Q_x=-W D_x W^\dagger$. All examples here are independent of the coordinate $s$ and covariant under material rotations. At $T=0$ they all give $f_sG+f_aX+f_bY$.

**A local failure.** Keep just that constant generator at all $T$, calling the law $H^1$. The curvature in the two pattern directions is $K(e_a,e_b)=-2Z$. On $T=(0,a,0)$ the advance along $e_a$ has charge rate $-2a Z$. The time charge $G$ is conserved. The material charge is not. Small patterned preparations detect this failure even though all initial generators agree at the uniform origin.

**A failure invisible to the first charge.** Set
$$H^2_f=H^0_f+\lambda(a^2+b^2) f_s W Z W^\dagger.$$
The material charge $Q_x$ is unchanged and conserved for every path since the added term commutes with it. In the frame $\psi=W\chi$, the remaining evolution is exactly

```math
i\dot\chi=\lambda(a^2+b^2)\dot s\,Z\chi.
```

The temporal charge is $G+\lambda(a^2+b^2)W Z W^\dagger$ and its expectation generally changes when the pattern amplitude changes. In this frame the curvature is $`\lambda\,d(a^2+b^2)\wedge ds`$ times $Z$. It vanishes at every uniform profile. Even exact comparisons confined to those profiles can miss it.

### Two forward-only paths

Start at zero with $\lvert+\rangle\otimes\lvert0\rangle$, where the first bit has positive $\sigma_x$ reading. Put $\lambda=1$, $A=\pi/4$, $S=4/\pi$. Both paths end at $(A+S,A,0)$.

1. Advance uniformly by $S$, then make a ramp with $a$ from 0 to $A$, $ds=da$.
2. Make the same ramp first, then advance uniformly by $S$.

The physical profile velocities are proportional to 1 and $1+\cos x$, both nonnegative. For law $H^2$ the rotating-frame phases are $A^3/3$ and $A^3/3+A^2 S$. Their difference is exactly $\pi/4$. Use the same final binary measurement on both paths, projecting onto the state predicted by law $H^2$ on path 1. The two positive probabilities are **1 and 1/2**. Under $H^0$ both probabilities equal $\cos^2(A^3/3)$ for that same measurement. No per-path adjustment of the readout is allowed. This tests path dependence in a possible finite quantum experiment. It does not show a difference between two actual clocks in nature.

## 5. How the conclusion can fail again

With two spatial harmonics the profile has five coordinates $(s,a,b,c,d)$. Use the same two symmetries, with rotation speeds 1 and 2 in the two planes. Put $r_1^2=a^2+b^2,\ r_2^2=c^2+d^2$. In an otherwise commuting system take

```math
H_f=G f_s+\lambda Z\,r_1^2\,d(r_2^2)[f],\qquad D_x=Z/2,\quad D_s=0.
```

Then $Q_s=G$ and $Q_x=-Z/2$ are conserved for all profiles, but

```math
K=\lambda Z\,d(r_1^2)\wedge d(r_2^2)
```

is generally nonzero. Starting from zero, grow the two radii to one in opposite orders, increasing the uniform component by one on each ramp to keep all local clock advances nonnegative. The two paths have identical endpoints and differ in their $Z$ phase by $\lambda$. At $\lambda=\pi/4$ the two final pure states from the previous input have squared overlap $1/2$.

This obstruction uses a dependence on the global harmonic amplitudes. It need not be a local spatial law. Additional spatial locality or access to additional charges might exclude it. The two-charge result by itself **cannot be extrapolated to the continuum**.

## 6. A way through the two-harmonic obstruction

There is a substantial difference between an arbitrary dependence on harmonic amplitudes and a curvature with the spatial form of the [classical bracket](Charge.md). Add a testable condition. At each starting state let the full quantum curvature be of **first spatial order** in the clock velocities,

```math
K_T(f,g)=\int (f\partial_i g-g\partial_i f)\,B_T^i\,dx.
```

The coefficients can be Hermitian matrices of any finite size and may depend on the background. The hypothesis excludes other spatial kernels and higher derivatives of the smearings, including possible quantum anomalies. No vanishing coefficient is assumed.

* **Any finite Fourier cutoff on a circle.** The same two charges now suffice, including the two-harmonic case. See [the finite proof](Modes.md).
* **Three-dimensional continuum of profiles.** Suppose time and all three shifts of the rod origin are exact covariances and the four corresponding charges are conserved. Work in one fixed finite quantum system with a smooth matrix-valued density $B_T$ depending continuously on the profile through the required derivatives. Allow all smooth spatial profile variations locally and exclude boundary terms. This can be formulated on a torus. Compact variations used below can be obtained by differences of positive advances. This is a continuum of controls. No limit of Hilbert-space dimension is being taken.

For the uniform time shift, (1) gives $K(f,1)=0$ for all $f$, so $\partial_i B_T^i=0$. For translation of the rod origin in direction $a$, the profile changes by $\partial_a T$ up to a common sign. Hence

```math
0=K_T(f,\partial_a T)=2\int f\,B_T^i\partial_i\partial_a T\,dx.
```

Consequently the Hessian of $T$ annihilates the three components of $B_T$ entry by entry. At a point where this Hessian is invertible, $B_T=0$. At any point a smooth local perturbation with arbitrarily small amplitude can make the Hessian invertible there. For example add a small multiple of a nonsingular quadratic form on a bump equal to one near the point, avoiding the finite set of determinant roots. The perturbation is only a choice of preparation in material labels. By continuity in the starting profiles the result extends to every profile. Thus the curvature vanishes on the entire tested domain. For a scalar component invisible to all meters the conclusion applies only modulo that component.

This deduction requires the first-order form and access to the continuous family of profiles. Establishing these assumptions for the quantum dynamics of the metric itself remains open. In particular a proof for each finite matrix dimension does not ensure a common domain of unbounded operators in a quantum field theory. The precise locality condition is now a target at which to try to break the programme.

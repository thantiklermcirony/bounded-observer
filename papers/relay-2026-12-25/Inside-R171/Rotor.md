# A clock that runs the exchange and comes back

**R171 · A closed model, with a locality limit** · [Wave argument](Exchange.md) · [Quantum test](Fock.md) · [Checks](fock.txt)

Can the proposed exchange be done by something inside the apparatus? Here is an autonomous controller in an exactly solvable class. Its clock comes back, including its quantum state. The input copies must already have a symmetry. The construction tests consistency of the proposed operation. It cannot establish the existence of that symmetry in nature.

## 1. The rotation

Let $u=(1,1,1)/\sqrt3$. Rotation by $\pi$ about $u$ is $2uu^T-I=M$. Take three copies of a set of identical linear oscillators. A common orthogonal rotation on the copy index of both positions and momenta preserves their summed quadratic Hamiltonian $H_0$. Let $L$ be its generator around $u$. For one classical triplet $L=u\cdot(Q\times P)$. Sum over internal labels. In the bosonic realization the circular combinations in the transverse plane pick up opposite phases. Their occupation difference is $L$ in units $\hbar=1$. The longitudinal combination is fixed. In particular $L$ has integer spectrum and commutes with $H_0$. These facts also hold on a fixed total occupation cutoff for identical number-conserving oscillators.

## 2. An internal classical controller

Take a rotor of inertia $I>0$, angle $\theta$ on a circle of length $2\pi$ and momentum $p$. Use a smooth periodic real coupling $g$ with mean $1/2$. It can vanish on an open arc. Define

$$
 H_{\rm joint}=H_0+\frac{(p+g(\theta)L)^2}{2I}.
$$

This Hamiltonian is time independent and bounded below for lower-bounded $H_0$. Both $L$ and $p+gL$ are constant along the classical flow. The angular speed is $(p+gL)/I$. Launch on the uncoupled arc with $p>0$. Each return of the rotor gives the extra signal rotation $\int_0^{2\pi}g(\theta)d\theta=\pi$. The ordinary free motion commutes and can be tracked separately. The rotor momentum, position on the circle and energy are restored. The signals remain available in their new ports.

## 3. Exact quantum reset

Use the periodic rotor $p=-i\partial_\theta$. Conditional on the integer signal eigenvalue $l$, the covariant derivative $p+l g$ is unitarily equivalent to $p+l/2$. Indeed $g-1/2$ is the derivative of a periodic real primitive, and a phase multiplication removes it. Define the squared operator by this equivalence, or work in each finite signal sector. At time $\tau=8\pi I$ its kinetic phase on rotor number $m\in\mathbb Z$ is

$$
 e^{-i4\pi(m+l/2)^2}=e^{-i\pi(2m+l)^2}=(-1)^l .
$$

It is independent of $m$, so undoing the phase multiplication changes nothing. The full propagator satisfies

$$
 \boxed{U(\tau)=e^{-i\tau H_0}e^{-i\pi L}\otimes I_{\rm rotor}.}
$$

Any initially separate rotor state returns exactly, with no final correlations, for every input signal in the specified sector. A smooth normalized wavefunction supported inside the uncoupled arc has finite rotor energy. The formula also holds for entangled inputs as a factorization of the propagator. A finite energy expectation does not imply finite Hilbert dimension or bounded energy support. At the intermediate times the controller can be entangled with the signal. Removing the free evolution requires a calibrated time comparison. For commensurate oscillator frequencies one can choose $I$ so the free evolution also revives.

[Quanta.rotor_phase](Quanta.lean) checks the integer identity. [fock.py](fock.py) tests 12,291 phase pairs and diagonalizes finite Fourier truncations with $g=(1-\cos\theta)/2$. This smooth test coupling has a zero at one point. The open arc example instead uses a periodic bump. The operator equivalence and physical model are written arguments.

## 4. How much of the nonlinear model can be implemented?

At constant coefficients the shear $W$ of [Form](Form.md) has a local canonical realization on source-free Abelian fields, with sufficient decay or compact variations and no boundary contributions. Take $k^A=\nabla\phi^A$, $B=\nabla\times\mathcal A$ and canonical momentum $D$ for $\mathcal A$. On the divergence-free surface consider the generator

```math
 S=-\tfrac12\int\phi^A k_i^B R_{AB}^T V_i\,d^3x
   -\tfrac1{4!}\int\mathcal B_{ABCD}\phi^A\epsilon_{ijk} k_i^B k_j^C k_k^D\,d^3x .
```

The scalar fields are unchanged since $S$ contains no scalar momenta. Variation in $\phi$ gives $\dot q=RkV+b$ by integration by parts, using skewness and both divergence equations. With the conventions $\dot D=-\nabla\times S_B$, $\dot B=\nabla\times S_D$, variation in $V$ gives $\dot V=\Omega$ since $L=JR$. Integrating for one unit produces the half correction in $W$. The flow preserves the divergence constraints. Thus on this local classical domain, if the complete signal Hamiltonian is the pullback of the rotation-invariant one, the **entire controller model** can be pulled back canonically with it. This construction explains the dressed exchange. Such constant-coefficient terms can be a change of variables. They do not by themselves prove a new physical interaction.

## 5. Why the controller does not settle the physics

The controller is a collective coupling to $L$, including its square. For spatially extended fields this is generally nonlocal. The example supplies a finite-mode apparatus, not a relativistic microscopic interaction. It neither prepares new copies nor switches them into the apparatus for free. It assumes a generator commuting with the free dynamics, access to a rotor and the specified couplings. A field-dependent shear can change constraints and acquire extra terms, and a canonical quantum implementation of an infinite-dimensional nonlinear map needs its own proof. The apparatus cannot pay an arbitrary mismatch while returning to the same state. [Whole](Whole.md) shows the severity of imposing one symmetry on complete interacting fields.

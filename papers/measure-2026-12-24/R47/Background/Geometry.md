Earlier programme note from `Inside-Learner/Gravity/Geometry.md`. Omitted local assets are identified by archive paths.

# A phase record in the gravitational constraint

## 1. Reduction and units

Take the free action in Return-Field, section 5 (archive file `../Earlier/Return-Field-Dynamics.md`) with $K,\kappa>0$, $\Lambda=0$. Use a flat three-torus with no other matter. Set $c=\hbar=1$. Write $\alpha=\log(a/a_0)$ and $V=V_0e^{3\alpha}$ for proper volume. The lapse is $N>0$. Retain the homogeneous field. For the product experiment restrict $U(4s)$ to $2s$ diagonal blocks of size two. This is an invariant **classical** restriction since the free homogeneous current times $V$ is constant in proper time. Spatial gradients and momentum flux vanish. The stress is isotropic. Quantize after these restrictions. This prescription does not identify the block subgroup with a normalizable sector of the larger quantum group.

Removing the gravitational boundary term gives
$$
L=\frac{V}{N}\left[-6K\dot\alpha^2+
\frac{\kappa}{2}\tau_{4s}((-iU^\dagger\dot U)^2)\right].
$$
With momentum norm dual to the normalized trace metric the lapse imposes

```math
-\frac{p_\alpha^2}{24KV}+\frac{\|p_U\|^2}{2\kappa V}=0,
\qquad p_\alpha=-12KV\frac{\dot\alpha}{N}.
```

Work on the nonzero expanding branch. Solve first with $\alpha$ as time and use the nonnegative Laplace–Beltrami operator $-\Delta$ for the matter momentum square, as in the rotor convention (archive file `../Earlier/Return-Field-Rotor.md`). On Haar measure
$$
i\partial_\alpha\Psi=\mathcal E\Psi,\qquad
\mathcal E=-p_\alpha=\sqrt{12K/\kappa}\sqrt{-\Delta}.
$$
These waves solve the constraint multiplied by $24KV$ with the indicated ordering. The branch, internal time and ordering are choices.

On a fixed $V$ slice the expansion and matter density are
$$
\mathcal H=\mathcal E/(12KV),\qquad
\rho=(-\Delta)/(2\kappa V^2)=\mathcal E^2/(24KV^2)=6K\mathcal H^2.
$$
The mean density depends on the **second** moment of expansion. The total material energy $\rho V$ decreases as $1/V$, appropriate to pressure equal to density. For classical trajectories at fixed $\mathcal E=E>0$, $dV/d\tau=E/(4K)$ in proper time. Reaching a given $V$ takes $4K(V-V_0)/E$. A larger load makes expansion faster and reduces this time. A quantum superposition has no single proper elapsed time from this formula.

## 2. Relative rotors

For pair $j$ put $e^{i\theta_j}=\det(U_{2j-1}^\dagger U_{2j})$. These phases survive common left and right changes within each pair. Defining the pairing and admitting relative comparisons are physical choices. The orthonormal waves $\prod_j e^{in_j\theta_j}$ with integer $n_j$ form an invariant subspace. A central velocity $I$ of unit norm in the two-channel normalized trace metric advances the determinant angle at rate two and traceless velocities do nothing. Each block's metric in the action has coefficient $1/(2s)$ relative to that metric. Each of the two blocks contributes $8s n_j^2$ to $-\Delta$. Thus
$$
\mathcal E(\mathbf n)=\Omega\sqrt{\sum_jn_j^2},\qquad
\Omega=\sqrt{192sK/\kappa}.
$$
Use $x=\Omega\Delta\alpha$ throughout. There is no additional $2\pi$. Increasing the number of pairs changes the normalization.

## 3. A controlled interaction in a fixed product basis

Use $s=2$ with momenta $k$ for the signal and $m$ for the pointer. Prepare $|+\rangle=(|12\rangle+|40\rangle)/\sqrt2$ for the latter. Let $|-\rangle$ denote the corresponding difference. The eigenfrequencies in units of $\Omega$ are

| Signal | $m=12$ | $m=40$ | Gap | Pointer at $x=\pi/2$ |
|---|---:|---:|---:|---|
| $0$ | 12 | 40 | 28 | $|+\rangle$ |
| $9$ | 15 | 41 | 26 | $|-\rangle$ up to phase |

The geometric condition is $V/V_0=\exp(3\pi/(2\Omega))$. The two relative phases are $e^{-28ix}$ and $e^{-26ix}$. Their state overlap has magnitude $|\cos x|$, giving optimal equal-prior success $(1+|\sin x|)/2$ at a known slice. A coherent equal superposition of the inputs produces one bit of entanglement entropy at the stated slice. A sum of independently evolving Hamiltonians would give the same pointer in both cases. Replacing $V$ by a prescribed common trajectory in the proper-time kinetic Hamiltonian would make just that change.

Projecting onto the two superpositions gives a perfect sign in principle. Measuring the pointer angle alone yields densities $(1\pm\cos(28\theta))/(2\pi)$. Classifying by the sign of the cosine gives $1/2+1/\pi$ success by integration. Both options assume a detector. Averaging over one whole uniformly unknown cycle of $x$ makes both pointer states identical. A volume event or phase reference still costs something. These predictions concern relational evolution in a homogeneous model. No spatial propagation has been derived.

## 4. Why the phase cannot drive a disjoint actuator under free evolution

Cut off a particular cell $A$. In its momentum basis the full relational evolution has the form

```math
W(x)=\sum_n |n\rangle\langle n|_A\otimes W_n(x).
```

The state of the remaining cells after tracing $A$ depends only on unnormalized blocks $\rho_{nn}=\langle n|\rho|n\rangle$. In each interval a block is conjugated by $W_n$. Any operation confined to the remaining cells transforms it by the same instrument applied to every block. This includes trace-decreasing outcomes with new choices from earlier reports. Induction proves that every unnormalized remote history depends only on the original diagonal blocks.

The local flip $|40\rangle\mapsto-|40\rangle$ interchanges plus and minus while preserving all the blocks, even for correlated inputs. It changes **no** future disjoint output or success probability. The same holds for unread local dephasing. Merely preserving marginal momentum probabilities need not preserve the blocks for correlated inputs.

The argument uses specified relational volumes or stopping choices from the other cells' reports. The flip commutes with the constraint, so it also leaves statistics of expansion and momentum-diagonal conditioning unchanged. Selecting on a measured sign in $A$, sending that result out, or supplying a control mixing different $n$ in $A$ lies outside this obstruction. This is precisely the difference between a phase the system has written and one it can use in a separate action.

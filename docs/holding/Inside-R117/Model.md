[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R117/Model.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When would repair imply a common wave cone?

[Overview](README.md) · [Harmonic threshold](Repair/README.md) · [Clock bound](Menu/README.md) · [Compensated carrier](Relative/README.md)

Two logically separate tasks are involved. First establish equality of speeds for every accessible polarization within each traveling group. Then show when sampling a finite number of directions decides a wave equation in all directions.

## 1. Frozen band

Use $n$ unconstrained scalar fields and their canonical momenta, three translation coordinates and a time coordinate. Freeze a positive local quadratic Hamiltonian for momentum and longitudinal gradient perturbations at one background. Its spatial covector $e$ enters as

```math
 K_e=\begin{pmatrix}C_e&B_e^\top\\ B_e&A\end{pmatrix}>0,\qquad
 J=\begin{pmatrix}0&I\\ I&0\end{pmatrix},\qquad M_e=JK_e .
```

Here $A$ is fixed and positive definite, $B_e$ is linear and $C_e$ is quadratic. For a first-gradient Hamiltonian density $F$, they are the momentum Hessian, mixed momentum-gradient Hessian contracted with $e$, and gradient Hessian contracted twice. These assumptions exclude constraints, dissipation, unobserved fields and frequency-dependent corrections to the principal part.

Similarity to $K_e^{1/2} J K_e^{1/2}$ gives a diagonalizable real spectrum with $n$ eigenvalues of either sign. In the quantized frozen massless band, use traveling Fourier modes at opposite momenta with positive excitation energies $\hbar p|\lambda|$, where $p>0$ scales the chosen covector. The two signs of $\lambda$ label the two traveling groups. Test within each group separately. A common frequency translation from the energy zero is irrelevant after fixing the interferometer phase. An equality decision requires no prior Euclidean distance between spatial points. Momentum labels and the time generator are inputs.

Two sufficient contracts at a sampled direction are as follows.

* For a fixed encoding with full speed support, dimension greater than half the traveling group and an unrestricted decoder, return the unknown state after a reported port at either of two consecutive harmonics. [The harmonic proof](Repair/README.md) also covers lower occupancies and multiple speeds.
* For every balanced pair, guarantee exact return of its actual phase after a reported port at any of $m$ scaled wave numbers, using a clock occupying fewer than $2^m$ energies prepared before the choice. The compared Hamiltonian must be the conserved carrier Hamiltonian. [The clock proof](Menu/README.md) also gives a finite-error bound.

Each contract forces equality within each sign, when its preparation and controls exist. A missing mode, extra time reference, different recovery target or internal compensating carrier invalidates the corresponding inference. None of these contracts follows just from the observer being finite.

## 2. Six tests per background

Let $u=\mathrm{tr}(M_e)/(2n)$ and $g=\mathrm{tr}((M_e-uI)^2)/(2n)$. They are linear and quadratic in $e$ respectively. Equal speeds within each sign are equivalent to $(M_e-uI)^2=gI$. Indeed with signed values $a,-b$ of equal multiplicity the shift is $(a-b)/2$ and the centered magnitudes are $(a+b)/2$. The converse follows from diagonalizability and the two signs.

Set $X=B_e-uI$. The two upper blocks of $(M_e-uI)^2-gI$ are
$$
 D=X^2+AC_e-gI,\qquad T=XA+AX^\top .
$$
They are quadratic and linear. Vanishing at a covector basis and its three pairwise sums forces both to vanish everywhere by polarization. The lower right is $D^\top$. Commuting $M_e-uI$ with its square gives the lower left block as $A^{-1}(DX-XD+TC_e)$, also zero. Hence all characteristic branches lie on
$$
                        (\lambda-u(e))^2=g(e).
$$
This allows a common tilt. The values of $u,g$ require actual speed calibration. Equality by itself does not determine them.

## 3. What this reaches

R116 gave the longer argument from a shared cone over an open set of backgrounds to a scalar action. In the regular first-gradient setting the longitudinal equations give a rank-one field/space factorization of the principal pencil, with the common quadratic spacetime form multiplied by an invertible field matrix. For the differentiability and normalization assumptions in that work, the local gradient dependence is restricted to a quadratic or determinant square root up to coordinate-field mixing and terms invisible to the principal symbol. This paragraph summarizes that earlier conditional result. The finite-energy arguments in this collection end at the common cone and do not use the action classification.

The underlying field content, Hamiltonian evolution, Born probabilities, accessible comparisons and requirement of perfect repair remain assumptions. Finite measured errors can constrain numerical splitting in a calibrated band. They cannot by themselves establish an exact equality at every scale. In particular the [closed-loop example](Geometry/README.md) has hyperbolic comparison geometry and two different local speeds. Identifying this geometry with physical propagation requires additional evidence.

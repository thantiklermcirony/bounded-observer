# Why the compensating node matters

**A finite-range obstruction using matrices and Stokes' theorem**  
[Three-port realization](Realize.md)

Let $U(k)$ be a finite-dimensional unitary for all $k$ on a full three-torus of twists. Require a finite number of integer Fourier marks. Suppose the eigenvalue-one space at zero is four dimensional. In that space the phase derivative is a nonsingular real Pauli frame on a spin tensored with the identity on a spectator qubit.

**Then $U$ has eigenvalue one at some other twist.** If all other such contacts are also isolated Weyl cones, the sum of their handedness, counting multiplicities, cancels the two copies at zero. The extra spectrum could be dark to the detector. This statement does not say every zero-phase contact is a Weyl cone.

The full-torus and finite Fourier hypotheses matter. Testing finitely many momenta alone does not establish unitarity between the tests. The result applies to a finite marked unitary whose twists are continuously tunable or algebraically specified. Standard discussions of Floquet doubling include [Sun et al.](https://arxiv.org/abs/1806.09296). The argument below handles finite Laurent matrices directly.

## 1. An elementary vanishing integral

For a smooth map $G$ of an oriented closed three-manifold into the invertible complex matrices put

$$
 \mathcal W(G)=\frac1{24\pi^2}\int\mathrm{tr}[(G^{-1}dG)^3].
$$

Products of forms include wedge products. The three-form on the group is closed. Indeed with $\omega=G^{-1}dG$ we have $d\omega=-\omega^2$ and $\mathrm{tr}(\omega^4)=0$ by graded cyclicity. Thus the integral is invariant under any smooth invertible homotopy by Stokes' theorem. It adds under block sums and vanishes on diagonal maps since each scalar one-form squares to zero.

Every invertible Laurent matrix with Laurent inverse has $\mathcal W=0$ on the torus. To see this, write $z_i=e^{ik_i}$. The matrix is invertible at every nonzero complex triple, so one can move the torus radially to $z_i=\exp(Ra_i+ik_i)$ for arbitrarily large $R$. First permute rows so all leading principal minors are nonzero Laurent polynomials, using ordinary elimination at $(1,1,1)$. A constant left multiplication does not change the integral. Choose a real vector $a$ separating the exponents in each of these finitely many polynomials. On the moved torus the largest exponential term of each minor uniformly dominates all others for sufficiently large $R$. Thus elimination without further pivots gives globally smooth lower-unitriangular, diagonal and upper-unitriangular factors. Contract the strictly triangular parts to zero while keeping the diagonal invertible. This proves vanishing without any global diagonalization of eigenvectors.

For a unitary Fourier polynomial the Laurent inverse is obtained by conjugate-transposing each coefficient and negating its mark. The two product identities on the whole torus imply identities of Laurent polynomials by Fourier uniqueness.

## 2. Charge of the isolated point

Interpolate $G(t,k)=U(k)-tI$ for $0\le t\le2$. The endpoints have zero integral. At $t=0$ this follows above. At $t=2$ contract the unitary term to zero. The only possible singularities have $t=1$ and eigenvalue one. If there were only the proposed contact at $k=0$, remove a small four-ball around it. Stokes' theorem forces the integral on the new boundary three-sphere to vanish.

In the fixed decomposition into the eigenvalue-one space of $U(0)$ and its orthogonal complement, the complementary block remains invertible near this point. Eliminate it by triangular factors. They contract to identity, and the complementary block extends over the ball. The remaining Schur complement has linear part

$$
 -(t-1)I+i[(V k)\cdot\sigma]\otimes I_2 ,
$$

where $V$ is real and invertible. The off-diagonal blocks vanish at the center, so their product contributes only to the quadratic remainder. On a small sphere the least singular value of the linear part is bounded below by a positive constant times the radius. Dropping the quadratic remainder therefore preserves invertibility by a straight-line homotopy.

Up to a common choice of orientation, each copy has integral $`\mathrm{sign}\,\det V`$. In fact the map $x_0 I+i(x_1 X+x_2Y+x_3 Z)$ on the unit three-sphere parametrizes $SU(2)$. At the identity its trace three-form on the standard three tangent vectors is 12 by the Pauli products. Left translations preserve the round metric and the three-form. Thus the integral before normalization is $12\cdot 2\pi^2$. A nonsingular real change of coordinates preserves or reverses degree according to the determinant sign. The two spectator copies contribute equal signs. This contradicts a zero boundary integral. Removing balls around multiple contacts instead gives the stated cancellation.

## 3. Consequence for an exact all-twist echo

Suppose now that $B(k)=(U(k)+U(k)^\dagger)/2$, that $BJ=JD$ at every twist and that $D$ is the calibrated discriminant of a connected reversible marked walk. The echo condition supplies the intertwining. For a list of directed marked steps $e:i\to j$ with probabilities $p_e$ and displacement $r_e$, choose conventions $`D_{ji}=\sum_{e:i\to j}\sqrt{\pi_i/\pi_j}\,p_e e^{ik\cdot r_e}`$. For $`v_i=\sqrt{\pi_i}\,h_i`$,

```math
 v^\dagger(I-D)v=\tfrac12\sum_e\pi_i p_e\,|h_j-e^{ik\cdot r_e}h_i|^2.
```

Thus eigenvalue one requires trivial phase around every closed path. When the closed-path displacements generate the full integer mark lattice, this occurs only at zero modulo reciprocal periods. Use the actual period lattice, or keep track of all copies if marks alias.

A zero-phase mode of $U$ at any other twist is orthogonal to the entire range of $J$, since $J^\dagger B=D J^\dagger$ and $D$ lacks eigenvalue one there. It is also orthogonal to all translates of that range by a fixed spectator algebra commuting with $U$. In particular there is no exact all-twist realization of the stated tangent if the translates span the microscopic space. This conclusion permits any number of observed ports. It also applies when those translates span a fixed invariant space for $U(k)$ at every twist, containing the full cone, by restricting the argument to that space.

This elementary proof by itself leaves open a possible dark complement when the port span is invariant only under $B$ and not under $U$. The explicit example uses a different option. It meets the long-wave test and the untwisted echo exactly while failing the full-twist requirement.

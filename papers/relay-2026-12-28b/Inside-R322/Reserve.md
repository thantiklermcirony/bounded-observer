# Can a passive vacuum have an idle reserve?

**Daniel John Murray · Bounded Observer · R322 · Mathematical example for review**

[Guide](README.md) · [Clock test](Alias.md) · [Finite check](reserve.py) · [Results](reserve.txt)

**Yes, if idle means absent from a specified response and free means no cost to keep it empty.** No, if free means that a distinguishable excitation can be made at zero energy in a sector with a unique ground state. The difference matters for the inference from conserved dimension to the sign of a curvature response.

There is a valid first-derivative argument for a smooth, freely optimized allocation. A curvature coefficient measured by varying a periodic strain is generally a *second* derivative in that strain. A dormant mode can change this coefficient while all homogeneous energies, the total state count, the particle number and the homogeneous subtraction stay fixed.

## 1. What passivity and minimization actually imply

Take a finite system, fix the conserved charges and allow every unitary within that sector. A pure passive state minimizes its Hamiltonian there, since a unitary could take it to any cheaper vector. If the ground state is unique with gap $\Delta>0$, any state $\rho$ satisfies

$$
 \mathrm{tr}(\rho H)-E_0\ge
 \Delta(1-\langle0|\rho|0\rangle).
$$

A second orthogonal zero-cost ground record contradicts uniqueness. Passivity alone permits degeneracy. A thermal passive state need not minimize energy, and a restriction on available operations can further weaken the inference. In particular the price of maintaining a register unused and the energy for populating it are distinct quantities.

For a classical allocation $x$ in a fixed compact feasible set, let the energy $C(x,B)$ and its partial derivative in a signed bend $B$ be continuous near zero. Put $F(B)=\min_x C(x,B)$ and let $X_0$ be the flat minimizing set. Then

```math
 F'_+(0)=\min_{x\in X_0} C_B(x,0),\qquad
 F'_-(0)=\max_{x\in X_0} C_B(x,0).
```

For the right derivative compare the minimum at $B$ with each old minimizer. In the opposite direction evaluate the change at a new minimizer and bound its old energy below by $F(0)$. Every limiting minimizer belongs to $X_0$ by compactness and continuity. The difference quotients converge uniformly to the partial derivatives. Reversing the sign gives the second equality. This supplies the hypotheses needed to turn a two-sided cost comparison into a derivative statement. It applies to finite discrete allocations too. There is no need to differentiate an integer count.

For a differentiable Hamiltonian the same proof uses the unit sphere and $C=\langle H\rangle$. At a unique ground state the derivative is the expectation of the explicit Hamiltonian derivative. With degeneracy, the extreme eigenvalues of that derivative restricted to the ground space give the two slopes. A silent reserve coupled only off-diagonally at order $B$ cannot change the first derivative at an isolated ground state.

Two qualifications follow.

* If a legal move **at the same geometry** takes a free blank and lowers the total energy, a passive ground state cannot leave that move available. This requires an actual competing state of the same Hamiltonian. Comparing spectra of two different geometries does not exhibit such a move. At a boundary optimum one gets a one-sided inequality on the marginal cost, not an equality of prices.
* The derivative and a changing-size limit need separate control. The lower eigenvalue of the matrix with diagonal $-\epsilon,\epsilon$ and off-diagonal $B$ is $-\sqrt{\epsilon^2+B^2}$. Every positive $\epsilon$ gives slope zero at zero. Taking $\epsilon$ to zero first gives a cusp. More positively, if $F_n(B)\le F_n(0)+s_nB+C B^2$ uniformly on a two-sided interval, $s_n\to s$, and $F_n$ have a differentiable pointwise limit there, the limiting slope is $s$ by dividing the limiting inequality on each side. A uniform old-allocation Taylor bound suffices.

## 2. Where a reserve can enter

Write $H(t)=H_0+tA+t^2K+o(t^2)$ in a finite sector with an isolated simple ground state. Projecting the first-order eigenvector equation off the vacuum gives the amplitude $-A_{r0}/\Delta_r$ on each excitation, with $\Delta_r=E_r-E_0$. The quadratic energy coefficient is

$$
 E_2=K_{00}-\sum_{r\ne0}|A_{r0}|^2/\Delta_r.
$$

For an initially empty spectral subspace $R$ of $H_0$, its population coefficient is $p_R=\sum_{r\in R}|A_{r0}|^2/\Delta_r^2$. Its contribution to the positive transition loss lies between $\Delta_{\min,R}p_R$ and $\Delta_{\max,R}p_R$. The bounds are sharp at a single transition frequency. A finite-energy state that mixes into the vacuum has a testable cost even when there was no flat energy difference between having and lacking the idle device.

For a normalized sinusoidal strain $t f$ the integrated two-derivative curvature signal is of order $t^2 k^2$. A local coupling linear in $t$ and in one spatial difference produces this order through the transition sum. Treating $t^2$ as the independent bend variable obscures that the off-diagonal Hamiltonian then varies as a square root. The differentiable first-derivative argument in section 1 has not been violated.

## 3. A finite countermodel with a fixed energy convention

Use one independent block on every positive-direction nearest-neighbour bond of a periodic cubic lattice. For a bond from $x$ to $y$ put $\bar A=(A_x+A_y)/2$ and $\delta A=(A_y-A_x)/2$. The two dimensionless sources are lapse $N$ and isotropic squeeze $q$ with local length $1-q$. There are three fermionic orbitals $a,b,r$ and a two-level companion $s$, giving exactly 16 states per bond. The one-body matrix is

```math
 h=\begin{pmatrix}
 -\bar N+m & X & Y\\
 X & \bar N-m & 0\\
 Y & 0 & 2\bar N
 \end{pmatrix},\qquad
 X=\sqrt2\,\bar N\bar q,\quad
 Y=\beta\bar N\,\delta q,\quad m=\kappa\,\delta N\,\delta q .
```

Reversing a bond only changes the orbital convention $r\mapsto-r$. Use the same real couplings on every axis. For $c=(c_a,c_b,c_r)^\top$ take exactly

```math
 H=c^\dagger h c-\tfrac12\mathrm{tr}\,h+
 2\bar N(n_s+\tfrac12)
 = c^\dagger h c+2\bar N n_s .
```

The two halves cancel identically. The second expression defines the model without any source-dependent multiple of the identity. The first shows its interpretation with signed half energies, using a finite two-level positive companion with its ground energy and first spacing specified. It is not a full bosonic oscillator. Each term conserves $\mathcal N=n_a+n_b+n_r+n_s$. Uniform changes of the lapse at fixed squeeze rescale the uniform Hamiltonian.

For small sources $h$ has exactly one negative eigenvalue. Filling that orbital and leaving the companion empty is the **unique ground state on the full block**, including all number sectors. The product over blocks minimizes the total energy even against unrestricted global unitaries. The occupied orbital can be rotated from its flat value using the exterior powers of a one-body rotation. This is a number-preserving unitary on the original space. It need not be an energy-preserving switch between Hamiltonians.

At every homogeneous $N,q$, the reserve and companion are empty, and the exact block vacuum energy is

$$
 E_{\rm hom}(N,q)=-N\sqrt{1+2q^2}.
$$

Removing both $r$ and $s$ from the definition at a homogeneous setting leaves this value unchanged, even with the half convention. The actual comparison below keeps both throughout. At a flat setting, moving the particle from $a$ to $r$ costs three units. Thus a cost-free idle pair does not supply a cost-free excitation.

## 4. Fixed subtraction and the sign test

For each bond subtract precisely $[E_{\rm hom}(N_x,q_x)+E_{\rm hom}(N_y,q_y)]/2$ for every model. This uses the same measured homogeneous function to all orders. Put $N=1+tP f$, $q=tQ f$, $f_x=\sqrt2\cos(k x_1)$, $k=2\pi/L$ with $L>2$. The flat gaps for transitions to $b,r$ are 2 and 3. The minimum on a bond expands to

$$
 -\bar N+t^2\left[\kappa PQ(\delta f)^2
 -Q^2\bar f^2-\frac{\beta^2}3 Q^2(\delta f)^2\right]+O(t^3).
$$

The homogeneous subtraction supplies $+Q^2\overline{f^2}$ in the second coefficient. Since $\overline{f^2}-\bar f^2=(\delta f)^2$, transverse bonds cancel and the axial mean of the latter is $g=\sin^2(k/2)$. The final quadratic coefficient per vertex and the axial reserve population coefficient are

$$
 \boxed{\Delta E_2=g\left[\kappa PQ+(1-\beta^2/3)Q^2\right]},
 \qquad p_r=g\beta^2 Q^2/9 .
$$

* Holding $\kappa=0$ and changing only $\beta^2$ from 0 to 6 reverses the spatial coefficient from $+g$ to $-g$. The missing contribution is exactly $-3p_r$. This reversal needs no explicit quadratic contact on the spatial-only path.
* The choices $(\beta^2,\kappa)=(6,2)$ and $(0,-2)$ give respectively $+2g(PQ-Q^2/2)$ and $-2g(PQ-Q^2/2)$. Both have zero pure-lapse coefficient. They give opposite signs with the static Einstein ratio on **these two probes**. The mixed term has been put in explicitly as an observable opposite shift of two levels. It does not follow from the reserve. In fact when the lapse-only first variation leaves the ground vector invariant, the transition sum alone cannot supply a mixed lapse term.

The block has no travelling waves. It can be tensored with an identical finite propagation sector in both tests, in which case the responses add. This demonstrates why fixed dimension, excitation-number conservation, passivity and homogeneous calibration alone cannot decide the sign. It does not change the counting in a prescribed free-wave calculation or imply either sign for gravity in nature.

## 5. Which number can change?

A unitary keeps the dimension of every conserved-number sector. A norm-continuous family of spectral projectors at fixed finite size also has locally constant rank. A count below a fixed spectral cutoff can jump at a crossing. A different count, the dimension reachable through a given port, can jump when a coupling switches on even if all level spacings stay separated.

Even at a fixed Hamiltonian one may **rotate the port**. Take two empty orbitals with distinct positive energies $a,b$. Rotate their one-particle states by $\theta$, leaving the vacuum and double occupation fixed. This number-preserving gate costs zero on the vacuum. Prepare through the rotated port and undo the rotation for readout. The return is $`\cos^2\theta\,e^{-iat}+\sin^2\theta\,e^{-ibt}`$, with one line at $\theta=0$ and two at generic $\theta$. The gate exchanges energy on excited inputs. If it must commute with the Hamiltonian, it preserves every spectral weight and this example is excluded. Rotating a port changes no vacuum energy.

In the one-particle subspace use $e_a$ as the port. The determinant of the columns $e_a,h e_a,h^2e_a$ is $XY(h_{rr}-h_{bb})$. The dimension is one at flat lapse and zero strain, two at generic homogeneous strain, three when both couplings are present and the diagonal entries differ. These are the same three orbitals throughout. A newly visible resonance may carry arbitrarily little spectral weight.

To check the claim, measure the complex return $\langle a|\exp(-i h j\tau)|a\rangle$ with a coherent path reference. The Gram matrix of three successive states uses the returns at delays zero, one and two plus their conjugates. Its rank is the number of visible levels when the sampled phases are distinct, by the Vandermonde determinant. Population-only returns need not determine that Gram matrix. An independent test measures the flat transfer gap and the quadratic population $p_r$. The latter predicts the spatial energy shift from activation without a fresh energy offset. A real finite-precision test needs a lower bound on the smallest resolved Gram eigenvalue.

The [replay](reserve.py) checks the complete 16-state blocks, number-preserving rotations, rank tests and homogeneous energies. It compares weak-source fits on three periods to both quadratic formulas. The positive switch cost in the log is the excess of the old flat state above the new minimum immediately after a sudden change. A cyclic Hamiltonian drive starting at a ground state cannot finish with lower energy. If the geometry is itself a dynamical register, passivity of the enlarged system requires counting the energy and work of that register too. Nothing here supplies a spontaneous source of reusable work.

Earlier programme note · Return-Field/Rotor.md · Links to omitted assets shown as archive paths.

# What is the least energy for a persistent trace reading?

Guide (archive file `README.md`) · Metric (archive file `Metric.md`) · Calculation (archive file `rotor.py`) · Results (archive file `rotor.txt`)

**Result under explicit premises.** Two identical quantum rotors can store opposite readings using only their relative orientation. In the common-left singlet sector of the homogeneous $U(2)$ model, the ordinary normalized trace metric uniquely minimizes the energy per unit *persistent mean* of the real normalized trace. At the optimum, the reading is $+1/4$ or $-1/4$ at every time. Either state costs half a specified reference excitation. No other positive relative inertia attains this efficiency, even with arbitrary mixtures or arbitrarily high excitations.

There is an important failure. If the preparation can carry unobserved common motion, a relative measurement alone does **not** give this selection. Section 5 constructs a cheaper competing record. The restriction on the preparation and the choice of observable are physical inputs.

## 1. Same two rotors, one relative coordinate

Keep only the spatially homogeneous degree of freedom **before** quantizing, on a circle of circumference $2\pi$ in the chapter's coordinates. Use log area $s$. Each rotor has Lagrangian

```math
 L=\frac I2\left(\frac{\mathrm{Tr}(A_0^2)}d+\frac{a^2}{\lambda}\right),
 \quad A=-iU^\dagger U_s,\quad a=\mathrm{Tr}\,A/d,\quad A_0=A-a\mathbf 1,\quad I=2\pi\kappa .
```

The inertia $I$ is fixed for traceless motion. The ratio of traceless to central inertia is $\lambda>0$. The normalized trace law has $\lambda=1$. Use the positive Laplace–Beltrami Hamiltonian on Haar measure of mass one, multiplied by $\hbar^2/(2I)$ for the metric in parentheses. For now use single-valued scalar wavefunctions. Section 6 treats a possible flat phase. Any offset removed in the periodic relative sector sets a reference within that sector. It need not be the ground energy of the unrestricted twisted system.

Take two copies evolving freely during storage. Permit wavefunctions of $V=U_1^\dagger U_2$ alone and their mixtures. This is exactly the subspace fixed by simultaneous left multiplication of both $U_i$. A common right change of basis conjugates $V$. Neither the chosen observable

```math
 R=\frac12\mathrm{Re}\,\mathrm{Tr}\,V
```

nor the attaining states require an orientation of the common axes. A preparation starting in the constant wavefunction and acting only by unitaries commuting with the common left action stays in this sector. Whether a specific apparatus can implement the required unitaries is a separate question.

The map $f\mapsto f(U_1^\dagger U_2)$ is isometric by Haar invariance. Each copy's positive Laplacian acts as the same positive Laplacian on $V$ by translation and inversion invariance. Hence relative energies are in units $`E_*=\hbar^2/I`$, twice the single-rotor scale. Energy here generates translations in $s$. We have supplied the time variable and the matter action. This is neither quantization of the inhomogeneous field nor a derivation of gravity.

For $d=2$ write $V=e^{i\theta}S$, $S\in SU(2)$. The normalized traceless metric gives the unit round three-sphere, by writing $S=x_0\mathbf1+i\sum_{j=1}^3 x_j\sigma_j$ with $\sum_{j=0}^3 x_j^2=1$. The central term is $d\theta^2/\lambda$. The pairs $(\theta,S)$ and $(\theta+\pi,-S)$ describe the same return. Thus the full relative mode list, including matrix coefficients beyond characters, is
$$
 e^{in\theta}Y_{\ell}(S),\qquad
 n\in\mathbb Z,\quad \ell\ge0,\quad n\equiv\ell\pmod 2,\qquad
 e_{n\ell}=\lambda n^2+\ell(\ell+2).                                      \tag{1}
$$
Here $e$ denotes energy in units $`E_*`$. See [Lachièze-Rey on three-sphere modes](https://arxiv.org/abs/math/0401153) and [Etingof on compact-group matrix coefficients](https://math.mit.edu/~etingof/lnlg.pdf#page=160). Degree $\ell$ has parity $(-1)^\ell$ and dimension $(\ell+1)^2$. These are precisely the matrix coefficients of the symmetric power of degree $\ell$ of the two-dimensional representation. The neutral reference energy $`E_{\rm n}=8E_*`$ is the first nonconstant excitation with $n=0$. This fixes a scale independent of $\lambda$.

## 2. The selection inequality

Let $E$ be mean relative energy above the constant mode. Let $\bar R$ be the infinite-time average of the expectation of $R$ in the freely evolving state. For any finite-energy state in the stated subspace,

```math
 \boxed{\displaystyle
 \frac{E}{E_{\rm n}}\ \ge\
 \begin{cases}
 2|\bar R| & \lambda=1,\\
 2\sqrt2\,|\bar R| & \lambda\ne 1 .
 \end{cases}}                                                           \tag{2}
```

Both constants are sharp. Exact persistence is sensitive to arbitrarily slow beating. A finite-duration inequality follows in §4.

Write $`F=\mathrm{Tr}\,V`$ and $D=\det V$. They are orthonormal in Haar measure. From (1), $e_F=3+\lambda$, $e_D=4\lambda$. At $\lambda=1$ the orthogonal states
$$
 \psi_\pm=(F\pm D)/\sqrt2
$$
are stationary up to one common phase. Their energies are $`4E_*`$ and $\langle R\rangle=\pm1/4$. Thus the signs cost the same. A projective test in this basis reads them perfectly in principle. A single sample of the configuration observable $R$ need not do so. The proof optimizes mean signal, not single-shot error. At arbitrary $\lambda$ the same preparations give

```math
 \langle R\rangle_\pm(u)=\pm\frac14\cos(3(\lambda-1)u),\qquad
 u=E_*\Delta s/\hbar.                                                     \tag{3}
```

A slowly drifting answer can resemble a permanent one during a short visit.

**Why all modes obey (2).** Blocks are indexed by $(n,\ell)$. Multiplication by $R=(F+\bar F)/4$ connects only blocks $(n,\ell)\to(n\pm1,\ell\pm1)$, omitting negative degrees. Each directed block has norm at most $1/4$, attained on normalized characters. To see the norm, use the [Clebsch–Gordan rule, Woit theorem 9.1](https://www.math.columbia.edu/~woit/QM/qmbook.pdf#page=131). Write a spherical coefficient as $\mathrm{Tr}(A\pi_\ell(S))$. Its norm squared is $\mathrm{Tr}(A^\dagger A)/(\ell+1)$. On multiplying by $`\mathrm{Tr}\,S`$, the new coefficient matrix in a summand of dimension $r$ is $C^\dagger(A\otimes\mathbf1_2)C$, where $C$ is the isometric inclusion. Its Hilbert–Schmidt norm squared is bounded by

```math
 \mathrm{Tr}\, C^\dagger(A^\dagger A\otimes\mathbf1_2)C
 =r\mathrm{Tr}(A^\dagger A)/(\ell+1).
```

Indeed the partial trace of $CC^\dagger$ commutes with the irreducible degree-$`\ell`$ action, hence is a scalar fixed by its trace. Divide by $r$. Taking $A=\mathbf1$ gives equality.

Time averaging retains only equal-energy edges. This holds first on finite sums by integration and extends by norm approximation since $`\|R\|\le1`$, and to mixtures by trace-norm approximation. Up to reflection $n\mapsto-n$, such an edge must be
$$
 (n,\ell)\longleftrightarrow(n+1,\ell-1),\qquad n\ge0,\quad\ell\ge1,
 \qquad \lambda(2n+1)=2\ell+1.                                          \tag{4}
$$
Successive edges of this type cannot meet along increasing $n$, since their signed gaps differ by $2(\lambda+1)$. The only meeting is at $n=0$, joining two reflected edges. A single edge has norm at most $1/4$ as a self-adjoint two-block operator. A pair meeting at zero has norm at most $\sqrt2/4$ by stacking its two columns of maps from the central block to the two leaves.

* At $n=0$, parity forces $\ell\ge2$ even. The common energy is at least 8. Thus the cost per absolute mean is at least $8/(\sqrt2/4)=16\sqrt2$ in units $`E_*`$. Equality occurs at $\ell=2,\lambda=5$ with a central normalized character of amplitude $1/\sqrt2$ and its two neighbour characters of amplitudes $1/2$ each.
* At $n>0,\ell\ge2$ the common energy is at least 8 and there is a single edge. At $\ell=1$, $n$ is odd. If $n=1$ then $\lambda=1$ and $e=4$. All remaining cases have $n\ge3$ and $e=3+3n^2/(2n+1)\ge48/7$, costing at least $192/7>16\sqrt2$ per unit mean.

Sum the bounds weighted by population of each disjoint component and use the triangle inequality. Dividing by 8 proves (2). The proof prices the stored relative excitation only. Preparing the state, clock synchronization, noise correction and measurement have no cost assigned here.

## 3. What the parity restriction contributes

If the target were the product $S^1\times SU(2)$ instead, with the same local metric, both parities would be available. For example at $\lambda=3$ the even-centre state $(n,\ell)=(0,1)$ can connect to both $(\pm1,0)$ at energy 3. The character combination with the same three amplitudes as above has $|\bar R|=\sqrt2/4$ and energy $`3E_*`$. This beats the $`4E_*`$ cost for signal $1/4$ in the quotient, even at the same traceless inertia. The product has a different neutral gap, so this comparison holds $`E_*`$ fixed. The entire product example is odd under the deck transformation. It cannot be prepared from the constant product state by deck-invariant controls.

A product theory restricted to deck-even states, their evolution and the same observables is indistinguishable from the untwisted quotient in this test. An observed low-cost violation could indicate access to more states, a different action or an uncontrolled reference. It would not establish a unique global topology.

## 4. A finite-duration test without fitting the initial wavefunction

Take the time average with the triangular density of the sum of two independent uniforms on $[0,L/2]$ in units $u$. Call the resulting expectation $R_L$. It can be estimated by independently preparing copies and choosing one inspection time per copy. A single history with repeated invasive readings need not have this mean.

For $0<\delta\le1/2$ and $3|\lambda-1|>\delta$, we claim

```math
 |R_L|\le\frac{E/E_*}{2\sqrt2(8-\delta)}
                   +\frac{16}{\delta^2 L^2}.                              \tag{5}
```

The Fourier multiplier at an energy gap $g$ in units $`E_*`$ has magnitude $\mathrm{sinc}^2(gL/4)$, where $\mathrm{sinc}(x)=\sin(x)/x$. For $|g|>\delta$ it is at most $16/(\delta^2 L^2)$. The block norms $1/4$ and degree at most four bound the far-gap part by this amount, using $2ab\le a^2+b^2$ on each edge.

For the remaining edges replace equality in (4) by a discrepancy at most $\delta$. Edges increasing both the squared charge and the degree have gap at least 3, so are still absent. Disjointness is unchanged. The special $n=1,\ell=1$ edge is excluded by hypothesis. Edges starting at $\ell\ge2$ have both energies at least $8-\delta$. For $\ell=1,n\ge3$ the smaller energy is at least
$$
 3+(3-\delta)n^2/(2n+1)-\delta\ \ge\ (48-16\delta)/7\ \ge\ 40/7 .
$$
The last case has single-edge norm at most $1/4$, and $4(40/7)>16\sqrt2$. This gives (5).

**One discrimination threshold.** A certified energy at most $E_{\rm n}/2$ and $|R_{200}|\ge0.24$ imply $|\lambda-1|\le1/30$. Indeed $\delta=0.1$ makes the right side of (5) less than $0.220$. The stationary pair above reaches $0.25$. This bound applies to the true mean after accounting for uncertainty. It requires the neutral energy calibration and the relative preparation. The effect of failure of that last condition is large.

For example, fix the two hypotheses in advance. One is the ideal stationary pair at $\lambda=1$ with one sign prepared consistently. The other is any allowed state at the same energy budget with $|\lambda-1|>1/30$. Classify the first when the absolute sample mean exceeds $0.235$. Both hypotheses have at least $0.015$ separation from that threshold. For $N=33000$ independent trials with exact bounded readings in $[-1,1]$ and the stated independent randomized times, [Hoeffding's bound](https://www.stat.berkeley.edu/~aditya/resources/FullNotes210BSpring2018.pdf#page=13) gives error at most $2\exp(-N(0.015)^2/2)<0.05$ under either hypothesis. This is a conservative model budget. It omits errors in calibration and hardware, and repeated sampling from one disturbed system would invalidate the independence assumption.

## 5. An explicit failure when only the measurement is relative

Allow the full two-rotor Hilbert space and no flat phase. With fixed matrix indices $i,j$ prepare

```math
 \Psi_\pm(U_1,U_2)=
       \big(\sqrt2(U_1)_{ij}\pm\sqrt2(U_2)_{ij}\big)/\sqrt2 .
```

One shared excitation can be on either rotor. The branches have equal energy $`(3+\lambda)E_*/2`$ for every $\lambda$. Haar orthogonality gives $\langle R\rangle=\pm1/8$. For example the nonzero cross term of $\mathrm{Tr}(U_1^\dagger U_2)$ between the normalized branches is $2(1/2)^2=1/2$. Multiplication by $1/4$ and addition of the conjugate term in the superposition give the stated mean. Averaging the density matrix over common changes of axes preserves the energy and the reading. It does not put the state into the singlet subspace. At fixed reference $`8E_*`$ the cost per unit mean is $(3+\lambda)/2$, below 2 for $0<\lambda<1$.

Preparing with no net left action and having no knowledge of the common axes are different restrictions. A prospective derivation of the kinetic law from memory efficiency must justify the former and explain why the fundamental trace is the measured quantity. Allowing other observables changes the question again. For example the two signs in $(F\pm\bar F)/\sqrt2$ are stored at the same energy for every $\lambda$ and have zero mean $R$.

## 6. An extra phase that identical pairs miss

A local kinetic metric leaves a choice of flat quantum phase. For scalar line quantizations, the determinant winding generates the fundamental group of $U(d)$, since $SU(d)$ is simply connected and the determinant map has a section. Fix the convention that taking a wavefunction around winding one on the cover multiplies it by $z=\exp(2\pi i b)$. See [Mouchet on path classes](https://arxiv.org/abs/2010.01504). This is an additional boundary condition. Assume no nonflat connection, extra internal fibres or potential.

Use a periodic scalar representation by factoring out $(\det U)^b$ on the cover. The dimensionless central energy contribution $\lambda Q^2$ becomes $\lambda(Q+db)^2$ on a mode of central charge $Q$, defined by $f(e^{i\theta}U)=e^{iQ\theta}f(U)$. For a relative wavefunction the two charges are opposite. In the same phase sector the linear terms cancel and the remaining constant shifts the common baseline. Equations (1)–(5) hold in the same relative-coordinate subspace of this periodic representation with the baseline subtracted. For $d=2$ the single-rotor spectrum in units $\hbar^2/(2I)$ is $\lambda(n+2b)^2+\ell(\ell+2)$ with the parity of (1).

**Individual return.** At $\lambda=1$ a single rotor of rank $d\ge2$ sends every packet to the central translate

```math
 U\longmapsto (-1)^d z\,U,\qquad
 T_d=\frac{2\pi I}{d\hbar}\quad\text{in log area}.                          \tag{6}
```

The statement is up to a common wavefunction phase. At $d=2$, the integers $n^2+\ell(\ell+2)$ are multiples of four by parity. At $T_2$, only the shift due to $z$ and a common phase remain. Thus sign holonomy $z=-1$ and trivial holonomy can give opposite readings of a localized packet relative to a separately fixed reference. A simultaneous identical reference undergoes the same shift. Without a reference sensitive to central phase this comparison is unavailable.

**A proof at every rank using exchanges.** Take Hermitian generators orthonormal for $\mathrm{Tr}(AB)/d$. Matrix completeness gives $\sum_a H_a\otimes H_a=dP$ for the tensor swap $P$ and $\sum_a H_a^2=d^2\mathbf1$. On coefficients of $U^{\otimes r}$ the positive normalized Laplacian is the sum of squares of the tensor generators, namely

```math
 rd^2\mathbf1+2d\sum_{i<j}P_{ij}.
```

The sum of swaps has integer eigenvalues. Indeed it commutes with all permutations. On each irreducible permutation summand it is scalar by Schur's lemma, rational by tracing the sum of involutions, and an algebraic integer because the full matrix in the tensor basis is integral. Products with $(\det U)^{-k}$ shift the central charge $r$ to $Q=r-dk$ and change the eigenvalue by $Q^2-r^2$. Their span is dense by the adjugate formula for conjugate entries on $U(d)$ and Stone–Weierstrass. For every resulting eigenvalue $\Lambda$ before adding the phase,
$$
 \Lambda/d=rd+2m-2kr+dk^2\equiv dQ\pmod 2,\qquad m\in\mathbb Z .
$$
In log-area time $T_d$ evolution multiplies that mode by

```math
 \exp[-i\pi(\Lambda+2dbQ+d^2 b^2)/d]
   =e^{-i\pi db^2}\,\big((-1)^d z\big)^{-Q}.
```

This is (6) by density. The step is the earliest common time for a rigid central translate at $\lambda=1$. Indeed compare constant, fundamental and symmetric-square coefficients. The second energy difference in units $\hbar^2/(2I)$ equals $2d$, so a linear phase in charge requires a positive multiple of $T_d$. At $d=2$ the unrestricted untwisted product has an extra unit eigenvalue from $(1,0)$ and returns in four times $T_2$. Deck-even states cannot reveal this longer period.

**Which assumptions remove the phase?** Invariance under unitary inversion $U\mapsto U^{-1}$ allows both $z=1$ and $z=-1$ since winding changes sign. Complex conjugation of amplitudes together with inversion would be a different requirement. Suppose further that the flat phase of the same closed path is unchanged by adding an idle tensor factor, $U\mapsto U\otimes\mathbf1_2$. Then $z_d=z_{2d}^2$. Unitary inversion in rank $2d$ forces $z_d=1$. Alternatively, preserving the flat phase also under $U\mapsto U\oplus\mathbf1_d$ gives $z_d=z_{2d}$ directly from winding. Together the two embeddings force triviality without inversion. These are hypotheses on the **flat phase** alone. The second embedding halves the normalized kinetic metric, so it would be incorrect to demand the same dynamical phase without recalibration. Tensor compatibility alone permits $z_d=e^{ic/d}$ for real $c$.

## 7. A second test, using beats

The two identical rotors in the relative subspace evolve as one without flat phase at twice the rate, after subtracting the common energy. In energy units $`E_*`$ the constant, fundamental and symmetric and antisymmetric squares have levels
$$
 0,\quad d^2+\lambda-1,\quad 2d^2+2d+4(\lambda-1),\quad
 2d^2-2d+4(\lambda-1).
$$
This follows from the exchange formula and the central correction $(\lambda-1)Q^2$. The ratio of the fundamental gap above the constant to the splitting of the two squares is
$$
 D_{\rm beat}=\frac{d^2+\lambda-1}{4d}.
$$
For $d=2,\lambda=1$ the ratio is $1/2$. A superposition $(1+F)/\sqrt2$ evolves into $(1-F)/\sqrt2$ after one full beat of the squares and returns after two. This is a **different** preparation from the stationary record. Counting only one beat can alias $\lambda=9$ with $\lambda=1$. Resolving both frequencies removes that alias.

At half of (6) in the relative system the extra phase relative to the trace law is $\exp[-i\pi(\lambda-1)Q^2/d]$. It describes a rigid central translation for every packet exactly when $(\lambda-1)/d$ is integral. Compare $Q=0,1,2$ for necessity and use $Q^2\equiv Q\pmod2$ for sufficiency. If the inertia ratio is common to arbitrarily large spectator dimensions and this shape return is required at the calibrated times in all of them, only $\lambda=1$ survives. This is an alternative extra condition. No observer premise given so far demands those returns.

These spectral tests use ideal isolated rotors, repeatable preparations and access to the indicated observables. They make no prediction of an experimentally measured particle spectrum, universal clock or survival of recurrences after coupling the omitted spatial modes.

## Reproduce and challenge

Run **python -B rotor.py** with NumPy. The saved output (archive file `rotor.txt`) checks the character means by Haar quadrature and the non-singlet comparison by finite averaging. Exact rational arithmetic enumerates 3,240 equal-energy components starting in a finite range of charges and degrees. The script tests the two signs of the finite-window matrix inequality on a truncated character basis and constructs tensor swaps for ranks two through five. These are consistency checks on the written derivation. They cannot replace the uniform bounds over all excitations.

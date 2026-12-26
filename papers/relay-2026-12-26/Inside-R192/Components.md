# From positive local counts to a free Dirac equation

**Daniel John Murray · Bounded Observer · R192 · Conditional reconstruction**

[Guide](README.md) · [Phase geometry](Current.md) · [Numerical checks](components.py) · [Transcript](components.txt)

Suppose an instrument detects only the positive energies of a massive wave. Is that enough to infer the negative-frequency solutions in its local evolution equation? In a finite class, yes. It matters how many ways the wave can reach the instrument at each momentum, how many internal components the instrument resolves overall, and whether a vanishing local record can transport a finite signal.

The [earlier balance argument](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R174/Spin.md) starts its first route with a Hamiltonian affine in momentum. Here we derive that form from measurements. We then recover the familiar algebra of [Dirac's free equation](https://mathweb.ucsd.edu/~nwallach/Dirac1928.pdf) by a finite test using only the positive shell. The conclusions apply to one free homogeneous sector. Existence and selection of that sector remain physical questions.

## 1 · When locality implies a matrix linear in momentum

Assume coherent waves with real translation and frequency labels $(p_i,E_i)$, local amplitudes $u_i$ spanning $\mathbb C^r$, and arbitrary complex combinations. At one point absorb their phases into the vector $z$ of coefficients. Write $U=[u_i]$. The local density is $`\rho=\|Uz\|^2`$ and each spatial current component is $z^\dagger J_a z$ with a fixed Hermitian coefficient matrix in the phased amplitudes. Assume

```math
 |z^\dagger J_a z|\le C_a\|Uz\|^2
```

for all combinations, with finite $C_a$. This is a local transport bound. Bounded memory alone does not imply it.

**Factorization.** Both $C_a U^\dagger U\pm J_a$ are positive semidefinite. If $Uz=0$, the two quadratic forms vanish on $z$, so both matrices annihilate $z$ by taking positive square roots. Thus $J_a$ kills the kernel of $U$. Its form descends to the image, giving a unique Hermitian $A_a$ with $J_a=U^\dagger A_a U$. A right inverse $R$ of $U$ gives $A_a=R^\dagger J_a R$ directly. Mere zero current on dark states would not suffice. Off-diagonal matrix elements coupling a dark state to a visible one must also vanish.

**Continuity.** Differentiate the density and currents of the waves with phases $p_i x-E_i t$. Balance for all combinations implies

$$
 (E_i-E_l)u_l^\dagger u_i = u_l^\dagger A(p_i-p_l)u_i,\qquad
 A(p)=\sum_a p_a A_a .
$$

Set $W_i=(E_i I-A(p_i))u_i$ and $W=[W_i]$. Then $U^\dagger W=W^\dagger U$. If $Uz=0$, the vector $Wz$ is orthogonal to all $u_l$, hence zero. Therefore $W=BU$ for a unique $B=WR$, Hermitian by the same identity. The data obey

$$
 H(p_i)u_i=E_i u_i,\qquad H(p)=B+A(p).
$$

Conversely this Hermitian pencil gives continuity with these currents, with finite bounds from the operator norms. The measured waves solve $i\partial_t\psi=(B-i\sum_a A_a\partial_a)\psi$. No unmeasured solution is assumed to be accessible. The result relies on common coefficients and a full set of coherent comparisons. Independent dispersion readings alone cannot recover this pencil.

## 2 · A finite positive branch forces the other sign

Use units set by the transverse metric from [the rest experiment](Current.md), or supply an independently measured shell. The identified frequencies and momenta must be those in this instrument too. Let $m>0$. Fix a unit direction $n$. Suppose the total local rank is $r=2k$ and at **each of five distinct real settings** $s$ the positive energy $E_s=\sqrt{m^2+s^2}$ occurs with at least $k$ linearly independent local vectors at $p=sn$. Both signs of momentum are allowed. No negative frequency is required.

**Claim.** For every real $s$,

$$
 (B+s A(n))^2=(m^2+s^2)I.
$$

The pencil has $k$ eigenvalues of each sign, counting multiplicity.

**Proof.** The polynomial $P(E,s)=\det(EI-B-s A(n))$ is monic in $E$ of total degree $2k$. At each of the five points it vanishes to order at least $k$ in the two ambient variables. Choose a constant basis of columns adapted to the kernel at that point. Each of at least $k$ columns vanishes there, supplying that many factors of the increments in the determinant expansion.

Parametrize the conic $F=E^2-s^2-m^2=0$ by

$$
 E=m(z+z^{-1})/2,\qquad s=m(z-z^{-1})/2.
$$

Multiplying the restriction of $P$ by $z^{2k}$ gives a polynomial of degree at most $4k$. The five distinct positive parameters $z=(E_s+s)/m$ give at least $5k$ zeros with multiplicity. The polynomial is identically zero. Both positive and negative real branches are covered by nonzero real $z$. Division by the monic $F$ leaves a remainder $a(s)E+b(s)$, which must vanish on both branches. Hence $F$ divides $P$.

At each sampled point $F$ has ambient order exactly one, so $P/F$ has order at least $k-1$ there and total degree $2(k-1)$. Repeat to obtain $P=F^k$. Hermitian diagonalization gives the square identity, ruling out Jordan blocks. This proves the claim.

Five settings on each axis and each normalized sum of two distinct axes now give by matching coefficients

$$
 B^2=m^2I,\qquad BA_a+A_aB=0,\qquad A_a A_b+A_b A_a=2\delta_{ab}I .
$$

In three spatial dimensions six lines suffice. Including the same rest point on every line costs **25 distinct momenta**. The sign of time, the value of the mass, the dimension and the local rank were inputs. The algebra is a conclusion.

## 3 · Five momenta in three dimensions when the flow is measured

Here is a shorter route. It uses the **vector** current in place of most of the spectral settings. Fix $s>0$. Use rest, both signs along the first axis and the positive setting along each remaining axis. In three dimensions these are

$$
 0,\quad +s e_1,\quad -s e_1,\quad +s e_2,\quad +s e_3.
$$

At each momentum require a measured subspace of dimension $k=r/2$ at the positive energy. Across that entire subspace require the measured current per unit density to be $p/E_p$ in the rest coordinates, including its zero transverse components. This is a **separate calibration** linking the current to the mass shell. Check superpositions within each subspace. It is not enough to check a chosen basis. No equality of the speed cap to one is required.

**Proof.** Choose the measured rest subspace as the upper block. Its energy is $m$ and all current compressions there vanish. Thus

```math
 B=\begin{pmatrix}mI&0\\0&D\end{pmatrix},\qquad
 A_a=\begin{pmatrix}0&C_a^\dagger\\C_a&F_a\end{pmatrix}.
```

Write $E=\sqrt{m^2+s^2}$ and $t=s/(E+m)$. For every measured moving vector $u=(x,y)$ the eigen-equation and current give

```math
 u^\dagger B u=(E-s^2/E)\|u\|^2=(m^2/E)\|u\|^2.
```

Projection onto the lower block is injective, since $m>m^2/E$. By dimension it is onto. Along the first axis the upper eigen-equations therefore describe both measured spaces as $(\pm C_1^\dagger y/t,y)$ for **all** $y$. Insert them into the two lower equations and subtract. It follows that $F_1=0$. The measured first current at the positive setting now reads

```math
 \frac{2}{t}\|C_1^\dagger y\|^2=\frac{s}{E}\left(\|y\|^2+\frac{\|C_1^\dagger y\|^2}{t^2}\right).
```

Since $2Et-s=t^2s$, this gives $`\|C_1^\dagger y\|=\|y\|`$. Thus $C_1$ is unitary and the lower equation gives $D=EI-(s/t)I=-mI$.

For every remaining axis the same expectation of $B$ now fixes $`\|x\|=\|y\|/t`$. The upper equation $x=C_a^\dagger y/t$ makes $C_a$ unitary. The lower equation gives $F_a=0$. Finally measure the zero transverse current $b$ at the positive setting on axis $a$. Substitution gives

$$
 y^\dagger(C_a C_b^\dagger+C_b C_a^\dagger)y=0
$$

for all $y$. By polarization this lower anticommutator vanishes. Multiplication by $C_a^\dagger$ and $C_a$ gives the upper one. All relations in section 2 follow.

**Only one sign reversal is needed.** It fixes the unobserved part of the rest generator for every other direction. The argument uses $d+2$ distinct momenta in $d$ spatial dimensions. This counts settings with rich coherent data, not individual clicks. The assumption on rank can be checked as a statement about a density Gram matrix on the accessible waves. The result remains silent about completely inaccessible channels.

### A four-setting impostor, even with a speed limit

There is a reason to reverse that one beam. Set $m=3$, $s=4$, $E=5$. Let $n_1,n_2,n_3$ be three unit vectors with pairwise inner product $-1/20$ (the Gram matrix is positive definite). With Pauli matrices let $V_a=n_a\cdot\sigma$, $c^2=4/5$, $c>0$. In the blocks of section 3 take

$$
 D=-51I/25,\qquad C_a=c V_a,\qquad F_a=4I/25 .
$$

At rest the top two components give the correct energy and zero current. At $4 e_a$ use vectors $(2c V_a y,y)$ for arbitrary two-component $y$. Direct multiplication gives energy 5. The density per unit $`\|y\|^2`$ is $21/5$. The $b$ current in the same units is $4c^2(n_a\cdot n_b)+4/25$, exactly $4/5$ of the density along the beam and zero transversely. This model satisfies continuity and matches every within-setting vector current in the four-setting design.

Even the global speed cap holds. For a unit spatial direction $w$, set $h=\sum_a w_a$. The squared off-diagonal block norm of $A(w)$ is $(21-h^2)/25$ and its bottom diagonal is $4hI/25$. Positivity of $I\pm A(w)$ follows by Schur complements since $21-h^2+4|h|=25-(|h|-2)^2$. Yet $D\ne-3I$. Reversal at $-4 e_1$ detects the discrepancy. Full cross-setting current tomography could expose the wrong matrices earlier. The example establishes failure of this reduced four-setting criterion, not a universal measurement lower bound.

## 4 · Other ways to fool the inference

**Four spectral settings can fail on every line at once.** Set $m=1$ and use $`H(p)=0.9 I+0.6\,p\cdot\sigma`$. Its upper eigenvalue is $0.9+0.6|p|$. It intersects $\sqrt{1+|p|^2}$ at two distinct positive radii since $0.64r^2-1.08r+0.19=0$ has two positive roots. Their signed values give four settings on every line. The cap holds. The required square identity already fails at rest. This shows the need for more than arbitrary four-point spectral sampling in section 2.

**Extra components can evade every positive energy test.** In three dimensions consider

```math
 H(p)=\begin{pmatrix}m&p^\top\\p&-m I_3\end{pmatrix}.
```

The positive energy is exactly $\sqrt{m^2+|p|^2}$ and a corresponding vector is $(E+m,p)$. These vectors span all four local components as $p$ varies. The speed cap holds. Two additional transverse modes at $-m$ spoil the square identity away from rest. The positive multiplicity is only one, below half the local rank. Even complete knowledge of the positive energies and their velocities would miss this defect.

**Repeated axes.** Take a valid mass matrix and use a single valid direction matrix for all three axes. All axial energies and multiplicities agree with the desired law. The mixed directions, transverse currents and isotropic speed bound fail. The [numerical controls](components.txt) include this case.

## 5 · What this says about spin

In three spatial dimensions $\Gamma=(B/m,A_1,A_2,A_3)$ consists of four pairwise anticommuting Hermitian involutions. The commuting involutions $i\Gamma_1\Gamma_2$ and $i\Gamma_3\Gamma_4$ have four joint sign spaces. Multiplication by $\Gamma_1$ interchanges the first signs and $\Gamma_3$ the second. All four dimensions agree. Thus **the total rank is a multiple of four** and a single independent positive polarization in half the rank is impossible. Rotations generated by $A_a A_b/2$ have a minus sign after a full turn since $(A_a A_b)^2=-I$ for $a\ne b$. This supplies the spinor representation. It leaves open extra copies, which physical rotations act on them, field quantization, statistics and particle identity.

**What to check first.** Measure the rank of the coherent density table and the ranks at fixed momenta. Resolve systematic errors before deciding that small singular values vanish. Check current bounds and continuity on the same superpositions. Reserve new directions for predictions. A second channel that sees the same phases with scalar cancellation must be established separately. No apparatus has passed this combined test here.

[PositivePort.lean](PositivePort.lean) verifies the forward factorization of section 1 from the bound and polarized continuity. [Finite resolution](Resolution.md) treats the spectral route of section 2 under additional controls. [Reversal.lean](Reversal.lean) checks the main block identities of section 3 from the measured equations. The determinant argument and the conversion from physical assumptions to those equations remain analytical. No experimental claim follows from the [synthetic data](components.py).

# A finite ring with a gapped mirror and a candidate 3450 light sector

**Daniel John Murray · The Bounded Observer · R255 · 27 December 2026 · Research draft for independent review**

[Study guide](README.md) · [Direct check](local.py) · [Spectrum](spectrum.py) · [Numerical results](spectrum-long.txt) · [Reproduction](Checks.md)

## 1 · Which part can be solved on the ring?

Can a local chain with finitely many states at each site support charged excitations going one way and different charges going the other way, while a reflected copy becomes heavy?

**Finite-ring result.** Two copies of a correlated hopping model use four fermion modes per site. With equal couplings the copies have opposite handedness under complex conjugation. Keep one copy uniform and pair the bonds of the other into isolated dimers. The full Hamiltonian has a unique ground state. Excitations confined to the dimer copy cost at least a fixed positive energy, independently of the length. The uniform copy has an orthogonal excitation costing at most $\pi^2/L$. Both statements follow directly on the lattice. [The charged-sector proof](Charged.md) goes further. It gives vanishing energy bounds at four specified charges and momenta. [The readout audit](Readout.md) tests which agreements contain independent information.

**Scaling result, conditional on the twisted XXZ spectrum.** At one choice of attraction and phases, the complete lattice of low-energy zero modes splits into four unit chiral generators. Their charges are 3 and 4 in one direction, 5 and 0 in the other. This is the proposed 3450 identification. The microscopic fermions carry charges 2 and 1. The candidates for the four light fields are local products of three of these fermion operators. The data below test the proposed identification through 18 sites. A proof of convergence of their local correlation functions remains open.

The copies are prepared separately and can be addressed separately. The period-two perturbation is explicit. These choices make the construction tractable and limit what it establishes about a generic microscopic mirror sector.

## 2 · Local Hamiltonian and seam convention

Take $L=4k+2$ with $k\geq1$, sites $j=0,\ldots,L-1$ and periodic fermions. For one copy let

$$
n_{aj}=c^\dagger_{aj}c_{aj},\qquad \nu_{aj}=n_{aj}-\tfrac12,\qquad
N_a=\sum_j\nu_{aj},\qquad X_{aj}=c^\dagger_{a,j+1}c_{aj}.
$$

Use the order of all sites of species 1 followed by all sites of species 2. Define

$$
h_j(\theta)=-\tfrac12\left(e^{i\theta\nu_{2j}}X_{1j}
+e^{-i\theta\nu_{1,j+1}}X_{2j}+\mathrm{h.c.}\right)
+\Delta\sum_{a=1}^2\nu_{aj}\nu_{a,j+1},\qquad H_\theta=\sum_j h_j(\theta).
$$

Here the Hermitian conjugate applies to both hopping terms. Set

$$
\theta=2\pi/5,\qquad \Delta=-\cos(\pi/10),\qquad
Q=2N_1+N_2,\qquad Q'=N_1+2N_2.
$$

The two species numbers are separately conserved. The subtracted background fixes the charge origin. Each rotation is a product of single-site rotations up to that constant phase. There are four states per site in one copy and sixteen in two. All terms act on adjacent sites.

The change of basis for density-dependent hopping phases has a direct precedent in [Schulz and Shastry, equations (18)–(26)](https://arxiv.org/pdf/cond-mat/9707135#page=7), including the interacting XXZ case. See also [Osterloh, Amico and Eckern](https://arxiv.org/abs/cond-mat/0003099). For this choice write

$$
B=\sum_{j>k}\nu_{1j}\nu_{2k},\qquad U=e^{i\theta B}.
$$

For a forward hop away from the seam, the change of $B$ is $\nu_{2j}$ for species 1 and $-\nu_{1,j+1}$ for species 2. For the hop from $L-1$ to 0 the changes are $\nu_{2,L-1}-N_2$ and $-\nu_{1,0}+N_1$. Thus $U^\dagger H_\theta U$ has real negative hopping amplitudes in the interior. At fixed $(N_1,N_2)$ it is the sum of two independent chains with forward seam multipliers

$$
e^{i\phi_1},\quad e^{i\phi_2},\qquad
(\phi_1,\phi_2)=\theta(N_2,-N_1).
$$

The seam in the **occupation matrix** also has the fermion reordering sign $(-1)^{L/2+N_a-1}=(-1)^{N_a}$. Omitting this sign changes the scaling lattice. The change of basis is nonlocal. The Hamiltonian before the transformation is local, and all tests of a local operator must account for its transformation as well.

## 3 · Two exact finite-size statements

### The uniform copy has a unique ground state

First consider the untwisted spin chain with Pauli bond operator

$$
\tfrac14(-XX-YY+\Delta ZZ).
$$

For even $L$ and $-1<\Delta<1$ its ground state is unique and has zero total $Z$. Here is a direct argument. Rotate axes to give the bond $\tfrac14(-ZZ-XX+\Delta YY)$. Each adjacent pair of bits can now be flipped with strictly negative matrix element, either $(-1-\Delta)/4$ or $(-1+\Delta)/4$. These flips connect every configuration of each parity $P=\prod_j Z_j$, since a succession of nearest-neighbour flips can flip any chosen pair. Perron–Frobenius gives a unique positive lowest vector in each parity sector. Both are even under $F=\prod_j X_j$, which permutes configurations within a sector and commutes with the Hamiltonian.

The conserved generator is now $S_y=\sum_j Y_j/2$. For even $L$, $e^{i\pi S_y}=FP$. Each parity ground vector therefore has rotation eigenvalue equal to its parity. Applying $S_y$ to a global ground vector of definite parity would preserve that rotation eigenvalue but reverse the parity. Any nonzero result would have to be a ground vector in the opposite sector, whose rotation eigenvalue is opposite. Thus $S_y$ annihilates every ground vector. Rotating back puts the ground space at zero total $Z$. In the original axes the negative exchange terms connect all half-filled configurations, giving uniqueness.

For each chain with a seam phase, replacing the amplitudes of a trial vector by their absolute values and setting the occupation-matrix seam phase to zero cannot raise its energy. This follows bond by bond from the negative hopping sign. In any sector with $N_a\ne0$, even this lower comparison energy is strictly above the untwisted half-filled ground energy. At $N_1=N_2=0$ both occupation-matrix phases vanish. The transformed two-chain ground state is the product of the two unique half-filled ground vectors. Applying $U$ gives the unique ground state of $H_\theta$.

### One copy remains light and the mirror has a fixed gap

Use a unit winding as in [Lieb, Schultz and Mattis](https://doi.org/10.1016/0003-4916(61)90115-4). Let $W=\exp[(2\pi i/L)\sum_j j n_{1j}]$. Translation changes $W$ by the factor $e^{-2\pi i(L/2)/L}=-1$ at half filling. The unique ground vector is a translation eigenvector. Both winding trials $W^{\pm1}|\Omega\rangle$ are orthogonal to it and preserve the particle numbers. If $T_1$ is the full species-1 hopping term, the average energy increase is

$$
(\cos(2\pi/L)-1)\langle T_1\rangle
\leq \tfrac L2(1-\cos(2\pi/L))\leq \pi^2/L.
$$

Each hopping bond has norm $1/2$, giving the first inequality. The lowest excitation in the balanced sector is bounded above by the better trial. This is a vanishing-gap result with no information yet about the charges of individual light fields.

Begin with two uniform copies $H_\theta$ and $H_{-\theta}$. Complex conjugation reverses their momenta while preserving their charges. The endpoint studied here is

$$
H_{\mathrm{end}}=H_\theta\otimes I+I\otimes G\sum_{j\ \mathrm{even}}h_j(-\theta),\qquad G>0.
$$

Every mirror bond is now internal to an isolated two-site cell. The diagonal transformation removes its phases. One species on that bond has energies $\Delta/4$ twice and $-\Delta/4\pm 1/2$. Each dimer has the sum spectrum of two such species and a unique ground state. The full mirror gap over all number sectors is exactly

```math
M=G(1+\Delta)/2=0.02447174185\ldots\,G.
```

Any excitation orthogonal to the subspace with the mirror in its ground state costs at least $M$. Fixing a charge sector may increase the threshold. The other copy remains unchanged. For example $G=8$ gives $M\simeq0.195774$, above the four selected sector energy differences already at $L=6$. For $G=1$ those differences are still above $M$ through $L=18$. The comparison of limits must specify the size and energy scale. No claim is made about an exactly solved transition between the two endpoints.

## 4 · Scaling input and the charge lattice

Here the argument uses external theory. In [Lukyanov, equations (2.1)–(2.14)](https://arxiv.org/pdf/cond-mat/9712314#page=3) the Pauli-chain convention is $-J_{\rm L}(XX+YY+\Delta_{\rm L}(ZZ-1))/2$. In the notation of this paper,

$$
J_{\rm L}=\tfrac12,\qquad \Delta_{\rm L}=-\Delta=\cos(\pi\beta^2),\qquad
\beta^2=\tfrac1{10},\qquad K=\frac1{2\beta^2}=5.
$$

The velocity in sites per unit time follows from the energy normalization in (2.6)–(2.8), $v=J_{\rm L}\sin(\pi\beta^2)/(1-\beta^2)=\sin(\pi/10)/1.8$. Energies are measured above the balanced ground state. The scaling dimensions in (2.12)–(2.14) use

$$
p-\bar p=s\beta,\qquad p+\bar p=(m+\vartheta)/\beta,\qquad x=p^2+\bar p^2
$$

for each chain before oscillator excitations. Choose spin up occupied, $s=N_a$. In (2.2) the raising operator across the seam has multiplier $e^{-2\pi i\vartheta}$. Thus $e^{-2\pi i\vartheta}=(-1)^{N_a}e^{i\phi_a}$. Take $\vartheta=N_a/2-\phi_a/(2\pi)$ modulo 1, absorbing any integer into $m$. The zero-twist case uses the periodic spectrum, equivalently the continuous limit in the twist. With $J_a=2m+N_a$ we have $J_a\equiv N_a\bmod2$. This $J_a$ is the current integer, distinct from $J_{\rm L}$ above.

Set $p_R=\sqrt2 p$ and $p_L=-\sqrt2\bar p$ componentwise. With $N=(N_1,N_2)^T$, $J=(J_1,J_2)^T$ the result is

```math
p_{R,L}=\frac{N\ \pm\ 5\left[J-\tfrac25(N_2,-N_1)^T\right]}{2\sqrt5},
\qquad x=\tfrac12(\|p_R\|^2+\|p_L\|^2).
```

For fixed labels the input predicts $E-E_0=(2\pi v/L)(x+n_R+n_L)+o(L^{-1})$, with nonnegative integer oscillator levels. The sign convention takes a forward translation eigenvalue as $e^{-iP}$ and positive residual momentum as right-moving. At zero coupling a wave $e^{ikj}$ has band energy $-\cos k$, fixing the positive-current convention near $+\pi/2$. Conjugating the ring reverses the assignment.

| Direction | $N$ | $J$ | $Q$ | $Q'$ | Momentum tested |
|---|---|---|---:|---:|---|
| R | $(2,-1)$ | $(0,-1)$ | 3 | 0 | $-\pi/2+\pi/L$ |
| R | $(1,2)$ | $(1,0)$ | 4 | 5 | $\pi/2+\pi/L$ |
| L | $(2,1)$ | $(0,-1)$ | 5 | 4 | $-\pi/2-\pi/L$ |
| L | $(-1,2)$ | $(1,0)$ | 0 | 3 | $\pi/2-\pi/L$ |

For the first two columns of generators the square bracket times 5 equals $N$. For the last two it equals $-N$. Each pair of $N$ vectors is orthogonal with squared length 5. Therefore these are pure chiral unit vectors with $x=1/2$. The whole lattice is accounted for. In integer coordinates $((N+J)/2,(N-J)/2)$ their columns are

```math
C=\begin{pmatrix}1&1&1&0\\-1&1&0&1\\1&0&1&-1\\0&1&1&1\end{pmatrix},
\qquad C^T\eta C=\eta,\qquad \eta=\mathrm{diag}(1,1,-1,-1).
```

The inverse $\eta C^T\eta$ is integral. There is no residual finite-index restriction on these zero modes. In this basis the two elementary backscattering labels $N=0,J=2e_i$ become $(2,1,-2,1)$ and $(-1,2,-1,-2)$. Both preserve $Q,Q'$, have zero self and mutual pairing under $\eta$, and have scaling dimension 5. Each has six units of absolute fermion number in the new labels. This explains the relation to six-field gapping terms at the level of labels. It does not identify the entire microscopic bond deformation with just those two continuum operators.

## 5 · Local probes and a numerical attempt to break the identification

A low level in a charge sector alone does not establish that a local probe reaches it. For each row of the table act on the balanced ground state by three fermion operations. For $N_1$ use sites $0,1$ in that order, taking only the first $|N_1|$ sites. For $N_2$ use $0,L-1$ the same way. Use creation for a positive entry and annihilation for a negative entry, applying species 1 first. Each product $O_N$ occupies just two neighbouring sites. These are charged, odd operators. Their two-point spectral weights can be considered without assuming access to coherent superpositions of charge sectors.

The particular sites matter. If the changes in the site occupations are $a_j,b_k$, the change in $B$ is

```math
\sum_j a_j\sum_{k<j}\nu_{2k}
+\sum_k b_k\sum_{j>k}\nu_{1j}
+\sum_{j>k}a_j b_k.
```

On the contributing initial configurations this reduces to $a_1\nu_{2,0}-b_0\nu_{1,0}+a_1 b_0$. The initial totals vanish and both initial occupations at zero are fixed by the required operations. The remaining diagonal phase is constant. The interspecies reordering sign is constant as well. Hence the absolute overlap factors into two single-chain matrix elements. A generic choice of sites need not have this property.

For the physical translation $T$ sending each site to its successor, write $z$ for a full configuration. Directly,

$$
B(z)-B(Tz)=\nu_{1,L-1}N_2-\nu_{2,L-1}N_1.
$$

Thus each factor of $U^\dagger T U$ rotates the occupation word and multiplies by $e^{i\phi_a\nu_{a,L-1}}$ and the ordinary fermion permutation sign. Using only the untransformed translation of the separated chains would give a wrong momentum test.

The [direct code](local.py) checks every hop on all 4,096 configurations of one six-site copy, the two-species dimer and the original correlated Hamiltonian in the selected sectors. Its [output](local.txt) includes the winding trials, the integer lattice identities and the local matrix elements. The [reduced calculation](spectrum.py) independently assembles the two seam Hamiltonians. It checks the four momentum eigenvalues and the local spectral weights. The [short run](spectrum.txt) uses dense diagonalisation. The [extended run](spectrum-long.txt) uses sparse diagonalisation for the last two lengths. Each row agrees across the four specified sectors to the displayed precision. This degeneracy follows from symmetry. [The complete multiplet test](Readout.md) also searches for unwanted extra states.

| Sites | Sector energy above ground | $L(E-E_0)/(2\pi v)$ | $`L\,\lvert\langle N\vert O_N\vert\Omega\rangle\rvert^2`$ |
|---:|---:|---:|---:|
| 6 | 0.08039921 | 0.44721185 | 0.23964364 |
| 10 | 0.05218388 | 0.48377856 | 0.23568710 |
| 14 | 0.03788984 | 0.49176887 | 0.23516972 |
| 18 | 0.02965815 | 0.49491074 | 0.23516842 |

Here the ket labelled by $N$ denotes the lowest state found in that sector. The scaled energies approach the proposed half-unit and the rescaled local weights appear to remain positive. Four sizes cannot establish either limit. The numerical eigenvalues are floating-point estimates. The residual tests in the code do not certify spectral ordering by interval arithmetic.

## 6 · Relation to previous work and open checks

[Wang and Wen](https://arxiv.org/abs/1307.7480) studied symmetric gapping and anomaly cancellation. [Zeng, Zhu, Wang and You](https://arxiv.org/abs/2202.12355) simulated selective gapping in a 3450 ladder with explicit six-fermion interactions. [Thorngren, Preskill and Fidkowski, §2.4](https://arxiv.org/abs/2601.04304) gave a solvable rotor construction. [Lu and Shao, §III.B and Appendix D](https://arxiv.org/abs/2608.02728) mapped a six-fermion deformation of a fermionic Villain model to mass terms in dual variables. Those rotor and Villain formulations allow infinite local Hilbert spaces. The present proposal uses finite occupation spaces, charge-dependent seam twists and composite low-energy labels. No historical priority is claimed.

The strongest next checks are to control the local form factors as $L$ grows, reconstruct the chiral local operator algebra including statistics, and determine stability under symmetry-preserving coupling between copies. A laboratory interpretation must address preparation and the accessibility of the required probes. This ring supplies neither a dynamical gauge field nor a derivation of particle assignments in three spatial dimensions.

# Can two units of charge arrive for less than one?

**Daniel John Murray · The Bounded Observer · R260 · Research in progress**

[Guide](README.md) · [Supported layers](Support.md) · [Checks](Checks.md) · [Replay](basis.py)

A bound pair in a two-site quantum system can oscillate between the sites at lower energy than the cheapest single charge. A different system, a shared oscillator with a repulsive interaction, obeys a linear energy floor even in a coherent superposition. The difference can be tested by checking the lowest energy at **each** charge.

## 1 · What must be checked

Use $\hbar=c=1$. Fix a length $b>0$ and an integer charge $Q$ whose sectors are preserved by the Hamiltonian $H$. Let $E_q$ be the infimum of the spectrum in sector $q$ and let the neutral ground state have energy $E_0$. The proposed cost per unit of charge is

$$
b(E_q-E_0)\ge |q|/2.
$$

For all populated or available sectors under consideration this is equivalent to both quadratic form inequalities

$$
H-E_0-Q/(2b)\succeq0,\qquad H-E_0+Q/(2b)\succeq0.
$$

Restricting to charge $q$ gives the two scalar requirements. Conversely, summing over orthogonal sectors proves the inequalities and gives $b\langle H-E_0\rangle\ge\langle |Q|\rangle/2$. Charge coherences do not contribute to these expectations. Equivalently the neutral ground state stays a ground state of $H-\mu Q$ throughout $|\mu|\le1/(2b)$. One isolated charge tests just one sector.

## 2 · A mobile bound pair

Use the two-site Hubbard Hamiltonian of [Matlak and colleagues, equation 5](https://arxiv.org/pdf/cond-mat/0204377#page=3) with attractive coupling, a specified linear energy per constituent and the following dimensionless parameters. The charge $N$ counts spinful fermions on the sites.

$$
bH=N-\frac3{10}\sum_{\sigma}
(c^\dagger_{1\sigma}c_{2\sigma}+c^\dagger_{2\sigma}c_{1\sigma})
-\frac85\sum_{i=1}^2 n_{i\uparrow}n_{i\downarrow}.
$$

The model has a unique empty ground state. The lowest values of $bE_q$ for $q=0,1,2,3,4$ are respectively

$$
0,\quad 7/10,\quad 1/5,\quad 11/10,\quad 4/5.
$$

The one-particle block has diagonal $1$ and hopping $-3/10$ for each spin. The three-particle block has diagonal $3-8/5$ and the same hopping magnitude for a single hole. Full occupation costs $4-16/5$.

For two particles write $D_\pm$ for the normalized sum and difference of the two doubly occupied site states. Let $S$ be the normalized spin singlet with one particle on each site. In the order $D_+,S$ the block is

```math
\begin{pmatrix}2/5&-3/5\\-3/5&2\end{pmatrix}.
```

Its eigenvalues are $1/5$ and $11/5$. The lower vector is $G=(3D_++S)/\sqrt{10}$. The odd state $D_-$ costs $2/5$ and the three triplets each cost $2$. The smallest $bE_q/q$ for $q>0$ is therefore $1/10$, although $bE_1=7/10$.

To see charge motion within the dimer, start in $(G+D_-)/\sqrt2$. The site imbalance $Z=(n_1-n_2)/2$ exchanges $D_+$ and $D_-$ and kills $S$. The relative phase gives

```math
\langle Z(t)\rangle=\frac3{\sqrt{10}}\cos\!\left(\frac{t}{5b}\right).
```

The sign reverses at $5\pi b$ while the charge stays exactly two. Both occupied energy levels are below the cheapest single particle.

Suppose each nonempty package also costs a fixed $w/b$, absent in the empty reference. At $w=2/5$ the two levels cost $3/5$ and $4/5$ in units of $1/b$. Each clears a single package floor of $1/2$ and misses the two-charge floor of $1$. Even $w=4/5$ repairs only part of the problem. The four-charge sector still costs $8/5<2$. The minimum overhead for all sectors is exactly

```math
w_*=\max_{q>0}\{q/2-bE_q\}=6/5.
```

This overhead is an illustrative added cost. The dimer gives no estimate of the mass of physical walls or of the work required to prepare a package.

## 3 · A shared mode for which the bound holds

For one complex mode take two real amplitude coordinates, radius $r$ in amplitude space and polar angle $\theta$. On $L^2(\mathbb R^2)$ take the regular oscillator

$$
H=\tfrac12(-\Delta+\omega^2 r^2)+U(r),\qquad Q=-i\partial_\theta,
$$

where $\omega>0$ and $U$ is continuous, bounded below and nondecreasing. This includes $U=gr^4$ for $g\ge0$. Then

$$
E_q-E_0\ge\omega |q|.
$$

**Proof.** Set $m=|q|$ and write the radial factor of an angular wave $e^{iq\theta}$ as $f=r^m u$. The norm measure becomes $|u|^2r^{2m+1}dr$ up to angular normalization. The kinetic identity is

$$
f''+r^{-1}f'-m^2r^{-2}f
=r^m\big(u''+(2m+1)r^{-1}u'\big).
$$

This is the radial equation in $2+2m$ dimensions. The identity holds on smooth regular radial test functions and extends by closure of the energy forms with the ordinary regular boundary condition at zero. The dimension shift is standard. See [Gu, Ma and Sun, opening discussion](https://arxiv.org/pdf/physics/0309093#page=1).

In the enlarged space split the coordinates into $x\in\mathbb R^2$ and $y\in\mathbb R^{2m}$. Monotonicity gives $U(\sqrt{|x|^2+|y|^2})\ge U(|x|)$. The enlarged Hamiltonian therefore dominates the original interacting oscillator in $x$ plus $2m$ free one-dimensional oscillators in $y$. The original ground energy is $E_0$ since any angular variation adds nonnegative kinetic energy. Each extra coordinate contributes at least $\omega/2$. The lower bound holds on every radial trial state, which proves the claim with the **interacting** vacuum energy subtracted. Equality occurs for $U=0$.

Thus $b\omega\ge1/2$ suffices for the sector test. For example, the lowest free massless radial mode in a three-dimensional Dirichlet ball of radius $b$ has $\omega=\pi/b$ since the regular radial wave is proportional to $\sin(\omega R)/R$ with its first zero at $R=b$. Keeping only that mode and adding the stated interaction defines a truncation. The comparison does not address coupling to other modes or the cost of the boundary.

## 4 · What the replay verifies

[Replay](basis.py) constructs all four fermion operators, checks their anticommutation relations and factors the characteristic polynomial in every sector of $10bH$ by exact integer arithmetic. It checks the pair block and charge motion algebraically and compares the full numerical evolution at 41 times.

For the quartic mode the replay uses circular oscillator occupations $(k+m,k)$ at fixed $m$. The free energies in units of $\omega$ are $2k+m+1$. The matrix of $X=\omega r^2$ has the same diagonal and adjacent entries $\sqrt{(k+1)(k+m+1)}$ from simultaneous raising of both occupations. The quartic term in these units is $(g/\omega^3)X^2$. One extra row of $X$ is kept before forming the projected square. The script compares 32 and 64 radial basis states at three couplings for $m=0$ through $6$. These Ritz energies check the calculation numerically. Differences of variational upper bounds alone cannot prove a gap inequality.

## 5 · Where the inference stops

Position and momentum uncertainty constrain spreads. They do not turn the total energy of an attractive system into a sum of isolated energies. The length $b$ sets the dimer energy units and is a cavity radius in the mode example. Neither calculation identifies a root-mean-square spread with a proper lowering height. A gravitational application must independently justify the allowed package, its localization and support, the energy actually delivered and the relation to area. Charge, number of packages and number of distinguishable messages remain different quantities.

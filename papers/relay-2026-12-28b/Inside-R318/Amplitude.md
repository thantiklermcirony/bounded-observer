# What happens when the probe has a fixed strength?

**Daniel John Murray · The Bounded Observer · R318 · Mathematical argument for review**

[Guide](README.md) · [Hopping spins](Soft.md) · [General result](Deadline.md) · [Trial calculation](amplitude.py) · [Output](amplitude.txt) · [Algebra](Amplitude.lean)

The twelve-spin construction cancels all six infinitesimal static stiffness errors through order $P^2$. At every fixed nonzero weak lapse contrast and fixed nonzero transverse flux, **the fraction of the arithmetic error that it can correct tends to zero** as the pattern grows. This statement concerns the exact ground energy, even if the spins have unlimited time to settle and can be entangled with the photons.

## 1. Quantity tested

Use the [tangential corner model](Soft.md) with the pin at vertex zero in each spin copy. Let $L\ge6$, $V=L^3$, $k=2\pi/L$, $g=\sin^2(k/2)$ and $f_j=\sqrt2\cos(kj)$. Take $N_j=1+P f_j$ with $0<|P|\le1/4$. Use a magnetic background $b$ along axis 2. Put $a_j=(N_j+N_{j+1})/2$ and $H(v)=1/\overline{1/v}$, with bars for period means.

Let $D(b)$ be the energy per vertex of the arithmetic field and empty spins **minus** the full ground energy per vertex at the same background. The empty spin trial has zero coupling expectation, so $D(b)\ge0$. Define $s=g|Pb|$. Constants in the bounds are uniform in this range of $P$ and independent of $L,b$.

**Claim.** For a fixed numerical constant $C$,

$$
 D(b)\le C\big[s^{4/3}+P^2g^2\big].
$$

For $|Pb|\ge\sqrt g$ and $s\le1$, one also has $D(b)\ge s^{4/3}/16$. These are estimates on the full minimizing energy. No small-source expansion will be used to prove them.

## 2. Why a finite density of flips costs energy

Consider one copy with lowering operators $a_x$ (distinct from the face weights $a_j$ above), $n_x=a_x^\dagger a_x$ and $\rho=V^{-1}\sum_x\langle n_x\rangle$. Write $K_0$ for its hopping energy with all bond strengths one and one positive pin of strength one. We first prove

$$
 \langle K_0\rangle/V\ge c_0\rho^2
$$

with an absolute constant. Reduced spin states may be mixed. For wider context on dilute lattice energies see [Ground state energy of the dilute Bose-Hubbard gas on Bravais lattices](https://arxiv.org/abs/2602.16566). We need only the following elementary estimate on a finite hard-core system.

**Box estimate.** On a rectangular box of side lengths between $R$ and $2R$, $R\ge1$ an integer, write $m$ for the box volume and $\mathcal D(u)$ for the sum of squared nearest-neighbour differences using only internal bonds. For a Hilbert-space-valued function vanishing at one vertex $x$,

```math
 \sum_y\|u_y\|^2\le C_0 m\,\mathcal D(u).
```

To verify this, expand in products of normalized Neumann cosine modes on the three paths of lengths $l_i$. Eigenvalues are $4\sum_i\sin^2(\pi j_i/(2l_i))\ge |j|^2/R^2$ with $`0\le j_i<l_i`$. Each eigenfunction has squared magnitude at most $8/m$. The sum of these squared magnitudes divided by the nonzero eigenvalues is bounded by an absolute constant. Indeed the number of nonnegative indices in shell $\max j_i=t$ is $3t^2+3t+1\le7t^2$ and there are at most $2R$ shells. This bounds the sum by $112R^3/m\le112$. Cauchy–Schwarz bounds $`\|\bar u-u_x\|^2`$ by $112\mathcal D(u)$, and the sum of squared deviations from $\bar u$ is at most $R^2\mathcal D(u)$. Thus $C_0=113$ suffices. Allowing a nonzero value at the marked vertex gives the analogous bound $`226m(\mathcal D(u)+\|u_x\|^2)`$ by subtracting $u_x$.

**Use the exclusion of a second flip.** Restrict the open box hopping operator to $n$ flips in the box. For a normalized vector $\psi$ and any fixed site $x$ use $u_y=a_x a_y\psi$. It vanishes at $y=x$ since $a_x^2=0$. Sum the box inequality over $x$. The left side is $n(n-1)$. The right side is $C_0m(n-1)$ times the box hopping expectation, because each bond difference applied to $\psi$ has $n-1$ flips. Thus for $n\ge2$ that energy is at least $n/(C_0 m)$. As the box hopping operator preserves number, it is bounded below by $(\hat n-1)/(C_0m)$ even without fixing the number sector.

For $\rho>0$ choose $R=\lceil(2/\rho)^{1/3}\rceil$. If $R\le L$, cut each periodic direction into $\lfloor L/R\rfloor$ intervals of lengths between $R$ and $2R$ and discard bonds between boxes. There are at most $V/R^3\le V\rho/2$ boxes of volume at most $8R^3$. Apply the number-sector bound using the positive part of $\hat n-1$ before replacing box volumes by their upper bound. The total energy is at least $V\rho/(16 C_0 R^3)$, and $R^3\le16/\rho$. If $R>L$, then $V\rho<2$. The estimate with the pin applied to $u_y=a_y\psi$ on the whole cube gives $V\rho\le226 V\langle K_0\rangle$, enough in this case too. Thus $c_0=1/(256\cdot113)$ works. Zero density is immediate. All actual lapse weights exceed $1/2$, so the estimate with $c_0/2$ holds per copy for the physical spin energies.

## 3. Bounding the full energy from below

Translate the arithmetic field by its classical minimizing configuration in the chosen flux sector. This is a unitary shift on the physical oscillator space. The classical flux is $b H(a)/a_j$ along axis 2 and zero in the other directions. Its magnitude is bounded by $3|b|$. The remaining zero-mean fluctuations have the arithmetic oscillator Hamiltonian.

For each of the eight active spin copies the coupling to the shifted magnetic fluctuation has strength at most $|P|g$ per site by [the explicit corner formula](Soft.md). All the spin flips appearing in this part are Pauli $X$ operators on distinct qubits and commute. In their common eigenbasis the field sees a numerical force, at most $4|P|g$ on each of two orientations. Completing the field square within the physical subspace lowers its ground energy per vertex by at most $32P^2g^2$. Indeed the smallest magnetic coefficient is at least $1/2$, and ignoring the constraint on translations only increases the possible lowering. The quantum zero-point frequencies do not change under a linear displacement. This gives an operator lower bound after restoring the spin space. The spin hopping energy need not commute with those flips.

The classical flux part has magnitude in expectation per vertex at most $6s\sqrt{\rho}$ for each of four copies. This uses $|\langle a_x+a_x^\dagger\rangle|\le2\sqrt{\langle n_x\rangle}$ and Jensen's inequality. Combining the estimates gives

```math
 D(b)\le32P^2g^2+4\sup_{u\ge0}\{6su-c_0 u^4/2\}
      \le32P^2g^2+18(3/c_0)^{1/3}s^{4/3}.
```

Here $u=\sqrt\rho$ and the relaxed maximum is at $u=(3s/c_0)^{1/3}$. This applies to arbitrary joint states, without a product ansatz. In particular $0\le D(0)\le32P^2g^2$ at finite contrast.

## 4. An explicit trial with matching power

Take the displaced arithmetic field ground state and all spins empty except the copy with normal 2 and zero corner offset. At each vertex in that copy use the real state

```math
 c_j|0\rangle-\mathrm{sign}(Pb)\,r f_j|1\rangle,\qquad
 c_j=\sqrt{1-r^2 f_j^2}.
```

For $0\le r\le1/4$ its gain per vertex is

```math
 G=\sqrt2\,s r H(a)\overline{f^2 c/a}
     -r^2\overline{a[D(fc)]^2}-9r^4-2N_0r^2/V
```

with $D$ the forward difference. On a bond the expectation of the hopping term is the squared difference of the two mean lowering amplitudes plus the two occupation probabilities squared. Summing the latter over the three positive directions gives $9r^4$ since $\overline{f^4}=3/2$ and the degree-five odd harmonics average to zero at $L\ge6$. The last term is the pin. The sign of the spin amplitude gives the favorable interaction energy.

For $r=s^{1/3}/8$ and $s\le1$ use $H(a)\ge1-2P^2\ge7/8$ by the endpoint chord bound for the reciprocal, $\overline{f^2/a}\ge1/\overline{f^2a}=1$ and $c\ge\sqrt{7/8}$. The map $u\mapsto u\sqrt{1-r^2u^2}$ is 1-Lipschitz on $[-\sqrt2,\sqrt2]$. Thus the weighted gradient mean is at most $\overline{a(Df)^2}=4g$. Also $2N_0/V\le3/L^3\le g/8$ for $L\ge6$. If $|P b|\ge\sqrt g$ then $g\le s^{2/3}$. Consequently

$$
 \frac{G}{s^{4/3}}\ge \frac{7\sqrt7}{16\cdot8}
        -\frac{33}{8\cdot8^2}-\frac9{8^4}>\frac1{16}.
$$

The variational principle gives $D(b)\ge G$. This establishes the claimed power from both sides when $|P b|/\sqrt g$ grows and $s\le1$.

## 5. Comparing orders of measurement

At the same nonzero background the arithmetic stiffness excess over the discrete harmonic reference costs

$$
 A(b)=\frac{b^2}2[H(a)-H(N)]
     =\frac{b^2 H(a)H(N)}8\overline{\frac{(N_{j+1}-N_j)^2}{N_jN_{j+1}a_j}}.
$$

This identity is the difference between the average of the reciprocals and the reciprocal of the average of a pair. With all rates bounded above and below, $A(b)$ lies between fixed positive multiples of $gP^2 b^2$. The actual change in flux energy from adding the spins, measured relative to zero flux in each system, is a lowering $D(b)-D(0)$. Hence

$$
 \left|\frac{D(b)-D(0)}{A(b)}\right|
 \le C_1\left[\left(\frac{\sqrt g}{|Pb|}\right)^{2/3}+
                   \frac{g}{b^2}\right].
$$

For fixed nonzero $P,b$ the fraction tends to zero. Even varying probes with $|P b|/\sqrt g\to\infty$ have this property. For a nonvanishing fraction one must shrink the product $|P b|$ to order $1/L$ or smaller along the successful sizes. This is necessary. It does not prove accuracy on every smaller scale.

In the other order, take the small-source coefficient first at fixed size. The [static calculation](Soft.md) gives $D(b)-D(0)=gP^2 b^2/2+o(P^2)$ for fixed $b$, the same leading coefficient as $A(b)$. The ratio tends to one. The two limits give different answers even for an experimenter willing to wait forever.

The discrete harmonic reference and the continuum sinusoidal harmonic reference also differ, but only exponentially in $L$ at fixed $|P|\le1/4$. Indeed expand $1/(1+P f)$ in its uniformly convergent geometric series. Every term of degree less than $L$ has the same discrete and continuous average. The two remaining tails are bounded by $2(\sqrt2 |P|)^L/(1-\sqrt2 |P|)$. This is negligible compared with the arithmetic error at fixed contrast.

The [numerical replay](amplitude.txt) evaluates the trial, tests small-box bounds and varies $r$ within that family. The all-state upper bound comes from the proof above. The flux experiment is static and external. It does not establish the performance of a particular human instrument, the nonlinear speed of a photon or a law of nature.

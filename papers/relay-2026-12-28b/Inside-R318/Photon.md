# The slowest spin can still split the photon readings

**Daniel John Murray · The Bounded Observer · R318 · Finite weak-source result for review**

[Guide](README.md) · [Static probes](Soft.md) · [Deadlines](Deadline.md) · [Calculation](photon.py) · [Output](photon.txt)

The tangential corner model gives the prescribed low-frequency photon coefficients when the period is held fixed and the photon wavelength grows. **Taking both scales large together gives a different test.** Even a photon much slower than the principal response can approach a weaker resonance caused by the pin. The two polarizations of a wave travelling parallel to the layers can resolve it.

All coefficients here mean coefficients of $P^2$ at zero source on the stated finite system, taken **before** any size limit. Near resonance there is no uniform finite-amplitude claim.

## 1. One pin in each repeated cell

Take a periodic cube of side $D=ML$ for integers $L,M\ge3$. The texture period is $L$, with

$$
 k=2\pi/L,\quad g=\sin^2(k/2),\quad \lambda=4g,\quad
 f_v=\sqrt2\cos(kv_1),\quad N_v=1+P f_v,\quad V=L^3 .
$$

Use the noncompact unit Maxwell lattice. Canonical momenta live on links, the face field $F_i(x)$ is the oriented curl of the link potential, and both canonical variables are restricted to the row space of the curl. This removes gradients and harmonic modes. Each half square carries the arithmetic mean lapse of its vertices.

Use a separate qubit array for each orientation $i$ and each of the four offsets $r$ from face base to corner. In each copy the spin Hamiltonian is

$$
 K(P)=\sum_{v,j}\frac{N_v+N_{v+e_j}}2
 (a_{v+e_j}-a_v)^\dagger(a_{v+e_j}-a_v)
 +\sum_{v\equiv0\bmod L}N_v a_v^\dagger a_v ,
$$

where $a_v=|0\rangle\langle1|$. With $s_v=a_v+a_v^\dagger$, the interaction for this profile is

```math
 P\frac{g}{\sqrt2}\sum_{i=2,3}\sum_{r,v}f_v s^{i,r}_v F_i(v-r).
```

The pins are at physical vertices, the same in every copy. There is no static flux background. Only the two tangential magnetic families couple. All comparisons use excitation energies **above the perturbed vacuum**.

## 2. Which levels are isolated?

The free photon energy at momentum $p$ is $|2\sin(p/2)|$ with componentwise sine. The lowest photon shell has twelve states, two polarizations for each of six signed axial momenta of magnitude $\kappa=2\pi/D$, and energy $\omega=2\sin(\kappa/2)$. There is no multiphoton state at this energy.

At $P=0$ each spin copy has unique empty ground state. Every lowering operator on a zero-energy vector must give the same result and the pin forces it to vanish. At fixed $L$ the minimum one-flip energy is positive independently of $M$. Indeed the one-flip Hamiltonian is a Laplacian with periodic unit pins. In each Bloch sector the energy of the componentwise modulus at zero twist is at most the original energy by the triangle inequality on every bond. If the one-flip matrix is at least $\epsilon I$, then the full operator is at least $\epsilon\sum_v a_v^\dagger a_v$ by factorizing the positive matrix difference. Thus eventually the shell lies below all spin excitations.

**A finite nonresonance check also works above this gap.** The spin Hamiltonian at zero source is a positive semidefinite integer matrix in the occupation basis, even with many flips. It cannot have the eigenvalue $\omega\in(0,1)$. Otherwise the monic minimal polynomial of $\omega$ divides its monic integer characteristic polynomial and has integer coefficients. For the last fact, clear denominators in both rational factors to primitive integer polynomials. Their product is primitive by reducing modulo each prime, so their leading coefficients must be units.

The same minimal polynomial divides $T_D(1-X^2/2)-1$, where $T_D(\cos t)=\cos(Dt)$. Its roots therefore lie in $[-2,2]$, since $T_D((z+1/z)/2)=1$ requires $z^D=1$. Positivity of the spin matrix puts all conjugates in $[0,2]$. Evaluating the minimal polynomial at one gives a nonzero integer of modulus less than one, as one factor is $1-\omega$ and all others have modulus at most one. This contradiction uses the exact unit hopping, pin and photon scale. For other choices one must check degeneracies anew.

At fixed size the shell is consequently isolated, even if lower spin states exist. The source terms grow at most quadratically in finitely many oscillator coordinates and momenta, with bounded spin factors. Their action in the number basis is bounded relative to the free Hamiltonian plus identity. On a contour isolating the shell the resolvent expands by a convergent geometric series at sufficiently small $P$. The first variation within the shell is zero. The arithmetic field perturbation has zero mean and cannot join different shell momenta, the spin variation annihilates the empty state and the interaction changes flip number. Thus the second coefficients are eigenvalues of the second-order matrix through the complementary states, with denominator initial minus intermediate energy.

## 3. The photon coefficient including the pin

For momentum $q=\kappa e_j$ let $h_q$ be the one-flip Bloch matrix on a single period. On periodic parts it is the Laplacian with differences $e^{iq_i}S_i-I$ plus a unit pin at zero, where $S_i$ is the forward shift. Define the unit vector $u=f/\sqrt V$ on the period and

$$
 R_j=\frac{\lambda}{2}\sum_{z=\pm\omega}
 \langle u,(h_q-z I)^{-1}u\rangle .
$$

The negative direction gives the same result by complex conjugation. Relative to the arithmetic Maxwell model the added quadratic coefficient of photon excitation energy is

$$
 \boxed{\Delta_j=-\frac{\omega g}{2}R_j}
$$

for a magnetic polarization along 2 or 3 perpendicular to travel, and zero for a magnetic polarization along 1.

To verify the normalization, a matching face matrix element has modulus $\sqrt{\omega/(2D^3)}$, since the curl of the unit polarization has length $\omega$. After multiplying by $g f_v/\sqrt2$, the one-flip vector from annihilating the photon has norm $g\sqrt\omega/2$ per corner. Its normalized periodic part is $u$ up to a common phase from the corner displacement. The intermediate one-flip energy $\epsilon$ gives denominator $-(\epsilon-\omega)$.

Creating a second photon first gives denominator $-(\epsilon+\omega_b)$ for added mode $b$. Commuting the final annihilator through the two creators gives one term identical to the vacuum shift and one removing the initial photon. In the latter term the added photon is the outgoing shell state, so $\omega_b=\omega$. This gives the second resolvent, including the extra factor for coincident photon modes. Distinct signed momenta cannot mix under translations by $L$ because $M>2$. The two magnetic polarizations at the same axial momentum have disjoint active copies. Pure field terms create no flip, so all cross contributions vanish. Summing four independent corners gives the stated coefficient.

## 4. Separating ordinary lattice dispersion

Compare with the **static reference** obtained by replacing the spanning face coefficient $n=(N_l+N_{l+1})/2$ by $h=N_l N_{l+1}/n$. Other coefficients are unchanged. The identity $h=n-(N_{l+1}-N_l)^2/(4n)$ gives an extra coefficient $-\omega g/2$ on the same photon branches relative to arithmetic, by the connected matrix element of the face square. Thus the spin system differs from the static reference by $g(1-R_j)$ in the $P^2$ coefficient of the **squared excitation energy divided by the flat $\omega^2$**. Multiply by $\omega^2/\kappa^2$ for squared coordinate phase speed.

Write $z=\omega^2$. The full coefficient in that normalization is

| Travel | Magnetic direction | Static reference | Add for spins |
|---|---|---|---|
| 1 | 2 or 3 | $-2-z[g-(1-g/2)z]/[4(g-z+z^2/4)]$ | $g(1-R_1)$ |
| 2 | 1 | $-1-z/g$ | $0$ |
| 2 | 3 | $-1-(1-g)z/g$ | $g(1-R_2)$ |

Interchange axes 2 and 3 for travel along 3. In particular the difference of the last two readings, third row minus second, is exactly

$$
 z+g(1-R_2).
$$

The known $z$ term is present even in the static lattice. Subtracting it isolates the clock contribution.

### Calculation of the static columns

Write layer weights as diagonal matrices, $S$ for the layer shift and $D_t=e^{it}S-I$. The squared frequencies are nonzero squared singular values of the curl with square roots of electric weights on input and magnetic weights on output, by eliminating the canonical momenta. Along 1 each polarization gives $\sqrt h D_\kappa\sqrt N$. Along 2 the sector with magnetic direction 1 at zero contrast uses the input square for electric direction 3. The other sector uses the output square for magnetic direction 3. Moving the outer square roots to the right gives generalized eigenvalue problems $A v=E B v$ in table order,

$$
 (A,B)=
 (D_\kappa^\dagger h D_\kappa,N^{-1}),\quad
 (D_0^\dagger h D_0+z N,N^{-1}),\quad
 (D_0 N D_0^\dagger+z n,h^{-1}).
$$

At zero contrast $B=I$ and the constant unit vector has simple eigenvalue $z$ in each problem. Write subscripts 1 and 2 for coefficients of $P$ and $P^2$. With zero first shift, the second coefficient is the constant expectation of $A_2-zB_2$ plus the squared transitions of $A_1-zB_1$ divided by initial minus intermediate eigenvalue, by solving the first derivative equation. Only the two layer momenta $\pm k$ enter.

Along 2 the direct contribution divided by $z$ is $-1$ in both sectors because the mean quadratic reciprocal coefficient is one. The first-order vectors are $2zf$ and $2z(f+Sf)/2$ times the normalized constant. Their squared norms are $4z^2$ and $4z^2(1-g)$, and the denominators are $-\lambda$.

Along 1 put $C=\cos(k/2)$ and $x_\pm=2\sin((\kappa\pm k)/2)$. The direct contribution divided by $z$ is $-1-g$. The two transition amplitudes are $(z+C\omega x_\pm)/\sqrt2$, using the centered phase of the face average. Thus the result is

$$
 -1-g-\frac12\sum_\pm\frac{(\omega+C x_\pm)^2}{x_\pm^2-z}.
$$

Substituting $x_\pm=C\omega\pm2\sqrt g\cos(\kappa/2)$ gives the first row.

### The iterated limit

At fixed $L$ take $M\to\infty$. The positive matrix $h_0$ here includes the pin. The periodic solution of $h_0 y=f$ is $y=(f-f_0{\bf1})/\lambda$. Hence $R_j\to1$ exactly in this limit. The speed coefficients approach $-2$ along 1 and $-1$ along 2 and 3, the continuum layered result for mean lapse times harmonic mean along the layers and harmonic mean squared across them. These values persist if $L$ then grows. This statement concerns the Taylor coefficients, without interchanging the source and volume limits.

## 5. Two large scales together

Here is an exact scalar expression for the frequency response. In the Fourier basis of one period the free spin eigenvalues are

$$
 d_m(q)=\sum_i4\sin^2((k m_i+q_i)/2),\qquad
 U_z=\frac12\sum_{\pm}\frac1{d_{\pm e_1}(q)-z},\qquad
 S_z=\sum_m\frac1{d_m(q)-z}.
$$

Use $z=\pm\omega$ in this section. The pin adds the all-ones matrix divided by $V$, and $u$ has entries $1/\sqrt2$ at the two indicated indices. Solving the diagonal system with the added common row gives

$$
 R_j=\frac{\lambda}{2}\sum_{z=\pm\omega}
 \left(U_z-\frac{2U_z^2}{V+S_z}\right).
$$

The free denominators cannot vanish either, by the integer argument applied to the unpinned large box. Put

$$
 A_L=1+\frac1V\sum_{m\ne0}\frac1{d_m(0)},\qquad
 A=1+\int_{[-\pi,\pi]^3}\frac{d^3p}{(2\pi)^3\sum_i4\sin^2(p_i/2)} .
$$

Then $A_L\to A$. Indeed the shell of centered maximum index $s$ contains $O(s^2)$ points with $d_m(0)\ge16s^2/L^2$. The contribution from radii below a small fixed momentum cutoff is bounded by a constant times that cutoff, and elsewhere ordinary Riemann convergence applies.

### The principal response

For $\omega/\lambda\to r>0$ away from squared lengths of nonzero integer vectors,

$$
 R_j\longrightarrow\frac1{1-r^2}.
$$

For each fixed $m$, $d_m(q)/\lambda\to|m|^2$. The finitely many low indices needed to avoid small denominators contribute only $O(1/(V\lambda))$ to $S_z/V$. Outside them the denominators are comparable in magnitude to $d_m(0)$, so the shell estimate gives $1+S_z/V\to A$. The pin term vanishes after multiplication by $\lambda$, and $\lambda U_{\pm\omega}\to1/(1\mp r)$.

The response can also grow with $L$. For travel along 2 choose $M=\lceil L/(2\pi)\rceil+3$ or $M=\lfloor L/(2\pi)\rfloor-3$ for large $L$. In either case $\omega/\lambda\to1$. The first sequence gives a positive response of order $L$, the second a negative response of order $L$.

Indeed $V(\lambda-\omega)=8\pi^3(M-L/(2\pi))+o(1)$. The six first-shell denominators multiplied by $V$ differ from this by $0,\pm16\pi^3$ up to $o(1)$, according to their component along travel. All have the designated sign and modulus eventually above 200. The zero index contributes $o(1)$ to $S_\omega/V$ and higher indices have positive denominators. Hence $1+S_\omega/V>1/2$. The quantity $U_\omega/V$ has the designated sign, modulus below $1/200$ and bounded away from zero. The pin correction cannot cancel it, and the negative-frequency contribution to $R_j$ stays bounded. Since $\lambda V$ grows linearly the result follows.

### A second crossing even when $\omega/\lambda\to0$

The lowest pinned energy is of order $1/V$. At zero twist the lowest root $\epsilon$ lies between zero and $1/V$ by positivity and the constant trial vector. The pin equation gives

$$
 \frac1{V\epsilon}=1+\frac1V\sum_{m\ne0}\frac1{d_m(0)-\epsilon}.
$$

The right side is $A_L+O(L^{-2})$ since $V^{-1}\sum_{m\ne0}d_m(0)^{-2}=O(L)$ by the same shell count. Thus $V\epsilon\to1/A$. A photon far below this scale recovers the static response. In fact for $\omega=o(1/V)$ the zero index dominates $S_{\pm\omega}/V$ in modulus, the pin correction vanishes and $\lambda U_{\pm\omega}\to1$.

But take $M$ of order $L^2$. Then $|q|,\omega=O(1/V)$ and $d_0(q)=\omega^2$. All nonzero-index denominators differ from $d_m(0)$ by $O(1/V)$. The same inverse-square bound gives

$$
 1+S_\omega/V=A_L-\frac{M}{2\pi L^2}+O(L^{-2}),\qquad
 1+S_{-\omega}/V=A_L+\frac{M}{2\pi L^2}+O(L^{-2}).
$$

For any fixed real $\xi\ne0$ take the nearest integer to

$$
 M_{\rm target}=2\pi L^2\left(A_L-\frac{\xi}{\lambda V}\right).
$$

Rounding changes $\lambda(V+S_\omega)$ by $O(1/L)$ in the expansion. Thus $\lambda(V+S_\omega)\to\xi$ while $\lambda U_{\pm\omega}\to1$ and the negative-frequency pin term tends to zero. The exact resolvent gives

$$
 \boxed{\omega/\lambda\to0,\qquad R_j\to1-1/\xi .}
$$

For example $\xi=1$ suppresses the leading correction and $\xi=-1$ doubles it. The difference of the two transverse polarization readings divided by $g$ tends to $1/\xi$, because $\omega^2/g\to0$. Even closer tuning with $\xi=0$ makes the modulus of $R_j$ unbounded. The finite spectra still avoid exact equality. This sensitivity concerns derivatives at zero contrast. It would be invalid to multiply a divergent coefficient by a fixed nonzero contrast to infer an unbounded physical speed.

## 6. Checks and scope

The [calculation](photon.py) diagonalizes the one-flip matrix on a $9^3$ array with 27 pins per copy. It constructs the four-state photon block for one magnetic direction using all four corners and the normalized two-photon intermediate states. It also tests independent twisted matrices for periods 3 through 5 and fits the three static branches from finite-source eigenvalues. Larger cases use the scalar sums. The [replay](photon.txt) gives $R_1$ about $1.980$ and $-0.0094$ for two integer choices at $L=128$, with both photon frequencies roughly $0.000158$ times $\lambda$.

The second crossing depends on the specified cosine at the marked vertices. The pin density, exact couplings, three spatial dimensions and independent copies are part of the model. A response coefficient describes a spectral experiment with arbitrary resolution. How much can actually be seen in a fixed time is a separate [deadline question](Deadline.md).

# A false extra direction

**R221 · Failure tests and scope**

[Guide](README.md) · [Shared detector](Shared.md) · [Physical flag](Flag.md) · [Run the example](colour.py)

The guarantee of zero false certification has a precise domain. Here is an explicit experiment outside it. It also supplies a check on the local colour projection, without a spectral limit.

## 1 · The smallest nontrivial example

Take two laboratory orbitals, two colours and two signal bosons. For two particles the totally symmetric joint space splits into symmetric spatial and colour pairs together, and antisymmetric spatial and colour pairs together. Write $s$ for the unit vector in the latter one-dimensional input sector. In normalized occupation notation,

$$
 s=(|0r,1b\rangle-|0b,1r\rangle)/\sqrt2 .
$$

The density in [Shared](Shared.md) is $1/4$ on this sector, and $1/12$ on each of the nine orthogonal symmetric-pair directions. Indeed $\phi_U^{\otimes2}$ has squared singlet amplitude $|\det(U/\sqrt2)|^2=1/4$. The remaining spatial reduced density on symmetric pairs is $I_3/4$ because the full two-slot spatial marginal is $I_4/4$. Averaging the colour rotation replaces the symmetric colour sector by its normalized identity independently of the spatial sector. For two colours this follows by diagonal phase rotations and rotations mixing the two basis vectors, whose only common commuting matrices on symmetric pairs are scalars. Cross terms with the antisymmetric sector vanish by the same rotations.

When both particles are gone, the reference alone remains. Its certificate projector is $|\bar s\rangle\langle\bar s|$. A pair with antisymmetric colours contains one of each in every basis. The symmetric pairs include the states with both particles orthogonal to $v$ as $v$ varies, spanning all symmetric colour pairs. With one or zero particles gone the projector is zero. To see this last assertion, consider the difference between the surviving colour and conjugate reference counts of red. Its zero eigenspace meets every irreducible colour component at those occupations. In the two-colour spin representation these components have integer spins at zero loss and half-integer spins at one loss. They contain weight zero or $1/2$ respectively, since the red imbalance equals the spin weight minus half the loss. The rotations of those weight spaces span their respective components. The [numerical check](colour.py) verifies the kernels directly by averaging over colour directions.

For identical colour-blind transmission $L$, the paired antisymmetric spatial amplitude has squared norm $\det(L^\dagger L)$. Therefore the probability that both particles are absent and the reference reports the singlet is $\det Q/4$. A single hidden spatial mode makes this exactly zero.

## 2 · Break just one assumption

Keep a single hidden spatial site, but let the two colours experience different orbital dynamics. Denote the two outgoing hidden rows by $\ell_r,\ell_b$. The amplitude from $s$ to one particle of each colour in that site is $(\ell_{r0}\ell_{b1}-\ell_{r1}\ell_{b0})/\sqrt2$. Including the reference weight gives

$$
 \Pr(\text{false spatial certificate})=\frac18
 |\ell_{r0}\ell_{b1}-\ell_{r1}\ell_{b0}|^2 . \tag{10}
$$

The test has found two distinguishable paths that cannot be attributed to two spatial sites. For example, a transfer that accepts orbital zero in red and orbital one in blue with unit amplitudes gives $1/8$.

Even the contact orbital can remain fixed. Couple orbital zero to the hidden site with rate $g$ for both colours, and the two laboratory orbitals with rates $h_r,h_b$, with zero diagonals. Then $\ell_{c0}=-igt+O(t^3)$ and $\ell_{c1}=-gh_ct^2/2+O(t^4)$, yielding

$$
 \Pr(\text{false spatial certificate})\sim g^4(h_r-h_b)^2 t^6/32
$$

for unequal laboratory couplings. If those couplings agree at $h$ and instead the hidden site has detunings $\Delta_r,\Delta_b$, the leading determinant is $-g^2 h(\Delta_b-\Delta_r)t^4/12$ for distinct detunings. This follows from the additional terms $-g\Delta_c t^2/2$ and $igh\Delta_c t^3/6$ on the two entries. The probability then starts at order $t^8$. Such a test is particularly sensitive to broken symmetry when additional spatial directions make only tiny contributions.

## 3 · A sufficient error budget

With one-particle generator error of norm at most $\gamma$, the corresponding $m$-boson change in the fixed sector has norm at most $m\gamma$ by the sum representation. Conjugation by the same flag dressing preserves the bound. If the initial vector has error at most $\zeta$ after phase choice and the remaining total Hamiltonian errors have norm at most $\rho$, the state norm error after time $t$ is at most $\zeta+t(m\gamma+\rho)$ by Duhamel. An initially forbidden outcome consequently has probability at most the square of this expression. The bound also applies to the whole clock and memory when the comparison evolution never writes the wrong label. It is sufficient and can be very conservative. With fixed imperfections the ideal asymptotic guarantee need not improve indefinitely.

## 4 · What would be inferred in a real test?

Separate spatial labels from conserved internal labels before running the test. With the ideal generator, choose independent preparations for a matrix of times so that observing one output does not change a later trial. Compare the terminal leakage eigenvalues and the joint local flag probabilities against the coefficients in [Leakage](Leakage.md) and the two-boson determinant here. Include deliberately colour-dependent controls, independent dark-count estimates and tests of the launch state. The clocked version has its own bounded transfer error in [Flag](Flag.md).

An observation inconsistent with these predictions outside the specified error model would count against the proposed device description. Conversely, agreement would establish compatibility in this experiment. It would not select a unique hidden topology, identify disconnected sectors or explain why the underlying dynamics are quantum.

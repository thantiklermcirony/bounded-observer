# Two clocks in a four-state subspace

[Map](../README.md) · [Hamiltonian](../Inertia/README.md) · [Read the gaps from the outside](../Bridge/README.md) · [Lean](Probes.lean) · [Log](Lean-log.txt) · [Explicit operators](check.py) · [Results](results.txt)

**The finite exchange model has a concrete pair of comparison operators.** One transfers phase charge between two banks. The other changes their joint spin while conserving total spin. Their free oscillations have the two gap frequencies used in the reconstruction. This construction works in the full tensor product, using addressable sites and a specific choice within the degenerate energy levels. It does not assert control over all multiplicity spaces.

## 1. Prepare opposite charges

Use the [two banks of twelve sites](../Inertia/README.md). Write $A,B$ for the positive central and spin metric coefficients and $J>0$ for the exchange strength. For charges $\pm k$ and common twice-spin $\ell$ the energy after a common shift is

$$
E_{k,\ell}=m_0+J[k^2/A+\ell(\ell+2)/B].
$$

Work in complex Hilbert space even for the real control group. In the four-mode case the positive and negative charge doublets can use the same spin basis, using the invariant antisymmetric tensor of $SU(2)$ to identify a conjugate doublet. For three modes the two active states form a doublet and the inactive state is a singlet, here called a vacancy. These labels refer to internal modes on fixed sites. Use a normalized spin singlet $(|01\rangle-|10\rangle)/\sqrt2$ on every chosen pair of spin sites.

Reserve one transfer block on each bank.

* **Four modes.** Fix eleven charge labels in the left bank with sum $+3$ and eleven on the right with sum $-3$. Put charges $-,+$ on the two remaining sites for the low state. Reverse them for the high state. The transfer $X$ interchanges these two local states and acts as zero on the other charge configurations of these two sites. It leaves their spin coordinates alone. In particular a spin on a transfer site may be singlet-paired with another site.
* **Three modes.** Fix ten active sites on the left and four on the right outside two reserved sites per bank. The two reserved sites in each bank can be a pair of vacancies or an active spin singlet. Take vacancy pair on the left and singlet on the right for low, interchanging for high. Use the sum of the transfer between these two states and its adjoint as $X$.


The centered charge is the sum of signs in the real case and the active count minus eight in the complex case. The bank charges are $(2,-2)$ for low and $(4,-4)$ for high. Pair the remaining active spins into singlets in each bank, including the spins on the two charged switching sites in the four-mode case. Choose one dedicated singlet per bank entirely away from the switch.

## 2. Change the spin

On one leg of each dedicated singlet, use the symmetric coupling

$$
O=\frac{1}{\sqrt3}\sum_{j=1}^3 \sigma^j_L\sigma^j_R .
$$

Here $\sigma$ denotes Pauli matrices, extended by zero on the vacancy. The two dedicated pairs are fully occupied. For their product $v$ put $t=Ov$. Each one-leg Pauli expectation is zero, and the three Pauli images of a singlet are mutually orthonormal triplets. Hence $t$ is normalized and orthogonal to $v$. It has twice-spin two in **each** bank. The combined spin is still zero since the dot product is invariant under simultaneous rotations. By the Pauli product identity $O^2=I-2O/\sqrt3$ there. In the basis $v,t$ the spin matrix is therefore

```math
\begin{pmatrix}0&1\\1&-2/\sqrt3\end{pmatrix}.
```

The charge operator $X$ is Pauli $x$ on the low and high switch states. The supports of $O,X$ are disjoint. Form the four states $G,B',A',A'B'$ by combining low and high with $v,t$, in that order. If exchange oddness is required, take each state minus its bank interchange, divided by $\sqrt2$. Use corresponding positions for the switches and dedicated spin legs in the two banks. Their selective control is an extra capability beyond the permutation-invariant free evolution. The swapped configurations have the opposite nonzero bank charges, and both probes commute with interchange. The same two matrices act. Spectator registers can be inert with identical neutral singlets in both banks. These states choose particular multiplicity directions in the full register, a different implementation from the vectorized harmonic compression in Inertia. $G$ is the lowest level of this block. Other sectors can lie lower.

## 3. Read both frequencies

The energies in this order, above $m_0$ and in units of $J$, are $(4,12,16,24)$ and $(18,30,72,84)$ respectively. For an equal real superposition of all four, with $\hbar=1$,

$$
\langle X\rangle_\tau=\cos(a\tau),\qquad
\langle O\rangle_\tau=\cos(b\tau)-1/\sqrt3,\qquad
a=12J/A,\quad b=8J/B.
$$

For example, assume the state $G$ is available and the free Hamiltonian can be compensated during control. A pulse $\exp(-i\pi X/4)$ gives equal charge probabilities. The off-diagonal probability of $\exp(-i\theta O)$ is $(3/4)\sin^2(2\theta/\sqrt3)$, so it too can reach one half. Separate phase controls can set the phases to zero, or the measured curves retain fixed phase offsets. Estimating both functions assumes repeated preparation and measurement. The [calculation](check.py) constructs the local matrices, checks the subspace and tests 804 expectations from the equal real superposition.

One could further postulate scalar couplings to $F_{\mu\nu}F^{\mu\nu}$ through $X$ and $O$. Inside this block each singly excited state then has a downward matrix element to $G$ with its corresponding probe. This is a possible interface for two-photon events, conditional on appropriate fields, kinematics and controls. No decay rate, universal selection of this interaction, absolute rest energy, locality in physical space or experimental implementation has been derived.

The [Lean module](Probes.lean) cancels the one-site terms of the two banks, identifies the resulting function with R93's mass formula, proves additivity on the rectangle of levels and composes the gap ratio with [Bridge](../Bridge/README.md). The register realization and the measurement model are separate arguments.

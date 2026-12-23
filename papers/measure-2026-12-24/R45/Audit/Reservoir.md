# What makes either equilibrium attainable?

[The static calculation](Proof.md) compares two states. Here a choice of contact operators **derives which polarization is reached** in a particular thermal Markov model. Initial system states can be correlated and far from equilibrium. Use the same finite-dimensional $H$ and $\beta>0$ as before.

## One generator, two contact sets

Write $H=\sum_E E P_E$. For each Hermitian contact $V$ resolve transitions into energy differences,

```math
L_{V,\omega}=\sum_{E'-E=\omega}P_E V P_{E'},\qquad
\mathcal L(A)=-2\pi i[H,A]+\sum_{V,\omega}\gamma_V(\omega)
\left[L^\dagger A L-\tfrac12\{L^\dagger L,A\}\right].
```

In each summand $L=L_{V,\omega}$. Assume positive rates on all present gaps, including zero, and
$\gamma_V(-\omega)=e^{-\beta\omega}\gamma_V(\omega)$. This is a specified frequency-resolved thermal Lindblad generator acting on observables. It imports a thermal bath and a Markov approximation. Although the contacts can be local, resolving the energies uses the full interacting Hamiltonian.

* With contacts $X_1,Z_1,X_2,Z_2$ the late observable $e^{t\mathcal L}(-X_1)$ converges to $h(U)$ from [section 2](Proof.md). The observed mean is the average of sector polarizations with **initial** sector weights, including for nonuniform initial states.
* Add hidden contacts generating the full hidden matrix algebra and it converges to $m_G I$. Hidden Pauli $X,Z$ on each hidden qubit suffice. Rates may be arbitrarily small but positive. This long-time conclusion supplies no uniform waiting-time bound.

## Proof

The full-rank state $\rho=e^{-\beta H}/\mathrm{Tr}(e^{-\beta H})$ is invariant. Indeed $L_{V,-\omega}=L^\dagger$, $L\rho=e^{-\beta\omega}\rho L$, and $L^\dagger L$ commutes with $\rho$. Substitution cancels opposite-gap contributions to the state derivative, including a vanishing zero-gap term.

The semigroup is bounded. Direct expansion gives
$$
\mathcal L(A^\dagger A)-\mathcal L(A^\dagger)A-A^\dagger\mathcal L(A)
=\sum_{V,\omega}\gamma_V(\omega)[L,A]^\dagger[L,A].
$$
Taking the invariant expectation with $A$ replaced by $e^{t\mathcal L}A$ shows its squared $\rho$-weighted norm is nonincreasing. Thus no growing eigenvalues or nontrivial Jordan blocks on the imaginary axis are possible. For $\mathcal L(A)=i\nu A$, $\nu$ real, the same identity and faithfulness force $A$ to commute with every $L$ and its adjoint. It commutes with each contact by summing over gaps.

The visible contacts force $A=I_{\rm vis}\otimes K$. The dissipator vanishes on $A$, and the visible partial trace of $[H,A]$ vanishes. Hence any nonzero such $A$ has $\nu=0$. Comparing the independent $Z_1,Z_2$ coefficients gives $[K,S]=[K,T]=0$. Conversely these relations suffice for stationarity with visible contacts since $A$ then commutes with $H$, its projectors, and all contacts. The extra hidden contacts restrict $K$ to scalars.

All remaining modes decay. The limit of $-X_1$ is therefore a fixed operator, scalar in the full-contact case, where the invariant expectation gives $m_G$. For the visible case, every fixed $A=I_{\rm vis}\otimes K$ commutes with $H,L,L^\dagger$, so $`\mathrm{Tr}(\rho A^\dagger\,\cdot\,)`$ is conserved. The operator $h(U)$ is fixed and has the same overlaps with these tests as $-X_1$. To see this first take $K$ a spectral projector of a Hermitian operator commuting with $S,T$, intersected with any sector of $U$. On that subspace the sector partition calculation still applies, giving exactly $h(u)$. Decomposing real and imaginary Hermitian parts extends this to every $K$ in the commutant. Faithfulness makes the fixed operator with these overlaps unique. This proves the claim.

## Test and limitation

[reservoir.py](reservoir.py) builds both complete superoperators in three four-qubit examples. It projects the observable onto the numerical null space along the range using both left and right singular vectors, checks all other eigenvalues decay, and compares the full limiting operator with the formulas. [Output](reservoir.txt) uses $\gamma(\omega)=1/(1+e^{-\beta\omega})$. The displayed mean starts from maximally mixed states.

This isolates a physical dependence that a closed theory would have to predict. Adding arbitrarily weak complete hidden contacts can change the infinite-time answer. At each fixed finite time the matrix exponential instead varies continuously in those rates. The limits of zero hidden contact and infinite time therefore disagree whenever $m_F\ne m_G$. Neither the choice of contacts nor their timescale follows from bounded observation alone.

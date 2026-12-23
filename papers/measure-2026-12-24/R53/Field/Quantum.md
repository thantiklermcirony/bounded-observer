# What the wave can carry between two quantum registers

**R53 · The scalar sector at quadratic order**  
[Action](Action.md) · [Classical response](README.md) · [Noise and nearby transmission](../Visibility/README.md) · [Finite memory](../Visibility/Meter.md)

This section takes the [reduced scalar action](Action.md) as a quantum model in its own right. It treats the source-dependent part of a matter Hamiltonian as an operator on finite registers. The spacetime background remains the specified solution. The registers have fixed eigenprojectors within each pulse, although different pulses may use different projectors. This is a choice of quantization and coupling. There is no proof that every material profile represents a physically available qubit.

## Canonical coupling

Work in the inner product given by the spatial mean. The free field $\chi$ has no constant mode. Let $\Pi=2\mathcal A v\dot\chi$, and impose the canonical commutator on nonconstant real orthonormal modes. With $F=R/(2hK)$ the Hamiltonian through quadratic order in the perturbations is
$$
 H_{\rm free}=\left\langle\frac{\Pi^2}{4\mathcal A v}
     +\mathcal A v a^2|\nabla\chi|^2\right\rangle,\qquad
 H_{\rm int}= \mathcal A v\langle R\rangle-\langle j,\chi\rangle+C,
$$
$$
 j=2\mathcal A v a^2\Delta F,\quad
 C=\mathcal A v\langle a^2|\nabla F|^2-K^2 F^2\rangle .
$$
Here $a=c_s/b$. The linear term is the constitutive energy before the metric responds. The force has zero mean. The contact $C$ retains all components of $F$ including its mean. A free normal-ordering constant common to every input drops from the experiment.

One can define the source-dependent evolution in the interaction picture. For each fixed label, integration of the free field against $j$ gives a linear combination of creation and annihilation operators. Its time-ordered exponential is a displacement times a scalar phase, since all commutators of the linear expressions are scalars. This follows first by multiplying short displacements

```math
 D(\alpha)D(\beta)=e^{i\,\mathrm{Im}\sum_n\alpha_n\bar\beta_n}D(\alpha+\beta),\qquad
 D(\alpha)=\exp\sum_n(\alpha_n c_n^\dagger-\bar\alpha_n c_n).
```

The polygonal sums converge if the displacement has finite path length in the one-particle norm and the scalar contacts are integrable. [A bound for the chosen slab profiles](../Visibility/Meter.md) proves this directly. Arbitrary vacuum energy and a single Fock representation of free evolution at all times are not required for the relative predictions.

## No channel across separated supports

The commutator of two free wave fields is a scalar solution of the homogeneous wave equation in either time variable. Its equal-time field value vanishes and the derivative is fixed by the field–momentum commutator. With *all* spatial modes the initial derivative is localized at coincident points, so the same energy argument as in the [classical proof](README.md) gives support in the two-sided acoustic cone. This can be checked first for a smooth compact smearing of the initial data.

Deleting the constant oscillator would generally change this argument by a spatially constant kernel. Here either force integrates to zero and thus annihilates that correction exactly. The commutator vanishes after both smearings when the supports are mutually outside the acoustic cones. For comparison, mode selection in light–matter models can spoil this property, as shown by [Tjoa and Martín-Martínez](https://arxiv.org/abs/1811.02036). The reason the mean can be removed from the *free* field here is the spatial Laplacian in the force. Dropping the mean from the **material contact** would create a spurious cross term.

For two disjoint supports each contact splits, since it is local in space. If the two world tubes are acoustically separated for every pair of active times, then every interaction term in one commutes with every interaction term in the other. Time ordering factors into $U_AU_B=U_BU_A$. For any receiver-register observable $O_A$ the Heisenberg result is $U_A^\dagger O_AU_A$. The remote unitary has disappeared. The proof also works with coherent decisions, extra memories and pre-existing correlations if the jointly accessible input state is held fixed. The elementary operational test is that of [Beckman, Gottesman, Nielsen and Preskill](https://arxiv.org/abs/quant-ph/0102043).

**This is exact within the quadratic quantum theory.** It holds beyond perturbation theory in the strength of its linear drives. The theory itself is a truncation in the gravitational and material perturbations. The statement neither controls neglected interactions nor guarantees sharply localized observables in a full quantum theory of gravity. For a distinct obstruction from gravitational dressing in perturbative flat-space gravity see [Donnelly and Giddings](https://arxiv.org/abs/1607.01025). Those boundary conditions differ from this compact model.

## Inside the cone

Fix a sender sign and factor its propagator to the left. Conjugating the receiver interaction by the past sender evolution replaces the free field by the free field plus the sender's classical retarded solution. A common final unitary on the field cancels from the reduced register. For receiver signs $\pm$, the receiver self-phase is even, whereas the linear drive, its shift from the sender, and the mixed contact are odd. The resulting relative phase due to the sender is twice the source variation in [the action](Action.md). The two signs displace the remaining field in opposite directions.

For a zero-mean oscillator vacuum, let $\alpha$ be the displacement for one receiver sign in the absence of the sender. The overlap of the two resulting field states is $`V=\exp(-2\|\alpha\|^2)`$. For an initial equal-amplitude superposition, and after removing any known sign-dependent reference rotation, the receiver's off-diagonal entry is $Ve^{it_Bd}/2$ for sender sign $t_B$. A negative-$`Y`$ read gives
$$
 P(1\mid t_B)=(1+t_B V\sin d)/2,\qquad
 \mathrm{TV}=V|\sin d|.
$$
For acoustically separated inputs $d=0$ in this calibration. The absence of a sender effect holds in any initial state under the stated factorization, even if the common readout probability differs from one half.

The [two finite profiles](../Visibility/README.md) illustrate the distinction between phase and contrast. A broad receiver and narrow sender give a nonzero difference at short range. Swapping them preserves the phase in this symmetric timing protocol yet makes a coherent measurement far harder.

### A constraint on genuinely sequential experiments

If the sender has **finished before the receiver starts**, only the emitted displacement matters. Write $\beta$ for the field displacement for the positive sender. In a common interaction picture the signal phase is $`d=4\,\mathrm{Im}\sum\alpha_n\bar\beta_n`$ up to orientation, by conjugating $D(2\alpha)$ by $D(\beta)$. Thus

```math
 |d|\le2\sqrt{\Gamma_A\Gamma_B},\qquad
 \Gamma_A=2\|\alpha\|^2,\qquad \Gamma_B=2\|\beta\|^2 .
```

Here $\Gamma_B$ is the cost *if* the sender were coherent. This gives a distribution-independent geometric bound on the displacement phase for these linear drives. The interpretation of the costs as negative log visibilities uses the vacuum. For any fixed $\Gamma_B>0$ the best possible contrast under this bound is at most
$$
 \max_{0\le r\le\pi/2} e^{-r^2/(4\Gamma_B)}\sin r.
$$
Fold any phase to the smallest nonnegative one giving the same absolute sine. Differentiation gives the unique maximizing $r$ by $r\tan r=2\Gamma_B$. Attainment requires access to the matched quadrature of the whole emitted wave. Spatial and temporal restrictions may lower the optimum. The simultaneous nearby profiles overlap in time and do not obey the sequential premise.

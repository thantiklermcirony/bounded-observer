[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Charge/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can an observer weigh an invisible offset?

**Daniel John Murray · Bounded Observer R135 · A finite quantum test and a conditional gravity test**

[Calculation](../../../../papers/signal-2026-12-25/Inside-R135/Charge/check.py) · [Saved replay](../../../../papers/signal-2026-12-25/Inside-R135/Charge/check.txt)

Two atoms become one bound object. An offset per **object** would change the energy released. An offset per **conserved constituent** cancels exactly. This distinction survives a coherent clock, a reference battery and a complete record of the conversion. A separate measurement of free fall could break the ambiguity **if** gravitational coupling tracks the disputed rest energies. That physical assumption is crucial.

## 1. What can change without moving a clock hand?

For a species $i$, write the family left open in R134 as

$$
E_i(p)=\sqrt{\mu_i^2+a p^2}-d_i,\qquad m_i=\mu_i-d_i,\qquad I_i=\mu_i/a.
$$

Here $m_i$ is rest energy, $I_i$ is the momentum per unit speed near rest, and $a>0$ is the proposed common coefficient. Hold $\mu_i$ fixed when testing a change of energy origin. Holding $m_i$ fixed while changing $d_i$ would change the inertia and would already be a different experiment. At fixed $\mu_i$, any velocity and any kinetic energy $E_i(p)-E_i(0)$ stay fixed. Two internal levels shifted equally also keep their splitting.

**Finite quantum statement.** Include the source, memory, other matter and any reference in the same description. Label a basis by complete configurations $j$, with species counts $n_j$. In units with $\hbar=1$, compare Hamiltonians $H$ and $H-D$ where $D$ is diagonal with entries $D_j=n_j\cdot d$. Add a common scalar freely. Suppose the initial preparation is the same, every Hamiltonian used during the experiment commutes with $D$, and the accessible final effects commute with $D$. Include any intermediate processing coherently in the apparatus with the same commutation property.

Then every final record probability agrees at every duration. In fact $U'(t)=e^{itD}U(t)$ even for time-dependent controls, by differentiating the product. Thus $U'^\dagger F U'=U^\dagger F U$ for each allowed effect $F$. Coherences in the initial state cause no exception. Joint clock and pointer probabilities, and hence conditional probabilities at clock readings of nonzero probability, also agree when the **joint effects** commute. A control applied conditionally on an earlier record can be included as a block control on the enlarged space. No purity, equilibrium or infinite reference is required.

There is a simple exact test for the required commutation. For every nonzero matrix element $O_{jk}$ of each included Hamiltonian, control or effect, collect the row $n_j-n_k$. Call the resulting matrix $R$. Then

```math
[D,O]_{jk}=(D_j-D_k)O_{jk},\qquad [D,O]=0\ \text{for all such }O\quad\Longleftrightarrow\quad Rd=0 .
```

This characterizes the commuting shifts, a sufficient invisibility criterion. Under a restriction to operations that preserve a total charge, a shift proportional to that charge has this form. If two parts of the apparatus can exchange a charge, their **difference** can be readable while their total remains invisible. This is the setting of [relational quantum observables](https://arxiv.org/abs/1703.10434). Only counting the target could create a fictitious effect.

For example, let one reference cell store a single $A$. The branches with two $A$ and an empty cell, or one $A$ and a full cell, can interfere within total charge two. An offset $t$ for each $A$, including the stored one, contributes $2t$ to both. Removing the reference term would predict a spurious fringe shift. If the stored $A$ has an independently varied local interaction, a new signal is possible.

The converse needs access. A disconnected initial state, a pointer blind to a phase, an unknown detuning or a clock read only at revivals can hide additional directions. One cannot infer detectability just from a nonzero commutator. And the proof concerns a Hamiltonian evolution with fixed preparation. In a constrained system changing the generator while keeping its required eigenvalue fixed may change the allowed states. An energy constraint or a physical clock reference must be checked separately.

### How quickly could a broken symmetry appear?

Use the operator norm. On $0\le t\le T$, suppose $`\|[D,H(t)]\|\le L`$ and $`\|[D,F]\|\le M`$ for an effect $0\le F\le1$. For the same initial state, a finite resolution limit is

$$
\lvert P'(F)-P(F)\rvert\le TM+\tfrac12 LT^2 .
$$

Indeed $V(t)=e^{-itD}U'(t)$ evolves with generator $e^{-itD}H(t)e^{itD}$. At each fixed $t$ the generator differs from $H(t)$ by at most $tL$, by integrating the commutator with the rotation parameter. Integrating the derivative of $U(t)^\dagger V(t)$ gives $`\|V(T)-U(T)\|\le LT^2/2`$. Rotating the final effect costs at most $TM$. For the remaining conjugation subtract $1/2$ times the identity from $F$. The centred operator has norm at most $1/2$, so the two changes of unitary together cost at most $`\|V(T)-U(T)\|`$. The bound holds for each binary outcome. For a conditional clock reading, add the bounds for the joint and clock effects and divide by the baseline probability of that clock reading, provided both denominators are positive. Rare postselection can therefore be costly.

The quadratic term is sharp at short times. Use Pauli operators, $H=gX$, $D=dZ/2$, the positive $X$ state as input and the positive $Z$ projector as effect. The input coherence is an extra preparation assumption. Here $M=0$, $L=|gd|$. Squaring $H-D$ gives $(4g^2+d^2)1/4$. Expanding its exponential gives the exact change

$$
P'-P=-gd(1-\cos(\Omega T))/\Omega^2,\qquad \Omega^2=4g^2+d^2.
$$

For $0<\Omega T\le1$ and $gd\ne0$, the fraction of the bound reached is between $1-(\Omega T)^2/12$ and 1 by the alternating cosine expansion. A very small mixing strength can hide a genuine offset in a finite experiment.

## 2. A signed energy comparison with finite references

Assume a resolved pair of complete configurations with count difference $r$, including a two-level energy store if used. Let the unshifted detuning be $\Delta_0$ and the new value $\Delta=\Delta_0-r\cdot d$. Include kinetic, binding, recoil and reference energies in this accounting. A single observed avoided-crossing gap can lose the sign of $\Delta$.

Suppose two calibrated settings supply opposite energy biases $\pm b$, with $b>0$, and the same magnitude of the mixing matrix element $g$. After removing a scalar, the two Hamiltonians are

```math
H_\pm=\begin{pmatrix}(\Delta\pm b)/2&g\\\bar g&-(\Delta\pm b)/2\end{pmatrix}.
```

The positive gaps $W_\pm$ obey

$$
W_\pm^2=(\Delta\pm b)^2+4|g|^2,\qquad
\frac{\Delta}{b}=\frac{(W_+/b)^2-(W_-/b)^2}{4}.
$$

Two measured frequency ratios thus determine signed detuning without a known mixing strength. A finite realization of the bias term uses a two-state selector with diagonal entries $+1,-1$ coupled to the pair's diagonal Pauli operator with coefficient $b/2$. Its state labels the setting. The selector can be held fixed during the reading. This assumes calibration of $b$ in a separate transition with known count change, and the ability to resolve both gaps with a common frequency reference. No absolute energy meter is required. It does not supply a free spectrometer or prove preparation of the two levels.

If each squared-gap error is bounded by $e_\pm$ and the two squared mixing magnitudes differ by at most $G$, the error on recovered $\Delta$ is at most $(e_++e_-+4G)/(4b)$ for exact bias. Unequal or drifting biases need another calibration. If calibrated signed detunings are available on rows spanning $R$, a shift is invisible to all those readings **exactly** when $Rd=0$. A battery with unknown changes introduces columns $B$ in the comparison equations. The target directions that can then be hidden obey $`Rd\in\mathrm{im}\, B`$, by compensating with a battery change. This last statement concerns linear detuning data alone.

In the checked two-species example $A+A\leftrightarrow B$, one neutral battery can absorb the released energy. The row $(2,-1)$ detects a uniform offset per object. It misses every offset $(t,2t)$. A five-state Hamiltonian in the replay mixes the two arrangements and battery levels while retaining a separate charge-one sector. The full interaction commutes with precisely those shifts in this family.

## 3. What changes with a moving source?

Keeping the entire interaction fixed preserves the first result for conserved charges, even with a dynamical source. A different proposal gives the disputed rest energy a **local** coupling to that source. The difference between the theories is then more than a global charge term.

A finite illustration has a tracer and a source each able to occupy two sites. Let $X$ exchange sites and $Z$ label them by signs. Assume real hopping strengths $h,k>0$ and a position-dependent interaction,

$$
H=hX\otimes 1+k1\otimes X+\lambda Z\otimes Z.
$$

The last term distinguishes like from unlike site labels. It can model the contrast of two separations. Both bodies move. Direct multiplication gives

$$
H^2=(h^2+k^2+\lambda^2)1+2hk X\otimes X.
$$

In each sector of $X\otimes X$ the Hamiltonian has trace zero, so the two within-sector gaps are $2\sqrt{(h\pm k)^2+\lambda^2}$. At fixed $h,k$ the ratio of their squares changes strictly with $|\lambda|$. The sign remains hidden from these two gaps. A constant per tracer changes neither gap. If a proposed change in the energy origin also changes the interaction magnitude, it can now affect the ratios. This is an example of a dynamical source with a specified interaction. It neither derives a gravitational field equation nor identifies which energy a real field couples to.

## 4. Conditional reconstruction using free fall and binding

Use one shared force profile and independently measured positive inertias $I_i$. As an extra weak-field hypothesis assume that the measured downward acceleration in a matched comparison is

```math
g_i=K\,m_i/I_i,
```

with the same positive factor $K$ for both bodies in that comparison. Any source dependence must cancel in the ratio. This assumes the rest energy $m_i$ supplies the gravitational coupling and excludes additional species-dependent forces. If gravity instead tracks $\mu_i$ throughout, the hidden shifts survive unchanged.

Let $\eta_{ij}=2(g_i-g_j)/(g_i+g_j)$. Each measurement determines the ratio of $m_j/I_j$ to $m_i/I_i$ as $(2-\eta_{ij})/(2+\eta_{ij})$. Within each connected component of the comparisons, fix one ratio to 1 and propagate to obtain relative responses $s_i$. Products around loops must agree or the exact hypothesis fails. All possible positive rest energies have the form

$$
m_i=\theta_{c(i)} I_i s_i .
$$

Now use measured conversions $R_m m=Q$, where the rows refer to matter counts and $Q$ contains independently calibrated transfers outside those counts. Do not count a transfer twice. Define

```math
T_{\ell c}=\sum_{i\in c}(R_m)_{\ell i} I_i s_i .
```

**Combined criterion.** The remaining unknown scales obey $T\theta=Q$. If a strictly positive solution exists, the masses are unique exactly when $T$ has full column rank. Any nonzero null direction permits a small perturbation preserving positivity. With unconstrained nuisance transfers $Bz$, replace that rank by $`\mathrm{rank}[T\ B]-\mathrm{rank}\,B`$. This argument also covers comparing a connected graph of clocks and reactions with several independent material references.

For a single connected component with equal accelerations, one measured release with $R_m I\ne0$ fixes the common ratio as $Q/(R_m I)$ for that row. Suppose the R134 family is applicable and the offset also cancels from the conversion, $R_m d=0$. Then $m=aI-d$ requires the common ratio to be $a$, so **all those offsets vanish**. In this conditional argument equal free fall reduces the ambiguity to one scale, and the binding contrast fixes that scale. It fails if the energy release was assigned by multiplying the inertial mass defect by the target coefficient in the first place.

### An exact example and its resolution limit

Take $I_A=10$, $I_B=19$, $a=1$, $m_A=10-t$, $m_B=19-2t$. Two $A$ convert to one $B$ with release 1 for every $t<9.5$. Under the stated gravitational law,

$$
\eta_{AB}=\frac{2t}{380-39t},\qquad t=\frac{380\eta_{AB}}{2+39\eta_{AB}} .
$$

At $t=1$ the signal is $2/341$. If $I_B=20$ with zero release, the same offset pattern gives equal fall at every allowed $t$. An unknown transfer in the only energy comparison can likewise absorb the anchor.

For one pair with known positive inertias, measured release $Q=2m_A-m_B$ and ratio $s=g_B/g_A$, one has $m_A/I_A=Q/(2I_A-sI_B)$. To use this with error bars, bound the denominator away from zero before dividing. A tiny binding contrast can make an algebraically unique recovery experimentally useless.

## 5. A real differential check

[Asenbaum and colleagues](https://doi.org/10.1103/PhysRevLett.125.191101) compared freely falling rubidium isotopes 85 and 87. They reported $\eta=[1.6\pm1.8\ (\mathrm{stat})\pm3.4\ (\mathrm{sys})]\times10^{-12}$. See their [experiment and uncertainty table](https://arxiv.org/pdf/2005.11624#page=4). This measures a differential acceleration. It cannot establish the model above or give absolute rest energies.

As a sensitivity exercise, take $|\eta|\le e=12\times10^{-12}$, the absolute central value plus twice the sum of both quoted uncertainty scales. This chosen box has no assigned confidence level. Assume $x=d_{85}/\mu_{85}$, $d_{87}/\mu_{87}=r x$, positive accelerations and no other cause of a difference. Then

```math
\lvert\eta\rvert=\frac{2|1-r|\,|x|}{2-(1+r)x},\qquad
\lvert x\rvert\le \frac{e}{|1-r|-e(1+r)/2}
```

when the denominator in the bound is positive and $r>0$. Use the [NIST tabulated atomic mass values](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Rb) 84.9117897379 and 86.9091805310 as nominal inertia ratios, holding them fixed and ignoring the small differences of atomic preparation for this illustration. Write their ratio as $u=I_{85}/I_{87}$.

| Assumed gravitational offset pattern | $r$ | Illustrative ceiling on the magnitude of $x$ |
|---|---:|---:|
| Equal per atom | $u$ | $5.22\times10^{-10}$ |
| Proportional to nucleon count | $87u/85$ | $1.95\times10^{-6}$ |
| Equal fractional offset | 1 | No differential sensitivity |

The comparison is thousands of times less sensitive to the second pattern. Rounding both inertias to nucleon counts would erase that contrast entirely. These are translations of a published summary under chosen couplings, with no raw-data reanalysis or new exclusion claim. The two isotopes alone lack the independently measured connecting energy transfer required by the reconstruction above.

Run **python -B check.py** for the exact arithmetic. The script checks the finite Hamiltonians, reference and transfer ambiguities, gap reconstruction, response ranks and sensitivity examples. The general implications are written arguments. Physical applicability, gravitational coupling and the availability of calibrated records remain open.

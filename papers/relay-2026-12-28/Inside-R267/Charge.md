# Can one conserved quantity make a clock transferable?

[Guide](README.md) · [Three](Three.md) · [Calculation](charge.py) · [Output](charge.txt)

A pulse can act on three different carriers through an actuator whose state nobody reads. Conservation of one quantity during that pulse can still force the same clock generator on all three. The quantity must connect the labels. An actuator that holds a reference for distinguishing the labels opens a loophole, even when the probability of changing labels tends to zero.

## 1 · The conserved quantity

Use a carrier label $A$, a common space of positions and directions $\mathcal H$, and an actuator $B$. A pulse acts **after** the carrier's free step, in the fixed physical direction basis of [Three](Three.md). At zero setting the pulse is the identity. Initially $B$ has the same state $b$ for every input, independent of label and motion. We can purify a mixed preparation by adjoining an untouched register. Write

$$
J_i\psi=|i\rangle\otimes\psi\otimes b,\qquad
J=\sum_i J_i(\langle i|\otimes I),\qquad M=Q_A+R_B.
$$

Identity factors are implicit. The bounded Hermitian operators $Q,R$ act on the indicated registers. Connect $i,j$ whenever $Q_{ij}\ne0$, and assume this graph is connected. For example use **one** projector $Q=|s\rangle\langle s|$ with $s=(1,1,1)/\sqrt3$. Ordinary conservation of total particle number gives no such connection.

**Exact pulse.** Suppose $W^\dagger M W=M$ and the pulse preserves each prepared label with probability one for every motion input. Then $WJ_i=|i\rangle\otimes T_i$ for isometries $T_i$ into motion plus actuator. Taking the $i,j$ matrix element of conservation for $i\ne j$ gives

$$
Q_{ij}I=J_i^\dagger W^\dagger M W J_j=Q_{ij}T_i^\dagger T_j.
$$

The actuator term vanishes between distinct retained labels. On each edge $T_i^\dagger T_j=I$, so $(T_i-T_j)^\dagger(T_i-T_j)=0$. All output isometries coincide, including every hidden record and relative phase. This requires conservation on coherent combinations, whereas equality of charge expectations tested only on the three separate labels would miss every off-diagonal block.

## 2 · A weaker test at zero setting

Let $W_\lambda=I+i\lambda K+o(\lambda)$ in operator norm, with $K$ Hermitian. Define $\mathcal G=J^\dagger KJ$ and $G_i=J_i^\dagger KJ_i$. The reduced output of the pulse on a density matrix $\rho$ of carrier and motion is $\rho+i\lambda[\mathcal G,\rho]+o(\lambda)$ by expanding and tracing out the actuator. Thus $\mathcal G$ is the effective generator even when the reduced pulse at finite setting is noisy.

Let $\Pi_j$ project onto label $j$. The maximum probability of changing from $i$ to $j\ne i$ over all normalized motion inputs is

```math
\|\Pi_j W_\lambda J_i\|^2=\lambda^2\beta_{i\to j}^2+o(\lambda^2),
\qquad\beta_{i\to j}=\|\Pi_j KJ_i\|.
```

Suppose the pulse conserves $M$ to first order and the probability of leaving each label is $o(\lambda^2)$. Then $KJ_i$ has label $i$ only, so $\mathcal G$ is block diagonal. As in the exact argument,

$$
0=J_i^\dagger[K,M]J_j=Q_{ij}(G_i-G_j).
$$

This proves equality of the entire generators. To apply [Three](Three.md) one still needs the analytic momentum description, the rest calibration and the band, direction and speed comparisons. The charge alone gives no clock curve.

**Only certain actuator fluctuations matter.** For $`\delta=\|\mathcal G-\bigoplus_i G_i\|`$, $`\epsilon_{ij}=\|J_i^\dagger[K,M]J_j\|`$ and $`\Delta_R=\|(R-\langle b,Rb\rangle)b\|`$, one has

```math
|Q_{ij}|\,\|G_i-G_j\|
\le \epsilon_{ij}+2\|Q\|\delta+
\Delta_R(\beta_{i\to j}+\beta_{j\to i}).
```

Indeed the $Q$ commutator compresses to $[\mathcal G,Q]$. Discarding its off-diagonal generator blocks costs at most $`2\|Q\|\delta`$. In the $R$ commutator subtract its mean. The vector $(R-\langle R\rangle)J_j\psi$ has label $j$ and norm $`\Delta_R\|\psi\|`$, so only the transfer from $i$ into $j$ contributes to that term. The other term uses the reverse transfer. This proves the bound. Add the resulting edge bounds along a path for a missing direct comparison.

In particular, if the prepared actuator is a charge eigenstate and $\mathcal G$ is block diagonal, conservation already suffices. A mixed actuator density matrix commuting with $R$ also works, since the partial expectation of $[K,R]$ then vanishes by cyclicity on the actuator. The transfer test is useful when that preparation guarantee is unavailable. Its supremum covers all motion inputs. A finite sample alone cannot establish the little-o condition.

## 3 · A counterexample at quadratic transfer probability

Give the actuator three more copies $B_1,B_2,B_3$ of the label space. Prepare $b=|1,2,3\rangle$, and use $R=\sum_j Q_{B_j}$. Let $S_j$ swap $A$ with $B_j$. For arbitrary bounded Hermitian motion generators $D_j$ set

$$
K=\sum_{j=1}^3 S_j\otimes D_j.
$$

Each term commutes with $M$ for **every** choice of $Q$, since that swap permutes the summands of the charge. But $\langle b|S_j|b\rangle=|j\rangle\langle j|$ on $A$, hence $\mathcal G=\bigoplus_j D_j$. The prepared copies distinguish the labels. A swap with a different label changes its actuator copy as well, making the transfer invisible in the compressed first derivative. The actual transfer probability can be of order $\lambda^2$.

Here is an explicit false clock for the three-carrier comparison if the common-generator premise is dropped. For $c_j=0.5,0.6,0.8$ put $\gamma_j=c_j/\sqrt{1-c_j^2}$ and choose $\eta=-1/4$. Use

```math
H_n(k)=\begin{pmatrix}0&e^{ink}\\e^{-ink}&0\end{pmatrix},\qquad
D_j(k)=(1+\eta\gamma_j^2\cos^2 k)H_1(k).
```

The projector formula of [Three §2](Three.md) gives signed response $\sigma(1+\eta p^2)/\sqrt{1+p^2}$ with $p=\gamma_j\cos k$. The numerator stays positive. Thus the three magnitudes agree for every shared speed, both bands and both orientations, and read one at rest. Yet at speed $0.4$ the common rate is $0.87287156$, different from both $1$ and $\sqrt{1-0.4^2}=0.91651514$.

A finite-range joint pulse realizes this derivative exactly. For $z_j=\eta\gamma_j^2$ write

$$
D_j=(1+z_j/2)H_1+(z_j/4)(H_3+H_{-1}).
$$

For each coefficient $a$ and corresponding index $n$, apply a rotation $\cos(\lambda a)I+i\sin(\lambda a)S_j\otimes H_n$. Each generator is a Hermitian involution before weighting. Each rotation preserves the charge and has finite range. The ordered product has derivative $iK$ at zero. This describes a finite-range motion coupled to a common actuator register. It makes no claim that a spatially distributed apparatus can access that register locally at no cost.

## 4 · Why the loophole survives weak observation

Use a fresh, independently prepared actuator at every pulse, discarding each output. Compare the reduced pulse with the ideal unitary $e^{i\lambda\mathcal G}$. Both have the same first derivative as channels. For the rotation product let $C=\sum |a|$ over its nine factors. For any input state including an untouched reference, the output trace distance per pulse is at most $2 C^2\lambda^2$.

To see this, a rotation channel has derivative given by a commutator of induced trace norm at most $2|a|$, and second derivative bounded by $4a^2$. The product rule bounds the second derivative of the whole channel by $4C^2$. Preparation and partial trace cannot increase the bound on Hermitian inputs. The ideal channel has the same bound since $`\|\mathcal G\|\le C`$. Taylor expansion of both channels, followed by the factor $1/2$ in trace distance, gives the claim. A coherent sign control just multiplies each generator by a Pauli matrix on the control and leaves the estimate unchanged.

Telescoping through $T$ pulses and any common intervening channels gives distance at most $2TC^2\lambda^2$. This includes storage of an entire first-hit record with a no-hit outcome. For $T=O(L)$ and $\lambda=O(1/L)$ the error vanishes. No estimate here covers arbitrary lifetimes, recycling the same actuator, or conditioning on a vanishingly rare event. The reduced pulse at finite $\lambda$ need not be an exact unitary on a fixed carrier. This is an obstruction to inferring the common generator from charge conservation and negligible **accumulated** transfer alone.

## 5 · What was checked and what is still assumed

The [calculation](charge.py) tests a retaining pulse with nontrivial actuator output and the swap construction. At $k=0.37$ the swap example gives maximum transfer probabilities divided by $\lambda^2$ approaching $1.1471,1.2370,1.6308$ for the three inputs. It checks 96 signed band responses. With both control signs coherent, one chosen input at that momentum and $\lambda=1/T$, the distance to the ideal carrier-dependent evolution fell from $0.07919$ at 16 pulses to $0.00517$ at 256. The [output](charge.txt) is a finite check of the model.

The charge is a symmetry of the **pulse**. Requiring a label-mixing symmetry of the free walk itself would generally fail. A translation-invariant conserved off-diagonal block would obey

$$
U_i(k)Q_{ij}(k)=Q_{ij}(k)U_j(k).
$$

At $\sin k\ne0$, the eigenvalues $\pm\sqrt{1-c_i^2\sin^2k}+ic_i\sin k$ have distinct imaginary parts across different carriers. Hence the spectra are disjoint and the block is zero. On the line this holds almost everywhere. The exceptional momenta alone cannot provide such a bounded translation-invariant coupling. This argument concerns the bare free walk, leaving open larger interacting systems.

The connected charge, its coherent conservation during an independently identifiable pulse, and the preparation or transfer guarantees remain physical hypotheses. If a superselection rule forbids such a mixing charge, this route does not apply.

[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Root/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The same gravitational history can write every pointer or none

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Ongoing research**

[Same gravity, different majorities](Correlations.md) · [Count meter](Echo.md) · [Inverse test](Inverse.md) · [The material law and stress](Matter.md) · [Sharp cost of flipping the records](Price.md) · [Numerical replay](../../../../papers/records-2026-12-25/Inside-R125/Root/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R125/Root/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R125/Root/Root.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R125/Root/Root-log.txt)

A sign lives in the relative phase of a pair of spins. It can be copied onto 64 imperfect internal pointers. Another device with exactly the same distribution of gravitating energy and pressure throughout the operation leaves every pointer blank. A third can write any chosen fraction of the available contrast. Even a sequence of coherent probes of the gravitational load cannot distinguish these devices in the model below.

There is still a measurable restriction. **A successful reversal requires a minimum integrated spread of the generator that sources expansion.** A reader could reject a proposed mechanism if the spread were too small. Observing the exact optimum does not establish that anything was written. The blind device attains the same spread.

For example, with independent initial pointer polarizations $r=0.2$ and equally likely signs, a successful 64-pointer device gives each reader 60% accuracy. A majority vote with a fair tie break gives 94.63094%. In the blind device even joint access to all the pointers gives 50%. Both have the same integrated spread, approximately $1.549521104$ in action units with $\hbar=1$.

This is a theorem about a homogeneous reduced model with specified matter, preparation and access. There is one cell and many internal subsystems. The word *history* means the full process seen by the gravitational and load probes defined in Section 3. It does not include unrestricted inspection of the apparatus.

## 1. The sign and the resources

Use spin labels $|01\rangle,|10\rangle$ with one shared excitation. The logical sign observable $L$ acts as exchange on this code, with eigenstates
$$
 |j_L\rangle=(|01\rangle+j|10\rangle)/\sqrt2,\qquad j=\pm1.
$$
A fixed relative phase in the second term, as in the imaginary exchange measurement in R124, changes the definition of $L$ by a rephasing. These states both have the same bare energy. Each single spin is maximally mixed. The interaction commutes with total bare excitation and with $L$. It can act trivially off the code. Thus the input sign remains available. A coherent superposition of the signs need not retain its off-diagonal coherence after the pointers are discarded.

Use $N\ge1$ degenerate two-level pointers, each initially in $\sigma_r=(I+rZ)/2$, independently, where $`0<r\le1`$ and $Z|0\rangle=|0\rangle$. Their answer is read in the $Z$ basis. One more degenerate helper starts maximally mixed. Its Pauli operators are $X_H,Y_H$. This helper supplies no initial polarization. The apparatus starts independently of the logical sign and the kinetic register. We assume these tensor factors, the relative exchange phase and a calibrated local basis for each answer.

The task is to preserve $\sigma_r$ for $j=+1$ and reverse the polarization to $\sigma_{-r}$ for $j=-1$. For a fully informed sign these are the most reliable simultaneous readings attainable with this closed ready state and no other memory to absorb entropy, as shown in [the cost theorem](Price.md). The outputs can be statistically independent **conditional on the logical sign**. They are copies of one observation. If the original sign is wrong with probability $e$, the majority accuracy $p$ relative to that sign becomes $e+(1-2e)p$ relative to the original source for symmetric errors. A new copy cannot correct a common upstream error.

## 2. A family of readers with one fixed load distribution

Let $F=X^{\otimes N}$ flip the entire pointer string. Denote by $\Pi$ the projector on all computational strings whose Hamming weight differs from $N/2$. This excludes nothing when $N$ is odd. Its populated probability is
$$
 w=1-\Pr(\text{weight}=N/2),\qquad
 1-w=\binom N{N/2}\left(\frac{1-r^2}{4}\right)^{N/2}
 \quad\text{for even }N .
$$
The omitted sector is already uniform within itself and reverses to the same state. Since $F$ commutes with $\Pi$, it can be left alone.

Use the Hermitian operator $K$ controlled by $L$. In its two logical blocks set

```math
 K_+=X_H\Pi,\qquad K_-=(\cos\theta\,X_H+\sin\theta\,Y_H F)\Pi ,
 \qquad 0\le\theta\le\pi/2.
```

Identities on other factors are implicit. Anticommutation of the helper axes gives $K^2=\Pi$. Its three spectral projections are $I-\Pi$ and $(\Pi\pm K)/2$. Tracing against the initial pointer and helper state gives
$$
 \Pr(K=0)=1-w,\qquad \Pr(K=+1)=\Pr(K=-1)=w/2 .
$$
These identities hold for every $\theta$ and every logical state. The expectation of $K$ vanishes as an operator on the logical factor after this partial trace.

[The material law](Matter.md) realizes, up to a scalar on each kinetic line, the propagator
$$
 U(g)=e^{-igK}=I-\Pi+\cos(g)\Pi-i\sin(g)K .
$$
The operation advances from $g=0$ to $\pi/2$ and then stops. A second version with constant positive generator passes the same readout point and continues. The matter law includes the energy of the interaction.

The plus preparation is unchanged as a density matrix. For minus, tracing out the helper gives

```math
 \rho_{B,-}(g)=(1-\lambda)\sigma_r^{\otimes N}
          +\lambda\,\sigma_{-r}^{\otimes N},
 \qquad \lambda=\sin^2g\,\sin^2\theta .
```

The cross terms vanish under the helper trace. The middle sector has the same probabilities in the two products, so it can be included on both sides. The single-pointer sign success is $(1+r\lambda)/2$ with equal priors. Intermediate values of $\lambda$ generally give correlated errors. At $\theta=\pi/2$ and the full pulse the product reversal is exact, and even the helper returns uncorrelated and maximally mixed for each classical sign. At $\theta=0$ the entire operation ignores the logical sign. Both endpoints have the same gravitational process.

For odd $N$, replace $F$ by the flip on **any subset** of the pointers. The spectral statement is unchanged since $\Pi=I$. Thus the number and identities of the readers that learn the sign can be varied at fixed load. In this odd case the load statistics do not even depend on the initial polarization. The exponential size of the register and an interaction acting jointly on many spins are genuine resources. [A second implementation](Matter.md) uses bounded interaction order with a different, larger spectral spread.

## 3. Why access to the whole gravitational history does not help

Throughout comparison the homogeneous stress, pressure, reduced expansion generator and their derivatives depend on the reader through a **single conserved operator** $K$. Its square is also a function of $K$. Include the kinetic register in the external space, with any spectator, probe memories or coherent controls. Permit arbitrary instruments on that space and arbitrary couplings acting on the reader through functions of $K$. The same protocol must be used with every candidate device. In particular, a protocol may interrogate the load at several scales, retain quantum phases, use incompatible external measurements or choose the next operation from a previous result. It may even directly measure the spectral label of $K$. It has no independent handle on its eigenvectors, the pointer axes or the logical sign.

**Process identity.** For each transcript, including all unobserved operations by dilation, a branch operator has the form
$$
 \sum_{k=0,\pm1} E_k\otimes J_k ,
$$
where $E_k$ are the spectral projections of $K$. This form is closed under products because $E_k E_l=\delta_{kl}E_k$. The operators $J_k$ depend on the chosen protocol and on $k$, and are identical across the devices. Adaptive choices are fixed within a given transcript. Tracing the reader cancels all different-$`k`$ terms. For initial external density $\rho_E$ the unnormalized external output is
$$
 (1-w)J_0\rho_EJ_0^\dagger+
 \tfrac w2 J_+\rho_EJ_+^\dagger+
 \tfrac w2 J_-\rho_EJ_-^\dagger .
$$
A sum over hidden Kraus indices can be taken afterwards. Even if the logical pair was entangled with external degrees of freedom, the result holds with its external marginal. The partial expectation of each $E_k$ over the fresh helper and pointers is a scalar times the identity on the logical pair. Thus prior shared preparation history is allowed if these fresh systems were still independent.

The output includes the probability of the transcript. Equality of all these states implies indistinguishability for all the stated protocols. Continuous bounded interactions diagonal in $K$ obey the same identity by solving each invariant block separately. There is no requirement that measurements made along the way leave the eventual pointer answers intact.

The claim compares devices with the same external initial state. If an earlier preparation already exposed the sign to an external witness, the witness can keep that evidence. If gravity resolves different positions or additional tensor components of the material, or if an external intervention changes the internal interaction axis itself, the block hypothesis must be checked again. The model proves no universal invisibility of information to a general metric field.

## 4. Looking at the load can spoil the answer

For the full writer $\theta=\pi/2$, let a monitor on a fixed kinetic line attach normalized states $|e_k\rangle$ to the three load sectors without changing $k$. Include any extra relative phase in the monitor states. Keep the intended pulse area $\pi/2$ and discard the monitor. Write $z=\langle e_-|e_+\rangle$. On the active sector the outgoing isometry is
$$
 -\tfrac i2\left[\Pi\otimes(|e_+\rangle-|e_-\rangle)
                 +K\otimes(|e_+\rangle+|e_-\rangle)\right].
$$
There is no initial pointer coherence between the active and omitted sectors. The helper trace removes the cross terms. Thus the effective reversal probability on minus is $`(1+\mathrm{Re}\,z)/2`$, and the plus state remains fixed.

For equal priors on the two active load values, the best monitor guess succeeds with $(1+D)/2$ where $D=\sqrt{1-|z|^2}$ by diagonalizing the difference of the pure meter states. The resulting sign success of an individual pointer obeys

```math
 \boxed{p_{\rm sign}=\tfrac12+\tfrac r4(1+\mathrm{Re}\,z)
       \ \le\ \tfrac12+\tfrac r4(1+\sqrt{1-D^2}).}
```

Real nonnegative overlaps attain the curve. Mixed monitor outputs can be purified, which can only improve their discrimination. This bound concerns a passive nondemolition load monitor with a fixed pulse and no outcome-dependent correction. It is not a theorem about arbitrary feedback. Perfectly resolving the two active branches halves the pointer advantage in this protocol. The meter itself still has no information about the sign in a fresh trial.

This gives a test distinct from comparing endpoint densities. Independently calibrate $r$, the active-sector discrimination $D$ and the relative meter phase. Vary the monitor strength at fixed control, then compare gravitating-load statistics and pointer sign frequencies across the full and blind writers. Extra accessible modes, direct sign leakage, preparation drift and changes in the pulse must be ruled out before interpreting a violation. These are synthetic predictions. No apparatus or empirical test is asserted.

## 5. What is established

The [material calculation](Matter.md) gives smooth pressure and energy budgets, a constant-generator alternative and a comparison with independent couplings. The [cost proof](Price.md) identifies the sharp conditional spread and a finite-error version. The [replay](../../../../papers/records-2026-12-25/Inside-R125/Root/check.txt) tests the algebra on explicit density matrices, including external probes. The [Lean statements](../../../../papers/records-2026-12-25/Inside-R125/Root/Root.lean) check selected scalar and finite-sum steps. The full operator, action and geometric arguments are written proofs.

The assumptions include the gravitational reduction, the internal factors, their degeneracies, the interaction law, the initial polarization and the probability rule. The result supplies a specific limit on inferring a record from its physical cost. It does not deduce which matter law nature chooses.

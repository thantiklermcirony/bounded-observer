# Recovering a scattering law from internal momentum counts

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026 · Research draft**

[Guide](README.md) · [Comparison wave](Reference.md) · [Delayed particle](Spectator.md) · [Proof inventory](Checks.md)

## The claim

Take the massive neutral scalar setting of [Reference §1](Reference.md), in three space dimensions and one time dimension. Assume coherent preparation of the specified incoming packets, including their relative phases. Count only unordered outgoing momenta and the number in the selected channel. The answer retained on each trial can be a single bit. Restrict every internal setting and outcome to be independent of common translations, boosts and rotations. Use packets of **total internal angular momentum zero**. The center of mass still has an ordinary normalizable external envelope.

With arbitrarily many such experiments and arbitrarily fine preparation and resolution, the data determine the two-particle scattering operator of this species, including the complex partial waves. Three incoming particles at a time suffice. In the purely elastic problem two incoming particles alone have no such phase sensitivity under these restrictions.

More generally, let $S_{bn}$ be the block taking $n$ incoming to $b$ outgoing quanta of this species, $n,b\ge2$. Allow at most one further particle on each side. If $b\ne n$ also allow coherent superposition of the incident $n+1$ and $b+1$ alternatives, within the same conserved charges. Then the same data determine the complex block in a common asymptotic convention. This conclusion applies to all such blocks where those preparations are allowed. The zero- and one-particle sectors are fixed by the vacuum and one-particle calibration and the mass gap here.

This is a conditional uniqueness theorem for **scattering data**. It does not reconstruct a unique underlying field algebra, select a particular scattering law, or prove that the observer can manufacture its own source. The hypotheses already include quantum mechanics and relativistic local fields. The method requires no analyticity of the scattering amplitude, no factorization into pair collisions, no absence of production, and no asymptotic completeness.

## 1 · A directly countable interference experiment

Take unit packets $F,G$ in the incoming test and comparison sectors, the latter with $r\ge3$ particles. $G$ denotes a vector in the free channel we want to project onto. Identify the incoming and outgoing copies by the free calibration. On this channel compute

```math
 H_r=\sum_{i=1}^r\frac{(P\cdot p_i)^2}{m^2 P^2},
 \qquad J_L=\mathrm{sgn}\,\cos(LH_r),
 \qquad P=\sum_i p_i .
```

Let $B$ be the scattering block from the test input to $r$ particles and $C=S_{rr}$. For $\lambda=1,-1,-i,i$ prepare

```math
 \Psi_\lambda=(F+\lambda J_L G)/\sqrt{N_\lambda},\qquad
 N_\lambda=\|F+\lambda J_L G\|^2 .
```

If the sectors differ then $N_\lambda=2$. If the sectors coincide the incoming normalization is known and tends to two by [Reference §4](Reference.md). Use the actual normalization. At a zero norm the unnormalized result is set to zero without a trial.

Count the sign $J_L$ of the outgoing momenta on events with exactly $r$ quanta in the target channel. Give every other outcome zero score, or return an independent fair bit. This defines an ordinary bounded binary effect on the channel and its complement. The ideal channel projection counts genuine scattering outcomes. Unresolved and missing physical events must be covered in the detector error model. Discarding them and conditioning on success would change the result.

Write $p_\lambda$ for the unconditional probability of the positive bit and $Q_\lambda=N_\lambda(2p_\lambda-1)$. With the inner product linear in its second entry,

$$
 Z_L=\frac{Q_1-Q_{-1}+i(Q_{-i}-Q_i)}4
     =\langle BF,J_L C J_L G\rangle.
$$

Indeed $Q_\lambda$ is the signed expectation on $BF+\lambda C J_L G$ before normalization. The two diagonal terms are independent of the preparation phase and cancel. The signs square to one. By the [comparison lemma](Reference.md),

```math
 |Z_L-\langle BF,G\rangle|\le
 \|C J_L G-J_L G\|\longrightarrow 0.
```

Thus the desired amplitude $\langle G,BF\rangle$ is the **conjugate** of the measured limit. The sign rule uses one scalar formed entirely from the outgoing momenta. No coherent recombination is performed on the outgoing particles. The reference is the very packet against which we want to test the amplitude, made to pass without interacting by changing its incoming phase.

### Keeping the total four-momentum distribution fixed

If each normalized $\Psi_\lambda$ is prepared separately, its distribution of total momenta can depend on $\lambda$. There is a version where the complete incoming total-momentum distribution is the same for either quadrature. Use a two-valued source flag carrying no four-momentum difference. For $\lambda=1$ or $-i$, prepare the joint state

$$
 \frac12\Big[|+\rangle(F+\lambda J_LG)+|-\rangle(F-\lambda J_LG)\Big].
$$

The parallelogram identity holds **on every total-momentum fiber**. Summing both flag populations gives precisely $`(\|F(P)\|^2+\|G(P)\|^2)/2`$ on that fiber for either setting. The two normalized internal vectors on each nonempty fiber are related by an internal unitary, extendible from their one-dimensional spans. This construction uses a source setting register. It does not use coherence of the flag at the output. Dephasing it in the indicated basis is harmless.

Read the outgoing sign and reverse it when the flag is negative. The average bit in sign units is $(Q_\lambda-Q_{-\lambda})/4$. It equals the required real or imaginary part directly. The flag can be a classical record of a randomized preparation with branch probabilities $N_{\pm\lambda}/4$. For conditioning on a given total, use the corresponding conditional norms. The two-branch identity removes changes in the total distribution **between quadrature settings**. Across different test packets or different $T$, separate source engineering is still needed. No momentum or angular directions are assigned to the flag.

## 2 · Why one more particle suffices

Now take $r=b+1$. For the $n$- and $b$-particle clusters with an additional momentum $k$ and active invariant mass $w$, use the normalized versions of

```math
 F_T=I_{n,T} f,\quad G_T=I_{b,T} g,\qquad
 I_{j,T}=\sqrt{j+1}\,\mathrm{Sym}_{j+1} e^{iTw}.
```

The last momentum is a coordinate in the unsymmetrized formula. The actual source and readout are fully symmetric. Restore the known positive packet norms after §1. By [the separated-shell argument](Spectator.md), with supports as specified there,

```math
 \lim_{T\to\infty}\lim_{L\to\infty}
  \|F_T\|\|G_T\|\ \overline{Z_L(T)}
 =\langle g,(S_{bn}\otimes 1)f\rangle .
```

For each desired tolerance first choose a finite $T$ adequate for the outer limit, then a sufficiently large $L$ for those fixed packets. There is no interchange of limits. The additional particle and the comparison wave solve different problems. The extra momentum supplies an internal direction and separates a particular subcollision. The sign modulation supplies the absolute phase comparison. Neither requires identifying the additional particle in the measured event.

## 3 · The angular information is complete

Use positive-energy mass-shell measure and disintegrate cluster momenta over total four-momentum $Q$ away from threshold. Boost the cluster to rest. For fixed $w$, rotations act on the relative momenta. The resulting Hilbert space is a sum over integer spins $j$ of $V_j\otimes M_{n,j}(w)$, where $V_j$ is the ordinary spin-$`j`$ representation and the second factor lists independent ways that spin can occur. This is the compact rotation group decomposition of square-integrable internal functions after boson symmetrization.

Translation covariance makes the scattering block diagonal in $Q$. Rotation covariance makes each block $1_{V_j}\otimes S_{bn,j}(w)$. Boost covariance transports it between frames. For two particles there is one copy of each even $j$ and none of odd $j$. See [Hebbar, Pochart and van Rees, Eqs. 181–189](https://arxiv.org/pdf/2611.38145#page=39) for the two-body decomposition and contraction bound. We absorb positive phase-space densities into normalized vectors on both sides. The amplitudes include the identity contribution.

At fixed combined mass $W>w+m$ the direction of $k$ in the cluster frame supplies a sphere with its rotation action. Its harmonics contain one copy of every integer spin. For a cluster multiplicity vector $a$ couple the spin basis $e_{j\mu}$ to the conjugate harmonics of that direction,

```math
 A_j(a)=\frac1{\sqrt{2j+1}}\sum_{\mu=-j}^j
 (e_{j\mu}\otimes a)\,\overline{Y_{j\mu}(\widehat k)} .
```

Use harmonics orthonormal for the normalized sphere measure. The contraction of a unitary representation with its conjugate is invariant. The cluster rest boost convention induces the same Wigner rotation on cluster variables and spectator direction. This is a scalar construction also at nonzero total velocity. The norm is $`\|a\|`$. With $a$ on the incoming side and $d$ on the outgoing side, orthonormality gives

$$
 \langle A_j(d),(S_{bn}\otimes1) A_j(a)\rangle_{\rm internal}
 =\langle d,S_{bn,j}(w)a\rangle .
$$

The invariant measure factors into cluster internal phase space and two-body phase space for masses $w,m$ at $W$. All radial Jacobians are positive inside the open windows. For a pair the singlet is $`\sqrt{2j+1}\,P_j(x)`$ up to basis phase, with $x$ the internal angle cosine of [Angular](Angular.md). There is no preferred spatial axis.

Use common normalized total and radial envelopes supported inside the windows of §2. Observations give integrals of the indicated matrix elements against the squared envelope. For each $w$ above both thresholds choose some $W>w+m$ and sufficiently small support near total rest. Varying the envelopes recovers measurable matrix elements almost everywhere. One can use countable dense sections of the multiplicity spaces, for example projections of simple functions in relative-momentum coordinates, and countably many window tests. A countable subcover suffices. Equality almost everywhere is equality of the scattering operators. No decision about an isolated value of a merely measurable function is possible from normalizable states.

## 4 · Size of a distinguishing signal

For two candidate theories sharing the channels and calibration put $`\delta=\|S_{bn}-S'_{bn}\|`$. The supremum over the experiments above of the absolute difference between their probabilities of a positive bit is at least $\delta/2$.

Choose spin, multiplicity tests and a window approaching that norm in §3. The decomposable operator norm is the essential supremum of the fiber norms. A countable dense family of unit tests and phases therefore works on some positive-measure subset to any strictly smaller target. Restrict the normalized envelopes to that set and adjust a common test phase so that the desired difference has positive real part. Use §2, then the two real settings of §1. If $D$ bounds the absolute differences of their bit probabilities, the real amplitude difference is at most

$$
 (2N_1 D+2N_{-1}D)/4=2D,
$$

since $N_1+N_{-1}=4$ for normalized branches. The restored norms tend to one. This proves the claim.

For two particles the restriction to invariant observations and no auxiliary particles is material. At fixed total mass and spin the identical scalar pair has multiplicity one, so a unitary scalar phase leaves all invariant effects on that sector unchanged. Inelastic probabilities, extra internal labels or an external angular reference can change this conclusion. The three-particle construction supplies the missing comparison within the stated class.

## 5 · What a finite measurement can certify

If each $p_\lambda$ is within $\epsilon$ of its ideal value, the error in each recovered quadrature is at most $2\epsilon$, using the sum of paired normalizations. Let $`\rho_L=\|C J_L G-J_L G\|`$ for the normalized comparison, and let $\sigma_T$ bound the absolute difference between the lifted matrix element and its cluster target. A bound on the final complex error for fixed exact norms is

```math
 \sigma_T+\|F_T\|\|G_T\|(\rho_L+2\sqrt2\,\epsilon).
```

Preparation, detector and sampling errors all belong in $\epsilon$. The first two physical approximation errors can become small for fixed test packets in the prescribed order. There is no model-independent resolution schedule here. With insufficient momentum resolution the rapidly varying sign can be averaged away. A phase-incoherent mixture of the two incident alternatives removes the desired cross term. See [the finite tests and controls](Tests.md).

Wave-packet interference to measure scattering phases has precedents. See [Karlovets on phases in wave-packet scattering](https://arxiv.org/abs/1611.08302). The specific argument examined here is that locality can supply the comparison packet, a symmetric count can read it, and one extra momentum can supply the angular multiplicity required for scalar-channel identification. Priority is unassessed.

## 6 · The remaining assumption

The experiment permits complex phases in the source calibrated identically for the two candidate laws. It still assumes an incident source capable of engineering invariant momentum correlations, including increasingly fine ones. All observables are functions of relative data, but wave packets and measurements still have to be built. A dynamical model of their production, accuracy, cost and storage is a separate requirement for a theory of observers. Distinguishability of scattering laws does not by itself select the law of our universe.

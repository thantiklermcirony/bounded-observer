[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R103/Carrier/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A moving reader that needs no encounter schedule

[R103](../README.md) · [Contact detector](../Detector/README.md) · [Source](../Delay/README.md) · [Checks](../../../../papers/observation-2026-12-24/Inside-R103/Carrier/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R103/Carrier/results.txt)

**Can a finite memory sweep through eight moving systems and bring back their quantum clock reading, even when their wave packets overlap?** Yes in an explicit one-dimensional model. The order of the eight encounters is immaterial. One time-independent translation-invariant Hamiltonian does the work. The price is a known address for each carrier, extra degenerate memory and particular interactions. A position-dependent change of basis makes the scattering problem exactly soluble. This is an existence construction. It cannot select that interaction uniquely.

## 1. Keep the same encoding throughout

Use eight distinguishable massive particles of masses $m_j=2+j$ for $0\le j<8$. Each has two degenerate tag states. A single excitation among the tags carries the logical label $|j\rangle$. The masses stay in fixed registers. Give every label the **same** motional and spin state. The initial logical amplitudes can be those of the [R102 clock](https://github.com/thantiklermcirony/bounded-observer/tree/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Engine), including a previously written phase. The storage test may instead supply a single occupied tag.

A ninth massive particle, the reader, has eight blank two-state slots and a setting register. Its rest mass is $M$. On the sector with exactly one excitation among all tags and slots the memory space has dimension 16 per setting. The construction extends to the full register. All gates conserve tag plus slot excitation number.

The setting chooses a unitary $B$ on the slots. Let it be the identity for the level test and a discrete Fourier readout for the phase test. Extend it as the identity off the one-excitation slot space. In particular the blank is fixed. Denote the swap of tag $j$ and slot $j$ by $S_j$. Set

```math
K_j=B\,\frac{\pi}{2}(I-S_j) B^\dagger,\qquad
V_j=e^{-iK_j}=B S_j B^\dagger .
```

The $K_j$ commute for different $j$ by simultaneous conjugation. The full product transfers any input from tags to slots, empties every tag and applies $B$ once. Different settings are blocks of one fixed controlled Hamiltonian. The setting need only reach the interaction when the memory is to be read. These are **addressed** interactions. They are more specialized than a single unlabelled collision repeated eight times. The ordered-counter implementation in [Detector](../Detector/README.md) illustrates what can fail without addresses.

This avoids a serious pitfall. If the incoming motional or mass state depends on $j$, say $|\chi_j\rangle$, transfer of the tags alone multiplies each reduced coherence by $\langle\chi_i|\chi_j\rangle$. Orthogonal mass assignments erase every phase in the reader. The mass permutations of [Delay](../Delay/README.md) therefore cannot simply be read by these swaps. The present model keeps a fixed set of masses and writes the phase in their tags.

## 2. An autonomous many-body Hamiltonian

Use one spatial coordinate per particle, reader $`x_*`$ and carriers $x_j$, with $`r_j=x_*-x_j`$. Write $\alpha=X,\ \beta=Z$ on each separate spin factor and $p=-i\partial_x$. In the free system take

```math
H_0=\alpha_*p_*+\beta_* M +\sum_j(\alpha_jp_j+\beta_jm_j).
```

Choose a smooth nondecreasing function $F$ equal to zero below $-R$ and one above $R$. On the full many-particle space set

$$
G(x)=\prod_j \exp(-i F(r_j)K_j),\qquad H=G H_0 G^\dagger.
$$

This unitary conjugate on the transformed free domain is self-adjoint. Differentiation on smooth compactly supported vectors gives

```math
H=H_0+\sum_j(\alpha_*-\alpha_j)F'(r_j)K_j.
```

The sign follows from $G(-i\partial)G^\dagger=-i\partial+(\partial F)K$ for one factor. The added terms are bounded. Each acts only between the reader and one labelled carrier at finite separation. The full evolution is autonomous. Common spatial translations leave $G$ unchanged, so total momentum is conserved. The exact conserved energy is $H$. Asymptotically the free energies and momenta are unchanged because the scattering operator acts only on memory. There is no assumption of separate conservation of $H_0$ inside a collision.

This construction is of the same mathematical type as coordinate-dependent unitary transformations of interacting one-dimensional systems. See [Schulz and Shastry](https://arxiv.org/abs/cond-mat/9707135) and [Jung on asymptotic gauge factors](https://arxiv.org/abs/math-ph/0412096). The incoming and outgoing slot measurements use one fixed physical convention. Transforming the observables with the states at both ends would erase the distinction.

## 3. Why simultaneous encounters work

Use positive-energy free packets with compact momentum support. Require the reader velocity $`p_*/\sqrt{M^2+p_*^2}`$ to exceed each carrier velocity by a uniform positive margin on their joint support. Carrier ordering is arbitrary. At large negative free time every $r_j$ is below $-R$ with probability tending to one. At large positive free time all exceed $R$. For smooth compact packets this follows by integration by parts in momentum outside each velocity interval, or by the strong free asymptotic velocity limit on the positive branch. Density extends the statement to square-integrable packets with that margin.

On the incoming free subspace the wave operators $W_\pm=\lim_{t\to\pm\infty}e^{itH}e^{-itH_0}$ therefore satisfy

$$
W_-=G,\qquad W_+=G V^\dagger,\qquad
W_+^\dagger W_-=V,\qquad V=\prod_j V_j.
$$

The motion cancels even for overlapping encounters. A common unitary change of slot basis costs no sequence of outside control pulses because it is built into the interaction. The reader carries a stable outgoing memory for an arbitrary subsequent free flight. A final irreversible classical observation, a reset, and a supply of fresh blanks are additional operations.

## 4. What writes a phase without an outside pulse?

A possible additional interaction writes a *relative* angle before swapping a tag. Use a source label $\ell=0,\ldots,8$ stored identically in isolated degenerate controls on the carriers. They remain on the source side. Let $N_j$ be the excited-tag projector. Use two smooth steps $F_{\rm w},F_{\rm r}$ with successive disjoint transition intervals inside $[-R,R]$. Replace each factor in $G$ by

```math
G_j(r)=e^{-i F_{\rm r}(r)K_j}
 e^{-i F_{\rm w}(r) (2\pi\ell/9)\,j N_j}.
```

Operators for **different** carriers still commute at every pair of separations. On the support of the writing derivative the reading step is zero. On the reading interval the writing has finished. The interaction is the previous one with $F'$ replaced by $F_{\rm r}'$ and an additional term $`(\alpha_*-\alpha_j)F_{\rm w}'(2\pi\ell/9) j N_j`$ per carrier. Thus even the writing part is independent of the readout setting. The exact outgoing factor is a write followed by a swap. On a one-excitation input with amplitudes $\sqrt{w_j}$ the code acquires the phase $e^{-2\pi i\ell j/9}$ before readout. A common coefficient multiplying every $N_j$ writes only a global phase.

The unknown is a calibrated interaction strength. Its integrated action is independent of crossing speed. This is **not an elapsed time generated by free motion**. The label is supplied and the coupling is engineered. At finite times different tags may be written and read in interleaved order. Although the asymptotic unitary factors as write then read, this alone does not realize the physical isolation or delayed-choice protocol of R102. For the memory test supply the independent prepared input before contact and omit the writer. Never give the source label to the receiving laboratory.

## 5. Finite flight bound

At times $-T,T$ let $\delta_-,\delta_+$ be the free probabilities that any separation lies outside the corresponding region of constant $G$. For a free input $\psi$ specified at reference time zero, insert $G e^{-2iTH_0}G^\dagger$ to obtain

```math
\left\| e^{-2iTH} e^{iTH_0}\psi - e^{-iTH_0}V\psi \right\|
\le 2(\sqrt{\delta_-}+\sqrt{\delta_+})=\eta.
```

The first difference acts on the incoming tail and the second on the outgoing tail. The difference of two unitaries has norm at most two. A binary readout that is deterministic ideally has error probability at most $\eta^2$ by projection. An expectation with score in $[-1,1]$ differs by at most $2\eta$.

Take independent normalized momentum envelopes $b^{-1/2}\cos(\pi(p-p_i)/(2b))$ on $|p-p_i|\le b$, zero elsewhere, times smooth real unit positive spinors. The distribution at time zero is centred at zero. At $\pm T$ the mean square deviation from $\pm v_i T$ is at most

$$
L_i^2=(\pi/(2b))^2+1/(4m_i^2)+(Tb/m_i)^2.
$$

In momentum space the position derivative splits into a real envelope and spin derivative, multiplied by $i$, and a real velocity contribution. The spin derivative norm is at most $1/(2m_i)$ by differentiating the half angle $\tfrac12\arctan(p/m_i)$. It is orthogonal to the spinor. The group speed has derivative at most $1/m_i$. For each pair use $`\|Y_*-Y_j\|_{\rm rms}\le L_*+L_j`$, which does not assume exact centring on the selected velocity at later times. Chebyshev and a union bound give

```math
\delta_\pm\le \sum_j \frac{(L_*+L_j)^2}{[(v_*-v_j)T-R]^2}
```

when the denominators before squaring are positive. The [calculation](../../../../papers/observation-2026-12-24/Inside-R103/Carrier/results.txt) uses $b=2\times10^{-4}$, $M=2$, central velocities $0.9,0.6$, $T=10^8$ and $R=4$ in the stated mass units. It bounds the expected score and level error at a specified finite flight time. The large time and narrow packet are resources, not experimental specifications. A perfectly timed external switch is unnecessary. The finite-time estimate still uses a prepared incoming packet and a read window.

## 6. Scope of the construction

The exact first-order model has both frequency signs. Positive asymptotic inputs emerge positive. A dressed positive sector $G\Pi_+G^\dagger$ is invariant, with a nonlocal projector. A free positive packet prepared at a finite incoming time need not lie wholly in this dressed sector. The displayed finite-time estimate concerns the full signed model. Finite range in one equal-time coordinate does not establish relativistic microcausality or a field vacuum.

An alternative with a lower bound is the same conjugation of $\sum_i p_i^2/(2m_i)$. The scattering proof survives separated group velocities. The covariant momentum squares then include terms coupling the reader and two overlapping carriers, and the free propagation no longer has a finite characteristic speed. Positive spectral restriction, strict propagation and interaction locality are separate demands.

The gates exploit degenerate tags. Every phase measurement needs an accessible relative convention, here encoded in the matrix elements of the interactions. Neither this construction nor the stationary constraint in [Delay](../Delay/README.md) derives those couplings from the exchange law. The finite internal memory lives with continuous motional coordinates. No creation of that reference from an incoherent initial state is asserted.

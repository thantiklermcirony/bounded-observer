[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/Clock.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# A clock that can hand over a prepared experiment

**R362 · Two autonomous local clocks, one finite time-independent Hamiltonian**

[Why this form](Access.md) · [The actual experiment](Trial.md) · [Test](../../../papers/relay-2026-12-29/Draft-R362/clock_test.py) · [Output](../../../papers/relay-2026-12-29/Draft-R362/clock_test.txt) · [Earlier obstruction](../Draft-R361/ContactClock.md)

An interaction that is permanently present in the microscopic equations can disappear **exactly** from every subsequent record available to specified observers. Here is a finite construction. The observers can check when the apparatus is ready without reading an exact time. They still need control over which parts of it can be touched.

## 1. The machine

There are two laboratories. Each has a clock with positions $0,\ldots,n$, data, and initially blank record slots. Position zero is the sealed sector of [Access](Access.md). At zero the instrument may ask whether the clock is there or shift the entire sector's phase. It cannot manipulate the contents there or coherently transfer population between zero and another position. A public measurement of data at the output must include the positive clock-position guard. Local data outside zero can be used by the specified instruments.

Let $A_j$ be the product of the local instructions through position $j$ with $A_0=A_1=I$. In units $\hbar=1$ write

$$
C=\sum_{j=0}^{n-1}\sqrt{(j+1)(n-j)}
  (|j+1\rangle\langle j|+|j\rangle\langle j+1|),\quad
A=\sum_j |j\rangle\langle j|\otimes A_j,\quad
H_i=\omega_i A(C\otimes I)A^\dagger .
$$

Each link applies only the next instruction $A_{j+1}A_j^\dagger$, and a reverse hop undoes it. The clock has no geometric interpretation beyond its specified ordered transitions. The excitation-preserving encoding can assign one excitation to each register, spread among as many modes as that register has basis states. A common bare energy per excitation is a scalar on that sector. This supplies no account of how the initial clean states were made.

Take $H_0=H_L+H_R$ with implicit identities, let $P$ project onto both clocks at zero and let $G$ be any joint unitary on the data being prepared, acting as identity on the other registers. Set

$$D=I+P(G^\dagger-I),\qquad H=D H_0 D^\dagger.$$

This is one time-independent generator. It modifies only edges leaving or entering the joint zero corner. At launch both clocks are zero, and the data are a product $\psi$ across laboratories. At any time the exact state is

$$D (A_L\otimes A_R)
\left(|c(t_L)\rangle|c(t_R)\rangle\otimes G\psi\right),\qquad
\langle j|c(x)\rangle=\sqrt{\binom n j}(-i\sin x)^j(\cos x)^{n-j},$$

with the natural tensor reordering and $t_i=\omega_i t$. To see the clock amplitudes, restrict the sum of $n$ independent bit flips to the permutation-symmetric subspace. It has matrix $C$ in the excitation-count basis. Applying the product rotation to the all-zero vector gives the displayed amplitudes. The two dressed local generators commute. The formula also permits separate elapsed local phases if rates vary independently multiplying just those generators.

Engineered transfer chains and circuit propagation are established methods. See [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131) and [Bausch and Crosson](https://arxiv.org/abs/1609.08571). The point here is the double-zero contact, its identification under a specified measurement menu and its use in a guarded experiment.

## 2. Continuous operational separation

For every allowed Kraus operator $M$, $MD=DM$. Consequently any finite history of allowed interventions, even at arbitrary times and chosen in response to earlier records, has the form
$$D U_0(t_m)M_{m-1}\cdots M_1 U_0(t_1)D^\dagger$$
with interval durations $t_j$, where $U_0$ is the product evolution. This follows branch by branch by cancellation. It holds for joint states with an untouched reference. If the actual commitment state has no support on $P$, the initial $D^\dagger$ does nothing. Final allowed probabilities are therefore **exactly** those from local evolution of the same state. Paths may later revisit zero. No bound on their number or the number of protected probes is needed.

This solves a different problem from switching off an interaction on the entire Hilbert space. For $K=(I-P)H_0P$ one has $K^\dagger K=n(\omega_L^2+\omega_R^2)P$. The difference $H-H_0$ has only the two off-diagonal blocks $K(G-I)$ and its adjoint on the sealed sector. Hence

```math
\|H-H_0\|=\sqrt{n(\omega_L^2+\omega_R^2)}\|G-I\|.
```

For $G=\exp[-i\theta Y\otimes X]$ with both rates positive and $0<\theta<\pi$, the crossing has operator Schmidt rank four. Expand $G-I$ into identity and the Pauli product. For each departure direction the symmetric clock hop multiplies the identity term, and the antisymmetric hop multiplies the Pauli term. In each lab these two hop operators and the two corresponding zero-position operators are linearly independent. The norm integral keeps growing throughout a run. The [analytic obstruction](../Draft-R361/ContactClock.md) to a universal exact switch remains.

At a coherent commitment with joint-zero probability $p$ and this Pauli gate, $0\le\theta\le\pi/2$, the absolute change in any allowed event after deleting the crossing is at most
$$\sqrt{1-[1-(1-\cos\theta)p]^2}.$$
Purify and compare the initial vector to $D^\dagger$ applied to it. Their overlap has real part $1-(1-\cos\theta)p$. If the flag has actually been measured with no subsequent interference between outcomes, the bound improves to $p\sin\theta$ by conditioning. For imperfect probe unitaries $W_j$ on dilations, commuting one copy of $D$ through the word costs at most $`\sum_j\|[W_j,D]\|`$ in vector norm by telescoping, with a separate allowance for the readout if necessary.

**What the records cannot say.** Starting at zero, the protected history could equally have come from a local generator with $G\psi$ supplied for free. A trusted product launch removes that alternative. For example a Bell preparation from $00$ gives probability one half of a completed $11$ carrier read, against zero for the same blank launch and identity contact. If the prior preparation is unverified, the same history does not locate the interaction in time.

## 3. Two wide reading windows

Use $n=512$. Apply no local data instruction before position 385. Use seven links to implement the [test circuit](Trial.md), then leave the data unchanged from 391 through 512. Define the handoff band $B=1,\ldots,384$ and the complete band $F=391,\ldots,512$ (here $F$ is a subset of the released sector). There are two options.

* With no intermediate read, a final clock in the complete band carries the completed program. The joint distribution conditional on both completion flags is exactly the intended one whenever the flags have positive probability.
* To check an actual commitment, each side records a coarse yes/no projection onto $B$. Both yes outcomes leave the prepared state $G\psi$ with the selectors still blank. This is true for the stated product launch, with no exact trigger time needed. Record failures and treat an incomplete bank as inconclusive. Never resolve the position inside the band when using the disturbance bound below.

Even for a general input in the two handoff bands, the accepted local transfer is
$$
F e^{-it H_i} B=(F e^{-i\omega_i t C} B)\otimes V_i ,
$$
where $V_i$ is the completed circuit. Hence clock success can be moved mathematically before the path experiment as a local filter. It preserves separability and untouched blank selectors. If success is correlated with other memories, the post-filter state can differ from the original state. The conditional path assumptions have to hold for that state as well. A protected mode supply cannot be inferred from success alone.

For the specified launch let the first local phase lie in $[\pi/6,\pi/4]$ and the final phase, measured from launch, satisfy $\sin^2 t_i\ge15/16$ in the first pass. The windows concern each laboratory's clock separately. An always-on isolated evolution supplies the programs. Coarse checks, recording the outcomes and reading the final bank require access at the stated times. There is no assertion of permanent retention or a guaranteed read at arbitrary phase.

At handoff the position $K$ is binomial with success parameter in $[1/4,1/2]$. Apply Markov to $3^K$ and count zero separately. At the final read use $2^{-K}$ on the unprobed trajectory. The one-clock failure bounds are

$$a=(3/4)^{512}+2^{512}/3^{385},\qquad c=2^{391}(17/32)^{512}.$$

Inserting the first projection deletes a vector of norm at most $\sqrt a$. On the good branch, without renormalizing, the final failure amplitude is at most $\sqrt c+\sqrt a$. Thus the probability of either failure is at most $a+(\sqrt c+\sqrt a)^2\le3a+2c$. The calculation can be done entirely in the local comparison, as the two clock projections commute with $D$. For 9,600 separate modules with two clocks each, the union bound is below $4.37\times10^{-19}$ in this ideal timing model. [The calculation](../../../papers/relay-2026-12-29/Draft-R362/clock_test.py) checks the rational estimates and independently propagates small systems. The tiny number only concerns clock-position tails. It says nothing about manufacturing errors, protection, calibration or missing laboratory records.

## 4. Can these clocks pass the access test?

For local evolution from the sealed position back to itself the block is $\cos^n(t_i) I$. Unitarity gives the least nonzero singular value of the released-to-sealed block as $\sqrt{1-|\cos t_i|^{2n}}$. For the released-to-released block the minimum is $|\cos t_i|^n$, by complementary row norms. Hence [coverage](Access.md) holds whenever both are nonzero on each side. At equal rates and $|\cos t_i|^n=1/\sqrt2$ the joint coverage parameter is $s=1/2$. The calculation uses the entire released subspace, including data registers. This full calibration is expensive. Measuring a few output bits on a single launch cannot replace it.

The construction uses a supplied laboratory split, selected rates and a restricted control algebra. It does not derive the restrictions on the sealed space, the common launch, the joint gate or the mechanism that supplies blanks. The next physical question is whether an independent description of what the observers can reach implies any of those resources.

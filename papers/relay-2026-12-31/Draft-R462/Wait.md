# A finite check of the whole motion without derivatives

**R462 · New argument to test · 30 December 2026**

[First result](First.md) · [Arithmetic and small models](wait.py) · [Output](wait.txt)

Use the stationary finite setup of First. Fix a proposed $H_J$ before validation. More generally the proposed dynamics need only preserve the exchange algebra and the density. Allow the true motion to leave the algebra. Write $\alpha_t$ and $\beta_t$ for true and proposed Heisenberg actions. For $T>0$ define the largest discrepancy of any exchange-algebra contraction, in the state-weighted norm,

```math
 d(t)=\sup_{A\in\mathcal A,\ \|A\|_{\rm op}\le1}
 \|\alpha_t(A)-\beta_t(A)\|_{2,\rho}.
```

This is a measure of single-time operator error with a reference state. It also controls two-time correlations against unit-norm references by Cauchy–Schwarz. A small error need not control conditioning on a rare postselected history.

## One comparison

Choose a uniformly random time $t$ between zero and $T$ and a uniformly random permutation $P$ of the tracks. Let $U$ be the true Schrödinger propagator, $V$ the proposed propagator at this time. Interfere two unitary branches, one applying $U$ followed by $P$, the other applying $\beta_t(P)$ followed by the **same** $U$. Their difference is $U(\alpha_t(P)-\beta_t(P))$. The probability of the minus port for an equal coherent superposition is

```math
 p(P,t)=\|\alpha_t(P)-\beta_t(P)\|_{2,\rho}^2/4.
```

No reversal of the true dynamics is needed. This requires controlled application of $P$ and of the predicted $`V^*PV`$, a phase reference, a coherent branch register isolated during the wait, and an unchanged evolution on both branches. It assumes independent repetitions with the same initial law. Arbitrary candidate unitaries may be expensive to implement. Without control of these operations this experiment is only a proposal.

Let $\mu$ be the average minus probability. Then
$$
 4\mu\le\sup_{0\le t\le T} d(t)^2\le48\mu .
$$
The constants do not grow with the number of tracks. No upper frequency bound or time derivative enters this ideal randomized test.

The short proof here gives a conservative bound. The [sharp proof](Sharp.md) replaces 48 by **24** on both the interval and a uniform grid. Single-source reuse has its own [restrictions](Reuse.md).

## Proof

At fixed $t$ put $`W=U V^*`$. Unitary invariance for propagators commuting with $\rho$ gives
$`\|\alpha_t(A)-\beta_t(A)\|_{2,\rho}=\|[W,A]\|_{2,\rho}`$.
Twirl $W$ by the permutation group to obtain its orthogonal projection $\bar W$ onto the commutant in the weighted norm. Averaging the squared distance between $W$ and its conjugates gives

```math
 4\,\mathbb E_P p(P,t)=2\|W-\bar W\|_{2,\rho}^2.
```

Since $\bar W$ commutes with $\mathcal A$, taking commutators of $W-\bar W$ with its contractions gives $`d(t)^2\le8\,\mathbb E_P p(P,t)`$. The reverse inequality $`4\,\mathbb E_P p(P,t)\le d(t)^2`$ is immediate.

The group laws and invariance of $\mathcal A$ under $\beta$ give $d(s+t)\le d(s)+d(t)$. Apply the triangle inequality after inserting $\alpha_t\beta_s(A)$. Also $d(-s)=d(s)$ by applying $\alpha_s$ and substituting $\beta_{-s}(A)$. For each fixed $0\le t\le T$ integrate
$$
 d(t)^2\le 2d(s)^2+2d(t-s)^2
$$
over $0\le s\le T$. The average of the last squared term before its factor of two is at most twice the average on $[0,T]$ by evenness. Hence the supremum squared is at most six times the time average of $d^2$, proving the result.

## Finite decisions and the price of timing

With independent trials, the sharper result bounds the probability of a zero-minus record by $(1-\epsilon^2/24)^m$ if any discrepancy reaches $\epsilon$ anywhere in the interval. For $\epsilon=0.1$ and one percent false certification risk, 11,051 trials suffice. If all trials give plus, certify the stated tolerance at that risk for the fixed candidate. On any minus outcome abstain from certifying the tolerance. In an ideal noiseless comparison a minus also rules out exact equality. If the candidate was chosen using data, apply this test to fresh trials.

The proof works unchanged for the grid $`\{0,h,\ldots,Lh\}`$, replacing integration by sums. Then the conclusion covers just the grid. A real time generator with frequencies $2\pi k/h$ can agree with a stationary candidate at every sampled time and disagree between ticks. No uniform conclusion between those ticks follows without more information. A continuously randomized wait with density at least $c/T$ over the interval preserves the bound with $24/c$ using the sharper result **if the proposed operation uses the same actual time**. If instead the implementation uses an intended time and the real wait is uncertain, the two branches need calibration. Any independently established shortfall in the observed mean minus probability of at most $\eta$ replaces $\epsilon^2/24$ by $c\epsilon^2/24-\eta$, which must be positive. The proof does not furnish this calibration.

A cheaper option samples a single transposition rather than a full permutation. The complete-graph spectral gap in First gives $d(t)^2\le 4(n-1)\mathbb E_e p(S_e,t)$. The sharp uniform bound becomes $12(n-1)$ times the mean. This exchanges a cost in coherent routing for one in repetitions.

The time argument is about one fixed time-independent law and one fixed comparison group. A time-dependent drive switched on during a tiny interval need not satisfy the subadditivity step. An observer with only one irreproducible history has no automatic access to the trial count.

## Two copies can share a wait of unknown duration

There is a way to remove the need to read the time, at the price of a strong preparation and reference assumption. Let the support dimension be $D$. Supply a second conjugate space, and use the vectorization convention $`(A\otimes\overline B)|X\rangle\rangle=|A X B^*\rangle\rangle`$. Prepare the normalized purification $|\sqrt{\rho}\rangle\rangle$. For the normalized trace this is a maximally entangled state. Let both systems evolve **at once** for the same unknown wait, under the real $H$ on the first and $-\overline{H_J}$ on the second. The latter sign is essential. The joint propagator is $U\otimes\overline V$. Because $\rho$ commutes with the proposed generator, the new vector is

```math
 |U\sqrt{\rho}V^*\rangle\rangle=|W\sqrt{\rho}\rangle\rangle .
```

The real part of the expectation of $`P\otimes\overline P`$ in this state is

```math
 \mathrm{Re}\,\mathrm{Tr}(\rho W^* P W P^*)=1-2p(P,t).
```

The first equality with the comparison follows by expanding the squared commutator and using that $P$ and $W$ commute with $\rho$. A single control qubit in the plus state, a controlled joint permutation and a measurement in the plus/minus basis give the required minus probability. For a transposition one can instead measure the two local swap signs and compare them. For a complete random permutation, using the same permutation on two ordinary tensor powers implements the conjugate permutation in the common computational basis.

The same distribution bound and decision rule now use a shared random wait without reading its value or controlling the unknown propagator. An independent spread condition on the wait distribution still matters. The reference must actually run the conjugate comparison law at the right relative rate and with synchronized start and stop. The observer also needs physical access to a purification, which is not provided by two ordinary copies of the same mixed state. Two independent maximally mixed copies remain unchanged under any such local evolutions and are completely insensitive to this signal. In an ordinary tensor model the trace purification factors into entangled pairs of corresponding carriers. This protocol tests a model when those resources exist. It does not create them.

[Direct doubled-space check](twin.py) · [Transcript](twin.txt)

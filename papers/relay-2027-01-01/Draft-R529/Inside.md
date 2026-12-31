# Can the reference be another observer?

**R529 · Deduction from [the six-laboratory argument](Six.md)**

The source bit in the [first paper](Record.md) was a known preparation choice. We can promote the reference itself to an untrusted seventh quantum laboratory. The conclusion now concerns which of its questions can be recorded together. The argument still assumes a joint finite quantum state and an externally enforced pattern of access.

## A test with one preparation

Distribute a single joint preparation to seven laboratories before a question label $s$ is chosen. Allow arbitrary mixed states, correlations, dimensions and entanglement. Repeat on fresh preparations. Choose $s$ independently from a finite menu. The reference laboratory sees $s$ only and replies with a binary result. The other six laboratories know $s$ and each gets its own side's question from an independent uniform edge. No reference answer can reach them before commitment, and no test question or outcome reaches the reference. Require fixed local binary instruments for each input, independent setting choices and retention of all attempts.

Score the six laboratories with all nine pairs if the reference answered zero, and with the three matched pairs if it answered one. Both outcomes must have positive probability for a genuine binary test. Conditional on either outcome there is a valid common quantum state on the remaining six systems, independent of the edge. This uses locality and absence of edge information at the reference. Apply [the six-lab construction](Six.md) conditionally. The mean on branch zero is at most four and on branch one at most $3\sqrt3$ whatever the reference did. If the experimenter cannot assume a fair answer, use the observed branch data with appropriate uncertainty. Do not substitute a fair prior into an uncalibrated experiment.

**At both maxima, each of the six laboratories could predict the reference answer to that question perfectly from its own portion of the original state.** The laboratory need not actually make the prediction. The proof obtains a projection from the orthogonal supports of its two conditional states. Nothing requires the answer to have been broadcast. Both roles can be parts of one system.

## Different questions must fit together

Purify the original joint state to $|\psi\rangle$. Use signs for the reference answers. Its binary observable $R_s$ is a Hermitian contraction. Let $P_s$ and $Q_s$ be local sign reflections realizing the optimal predictions at two distinct test sites. Perfect agreement gives $\langle R_sP_s\rangle=\langle R_sQ_s\rangle=1$. Since $R_s^2\le I$,

$$
R_s|\psi\rangle=P_s|\psi\rangle=Q_s|\psi\rangle,\qquad
R_s^2|\psi\rangle=|\psi\rangle .
$$

The equality to a remote operator shows that $R_s$ preserves the support of the reference marginal. In a Schmidt decomposition across the reference cut the remote action cannot put any reference component outside that support. Compression to the support is thus a reflection. For two successful questions,

$$
R_s R_t|\psi\rangle=Q_t P_s|\psi\rangle
=P_s Q_t|\psi\rangle=R_t R_s|\psi\rangle .
$$

Hence all the successful reference observables **commute on the occupied support**. Each test site has the same property, using two other sites for its remote representatives. The joint spectral labels coincide across all seven sites on the state. To see this, transfer products of sign projectors one factor at a time to another site, using commutation there on the occupied support. This yields one jointly readable random word, with whatever dependence its bits actually have. No independence, uniformity, or nonzero weight on every word follows from equal scores.

Redundancy implying compatibility has important precedent in [Riedel's account of local records](https://arxiv.org/abs/1608.05377). Here the proposed contribution would be a score-based sufficient test of the records. The exact argument does not extend automatically to overlapping laboratories.

## Finite deficits

For a reference question with observed population prior $b_s$, define $\Delta_s=4(1-b_s)+3\sqrt3 b_s-Y_s$ using the unconditional six-laboratory score. In the whole-laboratory model let

$$
C_s^2=\frac{b_s(2-\sqrt3)/2+2\sqrt3(1-b_s)}{(2-\sqrt3)^2}.
$$

Each selected site has minimum prediction error $e_s\le\min(b_s,1-b_s,C_s\sqrt{3\Delta_s})$ directly from [R528](Record.md) and averaging three site scores. For a predictor with error $e_s$, $`\|(R_s-P_s)\psi\|\le2\sqrt{e_s}`$. Replacing the two factors successively in each ordering, using different sites for the two questions, yields

```math
\|[R_s,R_t]\psi\|\le 4(\sqrt{e_s}+\sqrt{e_t}).
```

This conservative bound concerns a state vector. It gives no uniform operator-norm estimate, exact joint readout for noisy questions or claim of optimal scaling.

## What this changes

For a finite family of exact successes the shared word is a conclusion. If its separate probabilities, independently established, happen to be those of a full uniform word with independent bits, one can apply the archive count under its stated access conditions. Marginal fairness by itself is insufficient. The question labels, preparation, locality and quantum formalism are still assumptions. The demonstration cannot decide whether an outcome had a definite value before measurement, and a coherent superposition of perfectly matching labels is possible.

## Agreement on the complete word below the maximum

Fix an order of $m$ tested questions. Dilate the reference contractions to sign reflections on one common enlarged laboratory with a fixed pure ancilla, so all original single-question probabilities are unchanged. Denote the enlarged reflections by $R_i$. Use the six optimal sign reflections $P_{ji}$ in laboratory $j$ for question $i$. These are alternative decoders, possibly quite different from the instruments used to earn the scores. Let $E_i$ be the preceding bound on the error of each individual prediction.

Ask every site, including the reference, to run its own sequence of projective sign measurements, with the ordinary projection update. Then the probability of at least one disagreement anywhere in the seven words is at most

```math
\boxed{\displaystyle \min\left(1,\ 6\sum_{i=1}^m
\left[\sqrt{E_i}+2(1+\sqrt2)\sum_{h<i}\sqrt{E_h}\right]^2\right).}
```

This is an existence statement about a new protocol on fresh copies. The reference uses a chosen projective realization of its single-question effects. The bound makes no promise about destructive implementations of those effects.

**Proof.** To estimate a mismatch between the reference and site $j$ at step $i$, ignore every other site's outcomes. All operations there can be discarded by locality. On the two retained sites forget earlier signs. The corresponding nonselective projection channel of any sign reflection $L$ sends $\rho$ to $(\rho+L\rho L)/2$. Thus their premeasurement state is a mixture of histories of local sign operations, each step applying the sign or the identity on each of the two sites.

Choose a third, untouched site $k$. For each earlier step $h$, on the original state $R_h$ can be replaced by $P_{kh}$ with vector error at most $2\sqrt{E_h}$. Replacing $P_{jh}$ by $P_{kh}$ costs at most $2\sqrt{2E_h}$, since the two predictors can be measured together with the reference for that one question and their disagreement probability is at most $2E_h$.

For any sign-operation history, start with the rightmost factor acting on the original vector, replace it by its remote representative and commute that representative to the far left through the remaining two-site factors. Repeat. The remote factors accumulate in reverse order and need never commute among themselves. All are unitary. The total vector error is at most $`2(1+\sqrt2)\sum_{h<i}\sqrt{E_h}`$. The resulting remote unitary commutes with the mismatch projector $(I-R_iP_{ji})/2$, whose norm on the original vector is at most $\sqrt{E_i}$. The triangle inequality gives the claimed squared bound for this query and pair. Average over histories and sum over the six sites and all questions by the ordinary union bound.

The same transfer on the reference alone bounds the change in the marginal probability of either answer at step $i$ relative to the original isolated question by $`2\sum_{h<i}\sqrt{E_h}`$, using the pure-state trace distance bound. Thus agreement comes with marginal faithfulness in the small-error limit at fixed menu size. A sequence that always outputs zeros would of course agree, but generally fails this latter test. The bound is often vacuous for large menus and is unlikely to be sharp. It does not assign counterfactual truth to answers on a single unmeasured copy.

## A failure with just one partner

Give one partner and the reference a single Bell pair. Both can agree with certainty if both are asked for the same Pauli X or the same Pauli Z. Yet on this state the norm of the reference commutator is two. The second independent location for a perfect record does essential work in the transfer proof.

[Checks](inside.py) · [Results](inside.txt). The 300 seven-site simulations use directly specified errors and test the sequential projection claim. They do not demonstrate the complete seven-laboratory experiment.

The [improved whole-word bound](Transfer.md) supersedes the conservative estimate above. A [three-site variant](Three.md) uses a different scoring rule.

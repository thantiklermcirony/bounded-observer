# The completion gap, decided

Draft for The Bounded Observer, 15 December 2026. Status: **[D]**, derived and numerically checked, awaiting independent review.

**Scope.** This note compares possible worlds as if from outside. [`NATURE_FROM_INSIDE.md`](NATURE_FROM_INSIDE.md) asks the prior question: what nature is when there is no outside.

## 1. Result

The profile README says the programme "does not yet establish a complete theory of nature". This note settles what the word "yet" can mean, within the capstone's declared class of finite complex record systems.

1. **The present premises can never select nature's dynamics.** Every Hamiltonian satisfies them, so no later theorem from the same premises can fix the numbers (Theorem 1).
2. **What is missing is finite and exactly countable.** One complete set of measurements of the evolution over one short interval fixes the dynamics (Theorem 2).
3. **A bounded observer can narrow that gap without limit but never close it.** With total observation time $T$, models within $\delta/T$ of the true one cannot be separated from it with advantage above $\delta$ (Theorem 3).

So the framework is a complete grammar for possible worlds of this class, and measurement says which one is ours. This is not a complete theory of nature. It is a proof that the framework alone cannot be one, with the exact list of what must be added.

The ingredients are standard quantum information. What is offered here is only their use on the programme's own open question. No literature search for priority was done.

## 2. Setting

The premises are the capstone's: H1–H3, complex tensor composition and complete positivity. A *completion* is a record system together with its actual dynamics. Closed dynamics are $U_t=e^{-iHt}$; open dynamics are $e^{t\mathcal L}$ with a constant GKSL generator. $H$ matters only up to adding a multiple of the identity.

The test is the programme's own (capstone Theorem 2, Paper 8 Theorem 6): premises fix a quantity exactly when it is constant across all admissible completions.

## 3. Theorems

**Theorem 1 (no selection).** Let $d\ge3$. Every Hermitian $H$ on $\mathbb C^d$ gives an admissible completion. Ratios of energy gaps can be read without an external clock, and they take every positive value across these completions. The premises therefore fix none of them.

*Proof.* H1–H3 constrain the states, readings and reversible group, not which motion occurs. Conjugation by $e^{-iHt}$ is completely positive and trace preserving, so it is admissible for every $H$. Take $H_g=\mathrm{diag}(0,1,1+g)$ with $g>0$. The coherences $\rho_{01}$ and $\rho_{12}$ rotate through phases $t$ and $gt$. Plotting one unwrapped phase against the other reads $g$, and any common change of clock leaves it unchanged. All $g>0$ occur, so $g$ is not constant on the class. $\square$

*Corollary.* A proof from these premises of one particular gap ratio would contradict these models. Closing the gap needs a new physical premise or data.

**Symmetry does not rescue selection.** Take three spins with $`H_r=\mathbf S_1\cdot\mathbf S_2+r\,\mathbf S_2\cdot\mathbf S_3`$. For every $r$, the record space, effects, equilibrium $I/8$ and full rotational covariance are identical. With $\Delta=\sqrt{1-r+r^2}$, the ratio of the gap between the doublets to the gap from lower doublet to quartet is

$$\frac{2\Delta}{1+r+\Delta},$$

which is $1$ at $r=0$ and $2/3$ at $r=1$. This is a same-fibre countermodel for a named physical coupling, the exchange ratio. It is offered as an answer to research-board task **M3** for that coupling. It extends Paper 8's Proposition 3 from dissipative rates to closed dynamics.

**Theorem 2 (what completes it).** Suppose informationally complete preparations and readings are available, and the evolution is observed at one known time $\tau$.

- *Closed case.* If (largest energy gap)$`\,\times\tau<\pi`$, the data determine $H$ up to the identity: $d^2-1$ real numbers.
- *Open Markov case.* If every eigenvalue of $\mathcal L$ satisfies $`|\mathrm{Im}\,\lambda|\,\tau<\pi`$, the data determine $\mathcal L$: $d^4-d^2$ real numbers.

No continuous encoding in fewer real numbers can be injective.

*Proof.* Complete preparations and readings determine the channel $\Phi_\tau$. The matrix exponential is injective on matrices whose spectrum lies in the strip $`|\mathrm{Im}\,z|<\pi`$, so $\mathcal L=\tau^{-1}\log\Phi_\tau$ with the principal logarithm. In the closed case the spectrum is $-i$ times the gaps, and $-i[H,\cdot]$ fixes $H$ modulo $I$. Traceless Hermitian matrices have dimension $d^2-1$. GKSL generators add a positive $(d^2-1)\times(d^2-1)$ matrix, giving $(d^2-1)+(d^2-1)^2=d^4-d^2$. Both families contain open sets of those dimensions, and invariance of domain excludes a continuous injection into a lower dimension. $\square$

The initial state adds $d^2-1$ numbers. The time unit and the identification of readings with instruments are also supplied, not derived.

**Theorem 3 (resolution of a bounded observer).** Let an observer use unknown dynamics for total time $T$, with any ancillas, controls and adaptive measurements. For two closed models, the outcome distributions differ in total variation by at most

```math
T\,\lVert H-H'\rVert_{\rm op},
```

and for two open models by at most $\tfrac T2\lVert\mathcal L-\mathcal L'\rVert_\diamond$.

*Proof.* By Duhamel's formula, one use of duration $t$ differs by at most $t\lVert H-H'\rVert$ in operator norm, or $t\lVert\mathcal L-\mathcal L'\rVert_\diamond$ in diamond norm. Intervening operations are common to both models and do not increase the distance, so the errors add across uses. Measurements can be deferred to the end. For pure states, trace distance is at most the vector distance. $\square$

*Corollary.* For every $\delta>0$, all models with $\lVert H-H'\rVert\le\delta/T$ are indistinguishable beyond advantage $\delta$. For $d\ge3$ this ball contains models with different gap ratios. No finite record certifies one exact dynamics, while the unresolved radius can shrink as $T$ grows.

## 4. What this does and does not give

| Question | Status |
| --- | --- |
| Can the current premises derive the dynamics? | No, by Theorem 1 |
| What has to be added? | Generator, initial state, clock unit and physical readout |
| Can measurement supply the generator? | Yes, within the stated class and time window |
| Can a finite record settle it exactly? | No, by Theorem 3 |
| Could a new premise select it? | Yes. Paper 8's Proposition 4 is an example, with a much stronger premise |
| Does nature belong to this class? | Not shown. This is an empirical question |

The theorems cover finite dimension and time-independent generators. They do not cover quantum field theory, dynamical gravity or non-Markovian dynamics. Whether a new premise could select the observed constants is open.

**Loss condition.** Theorem 1 fails if some $H$ is shown to violate a stated premise. Theorem 3 fails on a protocol that beats its bound. The class itself fails as a description of nature if a finite system shows statistics that no complex density matrix and completely positive instrument can reproduce.

## 5. Corrections needed on the front page

Checking the premises exposed three conflicts between the bounded-observer README and the programme's own papers. Two are serious, because **the README's stated conditions for ending the programme are already met by the library's proved results**.

*This speaks of the front page as it stood on 15 December 2026. It was written anew on 17 December, and none of the three points below stands on it any more.*

1. **"A finite path to zero error."** Paper 4, section 7, gives a full-rank state that becomes exactly pure at $t=\pi/(2g)$. A single selective projective reading, allowed by capstone Theorem 1, also does so. The proved result is narrower: finite integrated activity prevents it in time-local GKSL evolution from a full-rank state.
2. **"Two effects that add in the system's own units."** The capstone's own law is $`\mathrm{artanh}\,b'=\mathrm{artanh}\,b+r`$. Filters along one axis add exactly in rapidity and their order does not matter. Curvature and order effects need at least two non-collinear directions.
3. **"Aczél's representation theorem forces the composition law, and the geometry that follows is hyperbolic" [P].** Paper 1, section 4, gives a different bounded associative law, built from $\tan(\pi b/2)$. Aczél's theorem supplies an additive coordinate, so it makes the law commutative and selects no curvature. Hyperbolic geometry comes from the cone premises and the filter class.

Suggested replacements:

> **UHL [P, conditional].** For homogeneous, self-dual records with the connected reading–generator correspondence, the binary state space is hyperbolic. Filters along one axis add in rapidity; filters along different axes generally depend on order.

> **Loss condition 1.** A system shown to follow time-local GKSL dynamics, starting at full rank, reaches a pure state with finite integrated activity.

> **Loss condition 2.** In a system shown beforehand to meet the filter premises, two calibrated non-collinear filters fail to show the order angle of Paper 1, Theorem 5.

The first replacement condition tests a theorem's premises, so a violation would show that the system lies outside the model. The second is the sharper empirical test and is already task **E3**.

> **Closing paragraph of the profile.** The framework does not select a unique theory of nature, and its present premises provably cannot. It specifies a class of possible dynamics, states which measurements identify one, and bounds how finely a finite observer can do so. Whether nature belongs to that class, and whether the framework gives a predictive advantage in biology, remain empirical questions.

## 6. Checks

[`check_completion.py`](check_completion.py) tests the three-spin spectrum and covariance, recovery of closed and open generators from one channel, both parameter counts, the Theorem 3 bound for closed models on 300 random adaptive circuits, and the conflicts in section 5. All 11 checks passed on 15 December 2026. They support the proofs but do not replace them.

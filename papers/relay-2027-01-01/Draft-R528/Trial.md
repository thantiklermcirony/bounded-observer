# A falsifiable record test

**Bounded Observer R528 · Prospective design · No experimental observations**  
[Model and proof](Record.md) · [Computation](trial.py) · [Tail probabilities](trial.txt)

## Primary question

Can high performance exclude a reader whose memory carries no information about a source choice after we remove the signal itself? The question concerns the state before either question is asked. An experiment supplying labels to readers by design mainly tests implementation. The more challenging use is to certify what a physical storage process actually retained.

**One pre-specified design.** Choose a fresh fair preparation on every attempt. The signal is $|00\rangle$ or $|\Phi^+\rangle$. The two memory systems and all other usable resources must have a separable joint preparation on branch zero. Require the exact pure signals and the access conditions of [Record](Record.md). On branch one extra entanglement is allowed. Independently choose a uniform permitted edge, isolate the two answers, assign absent signs by an advance rule and retain every attempt. Fix the sample size before collection.

The null is that at least one reader's two memory density matrices coincide. Under it, the maximum win probability is $0.8774576817\ldots$ by the sharp $\eta=1/2$ bound. With independent identical rounds, reject at **48,440 or more wins on 55,000 attempts**. The upper tail is at most 0.009662. At the ideal two-record win probability $0.8831730176\ldots$ the power is about 96.32%. The composite null has the same ceiling whichever reader lacks information. One score tests the union. Rejection would still leave the size and meaning of the record open.

A conditional win ceiling for every trial given the past also suffices for size by coupling to independent uniform random variables. Equality of pooled marginals alone does not justify such a conditional ceiling. The stated power uses independent draws. Do not apply the ideal threshold to trials chosen after the fact or selected on detection.

## Calibration changes the answer

A bound $\epsilon$ on trace distance of the **whole accessible conditional state** from the stipulated reference changes a fixed win probability by at most $\epsilon$. This robustness test takes the null to be within $\epsilon$ of a valid blind reference model. It does not assert that an imperfectly prepared experiment with identical memory marginals automatically has such a reference. Check isolation, setting independence and detector handling separately. The ideal separation is only 0.00571534 in probability. At $\epsilon=0.001$ on both sides a separate fixed design gives a threshold of **110,076 wins in 125,000**, worst null size below 1% and reference power about 95.71%. Do not select between designs using results.

The older 17,849-in-20,295 threshold applies to the stricter classical-memory contract or to the *whole* blind lab under the general theorem. It is unsafe for the memory-only null here. The attainable counterstrategy in [Examples](Examples.md) can exceed that older ceiling. The calculations include an optional biased source design for a separate preregistration.

**Why an observed success could mislead.** Build branch zero with physically separated preparations and audited shared classical randomness. Check the full incoming resources and old memory, not just two signal qubits. An extra common Bell pair on that branch or a source that only imitates the intended local table breaks the inference. A score exceeding the model maximum would first prompt investigation of sampling error, source calibration, hidden resources, settings and retention. The [counterfeit](Examples.md) makes even a complete observed correlation table inadequate for verifying that one physical premise.

For quantitative inference use a lower confidence limit on success probability, subtract a justified systematic tolerance, and convert to a score by $Y=12P_{\rm win}-6$. A negative resulting deficit is a failed compatibility check at the chosen confidence level. Do not silently convert it to perfect decoding. The [archive bound](Archive.md) requires additional controls on when the index is chosen and where the old history can reside.

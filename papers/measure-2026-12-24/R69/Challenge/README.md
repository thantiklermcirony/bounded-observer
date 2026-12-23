# What could a second observer verify?

**R69 · Proposed test · No trials have been run**  
[Finite record](../Counter/README.md) · [Memory bound](../Counter/Family.md) · [Exact arithmetic](check.py) · [Output](results.txt)

A second observer receives only an isolated pointer, once, at an unknown visit. Can the observer say whether it was launch, the first return or the second? The first question is how much information survived. The second is which dynamics produced it. These require different evidence.

## 1. A test that needs no spatial metric

Choose uniformly among three labels. The only accessible system is the memory. The send and receive devices may use shared classical randomness independent of the choice. They may not use arrival time, packet position, geometry, an additional entangled system, an external count or another choice-dependent cue.

With two perfectly distinguishable classical symbols a deterministic decoder can succeed on at most two labels. Mixing strategies preserves the bound. For a two-dimensional quantum pointer and a fixed three-outcome measurement, every correct probability is bounded by the trace of the corresponding effect. The sum of the traces is at most two, so the mean is at most $2/3$. This second argument assumes ordinary quantum states and effects. It does not appeal to any prior geometry of space.

The three-level construction in [Counter](../Counter/README.md) exceeds 0.99869 in every designated window. The rounded lower bounds averaged over the three inputs give error at most $p=0.000696667$. In bits the information in a single read obeys
$$
 I(\mathrm{visit};\mathrm{answer})\ge\log_2 3-h_2(p)-p>1.5759 ,
$$
where $h_2$ is binary entropy. To see the inequality, first describe whether the answer is wrong. If wrong, one additional bit identifies the true label among the other two. Conditioning on the actual answer can only reduce the uncertainty. This calculation assumes a completed three-way read. An erasure can be mapped to an arbitrary guess for the information bound, with its full erasure probability charged to the error.

## 2. Decision rule fixed before any data

Use **60 fresh trials**, one independent uniform choice per trial. Choose $s=0.50,1.25,2.20$ respectively in the three model windows. Count a blank, timeout, or invalid response as a miss. Require at least **57 correct**. Retain the complete table of requested and returned labels, preparation failures, detector settings and all attempted runs. Do not select runs by detecting a collision first.

Isolate the decoder from the duration of each run. For example deliver the pointer at a common later time using a validated storage channel, with matched packaging, reset procedure and no timing metadata. The common delivery procedure is an extra experimental requirement. The mathematical model guarantees its state within the windows. A late holding channel would need its own measured fidelity.

For any device satisfying the two-dimensional bound even conditional on previous results, the probability of passing is at most
$$
 \sum_{k=57}^{60}\binom{60}{k}(2/3)^k(1/3)^{60-k}
 \approx 1.29214\times10^{-7}.
$$
Monotonicity of the chance of passing in the number of successes already collected implies that each next conditional success probability can be replaced by its upper bound. Backward induction gives the displayed tail without requiring independent device noise. The [script](check.py) checks this recursion over exact fractions. If 5% of trials instead leak the **entire** label independently at each step and the remainder obey the same bound, the tail rises to $1.5472\times10^{-6}$. If timing always supplies the label, even a blank message can appear perfect.

## 3. Distinguish a working counter from the proposed mechanism

A larger memory programmed with the right lookup table can pass. Use separate holdout tests to probe the dynamics.

* Set both excitation labels to the same masses. The initial code and register form a gate eigenstate. The counter should remain at zero. With contact strength zero the pointer also remains at zero.
* Without changing the gate, extend the observation window to $s=3.10$ and $3.90$. The specified three-level device should read 2 and 1 with probability above 0.99669 and 0.99234 respectively. A saturating counter predicts a persistent 2.
* In the [different single-bit experiment](../Keep/README.md), keep the detector parameters fixed and vary only the population normalization. At $s\ge64$ the outcome should reverse between $D=2$ and $D=8$. A stable source of constant output fails this test.

This is a design for checking a realization, including an analogue or a simulator. The abstract parameters are not a laboratory specification. A simulation passing would test that implementation and the calculations. A physical claim about gravity would additionally need independent measurements of the matter, metric, coupling and clock parameters and a comparison to competing dynamics using those same measurements. The dimension bound by itself cannot select a law of nature.

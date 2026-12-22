[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Survival.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many readings keep a physical link intact?

[Guide](README.md) · [Mechanical proof](Link.md) · [What the probe records](Mass.md) · [Clock supply](Budget.md) · [Calculation](../../collection/Physical-Reader/survival.py) · [Results](../../collection/Physical-Reader/survival.txt) · [Selected formal checks](../../collection/Physical-Reader/LinkTest.lean)

This test connects two previously separate questions. The earlier mechanics paper supplied a sign that could keep two groups together. The physical reader now supplies a noisy estimate of that sign. How well must it work, and could the clock supply the specified energy before each challenge?

**Under the stated rules, 17 pairs of phase bits per challenge fall just short of 95% success over 100 challenges. Eighteen pairs suffice statistically. The illustrative clock at 2.30 mm cannot pay for 18 such pairs under the net work assumptions.** This is a constructed persistence task. All the resources needed to create the challenge, prepare each reader and reset the mechanical system are additional inputs.

## 1. Make the consequence independent of the readout

In [the mechanical example](Link.md), each of two groups has three elements. The right group has sign $b=\pm1$. The left group must be prepared before a pull. It can interact with the right group throughout the trial. Failure means the gap ever grows by at least $1.60\times10^{-6}$ in model units. Matching the tilt sign with a permitted preparation always passes. **No one allowed preparation passes both signs**, even allowing three different tilts in the left group.

Suppose that the only advance information about a fresh fair sign is the reader's data $y$. Conditional on $y$, a left preparation can protect at most one sign. Its success probability therefore cannot exceed the larger posterior probability of the two signs. Preparing for that sign attains the upper bound. Randomization gives no improvement. The mechanical optimum is exactly the statistical optimum for deciding the sign. This remains true with the within-trial forces of the example.

Take 100 successive challenges and count a run as successful only if every link test passes. Assume a fresh independent sign each time, correct resetting after a pass, the same resources per challenge, no access to the next sign, and no further advance information. If the smallest per-challenge error is $p$, conditioning on each previous history gives an optimal all-pass probability $(1-p)^{100}$. This is a series of reset trials with an absorbing failure criterion. It does not model a self-reproducing organism.

## 2. Feed it the two-window measurement

A common earlier event is assumed to prepare the right sign and $n$ independent copies of a two-window signal conditional on that sign. Each input has the [Gaussian preparation](Packets.md) with both means $b\sqrt C$. Each reader can have its own free fields and independent probes. For a fixed $b$ the two normalized recorded values have independent normal laws of mean $b$ and variance one, since the commuting Gaussian pair has zero covariance. There are $2n$ values. We assume the receiving side can convert the chosen answer into an allowed tilt before the pull. No lens, motor or autonomous reset implementing that interface has been supplied.

**If both real numbers survive**, the log likelihood ratio is twice the sum of the $2n$ values. Its sign achieves error $\Phi(-\sqrt{2n})$, where $\Phi$ is the standard normal distribution function. Six pairs give 97.37% all-pass probability. Five give 92.47%. This comparison assumes ideal access to the real outputs.

**If only the phase bits survive**, [the specified write](Write.md) has symmetric error $e\simeq0.2382136704$ for each bit. Conditioned on $b$ the errors are independent. Their likelihood ratio picks the majority, with ties worth one half under the fair prior. Thus
$$
 p_n=\tfrac12{2n\choose n}e^n(1-e)^n+
 \sum_{k=n+1}^{2n}{2n\choose k}e^k(1-e)^{2n-k}.
$$
Increasing $n$ cannot worsen the optimum because one may ignore additional outcomes. The [one-flip recovery circuit](Memory.md) can preserve the written probabilities under the specified storage fault. Copying one bit repeatedly adds no new signal samples.

| Pairs per challenge | All 100 pass using phase bits | All 100 pass with the real readings |
|---:|---:|---:|
| 1 | $1.53\times10^{-12}$ | 0.000277 |
| 3 | 0.0000682 | 0.48779 |
| 6 | 0.06256 | 0.97375 |
| 17 | 0.94887 | 0.99999972 |
| 18 | 0.96353 | 0.99999990 |

A single reliable distinction suffices in the earlier proof. A noisy physical realization of that distinction can require many samples. The difference depends on the signal alternatives and what was discarded. It is not a universal number of sensors.

## 3. Require that one clock pays the specified work

Take the [revised receiver](Write.md) with $B=96$, $h_0=0.45$ and long write half-duration $d=1.25$. Assume all $n$ copies operate in parallel with independent incoming states conditional on the sign, the same spatial region and deadline and **one common supply**. Use the late split allocation in [Budget](Budget.md) and $R=2.30$ mm. Charge each pair the specified net work of 122308.614 for both writes plus an illustrative 2.94 for collection in units $\hbar c/R$. Flipping both displacements reverses the mean field but leaves the quadratic collection estimate unchanged.

The common radius 3.475 yields at most 417225 in the same units, allowing at most three pairs. The all-pass probability under these restrictions is therefore at most about **0.00682%**. If the write also starts without previous label waves, the write-only radius 2.95 allows at most two pairs. Either cap would be unchanged using only the two write costs and dropping the 2.94 term.

Eighteen pairs would need a sampling radius of at least **3.486 mm** by the total test, or **3.942 mm** with the additional isolated-write test. This fourth-root scaling holds because the energy allowance grows as $R^4$ in the chosen units. These are necessary conditions for reproducing the prescribed loads. They do not show that the true autonomous apparatus achieves the assumed output law. Shared clock noise could invalidate independence. Preloaded batteries, extra time, a different encoding, correlated signals or a different causal region change the problem. The 95% reliability target is a design choice distinct from the confidence construction used in the earlier distance analysis.

## 4. Can selecting only surviving observers reveal which matter they use?

In the [mass family](Mass.md) each reader gives the same probability law for every input after its controls and probes are set. Suppose the next input, repairs and actions are chosen by the same rule using only earlier outcomes and independent randomness. Assume fresh readers at each round, a common environment transition rule given those actions, and no access to the discarded fields, tuning parameters, costs or other mass-dependent information.

Then every finite history has the same distribution for every member of that family. Start from the common prior. At a common history the rule selects the same distribution of inputs and actions. Apply the same outcome kernel from the characteristic function theorem, then the same environment transition. Integration gives equality for the next history, completing induction. Any positive-probability survival event measurable from these histories therefore leaves the same conditional distribution of records. Even a perfect survival filter cannot manufacture evidence absent from its inputs.

This last argument uses the family with the original gain, independently of the revised cost example. Imposing an energy cap that treats the different devices differently can itself introduce a new observation. Measuring the outgoing dispersion is another way to learn their masses. An observer's persistence can demand a reliable record while still leaving the underlying material undetermined.

# What changes when we include the person asking?

**Daniel John Murray · Bounded Observer R525 · 31 December 2026 · Ongoing research**

[Try the Bell calculation](R525-bell.html) · [Research guide](Draft-R525/README.md) · [Proof boundaries](Draft-R525/Kernels.md) · [Verification receipt](R525-replay.txt)

In R524 we could give two readers identical records and still leave them disagreeing about what the readings meant. The obvious repair was to record the questions too. There is a deeper issue. The person asking can change the questions in response to earlier replies, while leaving every possible question string just as frequent as before.

What does an observer need to keep so that a shared record means the same thing tomorrow?

## Three results that belong together

**1. The same operation can appear in different experiments.** Imagine a detector with two alternatives. In a second experiment one alternative stays the same while the other splits into two lights. If the unchanged alternative keeps the same probability, the two lights together must account for what was split. The mathematics asks which of those comparisons are physically possible, and what repeated comparisons can force.

The [short return test](Draft-R525/Marks.md) checks whether a family of marks describes a complete repeatable reading in the finite model. For more general filters, [a finite set of comparisons](Draft-R525/Probability.md) can fix one selected quantum probability exactly when it is rational. For other targets, the argument supplies an explicit accuracy budget. We preserved a shortcut that risked assuming the conclusion through its choice of symmetry.

**2. An exact number is within reach.** In the [Bell example](Draft-R525/Bell.md), two separated people receive independent bits. If both receive a 1, their replies have to differ. Otherwise they must match. A shared plan agreed before the questions can win at most three times in four on average. A specific two-system preparation and measurement design gives 85%.

What is interesting here is how that 85% is fixed. Nineteen extra calibration settings link the probabilities of the losing replies. The calculation does not insert the usual probability formula. It supplies the operations, which alternatives can go together, and the requirement that the same branch means the same thing across those comparisons.

There is a sharp point where a local explanation becomes possible. If the start signal appears one time in four, the first such model needs an allowance of about **0.262 percentage points per repeated branch**, counting every preparation. The [interactive example](R525-bell.html) shows it. This is a threshold for these particular calibration tables. A laboratory would have to establish any claimed tolerance independently to make a prediction before opening the game results.

**3. How the question was selected matters.** In a different, [two-round receiver experiment](Draft-R525/Feedback.md), we proved that a device and a reader restricted to the stated fixed binary gates cannot do better than 31.25% on both replies when the initial display and questions have a uniform joint distribution. The R524 example attained it. Prearranged questions under the same cell constraint allow at most 25%. Requiring the whole question string to look fair misses the feedback path. The separation can grow exponentially in relative terms on longer tests even though complete success becomes rare.

## What happens when the reader goes back inside?

The [archive model](Draft-R525/Reader.md) includes a finite source, a receiver, a record and a second copy. The receiver returns to blank. The copies persist for a while. At complete recurrence the record disappears. Restoring the source's original quantum coherence competes with how accurately the reader can answer later questions.

For 16 bits and 10% average bit error, an optimal arrangement lets the source pass its return test about **21.91%** of the time. Spreading the errors independently gives about **2.81%**. The average error is the same. How the errors occur together changes what can be recovered. At the exact interior optimum with uniform labels, a reader that could be asked for any one bit needs enough states for all 65,536 possible strings. The cost of preparing the archive and the choice of the final test still matter.

[Imperfect readings](Draft-R525/Stability.md) show why it is dangerous to infer that a device has preserved its state simply because it gives the same answer twice. A hidden operation can clear an internal register every time while leaving the visible answer unchanged.

## Where the programme stands

The original One Law constrains which return weights can have a finite representation. The new work asks how those weights become usable measurements, what fixes a particular probability, and which records an observer must physically keep. The formal chain reaches parts of this route. Several steps have written proofs and independent computational checks only.

The largest remaining assumption on this route is **what makes a path operationally identical in two different physical arrangements**. A new context can contain a new clock, hidden record or feedback channel. The next task is to account for the apparatus that implements and compares these paths. The mathematical bounds will then have to survive with the verifier inside as well.

The Bell score is compatible with established quantum mechanics. This work supplies a conditional reconstruction and a way to locate a failure. It does not select the observed particles and constants, spacetime dynamics, cosmological history, life or conscious experience. The larger theory remains open. No new experimental evidence is claimed.

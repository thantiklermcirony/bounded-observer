[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a finite reader can learn in one pass

**Bounded Observer · Chapter 16 · 21 December 2026 · Research draft for independent review**

[Interactive comparison](../../collection/Chronological/index.html) · [Main proof](Pass.md) · [Testable prediction](Test.md) · [Checks](Checks.md) · [Previous chapter](../Finite-Memory/README.md)

A receiver must answer just one question. Did the pulse point one way or the other? The answer fits in a bit. How much memory does it take to work out that answer reliably?

[Chapter 15](../Finite-Memory/Threshold.md) showed how a nonlinear decision on a complete signal could outperform a two-state reader that rotates in proportion to a field. That left a question about hidden memory. Here we restrict the reader to a fixed number of internal states, sample the light in separate time intervals, allow arbitrarily many linear rotations in any order consistent with those intervals, and keep only the reader for the final decision.

## The main result

For this class a reader of dimension $d\ge2$ has best possible error of order
$$
 \boxed{\epsilon_d(\mathcal A)=\Theta_d(\mathcal A^{-\lfloor d/2\rfloor}).}
$$
Here $\mathcal A$ is the initial transverse area in units of $4\pi G_{\rm N}\hbar$, with light speed one. The sender and reader must keep the light bundle at least half its initial width through the deadline in separate preparation and output tests. The reader dimension counts mutually orthogonal states, so two qubits supply four dimensions.

| Available states | When area grows tenfold, the example's error eventually falls by | Error reduction in the calculation from area 1,000 to 10,000 |
|---|---:|---:|
| 2 or 3 | 10 times | 9.95 times |
| 4 or 5 | 100 times | 96.88 times |
| 6 or 7 | 1,000 times | 920.52 times |
| 8 or 9 | 10,000 times | 8,538.40 times |

[Pass](Pass.md) gives a lower bound even when the reader changes orientation between samples and vacuum noise across intervals is correlated. [Spin](Spin.md) constructs a reader achieving the exponent and charges its outgoing radiation. This determines the power of area. It leaves the optimal constants open.

**The amount of working memory matters even when the answer is always a bit.** To make the error decrease exponentially with area, the leading number of qubits of coherent working space must grow as $\log_2\mathcal A$ in this gate model. The [growth argument](Growth.md) gives both directions, including a sharper result for a single interaction. It counts states and grants the controls. It does not price the apparatus implementing them.

## A second result about the observation window

When an arbitrary measurement can use the entire interval $(a,b)$, a natural coordinate for comparing events inside it is
$$
 z(x)=\log\frac{x-a}{b-x}.
$$
Differences in $z$ measure position relative to both boundaries. The same coordinate controls the [least possible overlap of local outcomes](LocalTest.md) and the [leading rate of the best local decision error](Interval.md). The second kernel evaluates the first at twice the distance. For a uniform unit write and $\hbar=1$, the best single linear measurement has rate $\pi/4$. All local measurements together give the larger rate $\pi/2-2/\pi$. The exact finite-amplitude decision error remains bracketed.

This result has a geometric meaning specific to access. The boundary coordinates break the assumption that every equal step on the laboratory timeline plays the same role in a decision. A hyperbolic function in this description does not establish the curvature of physical space.

## Counterexamples and an experimental question

- [What a clock supplies](Clock.md) compares a resonant signal needing an external phase reference with a broadband example whose relative phase can be read by an energy-conserving global operation. The latter permits early outgoing tails and has no demonstrated causal deadline.
- [The prediction](Test.md) compares common angular fluctuations with independent voting. A 90% two-state calibration predicts about 94.16% versus 97.20% success in the two designs. No data were collected. Ordinary shared Gaussian noise can reproduce the first prediction.
- [The verification record](Checks.md) separates 17 new Lean statements, six calculations and the written proofs. No formal certification of the entire physical argument is asserted.

## What the framework can claim

A restriction on sampling, a restriction on stored state and a restriction on phase references each have different mathematical consequences. The calculations locate an assumption that can make an apparent law change. They also show a limit that survives arbitrary reorientation of a finite linear reader. The standard quantum current, vacuum, Einstein focusing and a two-section mean-stress prescription are physical inputs.

The original task of a self-contained observer remains open. A gate on a smeared current is an ideal operation. A device with a real clock, an autonomous source of work, controlled delay and gravity inside one evolving spacetime has not yet been constructed here. In particular, a physical buffer could itself carry a record. Counting that memory and treating its stress consistently is the next test. A genuinely universal claim would also have to justify the underlying field and gravitational laws, instead of using them as input.

This is a local research draft. No claim of priority, independent experimental confirmation or complete theory of nature is made.

# What changes when one machine must write down both answers?

**Bounded Observer R567 · Local review · 2 January 2027**  
[Paper](Draft-R567/paper/Order.pdf) · [Guide](Draft-R567/README.md) · [Checks](R567-replay.txt) · [Previous overview](Where-we-stand-R566.md)

Suppose two instruments agree on the strength of every fluctuation and the correlation between every pair. Would they agree on whether the order of two operations matters?

**They can disagree.** In this model the difference first appears in products of four readings. For a quantity scaled to variance one, a probe that returns a number gives a fourth moment of three. Following the operations on one common register gives two. Both see the same curve at second order. The earlier curve could not decide which kind of field the observer was seeing.

## The condition that connects three questions

A carrier here is a physical register prepared for the measurement. Many carriers can use the very same five operations. They start independently. How much each contributes to the variance is a choice of the reader. Imagine choosing one carrier at random, with probability proportional to its contribution, then drawing again. The chance of drawing the same one twice is the number we need.

| If that chance is $\kappa$ | What the model predicts |
| --- | --- |
| Fourth moment at unit variance | $3-\kappa$ in the large-register limit |
| Squared size of the order effect for two orthogonal unit tests | $2\kappa$ in that limit |
| Smallest possible error in recording both together | Of order $\kappa^{1/4}$ with the RMS definition in [Records](Draft-R567/Records.md) |

When no single register keeps a fixed share of the variance, the two readings can be written into one classical record with arbitrarily small error. In exactly that limit, all fixed ordered moments obey the Gaussian rule. Choose a clock and the specified reconstruction of the fields, and the same condition also removes the obstruction to commuting at spacelike separation. [The argument and its limits](Draft-R567/Carriers.md) explain why a common two-point function alone could never have shown this.

The order effect is a property of a shared register. A failure of that register to represent separate local measurements is no demonstration of faster-than-light communication.

## Two numbers worth testing

- With $n$ equal contributions, the smallest possible joint recording error approaches $(\pi n)^{-1/4}$ in the stated limit. **Halving the error costs about sixteen times as many carriers.** This refers to measuring two fluctuations in the same input. The sharp coefficient allows an instrument calibrated to the two operators. The [finite alternative](Draft-R567/Route.md) reaches the same power without knowing the doors. Its coefficient is open.
- In a different test, send two operations and their inverses around a loop. At exposure two the predicted chance of the minus result is **49.89% for one carrier and 10.58% for 64** equal carriers. A simulation of auxiliary Gaussian matrices gave 49.95% and 10.63%. Those are checks on the calculation, not measurements of nature. [Exact limiting probabilities](Draft-R567/crossing.txt) · [Numerical controls](Draft-R567/order.txt)

The cost of detecting a suppressed signal band also comes down on two new mathematical preparation paths. The earlier power of register size was 47.5. It is 7.5 on the simpler alternative and 5 with additional volume and inverse estimates. All three include a slowly growing factor. They refer to **different preparations**. Even the new bounds describe unrealistically large systems. [The assumptions are explicit](Draft-R567/Scale.md).

## What the other investigations changed

The new probe proposal gives an exact average. A stress test showed that the uncertainty of that average could grow sharply for a badly aligned signal. The [replacement design](Draft-R567/Probes.md) matches the sampling variance too. The [collision audit](Draft-R567/Audit.md) shows why the proof has to use the closest commuting description.

A separate reader found that nearby and distant wiring changes can cost almost the same. [Going around twice](Draft-R567/Web.md) distinguishes them without coordinates in a regular web with one altered link pair. The method breaks in some small webs. This gives a way of recognizing adjacency. It does not derive the dynamics of a flexible space.

## What remains between this and the goal

Here we assume the independent registers and choose how to combine them. The next physical question is whether a finite system can produce, protect and replace those records by its own internal operations. The decisive control is a system with the same one-register observations and correlated records. If it can keep both answers equally well while retaining the order effect, then the equivalence above depends essentially on the preparation.

The programme has linked a condition on records to a condition on reconstructed locality. It has yet to show that the underlying world enforces that condition, selects the observed matter and interactions or recovers a dynamical geometry. The paper is a conditional derivation for review. The [machine checks](Draft-R567/Reader-log.txt) cover selected steps.

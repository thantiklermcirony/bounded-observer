# How much of a world can one detector learn?

**Bounded Observer · Daniel John Murray · R349 · 29 December 2026 · Local research draft**

[Whole programme](Overview.md) · [Eight-page paper](Port.pdf) · [Change the experiment](index.html) · [Verification](Checks.md) · [Previous result](../Inside-R348/README.md)

Imagine watching a signal enter a machine through the only opening you can reach. You can change its phase there and ask whether it returned. The machine does not tell you its size, its internal clock phases or even how many different frequencies you are hearing.

**In the specified quantum model, the observer can work out when it knows enough to predict every future experiment through that opening.** A single [Lean theorem](Port.lean) joins the probability calculation, phase alignment, finite dependence and future prediction. Exact probabilities and repeatable local controls are inputs. A single yes or no per trial is all the detector records. Learning the probabilities to the required precision is a separate problem.

## Where to start

1. **See the experiment.** [Two layouts](index.html) agree whenever only two marked bonds are used. With three bonds and waits of 2, 3 and 2 ticks, one predicts a 7.91% return and the other 71.19%. Under this two-layout promise the reading predicts what will happen to the weighted spanning-tree sum when three weights are doubled. The [derivation](Local.md) also constructs an invisible change.
2. **Read the theorem.** The [paper](Port.md) gives a complete proof in mathematical prose. [Port349.predict](Port.lean) is the formal implication for all later three-setting programs. It does not require an upper bound on a competitor's ambient dimension.
3. **Put the observer inside.** A [24-position clock and notebook](Room.md) run the seven-tick test and reverse it. With a retained bit, the signal may fail to return to its ready state. [Three Lean statements](Ready.lean) cover the concluding notebook identity.
4. **Try to break it.** [One numerical rank test stops too soon](Limits.md). A second calculation fails where the orbit basis is well conditioned. An alternative sequence amplifies the weak signal for a specified pair, at a price in coherent time.

## What each extension adds

| Question | Answer and boundary |
|---|---|
| How long must the observer wait? | The formal guarantee is $\max(d,d(d-1))$ ticks for cyclic dimension $d$. A [different schedule on paper](Horizons.md) lowers the uniform upper bound to $d(d+1)/2$. Consecutive loops require $(d^2-1)/4$ ticks for odd $d\ge5$. The exact worst case is open. |
| Must every plate pattern be tried? | The [adaptive calculation](Algorithm.md) needs at most $H+3H(H-1)/2$ probabilities through horizon $H$. [25 simulated devices](port.txt) gave 1,250 successful later checks. The tolerance fails outside those fixtures. |
| Can the observer see all the hidden motion? | [Contacts](Contacts.md) counts the coherent links to an added reference needed to expose a device. It uses the stronger comparison interface of [R348](../Inside-R348/Cycles.md). Even a reference leaves a common phase invisible. |
| What can local records predict about a whole network? | [Web](Web.md) relates trace comparisons to weighted tree sums. [Local](Local.md) replaces the complex comparison with one detector and up to two sign flips per trial under extra wave and visibility assumptions. A ring example shows why the response alone cannot be interpreted as distance. |
| Does any of this identify the actual laws of nature? | The [overview](Overview.md) sets the new result beside gravity, matter, clocks, living systems and experience. The tests here use synthetic models. No physical or uniqueness claim about our universe follows. |

## The three interfaces

The one-opening proof has a prepared ray and a calibrated phase plate at that ray. The network proof has extra flip sites and assumes a particular type of band-limited generator. The reference calculation has access to an algebra, coherent exchanges and complex comparisons. A conclusion from one interface cannot be imported into another without providing its physical ingredients.

## Reproduce

Extract the archive with its reference folders intact. Start with [the replay instructions](Checks.md), [verifier](verify.py) and [file hashes](SHA256SUMS.txt). Proofs and scripts are organized by question. Current work is local. The [public research edition through R333](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc) gives the earlier starting point.

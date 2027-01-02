# R560 · Can the law preserve what the observer can distinguish?

**Research direction · 2 January 2027 · Local working edition · Open for review**

A reader makes two different journeys. At what cost can the world keep a record of the difference? This gives us a way to test a proposed physical law against the observer requirement that motivated it.

**The central finding is a conflict between two goals of the proposed dynamics.** Make every journey around a loop agree more and more precisely while keeping a finite number of records and layers. At equilibrium, the five-door model eventually makes distinct returns look the same to its own reader. This follows from the full matrix measure. Assuming that the links already commute is unnecessary.

[Start with the observer](Observer.md) · [Read the microscopic argument](Microscopic.md) · [See the finite comparison](Finite.md) · [Replay the checks](Checks.md#replay-locally)

**Taking longer journeys does not fully repair this.** For this reader, any range short enough to suppress every ordering effect also loses all visible movement in the limit. At a range long enough to resolve movement, reversing two groups of steps can leave a visible difference. The [proof](Observer.md) identifies the scale. The [decoder theorem](Readout.md) extends this obstruction to uniformly stable readers calibrated to the matrices, when they only receive the final operator up to phase.

There is also a more selective failure. Two finite arrangements can agree perfectly on every shorter return tally. At the next radius one mistakes a journey for its opposite. Its effective cost is lower. The comparison holds at sufficiently large radii, with no duplicate records and controlled spacing. The local energy comparison and the equilibrium limit are different results.

## What changed

The revised local model allows nearest-neighbor steps. It gives each site two hands and charges for short waves. Its finite stack passed the numerical tests supplied with it. This reverses an earlier claim about the need for a longer elementary step. It also creates a precise question about how long those distinctions survive.

| Question | Answer in this review | Evidence |
|---|---|---|
| What happens at fixed size as the ring penalty grows? | Consistency improves while return overlaps tend to one at large ring penalty. The scaled ring error has a predicted Gamma distribution. | [Direct proof](Microscopic.md) |
| Do the reported tests reproduce? | All 23 original stack checks passed again, including 35,750 sampled entries through ten returns. | [Reference transcript](reference/check_stack.txt) |
| Do ideal short scores force four-dimensional records? | No. A one-coordinate example passes even the worst original short traces. | [Construction and stability](geometry/Witness.md) |
| At fixed height, do all long modes favor uniform spreading? | No. Eventually the sign is negative in all directions for five doors. | [Hand proof](tail-review/TailReview.md) |
| What buys more resolution? | At the reference parameters, one extra layer approximately doubles the high-frequency transition scale. | [Joint limit](Crossover.md) |
| Can we name an exact finite boundary? | Eight layers give a sign change between 236 and 237 on the one-angle restriction. This is a different test from the four-angle average. | [Integer certificate](Slice.md) |
| Can cost and usable records disagree? | Yes. A finite comparison loses one independent tally vector at lower cost in the effective model. | [Theorem](Finite.md) and [Lean arithmetic](ReturnGrid.lean) |
| Does this select our spacetime? | No. Other door counts have related behavior. The physical significance of the pair cost at small separations is unresolved. | [What remains](audit-claims/README.md) |

## What to work on next

**Priority one is to find out whether a useful range of operation survives as the number of records grows.** At fixed size we now know what happens when the loop penalty dominates. Even a stack growing more slowly than the logarithm of that penalty cannot prevent the failure at fixed record count. This leaves a joint limit to test.

* First check the equilibrium prediction at fixed size. Compare the scaled ring error with the predicted distribution and measure return overlaps from dispersed and concentrated starts. Disagreement between starts is evidence of incomplete sampling.
* Next vary the number of records, the height and the penalty together. Require a growing radius of well-separated tallies and small order errors on the same configurations. Keep the readout and its noise floor fixed before comparison.
* Ask what fixes those resource ratios within the model. Choosing them separately at each size would add an external assumption.

The next theoretical question is whether the same physical reader can keep a record of **where it arrived** separate from **what happened on the route**. A compass may come back rotated even though the traveler returns to the starting point. A successful model must exhibit the readout for position, describe the transported information, and account for both within the available memory. Simply declaring the rotation irrelevant would discard a measurable effect. The [memory result](tally/README.md) shows why a rank count alone misses signs. The [measurement protocol](Checks.md) specifies the extra observations. The next gravitational test is the [traceful response](audit-claims/README.md) on a finite model that actually realizes those variations.

## Earlier candidate, kept separate

The preceding overlap model has a [provable commuting spectral gap](Spectrum.md), but passing its short tests allows a [jump in the full determinant](second/Jump.md) when links do not commute. The [50,625-record comparison](Cost.md) finds a lower bare matter action for a list that forgets the fifth return. [Fresh fixed-budget runs](Checks.md#replay-of-the-older-eight-record-model) did not sample the constructed singularity.

## Where this leaves the programme

The observer condition and proposed physical dynamics can now be challenged together. The five doors, spin representation, matter content, common links, finite height and effective treatment of fluctuations are inputs. The calculations do not derive these inputs from bounded observation. A physical metric, its gravitational response, matter selection, cosmological history and subjective experience remain open. The general high-frequency mechanism has [prior literature](sources/Prior.md). This edition makes no priority claim.

Twenty Lean declarations check parts of the mathematics. The central energy and scaling arguments are written proofs with numerical and integer checks. No independent human review or experimental confirmation is recorded here.

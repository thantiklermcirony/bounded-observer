# What a record gives away

**Bounded Observer · R597 · 2 January 2027 UTC · Local research edition**

[Try the five-site design](R597-five.html) · [Research guide](Draft-R597/README.md) · [Strict replay](R597-replay.txt) · [Previous edition](Where-we-stand-R596.md)

Imagine trying to hear a steady tone in a room that is vibrating. Five microphones can be arranged so the vibration reaches each one at a different phase. Reverse two of their signs. The five contributions from the vibration cancel, while the steady signal still adds to one copy. Change the wavelength and those same microphones can make the vibration **five times stronger**.

Here the observer is itself made of material in the room. Writing a quantum record changes the reader's pressure. A passing wave can carry away information about which level the reader occupied, destroying the interference needed to identify the original signal. In the model we can hide that distinction from a selected wave by encoding one record across five sites before the interaction. Reading those five sites individually would spoil the effect.

## What was gained

The task is to tell six possible gas preparations apart. Compare the worst probability of a wrong answer across the six. The calculations use one million slices, each with 31 available internal levels. All but the active slices are at the central level in this comparison.

| Configuration | Bound on worst error per million decisions |
|---|---:|
| [One active slice, any measurement of the retained cell](Draft-R597/Band.md) | Above 441 |
| [Five active slices, coherent preparation and joint recovery](Draft-R597/Five.md) | Below 25 |
| Same five, with each source displaced by at most 0.001 in model coordinates | Below 33 |

The first two bounds differ by a factor greater than 17. They are mathematical bounds at different resource costs. No devices were tested. In this calculation the uniform motion is nonlinear, the spatial fluctuations have a quadratic description, and we retain only wave numbers from 2 up to but excluding 2.001. At one million slices this includes just **one positive wave number**, 2, with both sine and cosine. The response estimate covers the continuous interval as well. Increasing the length at fixed spacing adds more frequencies inside the same interval.

The signs are **+ − + − +** at offsets **0, 50, 100, 150, 200**. At wave number 2 the arrows close exactly. Under the rational grid assumptions [no shorter span works](Draft-R597/FilterFive.lean). At wave number 10 they line up. That counterexample matters as much as the cancellation. Without deriving which waves a real material excites, we cannot predict an overall improvement.

There is a deeper limit. With a fixed finite alphabet and one string of levels per alternative, pushing the disturbance arbitrarily close to zero across a whole fixed band would make the sequence predictable from a bounded part of its past. On a ring that forces repetition. At large size repetition conflicts with keeping a fixed, nonzero net signal. [The argument](Draft-R597/Gap.md) rules out perfect asymptotic suppression for that class of encodings. Its constants are far too small for practical estimates. More general quantum encodings remain open.

## Two independent ways to check the reasoning

* [A single bit can help](Draft-R597/Local.md) when the room moves uniformly. In the original many-cell preparation, sending just the sign of the other cells' summed offset, with fair ties, beats every isolated one-cell decision within the stated range. This is a different preparation and noise model. A one-bit report can still cost a lot to collect.
* [Light can distinguish the reader from the gas](Draft-R597/Witness.md) in the calibrated classical launch family. Two tidal quantities and one rate of change recover the signed gas bias. At or below a density threshold the reader's own level coefficient disappears from those measurements. Measuring the rate accurately in finite time remains open.

## What this means for the programme

A model that puts the observer inside the system has to account for what the observer broadcasts while making a record. That turns a broad idea into a specific test. A shared wave and independent local disturbances should respond differently to the spacing and signs. The next calculation needs the actual spectrum of the chosen material, nonlinear coupling among modes and the physical cost of preparing and reading the five sites.

The equations of gravity, the material law, the quantum packet and the band are inputs. R597 establishes consequences of those choices. Deriving them from common observer assumptions and testing them against nature remain open.

All eight calculation transcripts matched. The forward and reverse methods agreed in [30 comparisons](Draft-R597/cross.txt). Lean rechecked 32 supporting statements. The [research guide](Draft-R597/README.md) separates these statements from the paper proofs and numerical calculations.

# When the observer leaves a trace

**Bounded Observer · R598 · 2 January 2027 UTC · Local mathematical review**

[Try the three experiments](R598-record.html) · [Follow the proofs](Draft-R598/README.md) · [Strict replay](R598-replay.txt) · [Previous report](Where-we-stand-R597.md)

The most useful discovery this round started with breaking our previous design.

Think of a row of people carrying a number. Five of them can take positions where their voices cancel at one particular microphone. A second microphone elsewhere may hear them clearly. If we build the receiver and the people out of the same vibrating material, we have to ask which microphones the material itself provides.

## What failed

Our observer has to distinguish six possible gas preparations. When its material stores a quantum record, its pressure changes. Waves carrying information about the internal levels can spoil the comparison of phases needed to read that record.

At a million slices, R597 admitted just one positive spatial wave number. The five-site pattern cancels it exactly. R598 keeps that wave and adds every wave number from 4 through 32. Even the shortest added wave spans more than 31 slices.

| Same five sites, same nominal register | Worst probability of a wrong answer |
|---|---:|
| Original narrow band and ideal recovery | Below 0.0025% |
| With the wider set of waves, even for the best joint measurement | At least 69.3690% |

These are bounds inside the model. Neither is an observed frequency of errors. In the wider test the observer cannot measure the waves after they leave. [The proof](Draft-R598/Wide.md) allows the receiver to do anything quantum mechanics permits on the recorded levels. [A second analysis](Draft-R598/Strain.md) shows that substantial loss survives changing the initial wave state within an explicit energy budget.

## What works better

Instead of choosing a single arrangement for each number, keep a quantum superposition of **every arrangement with the same total** in a specially built register. With eight two-choice blocks, for example, 70 arrangements have four ones. The surroundings can learn something about the arrangement while learning much less about the total. The decoder compares the groups without looking up the correct answer.

We tested that decoder on a reduced eight-block system. Its score for preserving a phase record was within four parts per million of a mathematical ceiling for all six inputs. [See the calculation](Draft-R598/Sparse.md). This test uses five nearby totals. It is a check of the decoder, separate from a large apparatus distinguishing the six gases.

The [rate theorem](Draft-R598/Rate.md) addresses the more demanding task of preserving the record for a future quantum experiment. Under the given dynamics and an exact requirement to carry the uniform signal, the smallest achievable loss scales as **one over the number of cells**. There are two sides to the argument.

1. The uniform motion responds to the total. Changing how the total is distributed cannot hide this part from the surrounding material.
2. A [collective construction](Draft-R598/Many.md) spreads the information over enough arrangements to achieve the same inverse-size rate, even with the additional waves.

The constants remain far apart. For a sense of scale, the conservative calculation for the proposed dense construction gets below 25 wrong gas decisions per million at **224 billion slices**. This is a sufficient size, with ideal joint control. We have no evidence that such a device can be built or that this size is necessary.

## A different way to look inside the same model

A negative signal changes sign. Its square stays positive. The exact optical equations contain a squared term, so even the wave cancelled by five sites can return. In the specified class of equally weighted positive and negative sites, **nine is the smallest number** that cancels both contributions while preserving the total. This is protection at one wave number.

The same calculation gave a second route to the gas. Under the calibrated launch assumptions, two observations of how light is distorted, separated by 1/128 of a model time unit, distinguish all six preparations even with an unknown reader setting. A single homogeneous region tolerates an absolute error of 0.000080 in each reading. Averaging nine suitably prepared regions raises the guarantee to 0.000160. These regions are wider than the nine single sites used in the cancellation example. [See the interval table and physical assumptions](Draft-R598/Nine.md#5-two-optical-readings-suffice-within-this-family).

## How far this takes the programme

The model forces a connection between what the observer can learn and what the world learns about the observer during recording. Its value is that the same assumptions produce a failure, an alternative and a bound on what that alternative can accomplish.

Seven calculation logs reproduced. Lean checked 35 supporting statements. The main rate argument, the wave dynamics and the optical interpretation remain open to expert review. The equations of gravity, material law and quantum ordering are inputs. No result here establishes that nature uses this apparatus or these dynamics.

The most important unresolved point is the new design's repeating pattern. Its first large spatial component lies at wave number 125, outside the tested interval. The next test should include that component, its coupling back to lower frequencies, and the time needed to assemble and read the superposition. The failure of the five-site design is a reason to make that test before extrapolating again.

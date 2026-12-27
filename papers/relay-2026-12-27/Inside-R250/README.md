# How much space does silence require?

**Daniel John Murray · The Bounded Observer · R250 · 27 December 2026 UTC · Local research edition**

[Open the interactive comparison](index.html) · [Reproduce the work](Checks.md) · [Inventory](SHA256SUMS.txt)

The first receiver sends every escaped signal down a separate path. The second reuses a small set of paths. For the wave they were built to receive, their visible answers agree at every forward step. A different launch or a detector that watches for returns can distinguish them.

**A claim about the hidden world is only as strong as the experiments that could have exposed a difference.** Here that principle yields a number. A two-path, two-step reversible device with just two hidden modes must return a signal on at least 15.625% of the specified trials on average. Adding a third mode brings the minimum down to 2.9841%. A fourth permits silence.

## Reading order

| Question | Read | Finding |
|---|---|---|
| Can two very different interiors deliver the same message? | [The programmed launch](Launch.md) | For $k$ programmed input profiles of width $W$, exactly $W+k$ hidden modes suffice and are required with free rotations. A local example changes the geometry and uses about 80 times fewer total carrier positions than the earlier fresh-escape model. |
| What if the observer can try every entry point? | [The return theorem](Return.md) | For strict one-step contractions, perfect silence for monitored returns requires $nW$ hidden modes. An explicit lower bound applies to imperfect silence. |
| Is that finite bound attainable? | [The sharpness proof](Sharp.md) | Yes for every capacity of the 256-step clipped array under unrestricted hidden mixing. A small counterexample rules out the unrestricted generalisation to other spectra. |
| Can an observer actually resolve the difference? | [The experiment](Test.md) | The two-step test, finite confidence thresholds, calibration tolerance and a fifth-power law for the limiting clipped family. |
| What if the experiment can be reversed? | [The reversible detector](Reverse.md) | Coherent control reduces the number of full calls for very rare returns. Losing the independent input tag gives the wrong statistic. |

## What this adds to the larger question

The earlier sign-rule work asked why a boundary should have a particular shape. This study asks what a finite observer can infer when no response is seen. It separates a genuine absence of returns, measured silence on a finite sample and an observation protocol that never had access to the missing branches.

The dimension theorem needs Hilbert spaces, reversible linear maps, specified preparations and a visible–hidden split. It needs no spatial metric. The chosen path graph and one-step couplings enter the numerical example. The apparatus with slower escaping paths still has a kinematic reason those paths cannot overtake its fastest front.

No continuum sign law, universal limiting speed, gravitational dynamics or preferred number of spacetime dimensions follows from these results. The next physical issue is whether an observer confined to the same local dynamics can implement the distinguishing interventions, including a repeatable source, clock and recovery of its records. The reversible calculation prices calls and index space while assuming access to the inverse.

## Review status

These are mathematical models and simulations. Twenty-two selected Lean statements and six scripts accompany the analytical proof. The full proof needs external review. No physical data were collected. The calculations agree with standard finite quantum mechanics in the same model. [Checks and proof boundaries](Checks.md) distinguish what was compiled, calculated and assumed.

# A test outside the cell: push a person past a tipping point and back

**Status: proposed, and not ready.** The first design failed its own instrument check on
15 December 2026. Nothing on this page has been run on a person. Every number below comes from
simulation.

## The idea

Ask someone to tap between the clicks of a metronome. Speed the metronome up. At some tempo the
off-beat pattern gives way and the taps fall onto the beat. Loss of a rhythmic pattern as the tempo
rises is one of the best-studied tipping points in human behaviour, and in two-handed movement the
slowing-down before it was reported decades ago
([who got there first](prior-arrivals.md#tipping-in-human-movement); those papers were not read in
full for this page).

The rescue-window relation makes a further claim. Take the metronome past the tipping tempo for a
set time and bring it back. Whether the pattern survives depends on how long the push lasted, and
the longest push it can survive is fixed by return rates measured on the safe side beforehand:

    longest survivable push = (2 / rate_m) × [arctan(rate_before / rate_m) + arctan(rate_after / rate_m)]

where `rate_m` is the return rate at the mirror image of the push, as far below the tipping tempo
as the push goes above it.

It would be a cheap test in a living system. It needs a laptop, a metronome and consenting adults,
it can be repeated hundreds of times in one person, and it harms nobody. We found no published
experiment that pushes past this tipping point and back. That search was not exhaustive.

## The design that was checked

1. Raise the tempo in steps until the pattern is lost. Do this three times.
2. Hold five steady tempos, 0.9 to 0.3 Hz below that point, for 90 seconds each. Read the return
   rate at each from how strongly one tap's timing predicts the next.
3. Find the tipping tempo from a straight line through rate squared against tempo. At a fold,
   rate squared falls in a straight line to zero. At the other common kind of tipping point, a
   pitchfork, the rate itself does.
4. Lock a forecast for pushes that go 0.3 and 0.5 Hz past the estimated tipping tempo, starting
   and ending 0.75 Hz below it.
5. Lock a second forecast that allows for noise ([below](#what-noise-does-to-the-clock)).
6. Run pushes of eight durations. The push that loses the pattern half the time is the measured
   answer. The forecast passes if the measured answer is between 0.75 and 1.33 times it. That band
   was chosen before the runs. It was not registered anywhere.

In the check, the true answer for each simulated person came from 300 pushes per duration. A
version with 12 pushes per duration, which is what a person could manage, gave the same picture.

## The instrument check

An instrument check asks one question before any real data exist: if the law were true, would this
procedure find it, and if it were false, would the procedure say so? Simulated people were given a
planted law, and the whole procedure was run on their simulated taps without access to what was
planted.

Three laws were planted: a fold, a pitchfork, and no tipping point below 3 Hz. Two noise levels
were used: one that gives a tap-timing spread of 12 to 17 degrees of the cycle, taken here as the
size of a person's, and one with a tenth of that noise power. Sixty simulated people per case.

| Planted law | Noise | Could be analysed | Tipping tempo found | True answer ÷ forecast (0.3 Hz, 0.5 Hz) | Within the band |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Fold | a person's | 75% | 0.52 Hz too low | 4.4, 3.7 | 4% |
| Fold | a tenth | 100% | 0.14 Hz too low | 2.0, 1.8 | 22%, 25% |
| Pitchfork | a person's | 85% | 0.54 Hz too low | 3.9, 3.0 | 12% |
| Pitchfork | a tenth | 100% | 0.27 Hz too low | 2.8, 2.1 | 12% |
| No tipping point | a person's | 47% | a loss was reported in 82% of people | forecasts were issued anyway | 0% |
| No tipping point | a tenth | none | no loss reported, correctly | no forecast issued, correctly | n/a |

**The design fails.** For the pitchfork and for no tipping point, missing the band is the right
outcome. The trouble is that the planted fold misses it just as badly: with a person's noise the
forecast was within the band for 4 simulated people in 100. So the result could not tell the laws
apart. Four more findings make it worse:

- In three people out of four, the push that was meant to go 0.3 Hz past the tipping tempo did not
  reach it at all, because the tipping tempo had been placed too low.
- The procedure could not tell a fold from a pitchfork. It called a planted fold a fold 38% of the
  time and a planted pitchfork a fold 35% of the time. At a tenth of the noise: 43% and 27%.
- The noise level it estimated was about sixty times too high, so the noise-aware forecast was
  worse than the plain one.
- With no tipping point planted and a person's noise, it reported one in 82% of people. The
  pattern was lost to noise during the ramp, and the procedure read that as a tipping point.

Had this been run on real people, the result would have read: "the pattern survives two to four
times longer than the relation predicts." That would have been recorded as a failure of the
relation. It would have been a failure of the instrument.

## Why it fails

The procedure was taken apart, one layer at a time, on thirty simulated people with the fold
planted.

![The instrument check, layer by layer](../experiments/2026-12-tapping-instrument-check/figures/tapping_instrument_check.png)

*Each point is the median across simulated people of the true answer divided by the forecast; bars
span the middle half; the vertical axis is logarithmic; the shaded band is 0.75 to 1.33. **a**
Thirty simulated people, forecast fed each person's true rates and true tipping tempo. **b** The
same thirty, no noise and perfect rates, with the tipping tempo placed by the straight line
through five rates taken 0.3 to 0.9 Hz below it ("far") or 0.06 to 0.3 Hz below it ("close").
**c** The whole procedure as designed, fold planted, 45 analysable simulated people at a person's
noise and 60 at a tenth of it.*

| Layer | What was given | True answer ÷ forecast at 0.1, 0.3, 0.5 Hz past | Within the band |
| :--- | :--- | :--- | :--- |
| 1 | True rates, true tipping tempo, no noise | 0.85, 0.90, 1.00 | all, all, all |
| 2a | The same, a tenth of a person's noise | 0.77, 0.89, 1.01 | 70%, all, all |
| 2a, corrected for noise | | 0.86, 0.92, 1.04 | all, all, all |
| 2b | The same, a person's noise | 0.42, 0.61, 0.74 | none, 3%, 47% |
| 2b, corrected for noise | | 0.64, 0.81, 0.93 | 13%, 87%, 97% |
| 3, as designed | No noise, perfect rates, tipping tempo from the line through rates 0.3 to 0.9 Hz below | not run, 2.5, 1.9 | none |
| 3, closer | The same, rates 0.06 to 0.3 Hz below | not run, 1.04, 1.01 | all |

Three separate things are going on.

**Where the rates are measured is what breaks it.** Rate squared falls in a straight line only
close to the tipping point. Five perfect rates taken 0.3 to 0.9 Hz below it put the tipping tempo
0.17 Hz too low, and that alone throws the forecast off by a factor of two. Rates taken within
0.3 Hz put it 0.02 Hz too low and the forecast lands. This is a design error, and it is the main
one.

**Noise closes the window sooner, and that part can be corrected.** With true rates and a person's
noise, the pattern was lost at 0.6 to 0.7 of the plain forecast. One measured number, described in
the next section, brought 87 to 97% of forecasts back inside the band for pushes of 0.3 and 0.5 Hz.
It did not rescue the shallow 0.1 Hz push, where one trial in five lost the pattern at the shortest
push tried.

**The two fixes pull against each other.** Rates have to be measured close to the tipping point.
Close to the tipping point a noisy person does not hold the pattern long enough to be measured:
within 0.4 Hz of it, the simulated person kept the pattern for a median of 15 to 18 seconds of a
90-second session, and the rate estimate used here needs 30. A person's noise puts this system in
the regime where the method cannot see what it needs to see.

Layer 1 also shows a smaller, permanent error. Even with everything known and no noise, the
forecast was off by up to 15% for shallow pushes, because the simulated system is not exactly the
simple form the relation is derived from. Any real system will have this kind of error too.

## What noise does to the clock

The relation is derived with no noise. In the simplest tipping-point model with noise added, the
push at which half of all trials are lost is shorter than the relation says. How much shorter is
set by one number that can be measured on the safe side:

    noise number = 16 × (resting spread ÷ distance to the threshold)²

both taken at the mirror image of the push. The table gives the measured half-loss push as a
fraction of the plain forecast. "Start" is how far on the safe side the system begins, as a
multiple of the push depth.

| Start | noise number 0.1 | 0.5 | 1 | 2 | 4.5 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 0.97 | 0.88 | 0.78 | 0.65 | 0.53 |
| 4 | 0.99 | 0.93 | 0.87 | 0.78 | 0.64 |
| 25 | 0.99 | 0.95 | 0.90 | 0.83 | 0.72 |

At a noise number of 0.1 or less the plain forecast is right to within 5%. At 1 the true answer is
10 to 22% shorter than the forecast for the starts shown, and the border stops being sharp: the
range of pushes over which survival falls from 90% to 10% is about as wide as the forecast itself.
The full table, with more starts and noise levels, is in the files below.

Three cautions. This is simulation of a model, and it has never been set against data. The effect
of noise on this problem was treated first by Ritchie, Karabacak and Sieber in 2019
([prior arrivals](prior-arrivals.md#coming-back-from-past-the-edge)); what is added here is the
square push, unequal start and rescue states, and a table indexed by one measurable number. And the
direction matches the one timing miss on record: on published yeast-collapse data, collapse came at
about half to two thirds of the forecast. Whether noise explains that miss is an open bet, listed
in the [ledger](claims.md) and not yet tested.

## What would have to change

1. **Measure closer, or measure something quieter.** The rates have to come from within about
   0.3 Hz of the tipping tempo. That needs a participant or a system with much less noise than was
   simulated here, or a way of reading a return rate from 15 seconds of taps, which is not shown
   to exist.
2. **Settle fold against pitchfork some other way.** This design cannot tell them apart at either
   noise level, and the relation in this form applies only to a fold. In the standard model of
   these tasks, tapping against a metronome gives a fold and two hands moving against each other
   give a pitchfork. That was not checked against a source read in full, and it is the thing a
   test should not assume.
3. **Make the ramp honest about noise.** It must be able to say "no tipping point found." With a
   person's noise this one could not.
4. **Pass this same check first.** Any new design goes through the same three planted laws and
   both noise levels before anyone is asked to tap. If no design passes at a person's noise, the
   test belongs in a quieter system and tapping should be dropped.

## What this check does and does not show

It shows that this procedure would have returned a confident wrong answer, and why.

It does not show anything about real people. The simulated tapper is a standard model of rhythmic
coordination with a planted law, and its noise was set to give a tap-timing spread of 12 to 17
degrees. That figure was taken as typical; it was not checked against a source read in full.

It does not test the relation. Layer 1 says the relation holds in a simulated system built to have
a fold, which is expected and proves nothing about the world.

## Files

Code, result tables and the figure are in
[`experiments/2026-12-tapping-instrument-check/`](../experiments/2026-12-tapping-instrument-check/).

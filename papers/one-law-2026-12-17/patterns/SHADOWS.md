# What a loop leaves over: tests outside the quantum computers

Written 16 December 2026, before the numbers were worked out. Results are added below, and nothing above the line is changed afterwards.

## The two measuring tools

**Four readings.** Take four readings of anything, equally far apart in time: a, b, c, d. Work out

    N = (a − c)(b − d) / ((a − b)(c − d))

If the thing carries only two numbers from one moment to the next, N is the same for every set of four, and no lens can change it
(`every_shadow_keeps_the_loops`, `what_four_shadows_say`). Then:

* N below 4: it turns. A quarter of N is the square of the cosine of half the turn.
* N exactly 4: the edge.
* N above 4: it settles. The four readings also foretell where.

Any four numbers give some N. The real test is whether *different* sets of four agree.

**Evidence per step.** Count how often each step happens forwards and backwards. The average of ln(forwards / backwards) says how fast
a watcher learns which way time runs (`chances_leave_an_arrow`). ln 99 divided by it is the number of steps until the watcher is 99% sure.

## What I expect

| | Test | What I expect | Known beforehand? |
| --- | --- | --- | --- |
| S1 | **A photograph of a sundial.** Four neighbouring hour lines, read off the picture by eye, with no idea of the place, the tilt or the camera | N near 3.73 for lines one hour apart, so one full turn takes 24 hours, within 1 hour | No. The picture is not chosen yet. I will take the first one that shows at least six hour lines clearly |
| S2 | **Yeast in a bottle** (Carlson 1913). Four readings foretell the rest | The ceiling within 5% of 661.8, the last reading. Different sets of four agree | Partly. N for hours 0, 3, 6, 9 is 6.49. The ceiling is not worked out |
| S3 | **People on Earth** | Up to about 1960, N is at or below 4, which is what "doomsday, 13 November 2026" rested on. After that N is above 4, and it foretells a ceiling between 9 and 13 billion | Partly. From rounded numbers in my memory: 3.2 and 4.7 |
| S4 | **People in the United States.** An honest counter-test: a ceiling foretold in 1920, about 197 million, is known to have failed | Different sets of four do *not* agree. Then the thing is not a two-number record and no ceiling should be believed | The failure is known, the numbers are not |
| S5 | **The expanding universe.** How fast it grew at about 30 times in the past, from the ages of old galaxies | Above 4: it settles, to a final rate of 50 to 60 km/s per megaparsec | The usual theory says 56. These data are not looked at yet |
| S6 | **Music.** How many chords until you know the tape runs backwards | Bach: fewer than 15. Rock: more than 100 | I have read both tables, and worked out one loop of the rock table by hand. The answers are not worked out |
| S7 | **Letters.** The same for written English | Worked out before this page was written: 1.23 per pair of letters, so about 4 pairs | Yes, so this one counts as a description only |

What would count against the idea: S1 outside 23 to 25 hours, sets of four that disagree in S2, or S5 below 4.

---

## What came out (added 16 December 2026, after the numbers were worked out)

`shadows.py` holds all the data and prints every number below.

| | Expected | Found | Verdict |
| --- | --- | --- | --- |
| S1 Sundial photo | One turn in 23 to 25 hours | **One turn in 23.4 ± 0.4 hours**, from 33 marks on an unknown plate, tilted by an unknown amount, seen by an unknown camera | **Passed** |
| S2 Yeast | Ceiling within 5% from the first four readings (hours 0, 3, 6, 9) | 822 instead of 662, so 24% off. The nine later sets with the same gap give 637 to 675, all within 4% | **Failed as written** |
| S3 People on Earth | At or below 4 until 1960, above 4 later, ceiling 9 to 13 billion | Before 1960 the sets scatter to both sides of 4. Since 1950, gaps of 15 and 20 years give 4.3 to 4.7 and ceilings of 8.8 to 10.2 billion, but gaps of 10 years disagree | **Half. Trust no ceiling** |
| S4 United States | Sets of four do not agree | They give 3.0 to 7.5, and ceilings from 120 to 6,750 million | **As expected** |
| S5 Universe | Above 4, final rate 50 to 60 | 4.27, final rate 56, today 68 ± 3 (km/s per megaparsec) | **Passed** |
| S6 Music: Bach | Fewer than 15 chord changes | 8 on average | **Passed** |
| S6 Music: rock | More than 100 | 38 on average | **Failed** |
| S7 Letters | Description only | 1.23 per pair of letters, 3.7 pairs | No test |

## What the misses teach

**Yeast.** Only the very first reading is off the law. Without hour 0, any four readings three to five hours apart give the ceiling within 4% and a growth
of about 0.55 per hour. Two-hour gaps are too short for the noise: their ceilings run from −9 to 1,314. So four readings need gaps in which the
number changes by much more than it wobbles.

**People.** The test did what it is for. It said of both populations that they are not carried by two numbers, and it said so from the numbers alone.

**Rock.** This miss is the best find of the day. I had looked at the sizes of the moves between chords, where rock shows next to no
direction (0.003 per change, so 1,764 changes). But in the loops the direction is plain: I–VI–IV–I is 8.4 times likelier than the same loop
backwards, I–II–V–I 3.3 times, I–♭VII–IV–I 2.8 times. **The arrow lives in the loops and not in the steps.** That is now a theorem
(`steps_hide_what_loops_show`), and `loops_iff_readings` says who can still find such an arrow without seeing the places.

## What to be careful about

* **Sundial.** Four marks alone, one hour apart, give 12.9 to 21 degrees an hour instead of 15. One or two pixels of error move a single set by a
  degree or more. Only all marks together give the clean number. The picture was the first search result. Marks were found by computer.
* **Universe.** The law read here is the textbook equation for a flat universe with matter and a push that stays. So this is UHL in a known place, not evidence for
  the framework over ordinary theory. If the factor 3/2 is left free, the push is only 2.2 standard errors above zero. The errors of 15 of the
  points hang together, which is ignored here. The fit is better than the quoted errors lead one to expect (14.8 for 33), so those look too large.
* **Rock.** A song repeats its loop, so the counts are not separate tosses. If one counts about one toss per song, luck reaches the value in 30%
  of cases. Only counting song by song can settle it. That needs the public corpus, which is not downloaded.
* **Bach.** 30 chorales. The author of the table warns that changes of key are not corrected. That music has a direction in time is known for melodies
  (González-Espinoza and others, Physical Review Research 2, 033166, 2020).

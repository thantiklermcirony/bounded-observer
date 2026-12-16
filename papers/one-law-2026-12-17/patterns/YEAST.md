# Yeast at the edge: predictions, written before opening the files

Written on 16 December 2026, before any of the files below was opened, the description included.

**The data.** Dai, Vorselen, Korolev and Gore, "Generic indicators for loss of resilience before a tipping point leading
to population collapse", Science 336, 1175 (2012). Files on Dryad, public domain, doi 10.5061/dryad.p2481134:
`data_bifurcation.zip` (29,564 bytes), `data_indicator.zip` (19,426), `data_saltshock.zip` (2,772), `README.txt` (108,194).

**What we knew beforehand.** The abstract says that populations recover more slowly near the edge, and that they tremble
more and for longer. So the direction of predictions 5 and 6 is not blind. Claude, who wrote this page, also recalls from
general reading that the populations were diluted once a day by a fixed factor, that a larger factor is a harder life, and
that the collapse came at a factor somewhere above one thousand. It recalls no measured density and no rate. The files
had been on this computer since 5 November 2026. They were not opened in this work, and no earlier use of them is known to us.

**The idea.** Every day a population passes through a narrow place: a small sample of it goes into fresh food. The
programme calls such a place a *cut* and asks how many numbers pass through. Our bet is **one**, the number of cells in
the sample. Then density and dilution can act only through their ratio, the size of the sample. So one curve, tomorrow's density
against the size of today's sample, has to hold for every dilution. And what happens at a dilution that nobody has tried follows from
those that were. That is the fifth face of the floating theorem: *what was never measured follows from the rest*.

| | Prediction | It fails if | Odds |
|---|---|---|---|
| 1 | **One number crosses.** One smooth curve for all dilutions fits nearly as well as a separate curve for each. The typical miss grows by less than 15%. | it grows by 15% or more | 3 in 4 |
| 2 | **The edge, seen from the safe side.** The one curve, drawn only from dilutions at least 20% short of the edge, gives the dilution beyond which no population can last, within 10%. | more than 10% off | 3 in 5 |
| 3 | **The fall, never having seen one.** Beyond the edge the same curve, still drawn only from the safe side, foretells for each population when it falls below a tenth of its highest density. It is right within one day for at least 3 in 4 of them. | fewer than 3 in 4 | 1 in 2 |
| 4 | **The rescue window.** The programme's formula, with three return rates from before the edge, gives the time from the resting density of one safe dilution to the point of no return of another. In the middle case it is right within 50%, and we expect it too short and not too long. | the middle case is off by more than 50% | 1 in 2 |
| 5 | **Four readings.** The number N is above 4 at every dilution at which populations last, below 4 at every one at which all die out, and it sinks from each dilution to the next as the edge comes near, with at most one step the wrong way. | any dilution on the wrong side, or two wrong steps | 3 in 4 |
| 6 | **Two roads to one rate.** The return rate read from the small trembling of populations at rest agrees with the one read from large returns, within a factor of 1.5, at 3 in 4 of the dilutions or more. | fewer | 1 in 2 |
| 7 | **A shock leaves no mark.** Populations that were hit by salt come back along the same curve as any others with the same number of cells. | they leave it by more than twice the usual scatter, all to one side | 3 in 5 |

**What would sink the account.** If prediction 1 fails, a population carries more than its size from day to day. Then
predictions 2 to 5 have nothing to stand on and should fail with it. If 1 to 3 pass and 4 fails, the one-number idea is
right and the programme's formula is not good enough at these distances from an edge.

**What a pass would not show.** None of this can favour the programme over ordinary biology, which would expect much the
same. A pass would say that its tools work on something alive.

**How it goes on.** This page is locked now. Then we read the description, and only that. Then the judge is written and
tried on made-up yeast laid out in the same way. Then the judge is locked, the data are opened, and it runs once.

---

# Added the same morning, after reading the description and before opening any data

Everything above the line is untouched. It is the first 4,337 bytes of this file, fingerprint (SHA-256)
`6e6125ff06f9070ac01f459b3ad347529759e2c99390d805da0fe1d4c4662485`.

**What the description says.** Eight repeats of eleven starting sizes at each dilution, one file a day. The starting sizes
halve from one to the next, the largest is 0.05. The salt files hold eight repeats at dilutions 250, 500, 750 and 825. The
indicator files hold five days of many repeats. It names no density and no result.

**The judge is written.** [`yeast_test.py`](yeast_test.py) turns the seven sentences into yes or no. What they left open is settled in its
first lines. If the files are laid out in another way than described, only the part that reads them will be changed, and
this page will say so.

**How good is the judge?** [`yeast_madeup.py`](yeast_madeup.py) makes up laboratories in the same layout, 40 of each kind, with growth,
dilutions and number of days drawn at random. Share of them that pass:

| Made-up yeast | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Pull seen |
|---|---|---|---|---|---|---|---|---|
| honest: only the number of cells crosses | 100% | 100% | 92% | 100% | 95% | 60% | 100% | 0% |
| honest, but twice as unsteady | 100% | 100% | 88% | 97% | 85% | 55% | 100% | 0% |
| a crowded day leaves a mark of 1 to 2 hours | 78% | 100% | 10% | 91% | 80% | 15% | 100% | 100% |
| only the salt leaves a mark | 100% | 100% | 100% | 100% | 100% | 62% | 20% | 0% |

So the table says what each verdict is worth:

* **2 and 4 are easy.** They pass even where two numbers cross. A pass says little, a failure says much.
* **3 is the hard one.** It is what a yeast with a hidden second number cannot do. It can be judged only if at least half of
  the populations at some dilution fell before the end. That was so in 4 of 10 made-up laboratories.
* **6 is too strict.** It fails 4 times in 10 where nothing is wrong. The rule stays as it is.
* **1 is blunt**, so there is a sharper look at the same question, with a bet of its own:

| | Prediction | It fails if | Odds |
|---|---|---|---|
| 8 | **Nothing else crosses.** Take two samples of the same size, one from a crowded day and one from a thinner one. Tomorrow does not tell them apart. The pull b is zero within three of its errors. | b is more than three errors from zero | 2 in 5 |

We bet against our own idea here. Living cells that went hungry for longer may well wake up later. If so, b comes out
below zero, and two numbers cross, not one. The judge notices such a mark if it costs the cells 45 minutes or more (10 of
12 made-up laboratories). At 30 minutes it notices half, below that hardly any.

**What we expect of the formula in prediction 4.** On made-up yeast it foretold 0.69 of the true time (most between 0.59 and
0.80). Populations are far from the edge when they start, and there the law of two numbers is only roughly right.

**Fingerprints (SHA-256)**

`yeast_test.py` 1c2c4c4153795bcc33805891fdbf46cc6cd170e647634dc1a9b159daa31eafec
`yeast_madeup.py` b7f8b0cfa613ecc89ec9a175bd230c00e5bc53950c57b017d4a86076afae53fe

---

# Opened and judged, 16 December 2026

Everything above this line is untouched. It is the first 7,508 bytes of this file, fingerprint
`4e791d9560fee2d40bd528da8a437f088f94a9153fae89fa8b0820561de3db05`, locked at 08:37:36. The judge ran once, at 08:37:47.

**What is in the files.** Dilutions 250, 500, 750, 1,000, 1,133, 1,266, 1,400 and 1,600, for seven days. One thing differs from the
description: the salt files are called `saltshock_day1.txt` and not `day1.txt`. So the judge found none of them and left prediction 7
out. We copied them under the names of the description and ran the same judge again, unchanged. Nothing else moved.

| | Prediction | Odds we gave | What came out | Verdict |
|---|---|---|---|---|
| 1 | One curve serves every dilution | 3 in 4 | It misses 22% more than a curve for each. The limit was 15% | **Failed** |
| 2 | The edge, seen from the safe side | 3 in 5 | Foretold at 2,429. The data put it between 1,400 and 1,600 | **Failed** |
| 3 | The fall, day by day | 1 in 2 | At 1,600, 8 of 55 populations had sunk below a fifth of the highest density by the last day. None had fallen to a tenth of it | Not tested |
| 4 | The rescue window | 1 in 2 | No dilution lies clearly beyond the edge | Not tested |
| 5 | N above 4 before the edge, below 4 beyond it | 3 in 4 | It sinks: 51.7, 17.9, 10.2, 6.21, 6.22, 5.81, 4.93, 4.07. The judge had put 1,600 beyond the edge, and 4.07 is above 4 | **Failed** |
| 6 | Trembling and returns give one rate | 1 in 2 | At none of the eight dilutions | **Failed** |
| 7 | A salt shock leaves no mark | 3 in 5 | First day back: +6%, +12%, −56%, and no reading at 825. The middle size, 12%, is not unusual, and there is no common direction | **Passed**, weakly |
| 8 | Nothing but the number of cells crosses | 2 in 5 | The pull is −0.28 ± 0.11, so 2.5 errors from zero. The limit was 3 | **Passed**, by its rule only |

Four failed, two passed, two could not be tested. By our own odds we should have passed three or four of the six. We were too sure: on the
usual scale (Brier), where 0 is perfect and always saying one half earns 0.25, our odds earned 0.38. A coin would have done better.

# Why

All of this was done after the verdict, with the data open. It gives leads for the next test and no evidence. `yeast_why.py` works it out
again, and its numbers are in `yeast_why.json`.

**We had brought a ruler (1, 2 and 8).** What passes from one day to the next is a sample, and we measured it by counting cells. But a
cell from a crowded day does less the next morning than a cell from a thin one. Of samples that held equally few cells, 4 to 8 in
100,000, those at dilution 250 multiplied by 2,574 and those at 1,600 by 1,374. The way down between them is uneven (1,241 at 1,000, then
1,901 at 1,133). The samples at 250 had come from density 0.013, those at 1,600 from 0.085.

Let the data say what a cell is worth, and set it to 1 at density 1:

| Density it comes from | 0.03 | 0.1 | 0.3 | 1 | 2 |
|---|---|---|---|---|---|
| Worth, read from dilutions 250 to 1,000 | 2.06 | 2.30 | 1.65 | 1 | 0.79 |
| Worth, read from all dilutions | 2.76 | 2.44 | 1.55 | 1 | 0.64 |

In this currency one curve nearly serves. Take the four dilutions that ran side by side, and foretell every repeat from the other seven.
Counting cells misses 13% more than separate curves do, and counting worth misses 2% more. A formula with a single constant, 1/(1 + n/c),
does just as well. With it, prediction 1 would have passed by the judge's own method (ratio 1.12 or 1.13 instead of 1.22).

So one number does cross, or nearly. It is not the number of cells.

**Fewer and later are the same thing.** A likely cause is that cells from a crowded day wake later. We have not tested that. But it would not need a second
number. A sample that wakes later and a sample that started smaller give the same tomorrow, so the two fold into one number. That is why a lasting mark
can be there and one number can still be enough.

**The first day says it louder.** Its samples were set by hand from another culture. Equal numbers of cells then multiplied far less than on
later days: 400 against 911 times, 318 against 1,363, 166 against 1,918, 81 against 1,977. We do not know how those cells had been kept or how
long that day lasted.

**The safe side flatters (2).** If one number crosses, and crowding lowers the worth of each cell but never of the whole population, an edge
foretold from the safe side by counting always comes out too late. That is now a theorem (`forecast_from_the_safe_side`). Foretold from dilutions 250 to 1,000:

| How the sample is measured | Edge | In 80% of redrawn data |
|---|---|---|
| Number of cells | 2,428 | 2,384 to 2,545 |
| Worth, one constant | 2,052 | 1,931 to 2,149 |
| Worth, free line | 1,873 | 1,648 to 2,207 |
| A straight line for the distance k, read from N | 1,236 | 1,183 to 1,324 |

A later experiment by the same group (Dai, Korolev and Gore 2013, https://doi.org/10.1038/nature12071, found through PubMed) saw separate
populations last up to 1,600 and most of them collapse at 1,700. So the currency removes about half of the error with one constant, and about two thirds with the free line. The rest is open. The line through N
errs the other way, too early. That is the safe way to be wrong, but one case does not make it a rule.
On made-up yeast whose edge is known, where a crowded day leaves the cells slower to wake, the same steps bring the forecast from 4% too late to
within 1%, in the middle of ten laboratories. The other experiment in the package agrees in part. Foretold from the safe side, its misses at 1,133 to 1,600
shrink from −10, −20, −29 and −41% to −3, −7, −13 and −25%.

**The number held where the count did not (5).** Whole days were better or worse for several dilutions at once. With a shift for each day, N is

| Dilution | 250 | 500 | 750 | 1,000 | 1,133 | 1,266 | 1,400 | 1,600 |
|---|---|---|---|---|---|---|---|---|
| N | 36.4 ± 3.9 | 14.8 ± 0.5 | 10.4 ± 0.4 | 5.61 ± 0.17 | 5.89 ± 0.24 | 4.58 ± 0.21 | 4.26 ± 0.10 | 3.97 ± 0.05 |

At 1,600 that is 4 within its error: at the edge or close to it, and too close to call for either side. A straight line for the distance k
through 1,000 to 1,600 puts the edge at 1,555 (1,522 to 1,590 in 80% of redrawn data), so too early once more. The number needs no ruler, because it compares a
population only with itself. Counted in cells or in worth of the simple kind above, it is the same (`worth_keeps_four`). This does not favour the
programme. At the edge of any tipping point of this kind the number has to be 4, and that populations slow down there is what the authors found in 2012.

**Trembling measured the wells, not the yeast (6).** Something that forgets at a steady rate grows less like itself day by day. Here the likeness
hardly falls from one day apart to three: 0.49, 0.56 and 0.57 at dilution 250. So the wells differ from one another for good, perhaps by their place on the
plate, and that looks like very slow forgetting. The rule could not tell the two apart.

# What we took back

* **A memory of two days.** A first look showed one. The same steps show one in made-up yeast that has none. With the place on the plate taken into
  account it is −0.010 ± 0.012, so nothing.
* **"At 1,600 the number was right and the judge was wrong."** We said so when N was 4.07. With a shift for each day it is 3.97 ± 0.05. Nobody was right.
* **An edge at 1,624**, from a line through each dilution's own best day. It is close to the truth, but it was one of several variants tried after the
  fact, so it shows nothing.
* **Walking the small loops on the yeast itself.** The theorem says that one number crosses exactly when they close. We tried, and the wells are too few: made-up
  yeast that obeys one number leaves as much over as the real one. The comparison of misses above asks the same question more gently.

# What is still open

* **The far side.** The experiment stops at the edge. N below 4, the day of the fall and the rescue window have not had a locked test on anything alive.
* **The next test.** Veraart and others (2012, https://doi.org/10.1038/nature10723, found through PubMed) drove cyanobacteria to a tipping point with light.
  The data are public (doi 10.17026/dans-ztg-93aw, two files, 897,788 and 16,650 bytes, CC BY-NC 4.0). The authors write that chance forbids foretelling
  the moment of the fall, so it will be a hard test. It will be done as here: predictions with odds first, then the judge, then the files.

To repeat this: `python yeast_test.py <folder with the unzipped data>`, then `python yeast_why.py <the same folder>`. The salt files have to be renamed first.

**Added later the same day.** The next test has been run, and it is in `CYANO.md`. None of its six predictions passed. The light that comes through the
water is not the crowd in it, because something quicker moves as well. The record stops as the fall begins. So the far side of an edge, with N below 4, has still had no locked test on
anything alive, and neither has the rescue window.

**An earlier look, added 17 December 2026.** The locked page at the top says that no earlier use of these files is known to us. That holds for this work,
but not for the programme. Its public [claims ledger](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/claims.md) (entry `t-yeast-lookback`) tells of a look back, in November 2026, at the same experiment. The rescue-window relation
was held against it. The shape held, the timing did not: the fall came after about half to two thirds of the time foretold. We found that entry only after
our test, we used nothing of it, and its record is not public yet. It bears on the day of the fall and on the window, predictions 3 and 4, and neither could be tested here.

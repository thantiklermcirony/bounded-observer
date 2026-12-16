# Water at the edge: predictions, written before opening the data

Written on 16 December 2026. The file with the readings lay sealed on this computer, and no number in it had been read.

**The data.** A. J. Veraart, E. J. Faassen, V. Dakos, E. H. van Nes, M. Lürling and M. Scheffer, "Recovery rates reflect distance
to a tipping point in a living system", Nature 481, 357 (2012), [doi 10.1038/nature10723](https://doi.org/10.1038/nature10723), with
a [correction](https://www.nature.com/articles/nature11029). The readings are at DANS,
[doi 10.17026/dans-ztg-93aw](https://doi.org/10.17026/dans-ztg-93aw), under CC BY-NC 4.0, so they are not in this package. Fingerprint
(SHA-256) of the download: `6fa75836f6dea3ce7e837c93f2ef285f012e736185478499a6219126f30f4b7d`, 870,052 bytes.

**What is inside.** Two flat glass vessels, M1 and M2, hold water with cyanobacteria. Light goes in at the front and comes out at the
back, weaker. A pump replaces a fixed share of the water at all times. Each day the light is turned up by one step. Every four or five days
some of the water is flushed out, to see how fast the rest comes back. At some light the population falls.

## Only rulers that someone inside could have

| Usually brought in from outside | Used here instead |
|---|---|
| A count of cells | The reading $y$: by how many factors of $e$ the light gets weaker. Two waters in a row *multiply* what they let through, so this is the number that *adds* |
| The length of the light's path | It drops out. The file gives the reading per metre, and we undo that |
| A unit of light | Light enters only as a ratio: light out over light in, today's light over the light cells like best. The unit cancels |
| A clock on the wall | The pump. It takes the same share in equal times, whatever the light and whatever the crowd, so it keeps time from inside |
| A resting level, known beforehand | Nobody is told one. Each piece between two flushes starts where it is read to start |

## The law of the water, from inside

A cell earns by the light it sees, and what it earns is never less than nothing. Light runs from its value at the front to its value at the
back, and the cells along the way share it out. Add up what they earn, take away what the pump takes, and everything in between cancels:

$$y' = F(\text{light in}) - F(\text{light out}), \qquad F' = \text{earned} - \text{pump}.$$

**Only the two ends count.** The water rests where its two ends are worth the same. This is the textbook law of light-limited growth. We
claim nothing new for it. Written this way it says two things that need no fitted number, both checked by machine in
[`Water.lean`](../formal/InsideKernel/Water.lean):

* After a flush the water comes back at a rate that is the pump less what the last cell before the far wall earns. So **no return is
  faster than the pump** (`no_return_faster_than_the_pump`), and the edge is where that last cell just breaks even (`edge_breaks_even`).
* **No fall is faster than the pump** (`no_fall_faster_than_the_pump`).

Both are the one law's sentence, *nothing is ever less than nothing*, with two beliefs about the world added: cells leave only through the pump, and one
number crosses from one moment to the next. The data can refute either belief.

## What was known beforehand

* **The abstract.** Returns get slower near the edge, the trembling lasts longer, and strong light drives the fall. It also says that chance rules
  out foretelling the moment. Prediction 3 bets against that. So no prediction is made that the rate sinks: that would not be blind.
* **How it was done.** A helper read the methods and the correction and passed on nothing about results. From there: the thickness of the vessels, the
  pump, the light steps, the light at the first flush, the plan of the flushes, and that the authors took their rates from the first 18 to 20 hours
  after a flush. That choice hints at quick returns, which would break prediction 2. The helper held back how deep the flushes cut, how many there
  were, the numbers of the authors' own model, where readings are missing, and how the runs ended.
* **The file.** Its layout was looked at with every digit hidden. Then the judge's reader was tried on it and answered only yes or no: both
  columns found, one reading every five minutes, some missing, all above zero, at least two weeks long.
* Claude, who wrote this page, also has a vague memory of a picture in the paper, of a run of about a month with a steep end. It
  recalls no number.

## The predictions

Each has to hold in **both** vessels. [`cyano_test.py`](cyano_test.py) settles every word of them in its first lines.

| | Prediction | It fails if | Odds |
|---|---|---|---|
| 1 | **No fall is faster than the pump.** On no day without a flush does the reading lose more than the pump takes in a day. | on some day it loses more than 1.1 times that | 2 in 5 |
| 2 | **No return is faster than the pump.** At a flush, the jump in speed over the jump in level is at most the pump. | the middle value of the flushes before the fall is above the pump | 2 in 5 |
| 3 | **The fall, twelve days ahead.** Every evening the law of the two ends is fitted to what has been read so far, and to nothing else. The first time that it says "twelve days or fewer", two evenings running, it is right within three days. | it is off by more, or gives no alarm | 2 in 5 |
| 4 | **Any edge will do.** A law that knows nothing of light, pump or cells foretells the fall within three days when it says "seven days or fewer". It knows only that nothing comes from nothing, and that the number $d$ of an edge goes straight through zero (`edge_is_no_wall`). | the same | 1 in 3 |
| 5 | **One vessel foretells the other.** The four numbers of the cells are learnt in one vessel. From the other only one reading, after its first flush, is taken, with its pump, its light and the times of its flushes. Its fall comes within five days of the day foretold. Both ways round. | it is off by more, either way | 1 in 3 |
| 6 | **Two rulers of light agree.** For the meter, light gets weaker by so many factors of $e$. A cell has a ruler of its own: what it earns. One more number $g$ says how much faster light fades for a cell than for the meter. It is zero, within 0.3. | it is further from zero | 1 in 3 |

We expect two or three of the six to pass.

## What each outcome would tell

* **1 fails:** something takes cells, or their colour, besides the pump. The books do not balance with the pump alone.
* **2 fails:** more than one number crosses. Something besides the crowd itself comes back after a flush.
* **1 and 2 pass, 3 fails:** one number crosses and only the pump takes, but cells do not earn the way the law says.
* **3 fails, 4 passes:** the edge has the shape that all edges share, and our account of the light is wrong.
* **3 passes, 5 fails:** each vessel keeps the law, with cells of its own kind.
* **6 fails alone:** the meter and the cells do not read the same light. Water lets some colours through better than others.

**What would sink the account.** If 2 fails, a second number is at work, and then 3, 5 and 6 have nothing to stand on.

**What a pass would not show.** All of this is what ordinary biology would expect of a simple population. A pass cannot favour the programme over
it. It would say that a population can be read, and its fall foretold, with rulers that are all inside.

## What the judge is worth

[`cyano_madeup.py`](cyano_madeup.py) makes up vessels with the plan of the experiment and cells drawn at random. Share of the pairs that pass:

| Made-up water | Pairs | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Plain water | 40 | 100% | 100% | 95% | 58% | 98% | 85% |
| Plain water, a sensor twice as loud | 20 | 100% | 100% | 95% | 55% | 75% | 80% |
| Cells lose colour in strong light | 20 | 55% | 100% | 35% | 15% | 30% | 70% |
| Cells also die in strong light | 20 | 35% | 100% | 75% | 35% | 5% | 60% |
| Some cells sit on the walls and come back | 20 | 100% | 40% | 95% | 30% | 60% | 70% |

So if the account is right, the judge says so, and each way of being wrong leaves a mark of its own. Two weak points are known beforehand. A law that
knows nothing (prediction 4) tends to call one to three days early even in plain water. And water whose cells die can still pass
prediction 3. A further kind, cells that get used to strong light, is left out: such water hardly ever fell in the time given.

The odds above are far lower than the shares for plain water, because most of the doubt is whether the water is plain.

## How it goes on

This page and the judge are locked now, with their fingerprints in [`cyano_lock.txt`](cyano_lock.txt). Then the file is opened and the judge runs
once. If the file turns out to be laid out in another way than we think, only the part that reads it will be changed, and this page will say so.

---

# What came out

Everything above this line is as it was locked. The judge ran once, on 16 December 2026, half a minute after the lock. The file was laid
out as expected, so nothing was changed. This is all it said:

```
M1: 7 flushes found, the first at 1.55 days on the file's clock, usual drop 1.7%; fall nan days after the first light step that counts
M2: 4 flushes found, the first at 15.55 days on the file's clock, usual drop 1.9%; fall nan days after the first light step that counts
1  fastest fall over the pump: 1.01 (from day 26.0) and 0.51 (from day 12.0); at most 1.1: cannot be judged
2  middle return rate over the pump: 4.46 (5 flushes) and 1.91 (2 flushes); at most 1: FAIL
3  two ends, 12 days ahead: alarm on day nan, miss +nan and nan, miss +nan; within 3 days: cannot be judged
4  any edge, 7 days ahead: alarm on day 21.0, miss +nan and 12.0, miss +nan; within 3 days: cannot be judged
5  fall foretold from the other vessel, miss: +nan and +nan; within 5 days: cannot be judged
6  the cells' own ruler of light, g: -0.36 +- 0.29 and -0.44 +- 0.32; within 0.3 of zero: FAIL
   what the two-ends law leaves over on the whole run: 2.66% and 1.56%
```

**None of the six passed.** Two failed outright. The other four it could not judge. The record stops on day 28.9, when 56% and 69% of the
highest reading are left, and by our own rule a fall has to reach half. That would be a poor place to hide, so here is also what the words of the
page say.

| | Prediction | Odds | The judge | By the words of the page |
|---|---|---|---|---|
| 1 | No fall is faster than the pump | 2 in 5 | cannot be judged | **Fails.** On its last day M1 lost 1.45 times what the pump takes |
| 2 | No return is faster than the pump | 2 in 5 | fails | **Fails.** The middle returns were 4.5 and 1.9 pumps |
| 3 | The fall, twelve days ahead | 2 in 5 | cannot be judged | **Fails.** No alarm came in either vessel, not even on the last evening |
| 4 | Any edge will do | 1 in 3 | cannot be judged | **Open.** See below |
| 5 | One vessel foretells the other | 1 in 3 | cannot be judged | **Fails.** For M1 no fall was foretold at all |
| 6 | Two rulers of light agree | 1 in 3 | fails | **Fails.** But where the law does not hold, its number means nothing |

We had expected two or three to pass. The usual penalty for odds (Brier) is 0.14 for the five that fail. Zero is perfect, and a coin gets 0.25. Ours is
low only because we had given each of them less than even odds and then they failed, so it is no merit of the account. In the
yeast test it was 0.38.

**Two faults of the judge.** It asked for flushes of at least 1.5%. Three of M2's were a little shallower, so there it began two weeks late. And it
took a piece of the steep fall at the end for a flush, and so left the last day out of prediction 1. [`cyano_why.py`](cyano_why.py) puts both
right. The verdicts in the last column stay the same.

## Why they failed

The page had said what would sink the account: *if 2 fails, a second number is at work, and then 3, 5 and 6 have nothing to stand on.* That is
what happened. Three marks speak against one mixed crowd that the light simply counts and that only the pump takes away. The second is the
strongest, and it is the one that shows a second number. The first could also come from the water itself dimming the light, and the third
from a loss of cells besides the pump.

* **One flush, three rulers.** A tenth of the water went out. With it went 3 to 5% of the cells, say the authors in
  [their correction](https://ideas.repec.org/a/nat/nature/v484y2012i7394d10.1038_nature11029.html), because the water was not fully mixed. And the
  reading lost about 2%. If the reading were the crowd and nothing else, with no dimming by the water itself, the last two would agree.
* **The way back is too quick.** After a flush the reading came back at about 1 a day in both vessels. That is five to six pumps. No crowd that lives
  on the light it shares can do that **[Lean]** (`no_return_faster_than_the_pump`).
* **The fall is too quick.** In the last six hours the reading sank at about two pumps in both vessels. Cells that leave only through the pump cannot do
  that, even if none of them grows **[Lean]** (`no_fall_faster_than_the_pump`).

So besides the crowd something else moves, and it moves within a day. This record cannot say what it is. There are two candidates. One is *colour*. The
authors write in [the supplement](https://doi.org/10.1038/nature10723) that growth never dropped to zero. Then the cells left more slowly than
the pump while the reading fell twice as fast, so unless place explains it, each cell was losing colour. The same group later found that
[such cells adapt to strong light](https://doi.org/10.1111/oik.02006). The other candidate is *place*: where in the vessel the cells are, since the water was
not fully mixed.

This also says something about the paper. In the authors' own model a crowd never comes back faster than 0.11 a day. The readings came back about nine
times as fast. So what came back was not the crowd growing. The paper's main finding, that the way back fades near the edge, still stands for
the reading: near the edge it was gone. Whether it also stands for the crowd itself, this record cannot say.

**An outside picture had slipped in after all.** This page asks for inside rulers only, and then takes for granted that the water is one mixed thing which one
number can tell. Nobody inside had checked that. It could have been checked: a flush takes a known share of the water, so ask what share
of the reading goes with it.

## What is left standing

This part came after the verdict, so it claims no pass. The law of prediction 4 knows nothing of light, pump or cells. With the flushes put right, it gave
the alarm in M1 on day 22.4. That was 6.8 days ahead, and the day it named was 0.6 days early. In M2 the alarm came on day 26.4. That was
3.3 days ahead, and the day it named was right to 0.1 days. The falls themselves are drawn on beyond the end of the record, by 0.4 and 0.9 days. A
parabola through the last ten days saw nothing until the last evening in M1, and nothing at all in M2. In made-up plain water this law is
right in both vessels about six times in ten, so a good day may have helped.

![Two vessels. Above: how much of the highest reading is left. Below: the day of the fall that each law names, evening after evening. The law that knows only an edge closes in on it. The parabola names days that are far too late, and the law of the two ends names none.](../figures/law_water.png)

There is a reason why so little can be enough. A thing that was pushed has many ways back. Near an edge one of them gets slow. If all the
others stay quick, they are as good as over before the slow one has moved much. So far from an edge many numbers count, and near it only one **[Lean]**
(`near_an_edge_one_number_is_enough`). That is well known in the study of such edges. A number of this kind had also been read on such water
before us. [Grziwotz and others, 2023](https://doi.org/10.1126/sciadv.abq4558) follow the largest multiplier of a record as it nears 1, and they
tried it on cyanobacteria under dilution and light stress, among other records (found through PubMed).

> The law that told a story about the water failed on every count. The law that only followed the loop saw the fall coming, as far as this
> record can show.

## What to run next

* **Count the cells.** Read the light and count the cells side by side, through flushes and through a fall. *Then no return of the cells is faster than the pump,
  and no fall of the cells is either. What is faster is in the reading alone.* This loses if counted cells beat the pump.
* **Let the fall finish.** *A law that knows only the edge is asked every evening. When it first says "seven days or fewer", two evenings running, it is right
  within three days.* This loses as prediction 4 would have.

The same group has published [the data of a later experiment](https://doi.org/10.5061/dryad.8gr58). Its page names readings of the light and of the cyanobacteria, and spectra. We have not opened the file, so we do not know whether cells were counted in it.

To repeat all this with the file from DANS: `python cyano_test.py <file>`, then `python cyano_why.py <file>`.
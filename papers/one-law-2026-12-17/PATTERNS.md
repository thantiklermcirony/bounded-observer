# The same two rules in other fields

**Daniel John Murray** · The Bounded Observer · Working paper, 15 December 2026, corrected 17 December 2026

## In short

- Two rules of the closed kernel, *no negative chances* and *bounded*, are already in daily use under other names in many fields. One small program runs the same two checks on most of them.
- The second rule follows from the first, if the first is asked of any number of alike travellers at once. Sizes must then be whole numbers. This is machine-checked.
- We then used the size check on an open puzzle. Qubits on several quantum computers fail a basic test, and the published papers settle on no cause. **On one machine, IQM Garnet, a single ordinary fault predicts the large failures without being shown them** (link 0.96 over 11 qubits). **On another, IBM's Torino, the raw runs show a different one: a hidden switch.** It predicts, blind, how the failures change. `ONE_LOOP.md` shows that the qubit's own last answers help to set it. A blind test on two more IBM machines found no such switch there.

The qubit results are findings about machines. They are not evidence for the kernel over ordinary quantum theory, which says the same. Nothing here has been reviewed. **[Lean]** means machine-checked. `LEAPS.md` carries the same checks to eyes, minds, an AI and living systems.

## 1. The two checks

Every field below has something that goes round and comes back, and a number for each round trip.

| Check | In plain words |
| --- | --- |
| **Signed sum** | Take $k$ round trips. Add up the results of joining them in every possible way, with a minus sign for each swap. The sum is zero as soon as $k$ is larger than the record, so the last $k$ at which it is not always zero *is* the size |
| **Overlaps** | Compare every trip with every other. No combination may come out negative |

Nothing about the subject is told to the meter. If one trip can be undone, repeating that one trip is enough to read the size **[Lean]**.

## 2. One meter, many fields

| Field | What goes round | What the meter reads | Known there as |
| --- | --- | --- | --- |
| Number theory | Solutions of an equation, counted with 2, 4, 8 and more numbers | 0, 2, 4 and 6: twice the number of holes in the surface | Weil's theorem |
| Strings with memory | Rings of beads with no two blacks touching | 2 states of memory | Transfer matrix |
| Graph colouring | Ways to colour | 3 and 4. A box of 2½ colours fails | Reflection positivity |
| Quark mixing | Loops between kinds of quark | 3 families, and a direction | CP violation |
| Neutrinos | Decay of the Z particle | 2.9963 ± 0.0074. The signed sum for four is −0.0009 ± 0.0018 | Number of families |
| Quark colour | Jets in colliders | 2.89 ± 0.21 | Colour factor |
| Crystals | X-ray spots | Number of atoms (made-up crystal) | Karle–Hauptman determinants |
| Radio images | Triangles of telescopes | Not run here. Direction needs three | Closure phase |
| Thin-sheet particles | Particles swapped on a thin sheet | About 1.6, not a whole number | Fibonacci anyons |
| Quantum computers | A table of 5 preparations and 5 readings | Should stop at 4. Some qubits do not | Dimension witness |

Change one count in the number theory row by 1 and both checks fail.

**Direction needs three [Lean].** Ask two questions in turn. If each has two answers, a loop through four answers has the same value both ways round, so it shows no direction. With three answers each, a direction can appear. This is why a difference between matter and antimatter in quark mixing needs a third family, which Kobayashi and Maskawa argued in 1973 before any of its quarks was found. Radio telescopes need triangles for a similar reason: with two dishes the only loop is out and back, and it shows no direction.

**Sizes can force a direction.** Put only the *sizes* of the quark mixing numbers into the meter. The three loops that must close cannot do so without a turn, by 7 standard errors. Their corners come out at 23.9 ± 1.5 and 72.0 ± 6.6 degrees. Experiments that measure direction separately give 22.6 ± 0.4 and 65.7 ± 3.0.

**A sum that will not vanish means something was not counted.** Silicon has an X-ray spot that would be missing if its atoms were round. It is there mainly because of the electrons in the bonds between them. Two sums are open today. The first row of the quark mixing numbers adds up to 0.9984 ± 0.0007 and not 1, which may still be chance. The other is section 4.

## 3. Two rules are enough [Lean]

The kernel had a separate rule, rule 3, saying that each record is bounded. It is not needed.

> Keep rule 1, *no starting point*: a loop has the same value wherever it is entered. Ask rule 2, *no negative chances*, of any number of travellers at once, who may finish in one another's places. Then every size is a whole number, the signed sums vanish above it, and the links are complex matrices. The converse also holds.

*Why.* Let $k$ travellers stay put, with a minus sign for each swap. Rule 2 says that $n(n-1)(n-2)\cdots(n-k+1)$ is never negative, where $n$ is the value of staying put. For every $k$ at once, that forces $n$ to be a whole number. At $k=n+1$ the product is zero, and then nothing else of that size can differ from zero.

*The price.* The travellers must be alike, separate loops must multiply, and swapping twice must be the same as not swapping. The last is so wherever two can pass each other freely. On a thin sheet it can fail, and there sizes such as 1.618 are allowed.

The theorem is `two_rules_iff_quantum`. The method is known from particle statistics, group theory and graph theory. Rule 1 has since turned out to follow as well, if the travellers may also start at different places (`one_law_everywhere`; `THE_ONE_LAW.md`, section 2).

## 4. A published puzzle, predicted blind

### The puzzle

A qubit has two levels, so it has only four independent readings. A table of five preparations against five readings must then have determinant $W=0$. Rybotycki, Białecki, Batle, Tworzydło and Bednorz ran this test on machines from IBM, IQM and IonQ. Many qubits failed by more than ten standard errors. Their papers find no simple explanation and mention ideas as far as extra worlds. They call a leak to a third level negligible on IBM's machines and an unlikely cause on IQM's. They made all their data public, which is what made this possible.

### What a failure means [Lean]

Suppose a hidden record changes from run to run, with the same odds for every entry of the table. If only the preparation knows it, $W$ is still zero. If only the reading knows it, $W$ is still zero. So, if the qubit has only its two levels, **a failed test cannot come from what only one half of the run knows. It can come from something that both halves share** (`secret_of_preparations`, `secret_of_readings`, `shared_secret_shows`).

### The simplest candidate

Each pulse leaves a little of itself in the next. The first half of the run then leaks into the second.

The authors named this in 2023 as a possible cause, called it highly unlikely, and suggested gaps between pulses. We have not found a report that anyone tried. IQM's own engineers have measured such a tail on a system of theirs: 2.8%, fading in 8 billionths of a second. They remove it by shaping the pulses.

### The blind test

We fitted one model to each Garnet qubit: four equal pulses, each with the same slip and the same tail, and two settings for the read-out. **The failure number $W$ was removed from the data first.** Then we asked the model for $W$.

| Qubit | $W$ measured | $W$ predicted blind | Tail left in the next pulse |
| ---: | ---: | ---: | ---: |
| 1 | −29 ± 11 | −1 | 0.9% |
| 3 | **−247 ± 10** | **−239** | 3.3% |
| 5 | **246 ± 11** | **261** | 4.7% |
| 7 | −63 ± 11 | 62 | 2.8% |
| 9 | −40 ± 11 | 5 | 1.6% |
| 11 | −75 ± 9 | −23 | 1.1% |
| 13 | −4 ± 11 | −12 | 0.5% |
| 15 | **169 ± 10** | **204** | 2.5% |
| 17 | −30 ± 11 | −43 | 0.7% |
| 18 | −47 ± 11 | −35 | 2.1% |
| 20 | **−172 ± 11** | **−180** | 2.1% |

Units are 0.00001. All four large failures come out, with the right signs, two up and two down. Shuffling the qubits does as well about once in 10,000 tries.

**Jobs it never saw.** The raw runs allow a harder test. We learned the tail from half of the 12 jobs, with $W$ hidden, and predicted $W$ in the other half. The link is 0.96 and 0.95 for odd against even jobs, and 0.94 for the first six against the last six.

**Controls.** On the authors' own simulated machine, which has no memory, the method finds no tail and predicts zero. On made-up data whose pulses differ but have no memory, its guesses have nothing to do with the result.

### Why it looked impossible

The paper argues that a gate error of $10^{-4}$ could only give a failure of about $10^{-8}$, its square. But a quoted gate error is *already* the square of the slip that causes it. For this test we find:

- a tail gives $|W|$ up to about $0.2\sqrt{\text{gate error}}$,
- a random slip shared by the whole run gives $W$ of about $-1.5\times$ gate error.

So a gate error of 0.00026 is enough for $W=-0.0035$, more than the largest failure on Garnet. All 11 tails fit inside the gate errors quoted for the same qubits.

### IBM's Torino: a hidden switch

Fitted to Torino, the tail fails. So we went back to the raw runs: 40 jobs from September 2025, with two million runs in each.

**The failure grows when contrast falls.** Contrast is how clearly the two answers are told apart. It comes and goes between jobs, and $W$ follows it. The link is 0.87, 0.66, 0.59, 0.28 and 0.89 on the five qubits that fail badly. Sliding one list along the other never does as well on four of them.

**The change has one shape.** Between the 13 quietest and the 13 loudest jobs, the table changes in the same way on all five (likeness 0.95 to 0.99). The five steady qubits show nothing like it ($-0.25$ to $0.18$).

**One cause has that shape.** In an extra 1% to 5% of runs, the qubit's frequency is off by about 2 to 5 MHz, from the first pulse to the last.

**It predicts the failure blind.** As before, the failure number was hidden from the fit. Then we asked for its change from quiet to loud jobs:

| Qubit | Change in $W$, measured | Predicted blind by the switch | By lost contrast alone |
| ---: | ---: | ---: | ---: |
| 12 | **−202 ± 10** | **−246** | 12 |
| 23 | **−117 ± 10** | **−123** | 61 |
| 42 | **−44 ± 7** | **−50** | 20 |
| 122 | **−21 ± 8** | **−25** | 37 |
| 124 | **−148 ± 7** | **−156** | 49 |

Units are 0.00001, and the link is 0.99. Five other causes do not fit: a shift in only the first half or only the second, a shift that fades, one that goes either way, and a fast loss of energy.

**One pair goes wrong together.** Of 45 pairs, one goes wrong in the same runs: 122 and 124, by 21 standard errors. The next strongest pair reaches 2. A record that two observers share should sit where both can reach. IBM's wiring map shows that this is also the only pair with a common neighbour, qubit 123, which the test did not read. By luck that is one chance in 45. An older two-qubit test by the same group points to the same spot. It tried 28 groups of three qubits on Torino and two failed, one of them 131–122–123. Something else near both qubits, such as a shared line, is not ruled out.

*Corrected:* an earlier version said that these two share the switch. What they share is a small extra event, in at least 1 run in 770. Each has a switch of its own, which is on in 6% to 7% of runs.

**What sets it.** In part, the qubit's own last answers. After three 1s the switch is on about two to four times as often as after three 0s. By our estimate the last three runs write 30% to 67% of the failure. The evidence is in `ONE_LOOP.md`, section 3.

**It was there before.** In IBM's own check seven months earlier, the five failing qubits had read-out errors of 10% to 15%, among the 18 worst of 133. The five steady ones had 2.3% or less. This does not carry over to other machines. On Brisbane, qubit 114 had lost as much contrast, and it passes.

**What is not known.** The physical cause. A neighbour left excited would fit, and so would a defect beside the qubit. A study from October 2026 traces spells of minutes to hours in such qubits to one or a few defects. Also, the switch explains how the failure *changes*. It does not explain all of what remains in the quietest jobs, so there is at least one more cause. IBM retired Torino in April 2026, so the machine itself can no longer be asked.

The benchmark behind a quoted gate error would file such runs under read-out mistakes. That would explain why the quoted numbers show nothing.

**The other IBM machines.** We wrote down seven predictions and then opened the raw runs of 27 qubits on Pittsburgh and Brisbane. None has Torino's switch (`ONE_LOOP.md`, section 3). What fails on Pittsburgh is steady, about the same in every job, and its cause is open. Garnet's tail is a lead there: it points the right way on all ten qubits (link 0.83), but the link drops to 0.39 in a freer version, so it is not an answer. On Brisbane, where little fails, the links are 0.66 and 0.41.

### The experiment that would settle it

**Put a short rest between the pulses.** The two causes then part ways.

| Cause | What a rest of half a pulse, 16 billionths of a second, does to the failure |
| --- | --- |
| A tail, as on Garnet | Shrinks it about eight times, if the tail fades as fast as IQM measured |
| A shift for the whole run, as on Torino | Grows it, by 1.1 to 1.8 times |

A long rest does not separate them, because the shift then swings round. Reading the silent neighbours in the same run would show where a shared fault lives. IBM's free plan is enough for a first try.

Something close to this has already been done by accident. In a two-qubit version, the same group ran each circuit with gates as late as possible and as early as possible. By our reading, the second adds a rest after one qubit is prepared.

| Machine and qubits | No rest | Rest |
| --- | ---: | ---: |
| Brisbane 11–13 | 24.5 ± 0.6 | 5.5 ± 0.5 |
| Torino 129–115 | −4.0 ± 0.4 | −1.5 ± 0.2 |
| Torino 131–123 | −4.6 ± 0.7 | −2.2 ± 0.3 |
| Fez 28–30 | 4.9 ± 0.9 | 1.2 ± 0.9 |
| Fez 148–150 | 6.3 ± 1.0 | 2.4 ± 1.0 |
| Sherbrooke 108–126 | 18.3 ± 1.1 | 21.2 ± 1.2 |
| Fez 144–146 | −4.9 ± 0.9 | 4.8 ± 0.9 |

Units are 0.000001. In five of seven the failure shrank by more than half. One did not change and one changed sign. That favours something that fades, at least in most cases. The paper does not say how long the rest was, so a shift is not ruled out there.

`ONE_LOOP.md`, section 8, adds two tests that need no change to the pulses: choose what runs before, and double the wait between runs.

### What could be wrong

- The tail is not the whole story. With it, entries of the table are still missed by about 0.003, five times the counting noise. Other small faults are present.
- The smaller failures on qubits 7, 9 and 11 are not predicted. On 7 the model even gives the wrong sign, and on 11 it gives less than a third of the failure.
- We tried other models before this one, the simplest. Two natural variations of it give the same link of 0.96.
- These tables alone cannot rule out another fault that leaves the same pattern. The rest between pulses can.
- On Torino we tried several causes before the one that fits, and the quiet and loud jobs were chosen by the data. The steady qubits and the other 44 pairs are the control.
- It is two machines and one published data set, and nobody else has checked it.

## 5. The rescue window

The programme has a formula for the time left for rescue once an edge is crossed, from three return rates. We looked for public measurements of both, and at first found none. Then we tried [public data](https://doi.org/10.5061/dryad.p2481134) on living yeast at the edge of collapse, from [a study published in 2012](https://doi.org/10.1126/science.1219805), with predictions and judge locked beforehand. Of our eight predictions four failed and two passed. Two could not be tested, the formula among them, because the experiment stops at the edge (`patterns/YEAST.md`). Then we tried [public data](https://doi.org/10.17026/dans-ztg-93aw) on cyanobacteria under ever stronger light, from [another study published in 2012](https://doi.org/10.1038/nature10723). None of our six locked predictions passed. The record stops as the fall begins, and the light through the water turned out not to be the crowd in it (`patterns/CYANO.md`). So the rescue-window formula still waits for a locked test on anything alive. An earlier look back of ours at the same yeast data, in November 2026, was mixed: the shape held, the timing did not (`patterns/YEAST.md`, last note). Two things help:

- The law underneath it, that a narrow place which has just opened takes a time proportional to one over the square root of the gap, has been confirmed in an electronic circuit.
- Climate scientists use the same kind of window under the name *overshoot*: how long a threshold can be crossed before return is impossible. How far and for how long was shown by Ritchie, Karabacak and Sieber in 2019. For equal states before and after, our formula is the border found by Enache and others in 2025.

A bench circuit could test the full formula before any cell does.

We also tried it in 40 made-up systems of two to six parts. The typical miss was 5% to 12%, the true window was usually shorter than the formula says, and a few were off by half. Near an edge, read it as an upper estimate.

The formula is also simpler than it looks. It reads the time left as a sum of two angles, whose tangents are two return rates in units of the third. When angles add, their tangents add by the minus sign. That is the law of the turn **[Lean]** (`WHAT_A_LOOP_LEAVES.md`, section 3).

## 6. What is old, and what may be ours

**Old.** Each pattern in section 2. The method behind section 3 (`THE_ONE_LAW.md`, section 17, names its sources). That a test of this kind needs two halves with no secret in common (Bowles, Quintino and Brunner, 2014). That pulses can leave tails, and the idea of a rest between them. Defects beside a qubit that keep a memory of its use (Gosling and others, 2026). How to read from counts what the past does (`ONE_LOOP.md`, section 7, names the sources).

**What may be ours.** We have not found these two stated. One is the two-rule theorem for a web of observers. A relative of it, about counts and not traces, is by Lovász and Schrijver (2009). The other is that on five qubits of IBM's Torino the last runs account for an estimated 30% to 67% of the failure, with the same slip from two roads (`ONE_LOOP.md`, section 3). Our search was limited, and for the theorem it was not finished. The tail on Garnet, the switch on Torino and the estimate of what gate errors can do to this test are worked out here from public data.

**Not claimed.** That any of this shows the kernel is true of nature. Nor anything about the Riemann hypothesis itself. The meter covers only the case of curves, which Weil proved, and it takes his link between counts and roots as given.

## 7. Check it yourself

From the folder `patterns/`, run `python meter.py` for section 2, and `python qubit_tail.py` and `python torino_switch.py` for section 4. They need numpy and scipy. The Lean proofs are in `formal/InsideKernel/Patterns.lean`.

| In this paper | Theorem |
| --- | --- |
| Two rules are enough | `two_rules_iff_quantum` |
| Repeating one trip reads the size | `meter_reads_size` |
| The 5 × 5 test | `overlap_table_zero` |
| What a failure means | `secret_of_preparations`, `secret_of_readings`, `shared_secret_shows`, `secret_size` |
| Direction needs three | `two_answers_no_direction`, `three_answers_direction` |
| Rule 2 and the roots of a curve | `curve_iff` |

## Sources

**The puzzle.** [Cross-platform test, Scientific Reports, s41598-025-27248-7](https://www.nature.com/articles/s41598-025-27248-7), [also arXiv 2404.06792](https://arxiv.org/abs/2404.06792), and its [data, Zenodo 17223687](https://zenodo.org/records/17223687) (CC BY 4.0). [An earlier test by the same group, arXiv 2301.03296](https://arxiv.org/abs/2301.03296). [Two-qubit version, arXiv 2412.03197](https://arxiv.org/abs/2412.03197). [IQM's measured tail, arXiv 2402.17757](https://arxiv.org/abs/2402.17757). [IBM's wiring map and read-out errors for Torino, snapshot of February 2025](https://github.com/Qiskit/qiskit-ibm-runtime/tree/main/qiskit_ibm_runtime/fake_provider/backends/torino). [Spells caused by one or a few defects, arXiv 2610.34485](https://arxiv.org/abs/2610.34485). [Defects charged by use that keep a memory, Gosling and others 2026](https://arxiv.org/abs/2603.11889). [Two halves with no secret in common, Bowles, Quintino and Brunner 2014](https://arxiv.org/abs/1311.1525). [Torino's retirement](https://quantum.cloud.ibm.com/docs/en/guides/retired-qpus).

**Fields.** [Quark mixing, Particle Data Group 2025, review 12](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf). [Colour factors, Particle Data Group 2025, review 9](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf). [Neutrino count, arXiv 1912.02067](https://arxiv.org/abs/1912.02067). [Weil's criterion, Wikipedia](https://en.wikipedia.org/wiki/Weil%27s_criterion). [Graphs, arXiv math/0404468](https://arxiv.org/abs/math/0404468). [Counts and not traces, Lovász and Schrijver 2009](https://doi.org/10.37236/80). [Fibonacci anyons, arXiv 2404.00091](https://arxiv.org/abs/2404.00091). [Closure in radio images, arXiv 2108.11400](https://arxiv.org/abs/2108.11400). [Crystal phases, International Tables for Crystallography B, 2.2](https://it.iucr.org/Ba/ch2o2v0001). [The silicon spot, IUCr journal S, March 2019](https://journals.iucr.org/s/issues/2019/03/00/yi5064/).

**The rescue window.** [Circuit experiment, Trickey and Virgin, Physics Letters A 248, 185 (1998)](https://scholars.duke.edu/publication/680678). [Climate overshoot, Ritchie and others, Nature 592, 517 (2021)](https://www.nature.com/articles/s41586-021-03263-2). [Crossing an edge for a while, Ritchie, Karabacak and Sieber, Proc. R. Soc. A 475, 20180504 (2019)](https://doi.org/10.1098/rspa.2018.0504). [The border for equal states, Enache and others, Chaos 35, 013157 (2025)](https://doi.org/10.1063/5.0197940).

Prepared with assistance from Claude and other AI systems. The author is responsible for final review.

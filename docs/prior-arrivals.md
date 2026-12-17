# Who got there first

A framework that claims several fields are one structure owes each field a plain account of what
that field already knew. This page keeps that account. It is not a literature review. It lists,
for each part of the programme, the earlier work that reached the same place, what it showed, and
what is left that this programme can call its own.

**How to read the last column.** "Full text" means the methods and results were read, either in
the paper itself or in a tool's summary of its full text; exact numbers quoted from those should
still be checked against the paper before reuse. "Not read in full" means only the abstract or the
catalogue record was read, and nothing on this page leans on more than the title's claim. Every
link is a DOI that was checked to resolve to the paper named.

## The composition law

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| Hölder 1901; Aczél 1949 and his 1966 book *Lectures on Functional Equations and Their Applications* (not read in full) | A continuous, associative, cancellative operation on an interval is addition in some coordinate. The frozen capstone cites these, and Luce and Marley 1969, Ling 1965 and Fodor, Yager and Rybalov 1997 for the same structure in measurement theory and fuzzy aggregation | Not read in full; cited as in the capstone |
| Einstein 1905 | The composition (u + v) / (1 + uv) for velocities | Classical; not re-read |

**Not ours:** the representation theorem, and the laws themselves.
**Ours, as far as we know:** a machine-checked proof of the group case from the four conditions,
with commutativity and the unreachable ends as conclusions
([`formal/BoundedObserver/`](../formal/BoundedObserver/README.md)). We found no earlier
machine-checked proof and did not search for one exhaustively.

## Slowing down before a tipping point

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| [Wissel 1984](https://doi.org/10.1007/bf00384470) (not read in full) | The return time to equilibrium grows without bound as a threshold is approached | Not read in full |
| [Scheffer and colleagues 2009](https://doi.org/10.1038/nature08227) (not read in full) | Slowing down as a general early-warning signal for critical transitions | Not read in full |
| [Kuehn 2011](https://doi.org/10.1016/j.physd.2011.02.012) (not read in full) | A mathematical framework for critical transitions in fast-slow systems | Not read in full |
| [Veraart and colleagues 2012](https://doi.org/10.1038/nature10723) (online 2011; an erratum is registered) (not read in full) | Recovery rate reflects distance to a tipping point in a living system | Not read in full |
| [Dai and colleagues 2012](https://doi.org/10.1126/science.1219805) (not read in full) | Loss of resilience before population collapse in yeast | Not read in full; its data were used in the look-back recorded in [the record](the-record.md) |
| [Ghadami, Gourgou and Epureanu 2018](https://doi.org/10.1038/s41598-018-27573-0) (not read in full) | Rate of recovery from perturbations used to forecast future stability | Not read in full |
| [Meisel and colleagues 2015](https://doi.org/10.1371/journal.pcbi.1004097) (not read in full) | Critical slowing down at the transition to spiking in neurons | Not read in full |
| [Li and colleagues 2025](https://doi.org/10.1038/s41593-025-02091-1) (not read in full) | Falling asleep follows a predictable bifurcation | Not read in full |

**Not ours:** that return rate falls toward an edge, in ecology, climate, cells, neurons or sleep.

## Coming back from past the edge

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| [Ritchie, Karabacak and Sieber 2019](https://doi.org/10.1098/rspa.2018.0504) | A system that crosses a fold and turns around can avoid tipping. For a shallow, slowly traversed crossing the limit is an inverse-square law between how far and how long, with the constant fixed by the decay rate measured before the fold. They also compute the probability of tipping under noise. Applied to a conceptual monsoon model | Full text |
| [Enache, Kozak, Wunderling and Vollmer 2025](https://doi.org/10.1063/5.0197940) ([preprint](https://doi.org/10.48550/arXiv.2401.07712)) | The exact border between safe and unsafe pushes in the fold normal form for a square push, and bounds for other shapes. The parameter returns to its starting value. No noise. Analysis and simulation only | Full text, from the preprint |
| [Sinet and colleagues 2026](https://doi.org/10.48550/arXiv.2602.19696) (not read in full) | A safe-overshoot criterion for coupled tipping systems | Not read in full |

**Not ours:** the rescue window, the trade between depth and duration, the exact border for equal
states before and after, and the first treatment of noise.
**Ours, as far as we know:** the border written in three measured return rates with nothing else
to supply; the case where the state before the push, the rescue state and the mobilities differ;
the machine check; and the claim that a living cell is in this regime. The equal-state case of the
manuscript's formula is Enache and colleagues' border, which the manuscript should cite if it does
not.
**Not found:** a laboratory test of the border in any system. The optical-bistability literature
of the 1980s, where one might exist, was not searched.

## Tipping in human movement

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| [Haken, Kelso and Bunz 1985](https://doi.org/10.1007/bf00336922) (not read in full) | A model of the switch from anti-phase to in-phase hand movement as tempo rises | Not read in full |
| [Schöner, Haken and Kelso 1986](https://doi.org/10.1007/bf00336995) (not read in full) | The same model with noise | Not read in full |
| [Scholz, Kelso and Schöner 1987](https://doi.org/10.1016/0375-9601%2887%2990038-7) (not read in full) | Relaxation time lengthens before the switch | Not read in full |
| [Kelso, Scholz and Schöner 1988](https://doi.org/10.1016/0375-9601%2888%2990537-3) (not read in full) | Switching times follow from the same dynamics | Not read in full |
| [Kelso 2010](https://doi.org/10.3389/fnhum.2010.00023) (not read in full) | A review of instabilities and phase transitions in human brain and behaviour | Not read in full |
| [Anglada-Tort, Harrison and Jacoby 2022](https://doi.org/10.3758/s13428-021-01722-2) (not read in full) | A method for timing taps accurately through a laptop microphone in online experiments | Not read in full |

**Not ours:** that human coordination has a measurable tipping point with slowing down before it.
**Proposed here:** to push a person past that point for a set time and bring them back, and to
compare survival of the pattern with a forecast locked beforehand. The first design for it failed
its simulated instrument check ([docs/next-experiment-tapping.md](next-experiment-tapping.md)). We
found no such experiment and have not searched the motor-control literature exhaustively.

## What a record settles

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| [Manski 2003](https://doi.org/10.1007/b97478) (not read in full) | Partial identification: what data do and do not determine, and reasoning with the set of states they leave open | Not read in full |

**Not ours:** the fibre criterion as logic. **Bet here:** that it helps a bounded observer choose
what to look at next. One test of that failed.

## The cost of certainty

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| [Landauer 1961](https://doi.org/10.1147/rd.53.0183) (not read in full) | Erasing information has a minimum heat cost | Not read in full |
| [Masanes and Oppenheim 2017](https://doi.org/10.1038/ncomms14538) (not read in full) | A derivation and quantification of the third law of thermodynamics: a system cannot be cooled to absolute zero in finite time | Not read in full |

**Not ours:** that perfect erasure or perfect cooling is out of finite reach. This is why "a
finite path to zero error" was removed from the front page as a test of this programme.

## The One Law, and gravity from inside

The [One Law release](../papers/one-law-2026-12-17/README.md) keeps a fuller table, in the order of its paper, in section 17 of [the paper](../papers/one-law-2026-12-17/THE_ONE_LAW.md). Here are the arrivals that come nearest. *In part* means that the parts which matter here were read word for word, and the rest, if at all, in a summary.

| Earlier work | What it established | Read |
| :--- | :--- | :--- |
| [Doplicher, Haag and Roberts 1971](https://doi.org/10.1007/BF01877742) (not read in full) | Alike particles force whole numbers | Not read; known through later papers |
| [Freedman, Lovász and Schrijver 2004](https://arxiv.org/abs/math/0404468) | When a count on graphs comes from a finite model: no mixture weighs less than nothing, and a bound on size | In part |
| Procesi 1976; Taylor 1991 (not read in full) | If the start of a loop is free and the signed sum vanishes, the count is a trace | Not read; known through later papers |
| [Buchstaber and Rees 2002](https://arxiv.org/abs/math/0109122) (not read in full) | Frobenius's signed sums pick out the sums of *n* ring homomorphisms | Not read in full |
| Doplicher and Roberts 1989 (not read in full) | Positive symmetric tensor categories with duals are the representations of a compact group. With a free start this may give the theorem of the One Law by another road. We have not worked it out | Not read; known through later papers |
| [Szegedy 2005](https://arxiv.org/abs/math/0505035) | A count on graphs comes from a finite model exactly if it multiplies and no mixture weighs less than nothing. The nearest relative in form | In part |
| [Schrijver 2015](https://arxiv.org/abs/1501.04945) | That a vanishing signed sum is enough to make a trace, for drawings made of loops | In part |
| [Dudko and Nessonov 2009](https://arxiv.org/abs/0903.4987) | The accounts of crowds whose ways can all be undone | In part |
| [Regts, Schrijver and Sevenster 2015](https://arxiv.org/abs/1503.01882) (not read in full) | The same kind of statement for knots drawn with virtual crossings | Not read in full |
| [Im, Khovanov and Ostrik 2023](https://arxiv.org/abs/2303.02696) | Traces from vanishing signed sums, for webs of at most countably many places | In part |
| [Colafranceschi, Dong, Marolf and Wang 2023](https://arxiv.org/abs/2310.02189) | The same argument for whole numbers, for many copies of a surface | In part |
| [Chiribella, D'Ariano and Perinotti 2009](https://arxiv.org/abs/0908.1583) | Quantum theory from principles, one of which says that every mixed record is one side of a pure one | In part |
| Borchers 1961; Araki 1963; [Strohmaier and Witten 2023](https://arxiv.org/abs/2303.16380) (not read in full) | In quantum fields, what can be asked near one's own line gives what can be asked in a larger region round it | Not read in full |
| [Arrighi, Nesme and Werner 2007](https://arxiv.org/abs/0711.3975) (not read in full) | Evolutions on graphs in which only neighbours reach a place in one tick are built from happenings at places | Not read in full |
| [Jacobson 1995](https://arxiv.org/abs/gr-qc/9504004) | Einstein's equation from heat balance at every small edge | Full text |
| [Jacobson 2015](https://arxiv.org/abs/1505.04753) | Small empty balls are as unsure as they can be exactly where Einstein's equation holds | In part, the argument in full |
| [Buchholz, Florig and Summers 1999](https://arxiv.org/abs/hep-th/9905178); [Kuckert 2002](https://arxiv.org/abs/hep-th/0107236) | If what is empty gives nothing to anyone who moves steadily, steps turn one way only and an edge is warm | Full text; in part |
| [Davidson 1995](https://arxiv.org/abs/funct-an/9505002); [Longo and Witten 2010](https://arxiv.org/abs/1004.0616) | Steps that turn one way, steps that lead inward and the pace 2π of the clock: any two give the third | In part |
| [Basa 2026](https://github.com/borab96/Formal.ModularReconstruction/blob/main/formal/HalfSidedModularReconstruction/StandardSubspace/Borchers.lean); [Davis 2026](https://github.com/hilbert6/hilbert6/blob/main/Hilbert6/AQFT/Borchers.lean) | A machine check that inward steps force the pace 2π | Full file; in part |
| [Brodsky and Pippenger 1999](https://arxiv.org/abs/quant-ph/9903014) | A machine whose steps can all be undone cannot find out whether something ever happened | In part |
| [Grziwotz and colleagues 2023](https://doi.org/10.1126/sciadv.abq4558) | One number that tells from data alone how a rest is about to end, tried on cyanobacteria among other records | Not read in full |

**Not ours:** whole numbers from alike travellers, the twist of a part and its clock, the rest of a part, the road to
Einstein's equation, and the pace 2π.
**Not found stated, in what we could search:** that the one condition *no crowd below zero* holds exactly for what finite
quantum records leave, with the missing start coming out and not going in; the two-way statement about Einstein's equation on a
grid of places, checked by machine; and ten smaller things, listed in section 17 of [the paper](../papers/one-law-2026-12-17/THE_ONE_LAW.md). Some planned
searches could not be run. *Not found* does not mean *not there*. [Two short notes for experts](../papers/for-experts-2026-12-17/README.md) say in standard terms how near the known results come.

## Leads not yet read

Listed so that nobody mistakes them for ours. Each DOI resolves to the paper named. None has been
read for this page, and the programme says nothing about any of them until one has.

- Laws of accumulated dose and time to failure: [ten Berge, Zwart and Appelman 1986](https://doi.org/10.1016/0304-3894%2886%2985003-8) (not read in full), [Voight 1988](https://doi.org/10.1038/332125a0) (not read in full), [Sornette 2002](https://doi.org/10.1073/pnas.022581999) (not read in full).
- Escape over a barrier under noise: [Kramers 1940](https://doi.org/10.1016/s0031-8914%2840%2990098-2) (not read in full).
- Passage through a bottleneck: [Pomeau and Manneville 1980](https://doi.org/10.1007/bf01197757) (not read in full), [Adler 1946](https://doi.org/10.1109/jrproc.1946.229930) (not read in full), [Ermentrout 1996](https://doi.org/10.1162/neco.1996.8.5.979) (not read in full).
- Accumulating evidence to a bound: [Wald 1945](https://doi.org/10.1214/aoms/1177731118) (not read in full), [Palmer, Huk and Shadlen 2005](https://doi.org/10.1167/5.5.1) (not read in full).
- Slowing down in a climate record and in human ageing: [Ditlevsen and Ditlevsen 2023](https://doi.org/10.1038/s41467-023-39810-w) (a correction is registered) (not read in full), [Pyrkov and colleagues 2021](https://doi.org/10.1038/s41467-021-23014-1) (not read in full).

Last checked 15 December 2026. The section on the One Law was added on 17 December 2026.

# The second run: rules, written before it

18 December 2026. The first run **failed** by its own rule: 16 of 18 right, which was enough, but one empty network was called round, which was not allowed. The reason, found afterwards: an empty network hardly differs in what it says, and a cone can be laid through almost nothing.

`catcher.py` and `worlds.py` stay as they were. The judge (`run2.py`) now calls a network round only if

1. every way to differ in the room is really used (its spread is above 0.04),
2. all notes lie on one cone, to within 0.12, with one plus and the others minus,
3. every sign keeps that cone, to within 0.20 (it was 0.15; with twice as many pasts).

These numbers were chosen on the networks of the first run and on 210 empty ones. So only new networks count.

**Who is judged:** 20 new trained networks (five of each of the four kinds of world, seeds 800 and up) and 300 new empty ones (seeds 10000 and up).

**Passed if** at least 18 of the 20 are right, and at most 3 of the 300 empty ones are called round. *Undecided* and *too little kept* count as wrong for a trained network.

**Forecast:** passed, 7 in 10. The random worlds are the risk again.

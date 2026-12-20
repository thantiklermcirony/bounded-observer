# The catcher: rules, written before the run

18 December 2026. Written after practice on four trained networks (seeds 100 and 101) and on perfect guessers (seeds 300 to 311), and before any network below was trained.

## The question

An AI that only guesses what comes next has to keep some note of the past. What shape is that note? A list of places with odds on them, or the round room of a quantum bit? Can one tell from outside, without being told what the AI was trained on?

## Who is judged

Eighteen networks of one kind (a GRU with 48 units, 9,000 steps of training). Each hears signs from one world and guesses the next sign.

| How many | World | Right answer |
| --- | --- | --- |
| 4 | A quantum bit that is turned, or asked one soft question (as in practice) | Round |
| 3 | A quantum bit with three steps drawn at random. Not seen in practice | Round |
| 4 | Four places in a ring, moved on, or asked one soft question (as in practice) | Not round |
| 3 | Four places with steps drawn at random. Not seen in practice | Not round |
| 4 | None: networks that learned nothing | Not round |

A world is drawn again if its faintest way to differ is below 0.05 for a perfect guesser, since no network could be blamed for missing it. Seeds 500 and up.

## The judge

`catcher.py` as locked. It lets the network speak, lets it hear, and reads its odds. It sees no inside, no world and no label. For a room of 3, 4 and 5 it finds the one cone nearest to all notes, and measures how far the worst sign bends that cone. The least of the three numbers is `k`.

- `k` below 0.15: **round**
- `k` above 0.30: **not round**
- between: **undecided**, which counts as wrong

## What counts as passed

At least 16 of 18 right, and no untrained network called round.

## Forecast

Passed: 3 in 4. The random worlds are the risk: their steps may be too faint to learn well.

## What it cannot show, however it ends

- Not that the network is a quantum thing. It is a plain program that keeps numbers.
- Not that nature obeys the law. The worlds were made by us.
- Not that an AI finds this by itself where nothing in its data asks for it.
- A quantum bit that loses something at each step would be missed: the cone is then bent as well.

## Who was there first

That networks trained on such signs keep quantum-shaped notes was shown by Riechers, Elliott and Shai (arXiv 2507.07432, 2025), with a reading that has to be told the true notes. Reading the shape of a room from a table of odds alone is theory-agnostic tomography (Mazurek and others, arXiv 1710.05948, 2017). That the steps of a quantum bit keep the cone with one plus and three minuses is textbook mathematics. We have not found the three put together to judge a network blind. We may have missed it.

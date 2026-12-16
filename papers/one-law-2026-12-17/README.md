# The One Law

Daniel John Murray · ORCID [0009-0005-1794-5945](https://orcid.org/0009-0005-1794-5945) · The Bounded Observer · Release of 17 December 2026

> **Nothing is ever less than nothing, however many alike travellers go.**

This folder holds a candidate theory of everything, in form, told from inside. *In form* means that it says what a world must be like for whoever is in it, and not which world this is. *From inside* means that nothing is put first from outside: no space, no clock on the wall, no ruler. Whoever is inside can go out, come back and compare, and that is all that is used.

**Nothing here has been reviewed.** Where it speaks, ordinary quantum theory says the same. What it adds is a shorter way in, one free choice (where the cut is), and a list of bets with the ways in which each could be lost.

## Read in this order

| | | |
| --- | --- | --- |
| 1 | The whole in one sitting | [The whole understanding](THE_WHOLE_UNDERSTANDING.md) ([PDF](THE_WHOLE_UNDERSTANDING.pdf)) |
| 2 | The main paper | [The One Law](THE_ONE_LAW.md) ([PDF](THE_ONE_LAW.pdf)) |
| 3 | Its long companion, with every rule taken apart | [The Closed Kernel](THE_CLOSED_KERNEL.md) ([PDF](THE_CLOSED_KERNEL.pdf)) |
| 4 | One number for arrows, turns and edges, with tests on yeast, water, people and music | [What a loop leaves over](WHAT_A_LOOP_LEAVES.md) ([PDF](WHAT_A_LOOP_LEAVES.pdf)) |
| 5 | What quantum processors remember | [One loop](ONE_LOOP.md) ([PDF](ONE_LOOP.pdf)), after [the first patterns](PATTERNS.md) ([PDF](PATTERNS.pdf)) |
| 6 | Eighty-three leaps into other fields, with every failure | [What next?](LEAPS.md) ([PDF](LEAPS.pdf)) |
| 7 | Where every other project of the programme sits | [A map of the programme](PROGRAMME_MAP.md) |
| 8 | Where to look for a mistake | [A guide for a reviewer](REVIEWER_GUIDE.md) ([PDF](REVIEWER_GUIDE.pdf)) |

Three pages show the same in pictures that can be moved: `the_one_law.html`, `what_a_loop_leaves.html` and `one_loop.html`. Each is one file and needs nothing from the net. The folder `ssrn/` holds papers 2, 3 and 4 in the form of a preprint, prepared and not submitted.

## Marks

| In these papers | It means | In the [claims ledger](../../docs/claims.md) of the repository |
| --- | --- | --- |
| **[Lean]** | Proved, and checked by machine | **P**, machine |
| **[P]** | Proved on paper, or standard | **P**, paper |
| **[D]** | Worked out here. Nobody outside has checked it | **D** |
| **[H]** | A bet | **H** |
| Failed | Tried and lost. It is kept with its numbers | **F** |

A machine checks proofs. It does not check that a theorem says what the words beside it say. That is for a reader, and it is the first thing to ask of these papers.

## The proofs

[`formal/`](formal/README.md) holds a Lean library of 810 named theorems on Mathlib. With the smaller steps inside their proofs that makes 1,110 facts. Each rests on no more than the three standard axioms of Lean: `propext`, `Classical.choice` and `Quot.sound`. To run everything again, from `formal/`:

```
lake exe cache get
lake build
lake env lean Audit.lean
lake env leanchecker InsideKernel
```

The last line replays every compiled proof through the kernel of Lean once more. In the repository, `.github/workflows/one-law.yml` does all of this and fails if a theorem is missing from the list, uses a further axiom or leaves a gap.

## The programs

The programs need Python 3.11 or later, with numpy and scipy.

- `check_*.py` try the older notes on numbers: `python check_echoes.py`, and so on.
- `patterns/` holds the programs behind the papers on loops, leaps and processors, and the written predictions with what came of them: [yeast](patterns/YEAST.md), [cyanobacteria](patterns/CYANO.md), [quantum processors](patterns/PREDICTIONS.md), and [sundial, people, stars and music](patterns/SHADOWS.md).
- `yeast_test.py`, `yeast_why.py`, `cyano_test.py`, `cyano_why.py` and `blind_read.py` need files of other people that are not here. [`NOTICE.md`](NOTICE.md) says where they are.

The predictions were written down before the numbers were looked at, and the text above the line in each of those files has not been changed since. Of the fourteen locked predictions on living things two passed. And one result needs care: of 48 quantum bits that we looked at, 25 seem to pass more than a record of their size should ([section 15 of the paper](THE_ONE_LAW.md#15-held-against-the-facts)).

## The older notes

The other pages at this level are working notes of 15 and 16 December 2026. They show how the account was found, wrong turns included: *space first, then gravity; three rules, then one law; six premises, then three*. Some still speak of a space that is there beforehand, and they say so at the top. Where a note and [The One Law](THE_ONE_LAW.md) differ, the paper holds.

| About | Notes |
| --- | --- |
| Records and the law | [Why quantum](WHY_QUANTUM.md), [Composites](COMPOSITES.md), [Local charts](LOCAL_CHARTS.md), [The law of closed loops](THE_LAW.md), [The closed law](THE_CLOSED_LAW.md) |
| The first attempts | [The completion gap](COMPLETION.md), [Nature from inside](NATURE_FROM_INSIDE.md), [Where the inside view differs](PREDICTION.md) (withdrawn as a prediction), [One loop or two](ONE_LOOP_OR_TWO.md) |
| Near and far | [Geometry from inside](GEOMETRY_FROM_INSIDE.md), [The causal atlas](CAUSAL_ATLAS.md), [Who is next to whom](WHO_IS_NEXT_TO_WHOM.md), [Why there is near and far](WHY_SPACE.md), [Why the web is alike everywhere](WHY_ALIKE.md), [Is smooth space stable](IS_SPACE_STABLE.md) |
| Spacetime | [Spacetime from the smallest record](WHY_SPACETIME.md), [Why speeds agree](WHY_SPEEDS_AGREE.md), [Why short loops agree](WHY_LOOPS_AGREE.md), [Boosts come home](BOOSTS_COME_HOME.md), [Echoes](ECHOES.md) |
| Gravity | [What a chart contains](WHY_GRAVITY.md), [Records on the edge](WHY_AREA.md), [One area](ONE_AREA.md), [Area with echoes](AREA_WITH_ECHOES.md), [One account](ONE_ACCOUNT.md), [Why curvature is small](WHY_CURVATURE_IS_SMALL.md) |

## How it was made

The author set the questions, the framework and the direction. Claude, made by Anthropic, wrote and ran the Lean proofs and the programs, drew the figures, searched the literature and drafted most of the text, in conversation with the author. Other AI systems were used as critics. Section 18 of [The One Law](THE_ONE_LAW.md) says more. The author is responsible for what is claimed.

## Licence and citation

Code is under the MIT licence, text and figures under CC BY 4.0, as in the rest of the repository. Data of other people keep their own licences: see [`NOTICE.md`](NOTICE.md). `manifest.json` lists every file with its fingerprint.

> Murray, Daniel John. *The One Law: a candidate theory of everything, in form, from inside.* The Bounded Observer, release of 17 December 2026.

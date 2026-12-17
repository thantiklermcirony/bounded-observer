# From inside

*Second release of 17 December 2026. It comes after [The One Law](../one-law-2026-12-17/README.md) and stands on it.*

The One Law said what holds for whoever can only go out, come back and compare. This release asks what becomes of everything else, once nobody stands outside: space, distance, before and after, the present, one's own time, bodies, the pull between them, and gravity.

**Not peer reviewed.** The proofs are checked by machine. Whether nature meets their premises is a bet.

## Read

| | |
| --- | --- |
| **[The forest](THE_FOREST.md)** | The whole of it on one page. **Start here** |
| [Observers in space](OBSERVERS_IN_SPACE.md) | From *a singularity within a singularity* to near and far, own time, bodies, and the pull from afar |
| [Gravity in a lawful web](GRAVITY_IN_A_LAWFUL_WEB.md) | The law and gravity in one web of finite rooms, and the one bet that is left |
| [The closed map](THE_CLOSED_MAP.md) | Every question with its ending, two dozen paradoxes, every bet with its test, and what speaks against all this |
| [What is left](WHAT_IS_LEFT.md) | The one list: 44 lines, no known gap |
| [The living map](THE_LIVING_MAP.md) | The theorems as a web that settles by itself, what it showed, and what it did not |
| [Corrections](CORRECTIONS.md) | Which sentences of The One Law these proofs overtake, and what was taken back |

And in [`compare/`](../../compare/README.md): all of it held against quantum theory, the Standard Model and Einstein, [a rude product review of the view from outside](../../compare/THE_VIEW_FROM_NOWHERE.md), and [what it says about you](../../compare/WHAT_IT_SAYS_ABOUT_YOU.md).

## Look

[Eleven pictures that move](https://thantiklermcirony.github.io/bounded-observer/pictures/) and [five things to try](https://thantiklermcirony.github.io/bounded-observer/nobody-outside.html). The drawings are in [`figures/`](figures/), made by [one program](figures/make_figures.py).

| | |
| --- | --- |
| [![Two edges, one within the other, and a strip of Moebius](../../site/pictures/one_within_the_other.png)](https://thantiklermcirony.github.io/bounded-observer/pictures/one_within_the_other.html) | [![Two people in a grid of places, each with the ball that they can ask about](../../site/pictures/how_far_you_are.png)](https://thantiklermcirony.github.io/bounded-observer/pictures/how_far_you_are.html) |
| [![Two bodies that part and meet again, and what each has counted](../../site/pictures/who_comes_home_younger.png)](https://thantiklermcirony.github.io/bounded-observer/pictures/who_comes_home_younger.html) | [![A flash of light in an even web, which spreads as a ball](../../site/pictures/how_light_gets_round.png)](https://thantiklermcirony.github.io/bounded-observer/pictures/how_light_gets_round.html) |
| [![Two bodies that are held together by their meetings alone](../../site/pictures/two_that_hold.png)](https://thantiklermcirony.github.io/bounded-observer/pictures/two_that_hold.html) | [![Two bodies in a web of links, and how strongly each draws the other](../../site/pictures/from_afar.png)](https://thantiklermcirony.github.io/bounded-observer/pictures/from_afar.html) |

## Check

| What | Where | How |
| --- | --- | --- |
| The proofs: 682 theorems in 21 files | [`formal/`](formal/README.md) | `lake exe cache get`, `lake build`, `lake env lean Audit.lean` |
| Every theorem in words | [`formal/THEOREMS.md`](formal/THEOREMS.md) | Read it beside the Lean |
| The numbers | [`checks/`](checks/README.md) | `python check_from_afar.py`, and so on (numpy) |
| The web of theorems | [`living-map/`](living-map/README.md) | `python settle.py theorems.tsv <folder>` |

The files are listed with their checksums in [`manifest.json`](manifest.json).

**What a check does not show.** Lean shows that a statement follows. It does not show that the sentence beside it says the same. That needs a careful reader, and none from outside has looked yet. If you are one, start with the statement that you distrust most, and [tell us](../../CONTRIBUTING.md).

## Who made it

Daniel John Murray set the questions, the framework and the direction. The seed of [Observers in space](OBSERVERS_IN_SPACE.md), an observer as a singularity within a singularity whose shape turns into something that moves, is Murray's, and so is the thought of letting the theorems settle by themselves. Claude, made by Anthropic, wrote and ran the Lean proofs and the programs, drew the pictures, searched the literature and drafted the text, in conversation with the author. Other runs of the same model were used as critics. The author is responsible for what is claimed.

Code is [MIT](../../LICENSE), text and figures [CC BY 4.0](../../LICENSE-CONTENT).

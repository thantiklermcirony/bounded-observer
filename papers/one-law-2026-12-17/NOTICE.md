# Data and tables of other people

Code in this folder is under the MIT licence, text and figures under CC BY 4.0. What is listed here belongs to others, or is made from what belongs to others, and keeps the licence named beside it.

## Files that hold, or are made from, data of others

| Data | Whose | Licence | Here |
| --- | --- | --- | --- |
| Counts from quantum processors of IBM and IQM | T. Rybotycki, T. Białecki, J. Batle, J. Tworzydło, A. Bednorz: [Zenodo 17223687](https://zenodo.org/records/17223687) and [Zenodo 21775462](https://zenodo.org/records/21775462), version 7 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | `patterns/garnet_tables.json`, `machines.json`, `torino_counts.json`, `torino_jobs.json`, `runs_in_order.json` and `blind_runs.json`. We regrouped and packed the counts and left out the names of the jobs. `blind_results.json` and `two_roads.json` are worked out from them, and so are some figures and tables of the papers and of `one_loop.html` |
| Yeast near the edge | L. Dai, D. Vorselen, K. S. Korolev, J. Gore, *Science* 336, 1175 (2012): [Dryad p2481134](https://doi.org/10.5061/dryad.p2481134) | Public domain | The files are not here. `patterns/yeast_why.json` holds numbers worked out from them, and the pages and figures show these |
| Cyanobacteria under rising light | A. J. Veraart and others, *Nature* 481, 357 (2012): [DANS ztg-93aw](https://doi.org/10.17026/dans-ztg-93aw) | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | The files are not here. **The picture `figures/law_water.png`, its copy in `THE_ONE_LAW.pdf`, and the points behind the same picture in `the_one_law.html` are made from them, thinned and scaled by us. They stay under CC BY-NC 4.0: name the authors, and no commercial use** |
| Chords of rock songs | T. de Clercq and D. Temperley, *Popular Music* 30, 47 (2011): [rock corpus](https://rockcorpus.midside.com/2011_paper.html) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Counts from their Table 3 in `patterns/shadows.py` |

## Numbers read from published tables

Each is named in the program that uses it.

| Program | Numbers |
| --- | --- |
| `patterns/shadows.py` | Yeast in a bottle (Carlson, 1913). World population (United Nations and US Census Bureau) and the censuses of the United States, both by way of Wikipedia. 35 rates of expansion from the ages of old galaxies ([arXiv 2505.18226](https://arxiv.org/abs/2505.18226)). Chord changes in Bach and Palestrina (Tymoczko, 2003) |
| `patterns/leaps.py`, `patterns/odds.py` | Colour matches (Maxwell, 1855), pupils' marks (Spearman, 1904), the order of two questions (Wang and others, 2014, [doi](https://doi.org/10.1073/pnas.1407756111)) |
| `patterns/finder.py` | Shifts of light between isotopes of ytterbium, [2022](https://arxiv.org/abs/2201.03578) and [2025](https://arxiv.org/abs/2403.07792) |
| `patterns/meter.py` | Mixing of quarks (Particle Data Group, 2025) |
| `patterns/torino_switch.py` | Wiring and read-out errors of one processor, from IBM's public [qiskit-ibm-runtime](https://github.com/Qiskit/qiskit-ibm-runtime) |

The one number for written English in `patterns/SHADOWS.md` comes from [Norvig's table of letter pairs](https://www.norvig.com/mayzner.html). It was worked out before the tests, counts as a description only, and its program is not here.

The sundial is a photograph by TwoWings on [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:1913_sundial.jpg). The photograph is not here. We read 33 marks off it by computer, and `patterns/shadows.py` holds what came out.

## Files you need to fetch yourself

| To run | Fetch |
| --- | --- |
| `patterns/yeast_test.py`, `patterns/yeast_why.py` | The Dryad files named above, unzipped into one folder |
| `patterns/cyano_test.py`, `patterns/cyano_why.py` | The DANS file named above |
| `patterns/blind_read.py` | Four archives of Zenodo 21775462, named in the program. Nobody needs them for the papers: `blind_runs.json` holds what it makes |

The Lean library uses [Mathlib](https://github.com/leanprover-community/mathlib4) (Apache 2.0). It is fetched when the library is built and is not part of this folder.

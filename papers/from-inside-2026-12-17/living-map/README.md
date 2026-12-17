# The programs behind the living map

[What it showed, and what it did not](../THE_LIVING_MAP.md) · [The map itself](https://thantiklermcirony.github.io/bounded-observer/pictures/living_map.html)

```sh
pip install numpy
python settle.py theorems.tsv <a folder for the results>
```

- [`theorems.tsv`](theorems.tsv): every fact and definition of the two libraries, with what its statement and its proof use. It was read out of Lean by [`MapAll.lean`](MapAll.lean), before `NoOutside.lean` was written.
- [`settle.py`](settle.py): lets the web settle, with no number of directions chosen.
- [`find_missing.py`](find_missing.py), [`compare.py`](compare.py), [`near_or_far.py`](near_or_far.py), [`readings.py`](readings.py), [`how_sure.py`](how_sure.py), [`close_gap.py`](close_gap.py): the questions that were put to it. Each says at its top what it asks and what it needs. Some compare with earlier states of the web, which are not kept here.
- [`build.py`](build.py) and [`template.html`](template.html): how the page was made. Building it again needs three working files with older places and names that are not kept here either. The page itself is complete.
- [`make_flash.py`](make_flash.py): makes the picture [How light gets round](https://thantiklermcirony.github.io/bounded-observer/pictures/how_light_gets_round.html).

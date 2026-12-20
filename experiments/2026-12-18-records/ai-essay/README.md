# When would AI expose the Euclidean error?

Research essay · 18 December 2026

[When-AI-Exposes-the-Euclidean-Error.pdf](When-AI-Exposes-the-Euclidean-Error.pdf) asks when an observer could discover that two changes combine differently from their raw sum. Bounded readings alone do not determine a rule for combining them. The essay also asks when a different instrument can distinguish two states that produce identical readings.

## What the calculation establishes

[verify.py](verify.py) reconstructs the [14-site example at the cited revision](https://github.com/thantiklermcirony/bounded-observer/tree/1c350795c422bc8b0420c412655bf721eb0c04a5/observatory/echo). Run `python verify.py` in this directory with Python 3.10 or later and assertions enabled. It uses the standard library and requires no network access.

- The two local return matrices agree through tick 69. Both come from the same 70-dimensional evolution, so the Cayley–Hamilton recurrence extends agreement to every later tick.
- With one link marked per reset run, the first difference in anonymous onset counts occurs at tick five. The counts are two and three across a scan of 24 links. Inferring the boundary sizes of six and four requires additional knowledge of the graph. The rewired control shows why.
- A separate idealised sign measurement gives a probability gap of $2/27$ at $x=\sqrt{2/3}$. With 500 independent trials, the midpoint rule misclassifies A about 4.13% of the time and B about 3.28%. A classical model can reproduce this distribution.

## Limits

The offline check reproduced the model calculations on pages 3–4. It did not test hardware or AI agents. The proposed blind comparison on page 9 remains open. The field summaries on pages 5–8 refer to external work and were not independently rechecked for this edition. The essay's forecasts assume the proposed framework for discussion. Neither the graph calculation nor the forecasts establish a physical law or imply endorsement by the cited researchers.

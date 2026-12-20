# A shared reading with two thresholds

[Overview](README.md) · [Results](RESULT.md)

## From a label to a psychological prediction

The [ordered-label theorem](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L83) assumes a nondecreasing finite label on a life interval and a label whose occupied times have infimum $c$ and supremum $d$ with $`c<d`$. An echo sent and returned strictly inside $(c,d)$ has this label at both ends. Conversely, both ends carrying this label places them in $[c,d]$. Whether endpoints belong depends on the labelling. The theorem makes no assertion about agency judgements.

**[D] Threshold implication.** Within a participant and adapted delay, suppose a trial produces one real value $x$. Write $M=1$ for claiming control, $T=1$ for reporting synchrony. Let $M=1$ exactly when $`x<a`$ and $T=1$ exactly when $`x<b`$, with fixed thresholds. If $a\le b$ then $M=1$ implies $T=1$. If $b\le a$ then $T=1$ implies $M=1$. Thus one of the two disagreement counts is zero. Different criteria, noisy reports or varying thresholds can violate the implication.

The original candidates asked whether the agency window always covers the synchrony window, whether their lengths coincide, and whether the two move by equal amounts. The project abandoned the general equal-window and equal-change claims after surveying different paradigms. This second comparison allows different thresholds. It was formulated after that survey. Neither a subjective report of synchrony nor an implicit response establishes a person's discrimination limit. See the background leads [Venskus et al.](https://doi.org/10.1371/journal.pone.0256987), [Osumi et al.](https://doi.org/10.1371/journal.pone.0219222), [Arikan et al.](https://doi.org/10.1098/rsos.231962) and [Sugano](https://doi.org/10.1016/j.concog.2024.103806). Their estimates are outside this analysis.

## The historical statistic

[Sugano, 2021](https://doi.org/10.3389/fpsyg.2021.580441) compared agency and synchrony on the same tapping trials. The project already knew the article reported considerable agreement in some people. It recorded a forecast of a loss with probability 0.75 before opening the data. The later [local lock](ORIGINAL_LOCK.txt) is evidence of file identity only.

Use [figshare 12607697](https://doi.org/10.6084/m9.figshare.12607697), archive `Dataset_SoAbyTapping.zip`. Collapse duplicate rows by subject, adapted delay, session and trial. The scorer checks that the three binary codes agree across repeated rows. Restrict to complete binary answers. Values of zero in `resp` and `sync.judge` are treated as mine and synchronous. Stratify each participant and adapted delay (80 or 180 ms) by actual controller `c.resp`.

Within participant-delay stratum $i$, let $A_i$ count $(M,T)=(0,1)$ and $B_i$ count $(1,0)$. Let $m_{ik}$ and $t_{ik}$ be marginal proportions among $n_{ik}$ trials of controller $k$. The expected counts under within-controller permutation are

$$
E_{Ai}=\sum_k n_{ik}(1-m_{ik})t_{ik},
\qquad E_{Bi}=\sum_k n_{ik}m_{ik}(1-t_{ik}).
$$

Take the less frequent observed direction $J_i$ and keep only strata with expected count $E_{J_i i}\ge3$. Since $A_i-B_i=E_{Ai}-E_{Bi}$, the rarer direction follows from the margins, including ties. For the retained set $I$ use

$$
S=\frac{\sum_{i\in I}\min(A_i,B_i)}{\sum_{i\in I} E_{J_i i}}.
$$

With an empty retained set the ratio is undefined. Otherwise the [scorer](score.py) compares it to 0.30 and 0.45, and permutes synchrony 300 times within participant, delay and controller. Exchangeability inside these groups is an assumption. Session order, prior stimuli and the two questions appearing on the same trial can matter. The decision thresholds are heuristic and have no universal error rate.

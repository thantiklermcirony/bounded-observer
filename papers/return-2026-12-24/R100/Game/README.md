# From a passive table to an experiment with a choice

[Research map](../README.md) · [Archive study](../Evidence/README.md) · [Lean](Game.lean) · [Computation](check.py) · [Model scores](results.txt)

The [Sycamore data](https://doi.org/10.5281/zenodo.11403595) leave two possible descriptions of the same four readings. Imagine accessing the object that carries the dependence from the first two results to the next two. Could an experiment separate the two descriptions?

**Conditional answer.** For a single qubit with complete control at that boundary, every realization of a four-by-four probability table of rank above two has a strict cost to measuring early in the fixed game below. A fully readable classical label has zero such cost. We can bound the difference using only a distance from the passive table. The size of the difference depends on the realization. The original experiment never gave us this access.

## What the experimenter would do

1. Keep a private copy of the first two results $H$. Isolate the proposed carrier. On calibration trials confirm that measuring it with one common four-outcome measurement reproduces the original future table. On game trials the carrier is diverted and the original future is unnecessary.
2. Allow the early player any measurement on the carrier now and unlimited classical storage of its outcome. The late player receives a matched carrier on different trials and preserves it until the question arrives. Neither receives the history, other correlates or the scoring randomness.
3. Draw one of three questions uniformly after the early record is fixed. Ask about the first bit, the second bit or their parity. Compare the true answer with the answer from an independent history $H'$ from exactly the same population. When they differ, reward guessing the true answer. When they agree, award a fair coin. The independent comparator removes the benefit of always guessing the common answer. A scorer with the exact history probabilities can instead integrate out the comparator.
4. Compare the **best attainable** scores. An arbitrarily poor early player proves nothing. A classical player can copy the entire classical label at the start, and after the question arrives do anything a later classical player could do.

For a calibrated qubit the unrestricted early ceiling is computable from its conditional states. Independently calibrate operations and bound drift, extra registers, timing effects and measurement error. Neither a measured gap with an unoptimized early baseline nor agreement with one fit establishes quantum coherence. A classical mechanism with restrictions on copying, or a quantum carrier accompanied by a route flag, changes the hypothesis.

## Calculation

Write the candidate table as $Q_{if}=p_i\mathrm{Tr}(\rho_i E_f)$ for the four histories and futures. Use qubit Bloch vectors $r_i$, mean $\bar r$, effects $E_f=\alpha_f I+e_f\cdot\sigma$, and let $V$ have rows $p_i(r_i-\bar r)$. Put the columns $e_f$ into $E$. Then

```math
Q=p q^\top+V E,\qquad \|E\|_F^2\le1/2,
```

where $q$ is the future marginal. Indeed $|e_f|\le\min(\alpha_f,1-\alpha_f)\le1/2$ and $\sum_f |e_f|\le1$. Thus for every unit direction $u$ the rank-at-most-two approximation $p q^\top+Vuu^\top E$ leaves

```math
D_2(Q)\le\|V(I-uu^\top)E\|_F\le\|V(I-uu^\top)\|_{\rm op}/\sqrt2 .
```

Here $D_2$ is distance to the set of rank-at-most-two matrices. In particular the second singular value of $V$ is at least $\sqrt2 D_2(Q)$ by taking the leading right singular direction.

Allow more generally $m$ equally likely score rows $a_j$ with each row's range at most one. For a guess $g=\pm1$ the scorer awards a win with probability $[1+g(a_j(H)-a_j(H'))]/2$. The signed input matrix is traceless with Bloch coefficient $v_j=a_j V$, hence the optimal late measurement is along $v_j$. If the early effects are $w_i(I+n_i\cdot\sigma)$, the best decoder on outcome $i$ has bias $m^{-1}\sum_j |n_i\cdot v_j|$. Averaging with weights $w_i$ cannot beat the best unit direction, attained by a single projective measurement. Therefore

$$
P_{\rm late}=\tfrac12+\frac{\sum_j|v_j|}{2m},\qquad
P_{\rm early}=\tfrac12+\frac{\max_{\epsilon_j=\pm1}|\sum_j\epsilon_j v_j|}{2m}.
$$

### Two guaranteed gaps

In the fixed game the score rows are $(++--),(+-+-),(+--+)$ divided by two in history order 00, 01, 10, 11. These form an orthonormal basis perpendicular to constants, and the columns of $V$ sum to zero. Each $|v_j|\le1/2$ because a binary split of probability $p$ gives $p(1-p)$ times a difference of two mean Bloch vectors. Thus $|v_j|-|u\cdot v_j|\ge|v_j|^2-|u\cdot v_j|^2$. Summed over questions the right side equals $`\|V(I-uu^\top)\|_F^2\ge2D_2(Q)^2`$. Dividing by six gives a gap of at least $D_2(Q)^2/3$. If rank is at most two the bound is silent.

In the calibrated game choose the first two left singular vectors of $V$, transposed and divided by $\sqrt2$. Unit vectors have coordinate range at most $\sqrt2$. Now $v_1,v_2$ are orthogonal with lengths $a\ge b\ge D_2(Q)$. The gap is

$$
\frac{a+b-\sqrt{a^2+b^2}}4\ge\frac{2-\sqrt2}4 D_2(Q).
$$

The left side grows with each length. This stronger bound uses a **different pair of questions for each calibrated realization**. Freeze them before testing. [Lean](Lean-log.txt) checks the projection, sum and two-length inequalities. The operator and statistical reductions are separate.

## What the existing data imply if a qubit carries the record

For empirical table $T$ and compatible $Q$ within Frobenius distance $\epsilon$, replace $D_2(Q)$ by $\max(0,D_2(T)-\epsilon)$ by the triangle inequality. [Evidence](../Evidence/README.md) supplies the radius 0.0125, its sampling assumptions and two different realizations. The fixed and calibrated columns below use the **specific** qubit construction in Evidence. The last column bounds the calibrated advantage over all compatible qubit constructions, each with its own chosen questions.

| Layout at (9,3) | Fixed questions, early → late | Calibrated questions, early → late | Minimum guaranteed calibrated gain in percentage points, rounded down |
|---|---|---|---:|
| 000 | 61.008% → 61.339% | 57.252% → 58.557% | 0.0356 |
| 001 | 60.350% → 60.662% | 56.855% → 58.061% | 0.0193 |
| 003 | 61.499% → 61.859% | 57.571% → 58.981% | 0.0522 |

The competing three-label construction actually wins more often on these questions when its whole label is readable. For layout 003 it scores 60.878% both early and late on the calibrated game. The proposed discriminator is **how much the optimum changes with timing**, given access assumptions. The specific qubit fits predict 1.21–1.41 percentage points. The guaranteed gains are much smaller. The [full output](results.txt) includes both games, classical predictions and numerical question rows.

These are counterfactual calculations using the derived counts of Google Quantum AI under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [data description](../Evidence/README.md) explains how those counts were prepared. A pooled archive distribution might never be reproduced with an isolated accessible carrier. Even if the same passive probabilities recur, diverting the carrier and calibrating incompatible measurements are additional interventions.

The timing argument is related to [discrimination with later information](https://arxiv.org/abs/1804.09693). The use here is a conditional inequality connecting a passive rank residual to a timing experiment. No claim of novelty or hardware confirmation is made.

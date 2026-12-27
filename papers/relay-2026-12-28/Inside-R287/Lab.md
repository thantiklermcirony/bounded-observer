# Can a reader certify 100 emitted cells?

R287 · [Guide](README.md) · [Theorem](Forecast.md) · [Counts](bridge.txt) · [Sequential test](stream.py)

**A proposed finite test, with no experimental observations yet.** The goal is a statement about the original, unconditioned state at specified positions. For example, certify that *every* event measurable on 100 consecutive cells has probability within 0.05 of the five-level target. A successful run consumes its input. Trials test representative preparations. This design uses more cells than the shortest exact test to obtain a transparent finite guarantee.

## A complete trial at width four

| Region | Cells | Reader action |
|---|---:|---|
| Left fringe | 403 | Read the word. Require a visited range of exactly four. Infer the final height $a$. |
| Left buffer | 30 | Begin coherent path comparison from $a$. |
| Region being certified | 100 | Continue the same comparison without resolving individual paths. |
| Right buffer | 30 | Finish the comparison and read the terminal height $b$. |
| Right fringe | 403 | Read the word. Require range four and inferred initial height $b$. |

A fringe's initial height is the negative of the smallest relative displacement, including the initial zero. Its final height is the initial height plus net displacement. Every inconclusive fringe, off-code input, impossible continuation, failed comparison or terminal mismatch is a failure. The denominator includes **all** trials. No feed back to the emitter and no choice to repeat only bad trials.

For height $i$ use reader charge $S-i$. Initialize it at $S-a$ after reading the first fringe. Keep counts $C_0(i)=\mathbf1_{i=a}$, $C_{t+1}(j)=C_t(j-1)+2C_t(j)+C_t(j+1)$ with zero exterior. For each reachable $j$ rotate the row with entries $\sqrt{C_t(i)/C_{t+1}(j)}$ on the transitions $i\to j$ into output $h$ and reader level $j$. The row has norm one and lies in a single charge sector. The other directions in that sector fail. Measure only whether the emitted reader output is $h$, keeping the level coherent. The legal-word amplitude telescopes to $1/\sqrt{C_{160}(b)}$. Thus at endpoint $b$ the effect is exactly the projector on the normalized uniform bridge from $a$ to $b$.

The reader needs five coherent levels spanning four pairs, a definite-charge preparation conditioned on the left fringe, a clock and classical counts. At step $t$ a count is at most $4^t$. Storage or precomputation, charge supply, resets, delays, rotation precision and loss rates are real costs. This assumes controlled rotations, more than a fixed passive coupler. See [the explicit construction](stream.py) and [checked cases](stream.txt).

## Why a pass bounds the original state

Let $m$ be the fringe length and $g$ the buffer length. The overall pass effect is a projector, block diagonal in the two classical fringe words. On the $2g+n$ intervening cells each passing block is the single bridge projector. If its population failure probability is $f$, projecting a purification of the original input and normalizing changes the state by trace distance $\sqrt f$ at most. This is a proof technique. The actual reader can destroy the tested cells.

In the projected state trace the fringes, eliminating cross terms between different fringe words. In a bridge from $a$ to $b$, tracing both buffers gives a positive sum of unnormalized central path projectors $|D_{ij}^{(n)}\rangle\langle D_{ij}^{(n)}|$ with coefficients

```math
 \frac{(A_S^g)_{ai}(A_S^g)_{jb}}{(A_S^{2g+n})_{ab}}.
```

Compare with $v_i v_j/\eta_S^n$ in the target. Relative to the target the ratio of the largest to smallest nonzero weight multiplier is at most $R^2$ by the row-ratio argument in [Records](Records.md), with $`R=((A_S^g)_{00}/(A_S^g)_{0S})^2`$. Indeed each single buffer contributes a factor at most $R$ across its endpoint choices. For an event of target weight $p$, the largest reweighted probability is $R^2p/(R^2p+1-p)$. Subtract $p$ and maximize to obtain $(R-1)/(R+1)$. This works even if the central path vectors are not orthogonal, since expectations of positive effects and their complements are nonnegative. It holds for every accepted pair of fringes. Hence

$$
 D(\rho_{\rm center},\sigma_n)\le\sqrt f+(R-1)/(R+1).
$$

This inequality does not require stationarity for the specified positions. Applying it to other positions or future preparations requires a stability assumption.

On the ideal stationary target the bridge always passes once both fringes span the width. Missing a specified wall in one fringe, conditional on endpoints, costs at most $`\max_{i,j<S}(A_{S-1}^m)_{ij}/(A_S^m)_{ij}`$, by omitting the upper wall or reflecting for the bottom. Sum over two walls and two fringes. [Integer comparisons](bridge.py) give at width four

* ideal failure at most 0.000024624 per trial
* buffer contribution at most 0.008578
* 966 raw cells per trial.

## A decision rule set in advance

Take 2,000 **independently and identically prepared** trials, for 1,932,000 cells. Certify only if all pass. If $f\ge3/2000$ the chance of this is at most $(1997/2000)^{2000}<0.05$. Otherwise $\sqrt{3/2000}+0.01<0.05$. The probability of issuing a false certificate is therefore below 5% under the design assumptions. A completely ideal target passes the entire plan with probability at least 95% by the union bound. A failure withholds the certificate. It does not identify its cause. A continuous stationary trace cannot simply be cut into 2,000 independent trials.

All probabilities above concern the calibrated ideal measurement. For a known uniform absolute bias bound $b$ between the realized and ideal failure probabilities use $\sqrt{3/2000+b}+0.008578$ instead. To retain 0.05, require $b<(0.05-0.008578)^2-0.0015$. Independence, source drift, off-code leakage and back action require separate validation. No claim of present laboratory feasibility follows.

## A simpler alternative for exploratory measurements

The [fixed coupler schedule](ports.py) uses one coherent paired slot across a cut, with classical routing. Measure differences inside the same charge by mixing two active slots on matched balanced couplers, one for each fermionic species. A mismatch of output port sets rejects the antisymmetric pair. Check spectator slots without reading the active orientation. This requires a calibrated common phase and the paired code or a separate nondestructive code check.

Use $2S+1$ cells for the two holds and the indexed turns, then two cells for each of the shift and hold comparisons. To include the two forbidden straight words from [Records](Records.md), flag the branch when the initial run reaches $S+1$. That branch is already resolved and is disjoint from every turn and the first hold comparison. At $j=1$ the common spectator distinguishes whether the next letter could be the continuation of the straight run. Reading both slots too early would destroy the turn test. See the [routing checks](ports.txt) for the comparison schedule before adding the straight-run flags. The latter are classical decisions on the already read prefix.

Across the three reservations the sum of elementary rejection probabilities is at most three times the probability of any flag. One preparation needs 13 contacts at width four. One coherent pair is sufficient for these comparisons. This reader and its sample estimates address individual rejection rates and the hold fraction. They do not implement the 966-cell certificate or the shortest joint projector.

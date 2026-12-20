# Change the order and hold the settings fixed

**Proposed test · Four generated lists · No hardware results**

The [four lists](proposed_lists.csv) contain exactly the same labels at the same frequencies. Only their order changes. Their purpose is to test whether a dependence on the preceding ideal probability can move a dimension witness in both directions. Each column after the position index is one circular list. Every label occurs ten times in 200 positions. A label is five times the reading index plus the preparation index, both starting at zero.

## What is held fixed

Let $p_u$ be the ideal one probability for label $u$, and call $p_u>1/2$ high. For each target $s$, let $C_s$ be its [signed cofactor weight](../main/README.md). There are eight positive weights, eight negative weights and four zeroes. Write $g$ for the high-group mean probability less .6, approximately .270711.

| List | High predecessors per target | Mean predecessor probability | Schedule score |
|---|---|---|---:|
| balanced_A | 5 | .6 | 0 |
| balanced_B | 5 | .6 | 0 |
| plus | $5+5C_s$ | $.6+gC_s$ | +4.33137 |
| minus | $5-5C_s$ | $.6-gC_s$ | −4.33137 |

The two balanced lists match all six ideal levels on both sides of each target. In all four lists every target has five high successors, mean successor probability .6 and five high labels two steps back. The full two-step probabilities and more distant histories can still differ. The [per-target checks](checks.csv) give the counts and means.

Every list uses 200 distinct directed transitions, with the last-to-first transition included. Each complementary pair covers all 400 ordered transitions exactly once, including self-transitions. Pooling a pair before scoring would erase the effect the challenge was designed to reveal.

[make_lists.py](make_lists.py) builds a regular directed graph over the 20 settings. Each edge indicates an allowed predecessor–target pair. The complement supplies the other half. A linear programme assigns a binary mark to each edge so a tour can meet the two-step constraint. Each vertex is split by its incoming history bit. An Euler tour on this expanded graph gives a circular list. Feasibility, integrality, connectivity and the actual exported transitions are checked. This construction selects particular tours. It does not sample uniformly over all schedules.

## Why a classical detector can change the witness

Consider an ideal binary outcome $t$ with one probability $p_s$. Suppose the detector reports a one according to

$$
\Pr(Y=1\mid t,u)=a+b t+d(p_u-.6).
$$

The illustrative fit to the 22 historical jobs gives $a=0.110759$, $b=0.694989$ and $d=0.046916$. Fit $d$ by centring within each job and target. Estimate $a$ and $b$ from the 20 setting means after removing the fitted dependence on the predecessor. These constants merely set a scale. Both detector probabilities stay in the unit interval for every label.

For any fixed $u$, the response table is affine in the ideal table. Subtracting the constant via the final row of ones and factoring $b$ from four rows gives zero determinant. With the chosen challenge lists, averaging over actual predecessors adds $\pm dgC$ to the common baseline. Because $C$ has rank one, the determinant is exactly $\pm b^3dg$. The [illustrative values](model_example.csv) of $10^5W$ are zero, zero, +426.34 and −426.34. They depend on the assumed response law and the archival scale. The larger challenge is an extrapolation. None of these numbers was measured on a device.

## What would count against the model

For the narrow model with stable positive $b$ and $d$, the expected contrast $W_{+}-W_{-}$ is positive and the two balanced values are equal. An adequately precise opposite contrast under verified order would contradict the directional prediction. A contrast near zero with a tight interval excluding the calibrated magnitude would reject that scale. A substantial balanced-list discrepancy would challenge the assumption that this history term alone suffices. Even a positive contrast would leave other order-dependent mechanisms open.

A future experiment should specify hardware, reset conditions, number of independent job blocks, minimum effect, uncertainty calculation and exclusion rules before acquisition. Randomise list order within blocks and check actual timings, transitions across batches and first-position treatment. Varying reset delays or retaining shot-level readouts could help distinguish physical mechanisms. These lists are a design proposal, with no claim of prospective registration.

## Verification

Run `python -B verify_design.py` from this directory. The script checks the exported loops directly with Python's standard library, recomputes all 20 cofactors, evaluates each fixed-history and mixed-history table by determinant expansion and checks the complementary pairs. For regeneration and comparison use the [full runner](../README.md).

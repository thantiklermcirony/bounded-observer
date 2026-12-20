# Does the circuit before this one matter?

The 47 wins in 47 held-out jobs in the forecast analysis merit a direct test of order. They are a predictive result. A previous ideal probability describes a programmed circuit. It contains no observation of the previous readout. Counts averaged over shots cannot distinguish readout carryover, imperfect reset, scheduling, electronic response or another mechanism.

The [paper, IBM experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC12680753/) describes complete passes through the scheduled list, shuffling within jobs and independent shuffling by qubit for Brisbane. [Archived material](https://zenodo.org/records/21775462) should determine the actual shuffle unit, repeated blocks and any shared schedules before assigning probabilities. Submitted order remains a proxy for execution order without device logs. The order test below uses accessible local derivatives of the counts. It asks a different question from reproducing the reported Brier wins.

## What the score means

Let Y be the fraction of ones from S shots, X the complete present setting for this qubit, H the high-ideal bit assigned to the previous slot, and a, b the held-out probabilities from X and (X,H). A positive gain favours history. With d = b − a, the gain is

    (Y − a)² − (Y − b)² = 2d(Y − a) − d².

The individual binary Brier score equals the squared error on Y plus Y(1−Y). The difference is identical for a single position. Pooling positions equally equals pooling shots equally only if S is constant or the same shot weights are used. State qubit, job and collection weights. Neither the raw fraction nor a shot count is a number of independent schedules.

For ideal conditional means, the expected improvement at X is π(1−π)(μ₁−μ₀)², where π = P(H=1 | X) and μₕ = E[Y | X,H=h]. It is unsigned and includes any predictive proxy. A constant 0.006 separation at a balanced split gives a gain of 0.000009. A fitted predictor also pays estimation error. Under a constant conditional mean μ with independent fresh residuals given training and covariates, conditional expected gain is (a−μ)² − (b−μ)². With simple pooled and split sample means at a fixed setting and independent equal-variance samples, its expectation conditional on training group sizes is σ²(1/n − 1/nₕ), typically negative. A losing next-position control is therefore plausible even with no directional effect.

Do not use 2⁻⁴⁷ as the probability of these wins. Leave-one-job-out fits overlap, a fixed split shares one training fit, schedules may repeat, and the signs need not be independent fair coins. Training on later jobs evaluates transfer to an omitted job, not forward prediction. Retain all jobs from each reused schedule together in a separate out-of-schedule check. Keep calibration periods and devices separate, use the same interior positions for both directions, and freeze the ideal probability formula, tie rule, smoothing and missing-stratum fallback.

## What a uniform shuffle already implies

Take one uniformly random permutation of N labelled items including K high items. At an interior slot with exact present setting x and bit h(x), the two neighbours L and R are sampled without replacement from N−1 items. Then

    π = (K − h(x))/(N − 1)
    E[L | x] = E[R | x] = π
    Cov(L,R | x) = −π(1−π)/(N−2).

This follows by conditioning the second draw on the first. The finite list gives dependence between the bits. Alone it produces zero population gain conditional on the exact current setting when the outcome depends only on that setting. Coarsening settings, pooling unequal block compositions, or linking assignment to drift can change that conclusion. If the true mean is α(x)+β(x)L, a predictor using R alone can inherit 1/(N−2)² of the ideal L gain through sampling without replacement. It follows that a lead control need not be exactly null. These formulas require both neighbours in the same shuffled block and no wraparound.

## A test that leaves drift in place

The function flanks in flanks.py takes aligned arrays of integer settings, binary ideal indicators and readout fractions with dimensions jobs × slots × qubits for one collection. It implements the following independent diagnostic.

1. Within each verified uniform shuffle block, use consecutive disjoint triples starting with the first slot. Ignore trailing slots. Keep every centre's whole current circuit vector, position and outcome vector fixed. Discard all flank outcomes. This avoids conditioning on outcomes which would change if the current circuit at a flank changed.
2. For a centre i compute the readout residual from the centre-only average for its job, qubit and exact current setting. Multiply by L−R. A repeated setting with no residual variation contributes no information. Include the entire vector of qubits in one swap. Copies of one schedule receive one shared swap per triple.
3. Sum these signed products over jobs and triples for each qubit and setting. Square each sum and divide by the sum of squared contributions from independent swaps, combining copies before squaring. Omit zero denominators. Sum the resulting terms to form T. Different settings may respond in opposite directions. Large T indicates consistent orientation within settings.
4. For each simulated assignment flip an independent fair sign per allowed swap. Use p = (1 + number with T at least observed)/(1 + draws), with ties counted conservatively. There is no assumption that qubits, shots or job errors are independent. For four separately tested collections give all four values and adjust for multiple testing, e.g. multiply each by four and cap at one. Further searched definitions require their own adjustment or fresh validation.

**Why the test works.** Condition on all centres, the unordered pair of flank vectors in every triple and any unused slots. The assignment law must be invariant under all these swaps. Uniform permutations within verified blocks have this symmetry, including independent uniform qubit permutations under a common swap. Under the sharp null, each centre outcome is unchanged by all allowed swaps. Thus fixed position effects, arbitrary exogenous time drift, dependencies among counts and contemporaneous crosstalk can all remain in the data. The possible orientations form a fair randomisation distribution under this null. Squared residual sums use only quantities fixed by the swaps and their random signs.

**Limits.** Restrict permutations to actual randomisation units. Tied repetitions within a job, reuse of a subset of qubit schedules, constrained compilation, omitted slots, changing execution time or an unknown generator need separate treatment. The function assumes independent uniform block permutations, allowing exactly copied whole-job schedules. It cannot infer that design from arrays alone. If independent shuffle symmetry is unverified, the result is a sensitivity check. A rejection implicates varying the surrounding schedule, including possible effects through duration, crosstalk, previous passes or other lags. It cannot by itself isolate the immediately preceding physical readout. This diagnostic uses only one third of slots and can miss effects. It does not assign a p-value to the original win count.

## Constructed checks, no device data

Run `python flanks.py` with NumPy and SciPy. All examples use 47 simulated jobs, 240 slots, 12 settings per qubit, four qubits, 10,000 simulated binary trials per position, training on the other jobs and an equal-weight score on interior slots. Gains below are in millionths of Brier score. Conditional checks use 9,999 random swaps of the schedule orientations, drawn as complete sets. These examples illustrate logic, not the frequency of artefacts in the archive.

| Constructed generator | Previous gain | Jobs won | Next gain | Conditional p |
|---|---:|---:|---:|---:|
| Uniform independent orders, exogenous drift | −0.202 | 18/47 | −0.245 | 0.5805 |
| Same with a 0.6 percentage point previous-bit effect | +9.040 | 47/47 | −0.235 | 0.0001 |
| One uniformly chosen order reused, drift only | +7.393 | 47/47 | +7.242 | 0.6480 |
| Distinct but clock-linked orders, no order effect | +5.689 | 47/47 | −0.058 | Inapplicable |
| Same after adjusting for clock phase | −0.097 | 8/47 | −0.103 | Inapplicable |

In the last construction a fixed eight-position template 00010111 repeats. The planned high bit follows this clock with a balanced 10% of positions flipped, and settings are shuffled within high and low. All 47 high-bit schedules differ. The readout probability depends on the current setting, job offset and an external clock one phase behind that template. Changing a previous circuit leaves the current probability exactly unchanged. The previous bit nevertheless predicts the clock. The next bit does not help on average. This deliberately violates uniform assignment. It proves that distinct schedules and an unfavourable lead control alone cannot establish physical memory. It is no evidence that the experiment used this construction.

## Order check on the available counts

Run `python check_local.py PATH`, where PATH contains runs_in_order.json and blind_runs.json. The available derived tables credit Rybotycki, Białecki, Batle, Tworzydło and Bednorz, [earlier archive](https://zenodo.org/records/17223687) and [later archive](https://zenodo.org/records/21775462), CC BY 4.0. The first table supplies Torino and 12 Garnet jobs. The second supplies both Brisbane sets and Pittsburgh. The 12-job Garnet analysis excludes the separate thirteenth job. The input tables are compressed counts by slot and qubit. The original acquisition files remain independently unverified.

The setting number is 5 × reading index + preparation index. Using preparation angle b and reading angle f, the calculation gives the ideal probability of one as (1 − cos f cos b + sin f sin b cos(b−f))/2, rounded to 12 decimals before comparing with 0.5. Four settings tie. Each row below reports two analyses, first with ties low and second with ties high. The second-half column takes the last half in file order, an exploratory split. Pittsburgh offers no held-out order. A negative control fixes the first slot of each triple and contrasts the second and third (+1 vs +2). This changes the focal slots, so the control is a separate test.

| Collection | Jobs / distinct lists | Previous vs next, full | Previous vs next, second half | +1 vs +2, full |
|---|---:|---:|---:|---:|
| IBM Torino | 40 / 40 | .0001 / .0001 | .0001 / .0001 | .7992 / .3632 |
| IQM Garnet | 12 / 12 | .0001 / .0001 | .0001 / .0039 | .7371 / .5056 |
| IBM Brisbane, February | 20 / 20 | .0001 / .0001 | .0001 / .0001 | .9898 / .4549 |
| IBM Brisbane, March | 22 / 22 | .0001 / .0001 | .0001 / .0001 | .8599 / .4112 |
| IBM Pittsburgh | 30 / 1 | .0733 / .1654 | — | .1248 / .3362 |

Entries are exploratory one-sided Monte Carlo p-values for the nonnegative statistic T, assuming exchangeable flanks. Each .0001 means none of 9,999 simulated orientations reached the observed statistic. It is the reporting floor, not a measured tail frequency. For all 28 displayed comparisons, a Bonferroni adjustment gives .0028 for those entries and .1092 for .0039. This adjustment cannot repair earlier exploration. The future-only test found no unusually large statistic. A future slot may still influence a later pass through a repeated list.

Together these checks strengthen evidence for a directional link with the listed schedule relative to a model allowing arbitrary fixed slot drift. Uniform assignment symmetry and execution order remain assumptions. The test cannot label a particular physical carrier of that link.

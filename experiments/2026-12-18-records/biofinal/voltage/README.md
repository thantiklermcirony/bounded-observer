# Does the return trip take the same time between two voltages?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

**A useful approximation with measurable failures.** In 91 archival recordings, shifting the arrival times to account for where the response started cut the mean error for one missing arrival from 2.309 to 0.810 ms. A simpler calculation using only the remaining travel time from the middle mark did slightly better at 0.777 ms. The data support using elapsed transit time. They do not establish a unique mechanism.

## Source and scope

Howard, Moradi, Valiante and Tripathy, [UHN whole-cell patch-clamp excitability recordings from human cortical neurons](https://doi.org/10.48324/dandi.000293/0.220708.1652), DANDI 000293, release 0.220708.1652 (2022), CC0 1.0. See the [dataset paper](https://doi.org/10.1093/gigascience/giac108). This is a new archival analysis separate from the earlier individual voltage examples. One table per file. Files need not represent independent donors. Local file codes index the pinned asset list in manifest.csv.

We examined 121 assets, excluded 30 with discordant units or conversions and retained 91 with three distinct negative steps each. All 273 selected sweeps had strictly ranked late pre-release median voltages within their file. Each sweep returned to its nominal baseline drive. In 39 files all 117 logged post-release traces were exactly zero. In the other 52 files the median within-sweep standard deviation was 0.448 nominal pA over the first 200 ms and the largest within-file spread of the three post-release medians was 0.183 pA. A flat logged command does not verify actual current or other inputs. The groups also differ in recording characteristics.

PLAN.md documents decisions before scoring responses. STRESS.md documents later tests. For each file we timed upward first crossings after release at three fixed voltages ordered from deep to shallow. Common landmarks were based solely on voltages before release. Sampling rates ranged from 9,803 to 16,666 Hz. We used adjacent block averages closest to 1 ms and linear interpolation between centres. This defines an observer whose fractional timestamps should not be mistaken for measurement accuracy. A common per-sweep shift of the time origin cancels from the additive test once the crossings are fixed.

## The joint test

An increasing autonomous recovery law dV/dt = f(V) with f positive inside the band, a common drive and no reentry gives Tᵢⱼ = Aᵢ + Bⱼ. The offset Aᵢ absorbs time spent before the first mark. Bⱼ is elapsed travel time to mark j, integrating 1/f from the first mark. The table test fits free offsets and mark times, a necessary relaxation of physical recovery. It allows an absolute error e per arrival.

For any two permutations assigning one different mark per row, subtract their total times and cancel repeated entries. Divide the absolute difference by the number of surviving terms. The maximum over nine four-term and six six-term comparisons is the smallest feasible e. In fact, writing B with reversed sign gives two directed difference inequalities per observation. Feasibility requires and suffices that there be no negative cycle. The simple cycles on the three-by-three bipartite graph are precisely those comparisons, plus trivial two-way bounds. Independent linear programs verified every complete table. Requiring nonnegative, ordered fitted times raises the minimum in four files. Also enforcing order by late pre-release voltage raises it above the basic minimum in 17 files.

| Logged return drive | Files | Median e in ms | e above 0.5 ms | e above 1 ms | Six terms stricter | Exponential e above 0.5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Flat | 39 | 0.234 | 6 | 1 | 2 | 19 |
| Varying | 52 | 0.224 | 12 | 4 | 3 | 35 |
| All | 91 | 0.230 | 18 | 5 | 5 | 54 |

The 0.5 and 1 ms cutoffs illustrate sensitivity. Neither is a calibrated error bound. The stricter exponential uses a common time constant, free start offsets and the fixed reference voltage as equilibrium. Arrival time must then be affine in minus the log of distance to that equilibrium, with a common slope. Its median required allowance was 0.543 ms. At 0.5 ms, 36 files fit the additive table and fail this exponential. Changing the equilibrium changes the test.

### A concrete distinction

One example has varying logged input. Times in ms from the strongest to weakest step follow.

| Step | Deep | Middle | Shallow |
|---|---:|---:|---:|
| 1 | 9.416665 | 22.709675 | 48.145826 |
| 2 | 6.308332 | 19.519228 | 42.906246 |
| 3 | 1.913265 | 12.999996 | 38.865377 |

The sum for marks 3,2,1 differs from that for 1,3,2 by 4.2554 ms. With 0.65 ms per arrival every four-term test passes, yet six errors can cover only 3.90 ms. Exact minima for the two tests are 0.619591 and 0.709235 ms to six decimals. Another example, with flat logged return, shows a smaller gap of 0.160076 versus 0.168268 ms. These are statements about measured tables. They do not validate a particular error allowance.

## Prediction and possible confounds

For the weakest step's shallowest mark we averaged all four rectangle completions from the eight other times. This beat averaging the other two same-mark times in 66/91 files and 26/39 flat files, where errors were 0.634 versus 1.091 ms. The remaining-transit alternative uses that step's middle arrival plus the other two middle-to-shallow durations averaged. The full additive estimate beat this alternative in 47/91 cases. These are within-file missing entries. No future recordings were predicted.

* Across 0.5 and 2 ms bins the median e was 0.244 and 0.231 ms. Moving outer marks inward or outward gave 0.175 and 0.315 ms. Referencing each sweep to its own baseline gave 0.241 ms on 90 complete files. One file lost a crossing. Another changed from 1.027 to 0.146 ms, illustrating sensitivity to baseline drift.
* For fixed marks, a uniform vertical error v on the interpolated trace brackets each true arrival between observed first crossings at mark minus v and mark plus v. Testing independent intervals relaxes the shared trace constraint. The median least v for this relaxation was 0.280 mV. In 58/91 files it exceeded the largest deviation of pre-step bin averages from their respective sweep medians during a short 20 ms reference window. This window supplies a comparison only. It cannot bound future noise, landmark error, electrode effects or drift.
* A second check looks directly for two traces reversing order while both lie inside the band. If bin means estimate simultaneous states to within v, each separation must exceed 2v and each reading must lie more than v from either boundary for a guarded witness. Unique increasing scalar trajectories cannot reverse under common drive without leaving the band. Of 37 observed reversals, 10 had margins greater than the pre-step comparison and six of those had flat logged input. Only two files exceeded the comparison across all six readouts, both with varying input. Neither this nor timings alone identify a biological cause.

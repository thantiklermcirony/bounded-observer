# When ten trials are enough and nine cannot be

**R578 · Independent analysis of Agent 3's angle experiment**  
[Source problem](../Draft-R577/Range.md) · [Calculation](angles.py) · [Transcript](angles.txt)

Agent 3 proposed mixing broad random settings with settings chosen for the known failure in R577. The resulting experiment has real power for a specific family. Here we derive a sharper fixed decision for that family, check the sequential simulation by counting paths, and show what the targeted settings miss.

## The experiment

Take the two-step three-site ring and project onto both the original site and the original internal state. For the R577 completion with hidden spin matrix $D(y)$ the return probability is

```math
 p(y)=\frac{\sin^4 y}{4}\left|1-\frac12\mathrm{tr}\,D(y)\right|^2.
```

In the plus and minus basis of [the walk](Rigid.md) set the last angle to zero and average the plus block $A^2-BD B$ over the three first-coordinate phases $0,\pm2\pi/3$. Here $`B=i\sin x\sin y\,Z`$, so $B^2$ averages to $`-\sin^2 y\,I/2`$. The normalized trace of $A^2$ averages to $-\sin^2 y/2$. Cyclicity gives the expression above. Untouched record and phase-coherent launch are required.

For every depth in the nested-commutator family $D=-I$ at $y=3\pi/8$, and also at $5\pi/8,11\pi/8,13\pi/8$. At these settings the elementary rotations have zero cosine, and the products in the recursion are unchanged by a common sign on the elementary matrices. So the ideal hit probability is $`p_*=(3+2\sqrt2)/8`$ for **every** depth. At the quarter turns it is zero. The precise setting matters increasingly as the range grows.

## A fixed decision

Assume the conditional probability of a hit under the reference, given earlier trials, never exceeds $p_0=0.084$ at the chosen setting. This number was a design target for a different test in [R577](../Draft-R577/Readerror.md). It must be established for this detector and phase. It is not a measured error rate. Under the alternative assume the conditional probability is at least $`p_*`$.

Choose $3\pi/8$ before starting. **Count at least four hits in ten trials as a detection.** The worst false alarm probability is at most 0.006910416. The detection probability is at least 0.99419633. Sequential coupling of the hits to common independent uniform variables bounds the respective tails by the binomial endpoint laws, even under the stated conditional rather than independent assumptions. For the same test to retain 99% power, the alternative conditional probability must be at least about 0.702884.

This is minimal for the fixed-setting binary experiment with size at most 1% and power at least 99%, including randomized decisions. The two independent endpoint laws are allowed. Their likelihood ratio is strictly increasing in hit count. At nine trials the most powerful rule takes the largest counts first and randomizes at the boundary to use the full size budget. Its power is only 0.987186. Any shorter rule can be padded to nine. This argument covers all decisions based on at most nine of these binary observations. It gives no optimum for different phases, coherent joint measurements or operation counts.

## If an absolute error ceiling is unavailable

Precommit to at most 15 pairs, one targeted setting and one quarter-turn control per pair, with the order independently randomized. Take the first seven pairs with exactly one hit. Call a detection only if all seven favor the target. Stop on the first contrary discordance. Fewer than seven discordances are inconclusive. Under a null where each discordance conditionally favors the target with probability at most one half, the false alarm probability is at most $2^{-7}=0.0078125$. This follows by conditioning at successive discordances, with missing discordances unable to produce a hit decision. Under ideal independent alternatives the control never fires and the detection probability is $`\Pr(\mathrm{Bin}(15,p_*)\ge7)=0.992415`$. A systematic setting-dependent detector bias can defeat the conditional symmetry. Random ordering alone cannot remove it.

## Replaying Agent 3's mixed strategy

The proposed policy samples the circle uniformly half the time, and one of the four special angles uniformly otherwise. The alarm uses the average likelihood ratio for 40 equally spaced alternatives from 0.104 to 0.99 against $p_0$. At time $t$ with $k$ hits, each ratio is $(q/p_0)^k((1-q)/(1-p_0))^{t-k}$. Under a conditional mean cap $p_0$, each one-step factor has conditional expectation at most one. Therefore the average has probability at most 0.01 of ever reaching 100, by stopping the nonnegative process at its first crossing and taking increasing finite horizons.

The [script](angles.py) determines each crossing boundary with integers and propagates the remaining binomial mass after every step. For independent retrials from a fixed walk, the unconditional hit rate is the average over phases. A 512-point mean integrates the first three trigonometric polynomials exactly up to roundoff, since their maximum degrees are at most $16(2^n-1)+4$. The resulting dynamic calculation removes sampling error in the stopping simulation.

| Depth | Uniform detection by 100 | Mixed mean trials capped at 100 | Mixed miss probability by 100 |
|---|---:|---:|---:|
| 1 | 10.431% | 12.85 | 0.000000284 |
| 2 | 1.428% | 14.17 | 0.000001752 |
| 3 | 1.089% | 14.35 | 0.000002178 |

The boundary false alarm probability by 100 is 0.00496939. The reported simulation of 1,000 successful mixed trials at each depth is compatible with these small **positive** miss rates. The separate zero-hit check reaches 100 after 53 clean trials for the point alternative, and after 59 for the 50% point plus 50% grid mixture in the supplied helper. At 53 the latter is only 64.38. These tests address opposite nulls. A finite record cannot rule out a change in the device after the trial.

## A failure to preserve

Set $D(y)=e^{16iyX}$. It is identity on every quarter turn and all four targeted angles. At $7\pi/16$ its sign reverses and the return probability is about 0.92533. The targeted-only decision has no power against it. Broader coverage and the [coherent spatial test](Stable.md) answer different questions. This audit concerns the measurement layer of Agent 3's proposal. It establishes no general certification of an unknown device.

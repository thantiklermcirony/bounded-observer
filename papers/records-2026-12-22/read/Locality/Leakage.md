[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Leakage.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can a change of memory actually establish?

[The earlier intervention](../Collective/Intervention.md) · [Apparatus](../Collective/Device.md) · [Independent checks](../../collection/Locality/leak.py) · [Numerical results](../../collection/Locality/leak.txt)

An observer deliberately changes its memory, then sees the next reading change. Did the memory affect what was measured? The writer could also have disturbed the sensor. And the trials on which memory actually directs the signal could be the ones on which the sensor is most reliable. We can separate these two problems.

**Result.** In the model below, three ideal match rates of 80%, 20% and 68% require at least **60%** of trials to use the designated memory path. All trials could use it. Allow up to five percentage points of disturbance in each arm and the lower bound becomes **50%**. Both limits are attained. A different question, discrimination between the two *pure* mechanisms even for the most adverse data, has a sharp boundary at **20 percentage points** of disturbance. These are predictions for a proposed apparatus. No observations of nature enter the calculation.

## 1. A third instruction and two sources of error

Read a sign $Y$. Only after storing it, activate one of three instructions, assigned independently of the hidden state. Keep the first reading on an isolated scorer. Write the memory to certainty in $Y$ (same), certainty in $-Y$ (opposite) or leave it as it was (sham). In the [six-label device](../Collective/Device.md) the new same instruction can swap labels $(0,3)$ and $(1,4)$ with a fourth instruction value. Record just whether the second reading agrees with $Y$. The new instruction supplies an extra check against selective routing.

Each trial has three hidden bits assigned before the choice of instruction.

* $B=1$ if the signal the sensor would receive under sham differs from $Y$. Under persistence this is the first sensor error. In the two-reading feedback design it is the error of drawing a new sign from the first posterior.
* $E=1$ if the final sensor flips its input.
* $T=1$ if the controlled memory supplies the signal on an active write. For $T=0$ the signal follows the sham path on either active instruction.

These bits may have **any joint distribution**. The same $T$ must route both active instructions. The same $E$ acts on both possible signs in this ideal reference model. This is a specified switch with a symmetric flip, an extra physical assumption. Random choice of instruction ensures the populations match across arms. It cannot by itself establish this switch model. Let $b=\Pr(B=1)$ and $e=\Pr(E=1)$ be separately calibrated marginals. The examples use $b=e=0.20$.

Write $S=[B=E]$ for the sham match bit. With $T=0$, both active match bits are $S$. With $T=1$, same gives $1-E$ and opposite gives $E$. The measured quantity of interest is $\lambda=\Pr(T=1)$, the fraction of trials routed through memory. It is neither an observer's posterior confidence nor a probability that a proposed theory is true.

## 2. Exact interval with arbitrary correlations

Let $p,m,s$ denote the ideal same, opposite and sham match probabilities. Write $c_{ij}=\Pr(S=i,E=j)$ and $x_{ij}=\Pr(S=i,E=j,T=1)$. From $s,b,e$ the four cells are fixed. With $w=(s+b+e-1)/2$,

$$
 c_{11}=w,\quad c_{00}=1-s-e+w,\quad c_{10}=s-w,\quad c_{01}=e-w.
$$

All four must be nonnegative. The two experimental differences are

$$
p-s=x_{00}-x_{11},\qquad s-m=x_{10}-x_{01}.
$$

The two pairs of cells are disjoint. A difference $a=x-y$ with $0\le x\le c$, $0\le y\le d$ is possible precisely when $-d\le a\le c$. In that case the minimum of $x+y$ is $|a|$. Its maximum is $c+d-|a-(c-d)|$, by applying the same minimum argument to the unused cells. Intermediate values follow by interpolation. Thus after checking both feasibility conditions,

$$
\boxed{
 |p-s|+|s-m|\ \le\ \lambda\ \le\
 1-|p+e-1|-|e-m| .
}
$$

Every value in this interval occurs in a population with the given rates. Allocate the selected masses $x$ to $T=1$ and the remainders $c-x$ to $T=0$. The cell labels reconstruct $B$ and $E$. This is a constructive proof of sharpness. The value of $b$ affects feasibility even though it disappears from the displayed endpoints.

For $p=.80,m=.20,s=.68$, the four cells in order $(00,11,10,01)$ have masses $(.16,.04,.64,.16)$. Selecting all gives pure feedback. Selecting $(.12,0,.48,0)$ instead gives exactly the same measurements with $\lambda=.60$. In the latter population all final errors occur off the controlled path. If $E$ is independent of $T$ the difference becomes $p-m=(1-2e)\lambda$, and the same rates force $\lambda=1$. That assumption carries real inferential weight.

## 3. What an imperfect boundary costs

Suppose the observed population probabilities $\tilde p,\tilde m,\tilde s$ each differ from their ideal values by at most $\delta$. This bounds the change of each binary score distribution in total variation. A sufficient condition is that an unwanted influence can change the score on at most a fraction $\delta$ in each arm. The changes may target the most informative trials. No independence between disturbances and errors is needed.

For general measured rates, minimize and maximize $\sum x_{ij}$ over the preceding cells with each ideal rate in its measured interval. This is a small linear program. Equivalently use the eight masses of $(B,E,T)$ directly, as in [the calculation](../../collection/Locality/leak.py). Every permitted shift in a binary probability can be realized by flipping an appropriate fraction of matches or mismatches in that arm.

For observed rates $(.80,.20,.68)$ and $b=e=.20$, the exact interval simplifies to

$$
\boxed{\max(0,.60-2\delta,.40-\delta)\ \le\ \lambda\ \le\ 1.}
$$

The first nontrivial bound comes from $p-m$. For the second, $S$ fails only if $B$ or $E$ is one, so $s\ge1-b-e=.60$. This gives $\lambda\ge s-m\ge .40-\delta$. For sharpness take these three ideal populations and interpolate linearly between successive rows.

| Allowed disturbance | Same $p$ | Opposite $m$ | Sham $s$ | Selected masses $(x_{00},x_{11},x_{10},x_{01})$ | $\lambda$ |
|---:|---:|---:|---:|---|---:|
| 0 | .80 | .20 | .68 | (.12, 0, .48, 0) | .60 |
| .20 | .60 | .40 | .60 | (0, 0, .20, 0) | .20 |
| .40 | .60 | .60 | .60 | (0, 0, 0, 0) | 0 |

The last row continues to work above .40. The all-selected example with zero disturbance gives the upper endpoint throughout. The final row is a concrete alternative explanation for the entire pattern. A persistent source with disjoint first and last errors has 60% agreement. Raising the same arm by .20, lowering the opposite arm by .40 and raising the sham arm by .08 reproduces the exact feedback table. A trusted sham alone cannot rule out a disturbance that only occurs on a particular write.

## 4. When can the two pure devices always be told apart?

Keep $b=e=.20$. Under pure persistence the opposite match probability is at least $.60-\delta$. Under pure feedback it is at most $.20+\delta$. There is a uniform gap exactly for $\delta<.20$. To see why the boundary cannot be improved by all three arms, take $s=.60$ in each mechanism. The two ideal tables $(p,m,s)$ are $(.60,.60,.60)$ and $(.80,.20,.60)$. Both allow the observed table $(.70,.40,.60)$ at disturbance .20. Draw $Y$ fair independently of the error and routing bits, and make disturbances symmetric between the signs. Then the full pair laws agree on each instruction. Even adaptive repetitions on independent preparations cannot distinguish those two examples. This conclusion covers the specified three choices and readouts.

There is no contradiction with the .40 boundary above. At .20 some tables become ambiguous. It takes .40 for the particular ideal-looking feedback table in §3 to admit pure persistence.

**A finite decision rule.** Run $n$ opposite trials with fresh preparations. Call persistence for at least $k$ matches. Under either pure hypothesis require the corresponding probability bound to hold even conditional on all preceding trials. The resulting error probabilities are bounded by

```math
\Pr(\mathrm{Bin}(n,.20+\delta)\ge k),\qquad
\Pr(\mathrm{Bin}(n,.60-\delta)<k).
```

To prove this, generate each match by comparing a fresh uniform random number with its conditional probability. Compare those same numbers with the constant endpoint. The counts are then ordered trial by trial. Either worst case is attained by independent trials at its endpoint. Arbitrary dependence with only a single pooled calibration guarantee would invalidate this step.

| Disturbance cap | Opposite trials $n$ | Threshold $k$ | False persistence | False feedback |
|---:|---:|---:|---:|---:|
| 0 | 17 | 7 | 3.77% | 3.48% |
| .05 | 29 | 12 | 3.90% | 4.86% |
| .10 | 67 | 27 | 4.66% | 4.32% |
| .15 | 262 | 105 | 4.97% | 4.76% |
| .18 | 1,632 | 653 | 4.99% | 4.90% |
| .19 | 6,512 | 2,605 | 5.00% | 4.95% |

The first valid count for both errors at most 5% is shown for deterministic thresholds on opposite trials alone. Percentages are rounded. Calibration and sham trials cost extra. The [earlier ten-trial result](../Collective/Intervention.md) uses independent errors within each preparation and constrains average classification accuracy under a fair prior. Here both directional errors are controlled separately even when the two flips are correlated. A mixture or an unmodelled mechanism need not be either pure device.

For a partially routed population, use the interval in §3 instead. With independent repeats and $n_j$ trials per arm, one conservative simultaneous $1-\alpha$ confidence region expands each empirical rate by $\delta+\sqrt{3/(4n_j\alpha)}$ before the linear program. Each mean has variance at most $1/(4n_j)$. Applying the second-moment bound to each squared deviation and adding the three failure probabilities proves coverage. Tighter predeclared intervals can improve precision. Uncertain calibration rates require their own simultaneous intervals and probability budget. An empty feasible region signals a failed premise or a statistical fluctuation.

## 5. How could an observer justify the disturbance cap?

In a finite apparatus compare a specified ideal Hamiltonian $H(t)$ with the actual $H(t)+L(t)$, including the unwanted coupling during the write, propagation and scoring. Let $U,V$ be their unitary evolutions from the same initial state and use the same final score measurement. Differentiating $U^\dagger V$ and integrating gives

```math
\|V-U\|\le\frac1\hbar\int\|L(t)\|\,dt .
```

The norm is the operator norm. For a pure input the maximum change of an event probability equals the positive eigenvalue of the difference of the two output projectors, $\sqrt{1-|\langle U\psi,V\psi\rangle|^2}$. This is at most $`\|(V-U)\psi\|`$. Convex averaging extends the probability bound to mixed inputs. Thus a uniform integrated coupling below $`0.20\,\hbar`$ suffices for the pure-device separation **if it covers all score disturbances**. The operator bound can be very loose, especially for terms that merely change a global phase. It supplies no numerical estimate of a real apparatus. Initial-state errors, clock selection and detector changes must also be bounded before using the table.

A practical protocol would interleave all three instructions at matched times and energies, hide the first record from the writer except for the intended control, and include runs where a separate switch locks the input to a known sign. Also test deliberate faults of known strength. Monitoring a reference line can expose a shared disturbance. A quiet reference alone cannot bound a coupling specific to the active signal line. Transferring a measured bound from controls to the live device requires independent physical justification.

The most consequential distinction is between evidence that a **write matters** and evidence about **which physical path carries its effect**. The first is accessible to randomized comparisons. A claim about the second needs a boundary one can defend quantitatively.

### Reproduction

Run `python -B leak.py` with NumPy and SciPy. [Results](../../collection/Locality/leak.txt) compare the closed interval with direct optimization over eight hidden masses for 240 synthetic cases, check the sharp constructions with rational arithmetic at 41 disturbance values, and scan the thresholds up to 10,000 trials. The calculations are design studies. No laboratory fit or inference about subjective experience is involved.


# Can the observer check the switch it relies on?

**R358 · Prospective test with its own calibration**

[Two-step result](Quarter.md) · [Longer records](Access.md) · [Proof components](Reference.lean) · [Lean output](Reference-log.txt) · [Counts and decision rule](reference.py) · [Calculation](reference.txt)

The [two-step test](Quarter.md) depends on the imaginary part $d$ of the mean phase applied to one site. A label on a switch cannot establish that the switch works. There is a way to check it without knowing the calibration state or exactly what the calibration detector responds to. A shorter check can give the wrong answer when two nominally identical instructions share an error.

## One use at a time

Supply a calibration path. Prepare an unknown but fixed state with support on the two sites, apply a chosen phase once, and read an unknown but fixed binary detector. It can include a fixed recombination operation. The only dependence of this path on the setting must be the phase applied between the two site subspaces. Use the same phase distribution as in the main test, independent of the state. Idle and sign must be trusted operations. Internal memory, a different switch when the device recognizes calibration, or a signal reaching the detector by a second route can invalidate this inference.

For a unit phase $u+iv$ the click probability has the form

$$
a+ux+vy.
$$

Indeed the diagonal site blocks of any input density matrix remain unchanged, and the two off-diagonal blocks are multiplied by the phase and its conjugate. A fixed binary effect applied to that matrix has the stated real form. For the two mathematically possible phases $i,-i$ both $a+y$ and $a-y$ are probabilities. Hence $|y|\le1/2$, even if those settings have never been produced. The measured probabilities for idle, sign and the third gate satisfy

```math
p_0=a+x,\qquad p_\pi=a-x,\qquad p_*=a+cx+dy.
```

It follows that

```math
|d|\ \ge\ 2\max\{0,\ p_*-\max(p_0,p_\pi),\ \min(p_0,p_\pi)-p_*\}.
```

Indeed $a+cx$ lies between the first two probabilities. The bound is sharp. Launch an equal superposition of the two sites and test for the state after an ideal positive quarter turn. The first two chances are both $1/2$ and the third is $(1+d)/2$. This is one possible calibration experiment. The inference itself never uses the preparation or detector coordinates.

This is the essential extra resource. A completely flat table in the two-step test alone has no way to certify that the phase switch works. The reference path must let an interference effect survive. If calibration fails, the state, the detector and the switch all remain possible causes.

## One complete design

Select this design in advance. Use the same fixed nominal model and the conditional event allowance of 0.005 defined in [Quarter](Quarter.md) for **every** calibration and main row. The calibrated quantity must transfer to the main experiment. Do not pick the detector sign, omit settings, discard trials, repeat until passing or choose among the designs after seeing the data.

| Trial type | Launches | Preselected acceptance interval |
|---|---:|---|
| Calibration idle | 1,000 | At most 560 clicks |
| Calibration sign | 1,000 | At most 560 clicks |
| Calibration third gate | 1,000 | At least 980 clicks |
| Read halfway and at end | 700 | Each of four joint counts at least 130 |
| Idle halfway | 700 | Final home count from 304 through 396 |
| Sign halfway | 700 | Final home count from 304 through 396 |
| Third gate halfway | 700 | Final home count from 304 through 396 |

Only if **all** requirements hold, reject the class of pure reversible devices with total dimension at most three under the specified access assumptions. All other results are inconclusive. The 5,800 launches include calibration. This design stands alone. It does not require the separate 1,600 launches in Quarter.

### Error calculation

Write $B(n,k,p)$ for the probability of at least $k$ successes in a binomial sample of size $n$ and chance $p$. The same conditional comparison argument as in [Quarter](Quarter.md) applies.

1. If $|d|\le0.70$, either $`p_*\le0.96`$ or one of $p_0,p_\pi$ is at least $0.61$. Passing calibration has probability at most the larger of $B(1000,980,.965)$ and $B(1000,440,.395)$. The second expression counts nonclicks.
2. Otherwise the [sharp inequality](Quarter.md) forces an error greater than 0.12 for a small device, since $.70^2(.25-.12)>4(.12)^2$. Passing the main test has probability at most the larger of $B(700,130,.135)$ and $B(700,304,.385)$.
3. These are mutually exclusive parameter cases. Take the maximum. The probability of falsely excluding a compliant small device is **below 0.433%**.
4. For the target table with the ideal calibration probabilities $(1/2,1/2,1)$, the failure probability is at most
   $2B(1000,561,.505)+B(1000,21,.005)+4B(700,571,.755)+6B(700,397,.505)$.
   This is **below 0.413%**. Weaker calibration or a different target has no such power guarantee.

[Exact arithmetic and a count scorer](reference.py) implement the rule. The error rates are design bounds. Passing a rule cannot certify that the hardware satisfies the assumptions behind the rule.

## Why doubling a pulse can mislead

Another design compares an idle trial to a trial with two independent uses in succession, without intermediate dynamics. The effective mean is then $(c+id)^2$. Since $a+ux+vy$ is a probability all around the unit circle, $\sqrt{x^2+y^2}\le1/2$. Thus the click contrast is bounded by

$$
\Delta\le \tfrac12|1-(c+id)^2|\le(1+d^2)/2.
$$

The last inequality follows by squaring and using $c^2+d^2\le1$. It is tight at $c=0$ with an equal launch and a return test. This option needs phase draws independent **within a pair**.

Suppose a hidden fair coin chooses $+i$ or $-i$ just once for both pulses. The single-pulse mean is zero but the product is always $-1$. The two-pulse calibration can now pass perfectly, while the single-pulse two-step test can be copied by a two-dimensional unitary. This is why the single-use design above is preferable when the switch may remember a previous setting. It still requires stable behaviour between the calibration path and main path.

For comparison, with independence assumed, use 1,000 idle and 1,000 paired calibration trials, allowing at most 20 total errors relative to deterministic click and no click. Also require the [1,600-launch main rule](Quarter.md). If $|d|\le.95$, the sum of the conditional error lower bounds over the calibration schedule is at least $M=1000(1-(1+.95^2)/2-.01)=38.75$ after drift. Use the nonnegative part of each individual lower bound. For $u=20/M$, iterating conditional expectations gives $\Pr(S\le20)\le u^{-20}\exp(-(1-u)M)$ for the number of errors $S$. This is below 0.4%. For larger $|d|$ use the main rule. At the ideal deterministic reference, calibration failure is at most $B(2000,21,.005)$, below 0.1542%. The combined 3,600-launch option has false exclusion below 0.4171% and ideal target failure below 0.8713%. The correlated-pulse example invalidates this option's independence premise.

## Scope

[Lean](Reference.lean) checks the one-sided calibration inequality used by the design, its numerical cut, the main lower-bound arithmetic and the squared paired-phase inequality. The quantum reduction and statistics are written arguments with numerical and exact arithmetic checks. No device has been built or tested here. [A finite realization](Movement.md) supplies the operations with an engineered clock. Renewal remains open. [Hidden control correlations](Context.md) can also defeat transfer.

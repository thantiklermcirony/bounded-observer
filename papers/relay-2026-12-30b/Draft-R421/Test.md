# Can one stop rate explain two counts?

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Proposed experiments**

[Guide](README.md) · [Angle](Angle.md) · [R420 pointer](../Draft-R420/Pointer.md) · [Calculation](test_rates.py) · [Output](test_rates.txt)

**A 2,000-trial design can reject one common rate with less than 0.743% false alarm risk.** For the specified two-rate alternative the miss risk is below 0.675%. There is no assumption on the energy spectrum for the false alarm bound. The experiment asks whether one rate could explain both records. It cannot certify a constant rate from agreement or identify why a rejection occurred.

## Two drives and one pointer per launch

Use the [R420 model](../Draft-R420/Dependent.md). Each launch starts a fresh pointer at $+Z$, evolves with $(d Z+l X)/2$ for an unrecorded exponential wait at rate $R>0$, then measures one Pauli axis. Here $d=D-u$ is an unknown detuning difference. The two event probabilities conditional on the hidden sector are

$$
 F=\Pr(Z=-1)=\frac{l^2}{2(d^2+R^2+l^2)},\qquad
 P=\Pr(Y=-1)=\frac12+\frac{lR}{2(d^2+R^2+l^2)} .
$$

The weak drive gives a flip most easily for slow stops. The strong drive gives a large transverse signal for a much faster range of stops. Preselect $u=0$ in both arms, interleave the settings and record every launch.

| Drive $l$ | Event | Launches | Required count |
|---:|---|---:|---:|
| 0.24 | $Z=-1$ | 800 | at least 32 |
| 8 | $Y=-1$ | 1,200 | at least 738 |

**Reject only when both thresholds are met.** Allow each actual drive to depart by 1% from its setting. Allow a further absolute error of 0.005 in each conditional event probability, covering all other unmodelled preparation, stopping and readout effects together. The bounds must hold given the preceding record and chosen setting. A fresh conditional exponential wait suffices for the timing assumption. Validate the drive range, axis signs, reset and detector budget separately. The launch count excludes such calibration.

Split possible common rates $r$ at 1.2. In either arm the relevant probability is largest at $d=0$.

* If $r\ge1.2$, even the largest weak drive gives $F+0.005<0.025$.
* If $r\le1.2$, the strong drive exceeds $r$. Its largest $P$ occurs at the smallest drive and the largest permitted $r$, giving $P+0.005<0.580$.

These inequalities hold pointwise for every $D$. At least one arm therefore has a small upper tail. With $`U(n,k,p)=\Pr\{\mathrm{Binomial}(n,p)\ge k\}`$, the probability of a false alarm is at most

```math
 \max\{U(800,32,0.025),U(1200,738,0.580)\}<0.00743 .
```

The maximum works because each fixed common rate selects a valid arm before observing the counts. For conditional event probabilities bounded above by $p$, generate each binary event with a fresh uniform variate and its conditional threshold. Raising the threshold to $p$ only adds events and yields binomial counts. Lower bounds work in reverse. The two arms need no independence from one another.

## What it can detect

For a synthetic target launch three independent equal-weight energy draws from $`\{0,1\}`$. Then $D=E_1+E_2-2E_3$ has masses $(1,2,2,2,1)/8$ in order from $-2$ to 2. Use $R=0.2$ at $D=0$ and $R=5$ elsewhere. The predicted probabilities are 0.07457 and 0.66800. The power guarantee permits the following wider conditional bands.

* In the weak arm at least 0.24 of the mass has $|d|\le0.01$ and $R\le0.21$. At the minimum drive 0.2376 this gives $0.24 F(0.01,0.21,0.2376)-0.005>0.062$, writing the arguments in the order $d,R,l$.
* In the strong arm at least 0.74 has $|d|\le2.01$ and $4.9\le R\le5.1$. On this part, $lR/(d^2+R^2+l^2)=1/[2+((l-R)^2+d^2)/(lR)]$. Use $|l-R|\le3.18$ and $lR\ge7.92\cdot4.9$. Everywhere else $P\ge1/2$. Even after subtracting 0.005 the mean exceeds 0.651.

A miss requires at least one low count. The sum of the two lower tails at 0.062 and 0.651 is below 0.00675. [Exact integer sums](test_rates.txt) check both risk bounds.

With one stable rate distribution the same split gives **lower bounds on the mass on each side**. For actual recorded-event probabilities $f,p$,

$$
 \Pr(R<1.2)\ge\frac{f-0.025}{0.480},\qquad
 \Pr(R>1.2)\ge\frac{p-0.580}{0.175}.
$$

Use the universal upper limits $F\le1/2$ and $P\le3/4$, add 0.005 and mix with the respective null bounds. At the nominal target probabilities these bounds certify over 10% slow and 50% fast. For data substitute simultaneous lower confidence limits for the probabilities. Raw sample fractions alone have no such guarantee.

## A separate control for detector drift

The [angle example](Angle.md) uses the same energy draws with $R=0.2$ for $D\le0$ and 5 otherwise. Here one fixed detector axis suffices. Set $l=1$ and measure

$$
 M=(231 Z-520 Y)/569 .
$$

The coefficients have squared sum one. For a fresh unevolved $+Z$ reference the probability of $M=+1$ is $q=400/569$. In any sector the driven pointer gives

```math
 \Pr(M=+1)-q=\frac{520}{569} F\,(R-231/520).
```

Every constant rate puts both detunings on the same side of the reference, allowing equality. At $u=-1,2$ the alternative gives 0.680429 and 0.723138, straddling $q=0.702988$ by more than 0.020 each.

Make each block three fresh trials in uniformly random order. Let $L,C,H$ be the binary plus outcomes at $u=-1$, the reference and $u=2$ respectively. Use 175,000 blocks. Reject when **both** sums of $C-L$ and $H-C$ reach 1,575. Each difference has range $[-1,1]$.

The detector may report a plus probability $f_i+s_i p$ for true probability $p$ in slot $i$, with $s_i\ge0$. Its response may change between slots and blocks. Conditional on earlier blocks the slot responses must be independent of the blind assignment and the fresh hidden sectors, with no carryover from the chosen order. Random assignment then averages the same offset and slope for all three labels. The offset cancels. Allow an additional absolute error of 0.001 in each conditional **mean difference** after that cancellation, including any drive error. Under a constant rate at least one fixed difference has mean at most 0.001 in every block. For power require the stated target law in every slot and a mean slot slope of at least 0.90 per block. Both target differences then exceed $0.90\cdot0.020-0.001=0.017$.

The threshold mean is 0.009. The one-sided Hoeffding bound for conditionally bounded differences gives $\exp[-175000(0.008)^2/2]=e^{-5.6}<0.00370$ for each required tail. Thus false alarm risk is below 0.370% and miss risk below 0.740%. This version spends more launches to tolerate a drifting baseline.

## Where these guarantees stop

Choose one protocol before seeing its data. A setting-dependent trigger, faulty couplings, nonexponential waits or selective losses could also produce a rejection. Rates varying independently of the energies can give inconsistent apparent rates. Neither protocol isolates dependence.

Correct single-trial marginals alone are insufficient. For the two-drive test take $D=0$ and $r=1$. Generate every reported event using the **same** hidden uniform variate below the appropriate event probability. Each marginal is exact, yet both thresholds are crossed with probability 0.02723. This fault violates the conditional bounds. Blind controls, independent resets and checks for shared timing and reporting faults matter.

All numbers are synthetic. The calculations concern specified alternatives and make no uniform power claim against arbitrarily small variations in the rate.

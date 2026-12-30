# Count opportunities as well as failures

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written inference rule**

[Guide](README.md) · [Detector](Gate.md) · [One-spin design](Local.md) · [Calculation](count.py) · [Output](count.txt)

A detector that stays quiet can mean either that the proposed law is right or that the detector never had a chance to see a difference. The two references distinguish these possibilities statistically. The protocol can wait until enough opportunities have accumulated. It does not need the times between observations.

## 1. What counts as a wrong prediction?

Fix $K$ before collecting the data. Choose a tolerance $0<\epsilon<2$, horizon $T_0$ and false acceptance risk $0<\alpha<1$. A bad candidate here means that at some $|T|\le T_0$, some active contraction has normalized Hilbert–Schmidt evolution error greater than $\epsilon$. In particular this includes any normalized trace response error greater than $\epsilon$. Fix one design and put

```math
 \lambda=
 \begin{cases}
 \epsilon^2/[32C(2gT_0)^2] &\text{for the swap},\\
 \epsilon^2/[24 n F_m(T_0)^2] &\text{for the random local axis}.
 \end{cases}
```

Use the functions defined in [Gate](Gate.md) and [Local](Local.md). For a finite menu of rates with a common physical horizon take the **minimum** over the chosen rates. Use independent fresh preparations with the same law and the required setting weights. Inspection times can be arbitrary given the past, subject to the common-time and independence rules of those designs. For the local design, the inspection law must be common to the axes for each rate. An unknown fixed time is allowed.

On every such trial under a bad candidate, the conditional probabilities of red and green satisfy
$$
 p\ge\lambda r .
$$
This follows pointwise for the tested time and hence for arbitrary permitted mixtures. An ideal matching candidate has $p=0$ at every time. The experiment cannot generally claim equality after observing finitely many outcomes.

## 2. Two counters and a stop

Count every trial including coincidences. In the ideal design, reject exact agreement upon the first red. Otherwise certify the prediction tolerance when green has occurred

```math
 m_*=\left\lceil\frac{\log(1/\alpha)}{\log(1+\lambda)}\right\rceil
```

times. A red on the same trial takes priority. Any finite cap on trials is allowed. If neither condition occurs before the cap, report **inconclusive**. The chance of ever certifying a bad candidate is at most $\alpha$.

For a proof let $R,G$ be red and green indicators on the next trial. For any fixed $0\le a<1$ set $b=1+(1-a)\lambda$. The conditional mean obeys
$$
 \mathbb E[a^R b^G]
 =1-(1-a)p+(b-1)r-(1-a)(b-1)\Pr(R=G=1)
 \le1 .
$$
Use $0^0=1$ for a counter with no red. This calculation does not require independent red and green on a trial. Multiply these factors starting from one and freeze the product when it first reaches $1/\alpha$. By induction at every finite step its expected value is at most one. The probability of crossing by that step is at most $\alpha$. Taking the increasing union proves the ever-crossing statement. With $a=0$ this is precisely the stopping rule. With $a>0$ it allows some reds at the price of a larger green count. The same confidence claim covers all observables and times in the horizon because the bad-candidate implication was simultaneous. Selecting new candidates from these same records would require additional control of errors.

## 3. Calibration errors

Suppose known conditional absolute errors of at most $\beta_p,\beta_r$ separate the real red and green probabilities from the ideal values on a common allowed trial. Set $d=\beta_p+\lambda\beta_r$. On a bad candidate the observed probabilities now obey $p\ge\lambda r-d$. Divide each trial's factor by $1+(1-a)d$ and repeat the proof. For fixed bounds the running evidence is
$$
 \frac{a^{N_R} b^{N_G}}{[1+(1-a)d]^N}.
$$
Store the trial count as well as the red and green counts. With nonzero uncertainty, red alone need not reject exact physical agreement. The cost of calibration can swamp the signal. Even perfect strings of green with no red cannot raise the displayed evidence above one if $d\ge\lambda$. [Calibration](Calibration.md) tests one way a small mismatch can matter. A bound on the rates alone need not supply a uniform probability margin for unbounded waits.

## 4. A prospective test and its limits

For $\epsilon=0.1$, $\alpha=0.05$, $2gT_0=1$ and a swap test, $C(1)^2=10$ and $\lambda=1/32000$. The threshold is **95,865** green readings, with no red. This counts informative readings. At inspections with $2gt=\pi/2$ all trials are green. At $2gt=\pi/4$ only a quarter are green in expectation. When every inspection is blind even infinite repetition gives no certificate. See [Menu](Menu.md) for a way of improving the opportunity rate over a chosen range. All numbers are design calculations.

The protocol does not charge for the number of sites touched by the full swap. It is a different experiment from [R433](../Draft-R433/Record.md). A small count under one access assumption cannot establish that the same performance is available to a device with different interactions. Nor is the guarantee a bound on generator error in a rare unprepared sector. It controls free normalized trace predictions in the model.

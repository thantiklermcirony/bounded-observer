# What can the reader do to a passing record?

**R74 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [End-to-end runs](Arrival.md) · [Time evolution](../Walk/README.md) · [Exact sources](../Sharp/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Experiment.lean) · [Compiler](Lean-log.txt)

The first station has written a record. The second station has the option of changing its motion when they meet. Could the second station consume the record, split it or divert it? We did not require this operation to copy the word forward. Instead we imposed the same gravitational and clock equations on the collision itself.

**Result.** In the specified model a passive reader has to let the entire passing charge continue. For the exact R73 discrete spectrum and expansion history, even a reader able to draw additional charge from the clock cannot change a nonzero word. An extremely small change in the expansion history defeats this second conclusion. We retain both results and a counterexample.

## 1. The price of consuming a record

Adopt the [R73 clock, wave and charges](../../R73/Record/README.md) and its positive spectrum
$$
E(x)=d(x-x^2/2),\quad d=2/147,\qquad 0\le x\le1/4.
$$

Consider the reader with bottom $S=(16,0)$, sides $L,R$ and common future $N=(18,0)$. The edge $SR$ brings the record of charge $f$. The other input brings zero. Let the outgoing $LN$ carry any charge $u$ and $RN$ carry $v$ in the same interval, both priced by $E$. The comparison meter is neutral. Keep the wave update, edge bases and timing offsets as specified. There is no other sink, clock or branch-dependent source in this test. Write the material clock values as $s,l,r,n$ and its two step multipliers as $k_-,k_+$. Charge conservation requires
$$
k_-(l+r-2s)+f=k_+(2n-l-r)+u+v.
$$

Subtract the price of route $SRN$ from $SLN$. The wave cancels by its own local identity. Factor the clock differences of squares and use the charge equation. The residual, which must vanish, is
$$
R=E(u)-E(v)-E(f)+\tfrac12(l-r)(u+v-f). \tag{1}
$$

Here $t=l-r=cdf$, where $c$ is the clock transfer factor. Thus $0\le t\le d/4$. Over the whole charge interval the function $E(x)+tx/2$ has slope at least $3d/4$, and $E(x)-tx/2\ge3dx/4$. If $u\le f$, it follows that
$$
R\le-\tfrac34 d(f-u+v).
$$

This proves $u\ge f$ for any allowed exit. If the reader creates no extra total carrier charge, $u+v\le f$ forces $u=f,v=0$. Even losing just one charge bin from the continuing carrier incurs an absolute discrepancy at least $3.89\cdot10^{-8}$ in the scale equation. For the nominal negative unit curvature example complete absorption gives a discrepancy of about 0.0016441.

This is a conditional statement about charge and price. Orthogonal words are identified with distinct charges. Additional unpriced internal degrees of freedom could still change. A claim about all physical memories would require a separate argument.

## 2. When an active reader is allowed

Suppose the outgoing words are integers $a,b$ and the incoming word is $j$, all from 0 through 65,535. Charges equal words divided by $M=262144$. The specified expansion history gives
$$
c=\prod_{i=74}^{80}\frac{2i}{2i+1}
=\frac{6505915187200}{6807669190977}=p/q .
$$
Multiply (1) by $2M^2q/d$. With $P(x)=x(2M-x)$, path consistency becomes the integer equation
$$
q[P(a)-P(b)-P(j)]+p j(a+b-j)=0.
$$

The product $j(a+b-j)$ has absolute value below $q$ and must be divisible by $q$, since $p,q$ are coprime. For $j>0$ this forces $a+b=j$. Section 1 then applies. If $j=0$ the equation requires only $a=b$. The clock can fund a new pair.

[Lean](Experiment.lean) checks the charge elimination, continuous bounds, the conversion to the integer polynomial and the actual nonzero-word theorem **wordForced** using the numerical spectrum. The transfer formula and choice of measurement sector are supplied separately. The output in a coherent superposition obeys the same restriction branch by branch if each outgoing configuration is constrained, the incoming field endpoints are retained as specified and the old word is distinguished by the side-clock record. A law for expectations alone cannot enforce this conclusion.

### An exact failure under a tiny change

Take $j=31763$. Replace $c$ by $1092570607/1143245659$, a decrease of about $4.54\cdot10^{-9}$. This can be done by adjusting just the last free clock ratio and keeping expansion strict. The output $a=49815,b=17941$ then solves (1) **exactly** with extra charge drawn from the clock. The modified $n$ is determined by charge conservation. The outgoing time increments remain positive. The test concerns that local collision and does not claim the whole launch was unchanged under a new expansion history.

At the original $c$ the same alternative misses by only $5.14\cdot10^{-13}$. The smallest discrepancy guaranteed solely by the integer argument is about $1.45\cdot10^{-26}$. Both are below the detector tolerance. The robust part is the one-sided constraint on loss. The exact word result is sensitive to calibration and depends on the discrete spectrum. [See the rational test](check.py).

## 3. When does the internal report exist?

Use the [matched stationary state](../Sharp/README.md) with one copy of the clock on each side. Its individual cuts have equal probability. Let $K$ count up slopes among the first $m$ positions. The height at the origin equals $2K-18$. The two outgoing report wires at tick 18 are present precisely when $K\ge18$. The central edge stores that endpoint height. No global prefix measurement is required. By parity and the unit slope constraint a completed tip forces the rest of the needed cone to have been processed. In every such cut the same complete data unitary has acted.

Counting the choices on the two halves gives
$$
p_{\rm ready}=\frac{1}{D}\sum_{k=18}^m \binom{m}{k}^2.
$$

| Half length $m$ | Physical updates | Idle moves on a complete forward path | Probability ready in the exact stationary state |
|---:|---:|---:|---:|
| 18 | 153 | 171 | $1/9075135300$ |
| 32 | 153 | 871 | 0.22679012 |
| 64 | 153 | 3943 | $1-9.06\cdot10^{-8}$ |
| 96 | 153 | 9063 | $1-2.82\cdot10^{-20}$ |

The [meter bound](../Meter/README.md) is below $2\cdot10^{-18}$ on a completed experiment with the stated tolerances. The joint probability of an absent, invalid or incorrect report on the matched history at $m=96$ is below $2.03\cdot10^{-18}$ by adding the unready probability. This is an ideal mathematical design bound for a specified input encoded in that state. Enlarging the clock increases the amount of history holding a completed report. It does not add statistical evidence for the model or accelerate the moving run.

## 4. Readiness has a cost even in a stationary solution

A sharp state with the first clock projected only onto ready cuts would have zero probability on some allowed cuts. [Uniformity](../Sharp/README.md) rules this out. Thus asking for a definite ready value by projective measurement disturbs at least one constraint. A record already correlated inside the state and a later external projection are distinct operations.

For the matched history the disturbance can be found exactly. Only the central exchange changes $K$. There are $`N_*=\binom{m-1}{17}^2`$ undirected crossings of the threshold, since a forward crossing needs 17 ones in the first $m-1$ places, then a zero and a one. Let $Z$ be the number of ready cuts. Project onto readiness and normalize. In the basis without the data gates, cancellation survives on exchanges with both ends ready. On a crossing one term survives on each of two orthogonal output pairs. No other exchange gives those pairs. The central source residual norm is therefore

```math
\|L_{\rm center}\Psi_{\rm ready}\|=\gamma m\sqrt{2N_*/Z}.
```

This ratio to the largest exchange rate drops from $\sqrt2$ at $m=18$ to about $1.91\cdot10^{-10}$ at $m=96$. It never vanishes at finite size. This concerns selection on readiness alone. Projections onto an individual reported value can require further analysis. The exact code gives correlations and a price for projecting them. It supplies no theory of conscious access.

## 5. Reproduction

[The integrated replay](Arrival.md) tests all 153 physical cells, the three meter distributions at the nominal inputs and the two types of clock. It includes an incorrect wiring control. [The arithmetic script](check.py) verifies the exact passive and retuned examples, stationary count and projected norm. The [formal file](Experiment.lean) covers the collision algebra and the failure-budget inequality. The stationary measurement argument is analytic.

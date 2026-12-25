[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Echo/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the recorder work without being given the kinetic law?

**Daniel John Murray · R133 · Conditional control construction**

[Writer](../Writer/README.md) · [Proof steps](../../../../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R133/Echo/Echo-log.txt) · [Script](../../../../papers/signal-2026-12-25/Inside-R133/Echo/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R133/Echo/check.txt)

The [exact interaction](../Writer/README.md) contains the velocity function of the world it is supposed to test. Can we replace that table with the world's own free motion? On a regular patch the answer is yes to arbitrary accuracy **if** one can run a particular drift in both directions and apply clock-dependent potentials. The same recipe then works across kinetic laws. Access to that reversible drift is the price.

## Assumptions on operations

Use the reduced canonical pairs of the writer. Keep the landmark $s$ fixed and suppose the free **frozen** generator $F(q,d)=H_0(s,q,d)=W(q,d)/s$ is available as a reversible control. Running it for parameter $t$ sends $Y$ and $R$ to $Y+tX$ and $R+tX$, with charges fixed, where

$$
X=F_d=F_q=1/(s v_s).
$$

The apparatus need not know $X(q,d)$. It must know an upper bound $M$ and, to certify accuracy, a lower bound $m>0$ on the working patch. Assume clock units fixed, access to signed smooth potentials of $Y$ alone and sufficient resolution, stock and room for intermediate states. This is control on the reduced section. The actual evolving cosmological background does not automatically let one freeze $a$ or run the frozen generator backwards. Classical divisibility of charges is assumed.

## Replacing the table

Write $x=X/M$ and $P_N(x)=\sum_{r=0}^{N-1}(1-x)^r$. For $N$ positive, take the desired effective generator

$$
B_N=-\frac{Y}{sM}P_N(x).
$$

For the flow parameter $u$, Hamilton's equations give $dq/du=0$, $dd/du=P_N(x)/(sM)$ and so

$$
\frac{dW}{du}=xP_N(x)=1-(1-x)^N.
$$

Thus on any swept segment satisfying the bounds, for a signed setting $h$,

$$
|W(h)-W(0)-h|\le |h|(1-m/M)^N .
$$

The approximate flow moves in the same direction as the ideal step and goes no farther. A full guarded ideal segment suffices for this estimate. With no positive lower bound on $X$ this construction has no uniform relative accuracy. The estimate controls the displacement, not the slope of its error or the cost of controlling a device.

## Obtain each term from free drift and a clock kick

Drift for time $t/M$, apply a short potential kick, undo the drift. Canonical conjugation implements the transformed potential $Q(Y+tx)$. The inverse drift uses the **new** charge after the kick. Clock moments shifted this way generate the monomials needed above. For $r\ge0$,

$$
Yx^r = \frac{1}{(r+1)!}\sum_{j=0}^r (-1)^{r-j}{r\choose j}
  \big(Y+(j-r/2)x\big)^{r+1}.
$$

For $r>0$ the sum is an $`r`$th centered difference of a power. Iterating the fundamental theorem integrates its $`r`$th derivative over $r$ centered unit intervals, with a factor $x^r$. The remaining linear function averages to its central value. The case $r=0$ is immediate. The coefficient of $x^r$ in $P_N$ is $(-1)^r{N\choose r+1}$ by the binomial expansion. All timings and potential coefficients now involve only the bounds, $s$ and the chosen order.

For example, three distinct drift settings suffice at order three, using a common spacing for this special case.

$$
YP_3(x)=3Y-3\frac{(Y+x)^2-(Y-x)^2}{4}
 +\frac{(Y+x)^3-2Y^3+(Y-x)^3}{6}.
$$

Terms at the same argument can be combined in a single potential. The general script uses the centered formula above, including half-steps.

## The cost of adding the terms

The transformed potentials usually do not commute. Apply each for a half step, then in reverse order for the remaining half, and repeat with smaller steps. For fixed $N$ assume smooth fields with bounded derivatives on a compact neighborhood of all paths, including the intervening conjugations. Each complete symmetric step of size $z$ has linear term $z$ times the sum field $B$ and quadratic term $`z^2 DB\,B/2`$. To see the second statement, write the step as $I+zB+z^2D+O(z^3)$ and compose it with the step at $-z$, its exact inverse. The coefficient of $z^2$ gives $`2D-DB\,B=0`$. This matches the true flow through order two.

If the one-step discrepancy is at most $C|z|^3$ and the summed field has Lipschitz constant $L$, integrating the difference inequality gives flow amplification at most $e^{L|z|}$. Summing the errors for $b$ rounds gives at most $C e^{L|h|}|h|^3/b^2$ in state norm, before multiplying by a bound on the gradient of $W$ for the displacement error. For each fixed order, sufficiently small steps preserve a strict guard around the limiting path, provided the drift excursions themselves fit. Take the order first and the number of rounds second. Coefficients and drift excursions can grow quickly with order. There is no efficiency or finite-precision guarantee uniform in $N$.

## One setting, three laws

Use $s=1$, $W(0)=2$, $q=0$, $d=1$, $V(1)=0$, $M=4/5$, $m=1/3$. On $[1.6,2.4]$ the bounds hold for $k(w)=w^2/2$, $k(w)=w^3/6+2/3$ and $k(w)=2e^{w-2}$. All three start with the same speed and charge. The control code sends the same timings and potentials to each model. Only the simulated drift evaluates its own law.

For $h=\pm0.4$ the guaranteed displacement error of the **effective** generator at order eight is at most $0.4(7/12)^8<0.00537$. In the six examples the largest calculated bias was about 0.001743. The extra discrepancy from 2,048 symmetric rounds was below 0.000005 against a numerical integration of the effective flow. These last numbers are numerical comparisons. Entries displayed as zero may be below print precision. The [replay](../../../../papers/signal-2026-12-25/Inside-R133/Echo/check.txt) keeps both error sources separate, checks 450 rational pairs and checks the stock guard at every conversion. It does not certify physical precision.

[Lean](../../../../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean) checks the scalar recurrence, quantitative displacement implication and three-setting example. The general difference identity, canonical conjugation and product convergence are written arguments. The construction does not select a quadratic. In fact its success on rival kinetics is the desired control property. An autonomous implementation without a supplied reversible frozen generator and a microscopic quantum version of the conversion remain open.

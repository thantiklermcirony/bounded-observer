[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Cube/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Three backgrounds and one repeatable switch

**Daniel John Murray · Bounded Observer R129 · 25 December 2026**

[Lean proof](../../../../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R129/Cube/Cube-log.txt) · [Interval test](../../../../papers/signal-2026-12-25/Inside-R129/Cube/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R129/Cube/check.txt)

A switch adds an unknown positive amount. Try it at three ordered backgrounds, recording a phase before and after each addition. **The three pairs determine the positive inverse-power exponent exactly** within the stated model. The backgrounds need no known spacing. Even the scale of the switch can remain unknown.

## The observation model

Let the slope of a generator be proportional to $t^{-r}$ for $r>0$. Use a common reference $u>0$ and common positive multiplier $G$. Normalize the argument by $x=t/u$ and write
$$
   G(u^{-r}-t^{-r})=A(1-x^{-r}),\qquad A=Gu^{-r}.
$$
For a square-root generator $r=1/2$. For a logarithmic generator $r=1$. We assume signed, consistently unwrapped phase differences. The same multiplier, reference and switch increment must apply across all pairs. A meter returning only a folded probability needs a separate argument for this step.

At each $`x_0<x_1<x_2`$, all positive, measure at $x_i$ and $x_i+a$ for the same $a>0$. Suppose a rival reproduces all six values with exponent $s>0$, scale $B>0$, three potentially different backgrounds $`X_0<X_1<X_2`$ and a different positive step $d$. **Then $r=s$, $A=B$, $x_i=X_i$ and $a=d$.** The absolute unit $u$ remains undetermined.

For three positive additive switches take backgrounds $1,1+b,1+b+c$ and toggle $a$. These are the subsets empty, A, B, AB, BC and ABC, with the empty phase already zero. C and AC remain predictions. The theorem works even when some readings coincide. With only two switches there is no such general guarantee. For example, $r=1/2,A=1$ and both steps 24 give the same table $0,4/5,4/5,6/7$ as $s=1,B=12/13$ and both steps $13/2$.

## Proof

Interchange the two fits if needed so $r\le s$. Put $D=A/B$ and
$$
 Z(t)=1-D+D t^{-r},\qquad H(t)=Z(t)^{-1/s}.
$$
At each sampled argument, $Z$ is positive since it equals the rival argument raised to $-s$. It stays positive on the whole span by monotonicity. Matching the readings forces $H(x_i)=X_i$ and $H(x_i+a)=X_i+d$.

The function $H(t+a)-H(t)$ therefore has the same value $d$ at three distinct ordered positions. Rolle's theorem gives two points $`v<w`$ between successive positions such that
$$
 H'(v)=H'(v+a),\qquad H'(w)=H'(w+a).
$$
Set $k=(r+1)s/(s+1)>0$. Direct differentiation yields
$$
 H'(t)=\frac{rD}{s}\left[t^k Z(t)\right]^{-1/s-1},\qquad
 t^k Z(t)=(1-D)t^k+D(t^k)^{(k-r)/k}.
$$
Thus the equal derivatives force two equal-value pairs of the last expression. If $`r<s`$, then $\beta=(k-r)/k$ lies in $(0,1)$. Both chords of $z^\beta$, over $[v^k,(v+a)^k]$ and $[w^k,(w+a)^k]$, must have slope $(D-1)/D$. But both endpoints have moved strictly to the right. Strict concavity makes the second slope strictly smaller even if the intervals overlap. One can compare both chords with the chord from $v^k$ to $(w+a)^k$. This excludes every unequal pair of exponents.

If $r=s$, then $k=r$ and the expression is $(1-D)t^r+D$. A single equal-value pair at distinct arguments forces $D=1$. Strict monotonicity of the response now recovers every normalized argument, hence the step. The full exact uniqueness results are formalized as **Cube.six_readings** and **Cube.cube_identification**.

## A finite-error exclusion for the logarithm

Write the three observed pairs as $(l_i,h_i)$ in increasing background order. For a candidate logarithmic scale $p>\max h_i$, the numbers
$$
 M_i(p)=\frac1{p-h_i}-\frac1{p-l_i}
$$
would all have to agree. Indeed the reciprocal reconstructs the normalized argument divided by $p$. With both endpoints increasing, the ratio $M_j(p)/M_i(p)$ decreases with $p$ for $`i<j`$. Its variable factors are $(p-l_i)/(p-l_j)$ and $(p-h_i)/(p-h_j)$.

Find a single $q$ larger than all phase bounds at which both $M_0(q)$ and $M_2(q)$ exceed $M_1(q)$. Then every $p\ge q$ fails the first comparison and every smaller admissible $p$ fails the second. For intervals use the smallest possible outer gaps and the largest possible middle gap, taking opposite endpoints. Require the ordering itself to survive uncertainty. **Cube.log_gap**, **Cube.pole_order** and **Cube.log_separator** verify the exact comparison. Interval widening and the numerical examples are checked separately in Python. Failure to separate is inconclusive.

With $A=1$ and three unit loads, a separator $q=0.774$ works through an independent error of 0.001 on every phase. With loads $4,5,6$ a separator $q=0.860$ works through 0.0024. These are total allowances around exact synthetic phases. For two competing explanations of the same noisy readings, budget for both deviations from those readings. Run **python -B check.py** for five rational certificates, the two-switch ambiguity and controls.

## Where the inference stops

No positive error tolerance works uniformly down to arbitrarily small inputs. All phase differences can shrink below the resolution. Exact identification within the family cannot rule out functions that agree at the sampled points. In particular the physical assumption of a common additive step matters. At scale 1 a reciprocal model using $X=\sqrt{x}$ and the varying increment $\sqrt{x+a}-\sqrt{x}$ reproduces every square-root reading. The latter increment strictly decreases with background. This failure is undetectable if the switch is free to change strength at every use. The algebra alone supplies no physical mechanism ensuring repeatability.

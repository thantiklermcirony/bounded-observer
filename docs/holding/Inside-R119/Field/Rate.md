[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Field/Rate.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The exponential price of a menu of phase readings

[Setup](README.md) · [Finite precision](Precision.md) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R119/Field/check.py)

The same rate applies to two menus of positive energy gaps. With an arbitrary common energy unit $h$, take $g_i/h=2^i$ or $2^m+2^i$, $`0\le i<m`$. The latter fits inside a single octave.

For $`0<c<1`$ let $D_m(c)$ be the least number of occupied clock energies allowing sign success at least $(1+c)/2$ at every setting. This is one request per independently prepared trial. The clock is fixed before the setting is chosen. Assume unrestricted operations within energy sectors as in the [setup](README.md). The theorem counts spectral support without a width restriction. It does not price the control complexity of the pair rotations.

## 1. From continuous energy values to a finite cyclic problem

For probabilities $p$ define the shift affinity
$$
 J_k(p)=\sum_x\sqrt{p_x p_{x+k}} .
$$
The sum is taken on the integers or a finite cyclic group as indicated. Under a deterministic map commuting with the relevant translations the affinity cannot decrease. Group the sum into fibers and apply Cauchy–Schwarz on each fiber. A mixture's affinity is at least the mixture of affinities by the same inequality.

Round energies down after division by $h$. Integer translations act exactly on these bins, even across different fractional residues. The resulting integer law $p$ has no greater entropy or support, and its affinities dominate the originals. Conversely every finite integer law can be realized with a pure clock on that ladder after an overall shift. This proves exact reduction for the optimization.

Let $N$ have this integer law. For a block of $b$ consecutive binary digits starting at $s$ with $s+b\le m$, condition on $L=N\bmod 2^s$ and take
$$
       Y=\lfloor N/2^s\rfloor\bmod 2^b .
$$
The gap at $i=s+j$ fixes $L$ and shifts $Y$ by $2^j$ modulo $2^b$. Hence for the conditional laws $p_l$ of $Y$ given $L=l$,

```math
      \sum_l \Pr(L=l)J_{2^j}(p_l)\ge c,\qquad 0\le j<b .
```

Let $C_b(c)$ be the minimum of $\sum_a t_a H(q_a)$ over mixtures with weights $t_a$ of probability laws $q_a$ on the cyclic group of size $2^b$, subject to these same $b$ **mean** affinity constraints. Entropy is in bits. The convex hull of the vectors of $b$ affinities and entropy is compact, and at most $b+2$ laws suffice by the finite-dimensional convex hull theorem. Each block costs at least $C_b(c)$ bits of conditional entropy. The chain rule on $N\bmod 2^m$ gives
$$
                \log_2 D_m(c)\ge\lfloor m/b\rfloor C_b(c) .
$$
A mixture here is a distribution of conditional laws. The clock need not have a product structure.

## 2. One and two digits

On two residues the affinity $u=2\sqrt{a(1-a)}$ has entropy $f(u)=h_2((1-\sqrt{1-u^2})/2)$. For $y=\sqrt{1-u^2}$,

```math
 f'(u)=\frac{u\mathrm{atanh}\,y}{y\ln 2},\qquad
 f''(u)=\frac{\mathrm{atanh}\, y-y}{y^3\ln 2}
             \ge\frac1{3\ln 2}.
```

The inequality follows by integrating $z^2/(1-z^2)\ge z^2$ from 0 to $y$. Thus $C_1(c)=f(c)$ by Jensen and a two-point law. Endpoint values follow by continuity. The same argument using convexity across settings needs only mean sign success. This binary entropy function is familiar, for example from [Wootters' two-qubit formula](https://arxiv.org/abs/quant-ph/9709029). No entanglement assumption is used here.

On four residues let the even mass be $a$, the two within-parity affinities be $A,B$ and
$$
 u=2\sqrt{a(1-a)},\qquad v=J_2=aA+(1-a)B,\qquad j=J_1 .
$$
Unoccupied parities can be assigned arbitrary conditional laws. Entropy is $f(u)+a f(A)+(1-a)f(B)\ge f(u)+f(v)$. The four-edge sum gives
$$
 j=\frac{u}2\sqrt{(1+A)(1+B)}
 \le \frac{u}4(2+A+B)\le\frac u4(3+v).
$$
At the last step $A+B-v=(1-a)A+aB\le1$. Writing the square roots of the four masses in order as $x,y,z,w$ gives $j=(x+z)(y+w)$ and $v=2(xz+yw)$. The theorem *carry* in [Entropy.lean](../../../../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean) verifies the final inequality directly, including the boundary cases.

Set $d=f'(c)$, $r=1/(6\ln2)$ and $k=\min(d/(3+c),2r)$. By the second derivative bound, the entropy cost is at least
$$
    2f(c)+d(u+v-2c)+r\big((u-c)^2+(v-c)^2\big).
$$
Use $4j\le u(3+v)$ and the square of $u-v$ to obtain
$$
 c(1-c)\le (3+c)(u-c)+c(v-c)
        +\frac{(u-c)^2+(v-c)^2}{2}+4(c-j).
$$
Multiplying by $k$ and using $j\le u$ gives the affine entropy lower bound
$$
 2f(c)+k c(1-c)+(d+(1-c)k)(j-c)+(d-ck)(v-c).
$$
Both slopes are nonnegative. Averaging proves $C_2(c)\ge2f(c)+k c(1-c)$. The statements *tangent* and *mixture* check this algebra and averaging given the analytic premises. Pairing digits from the bottom and applying $C_1$ to a possible remaining digit proves the [announced finite bound](README.md). The positive correction shows that treating the binary decisions as independent requirements at their individual lower costs misses a genuine constraint.

## 3. A constructive limit

For both menus,
$$
 \boxed{ R(c)=\lim_{m\to\infty}\frac{\log_2 D_m(c)}m
           =\sup_{b\ge1} C_b(c)/b .}
$$
In fact for any $b\ge1$ with $K=\lceil 4b/(1-c)\rceil$,
$$
 0\le R(c)-C_b(c)/b\le (1+\log_2 K)/b .
$$
The lower bound on the lower limit is Section 1. Here is the matching construction.

**Slack.** Mix a minimizing mixture for $C_b(c)$ with the uniform cyclic law, using the latter with probability $1/b$. Mean entropy rises by at most one bit. Every mean affinity is at least $c+(1-c)/b$. Replace the weights by rationals with a common denominator $q$, losing less than $(1-c)/(8b)$ in each mean affinity and at most an arbitrarily small $\eta$ in the entropy estimate.

**Lift.** Replace each cyclic law by its integer law on $K$ adjacent periods, each carrying $1/K$ of the probability. Entropy rises by $\log_2 K$. For each shift $2^j$, $`0\le j<b`$, all non-wrapping terms remain and each wrapping term loses only its contribution in the final period. Each affinity drops by at most $1/K$. All mean affinities still exceed $c$ with a fixed positive slack at this $b$.

**Combine.** Take $n$ independent lifted blocks with $n$ divisible by $q$. Schedule the $q$ types including repetitions from the rational mixture in a periodic list. Average the product laws over all $q$ cyclic offsets of this list. Each block sees precisely the mixture of types. A shift in one coordinate of a product has the corresponding one-block affinity. Concavity gives the mean affinity bound for every coordinate. Map $(x_0,\ldots,x_{n-1})$ to $\sum_l 2^{bl}x_l$. This maps coordinate shifts to whole integer shifts even when the digits cause carries. Its many-to-one nature can only help.

**Count support.** Before taking the mixture and mapping to integers, condition each product on its typical set. The sum of the independent negative base-two log probabilities has mean $n\bar H$ and variance $O(n)$ because there are finitely many fixed types with finite support. Here $\bar H\le C_b(c)+1+\eta+\log_2 K$. The set where the sum is at most $n(\bar H+\eta)$ has probability tending to one by Chebyshev and size at most $2^{n(\bar H+\eta)}$. Conditioning changes the unit vector of square-root probabilities by a norm tending to zero. Every shift affinity changes by at most twice this norm, uniformly over shifts. The slack survives, and the mixture uses at most $q 2^{n(\bar H+\eta)}$ points.

**Fit the octave.** For arbitrary $m$, pad up to the least $bn\ge m$ with $q\mid n$. This adds fewer than $bq$ positions at fixed $b,q$. Use the first $m$ dyadic shifts. For the one-octave menu append an independent uniform integer $Z$ on a fixed number $L$ of levels. Map $(X,Z)$ to $X+2^m Z$. The joint shift $(2^i,1)$ maps to $2^m+2^i$ and before mapping has affinity $J_{2^i}(X)(1-1/L)$. Choose $L$ large enough to keep the remaining slack. The factor $L$ in support is constant in $m$. In both constructions use the pure clock with amplitudes the square roots of the final probabilities.

For the octave menu the physical width of each fixed-precision construction is bounded uniformly in $m$. Before the high digit, the lifted integer values are bounded by $(K2^b-1)(2^{bn}-1)/(2^b-1)$. Since $`bn-m<bq`$, the final integers after adding $2^m Z$ are bounded by a constant times $2^m$. Multiplication by $`h=p_*\Delta/2^m`$ cancels this growth. The constant can grow as the desired precision in the rate is tightened.

Taking $m\to\infty$ first and then $\eta\to0$ gives the asserted upper estimate for the upper limit for every $b$. Its gap above $C_b(c)/b$ vanishes as $b\to\infty$, proving equality of the limits. Computing large cyclic programs can be expensive. We give no closed-form evaluation of $R(c)$.

## 4. Further bounds

At $`0<c<1`$ one has
$$
         f(c)+\tfrac12 k(c)c(1-c)\le R(c)\le
         \min\big(c,f(2c/(1+c))\big).
$$
Mixing the cyclic uniform law with mass $c$ and a point law with mass $1-c$ gives $C_b(c)\le bc$. For the second estimate choose independent binary digits, each with probabilities $p,1-p$, and $a=\sqrt{p(1-p)}$. A shift by $2^i$ in a ladder of $m+L$ digits has affinity
$$
       a+a^2+\cdots+a^{m+L-i},
$$
by counting trailing ones from bit $i$ before the first zero. Choose $a>c/(1+c)$, then fixed $L$ large enough to give positive slack on the bottom $m$ shifts. Typical-set truncation and the octave construction work as before. Let $a$ decrease to $c/(1+c)$ for the stated rate. These upper bounds neither reuse the spent clock nor construct its physical preparation.

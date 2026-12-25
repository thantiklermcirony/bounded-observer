[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/Alias.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A periodic correction that every integer mark misses

[Clock reconstruction](README.md) · [One-record equivalence](../Floor/README.md) · [Computation](../../../../papers/signal-2026-12-25/Inside-R133/Bridge/check.py)

Consider two kinetic laws in scaled units. Take a positive integer $m$ and $\omega=2\pi m$.

$$
k_0(w)=w^2/2,\qquad
k_m(w)=w^2/2+\frac{(1-\cos(\omega w))^2}{8\omega^2}.
$$

Their difference is periodic with period one. Every integer mark from every centre therefore gives a quadratic sequence in its repetition number, with **exactly the same charge changes**. Every lottery of those shifts has the same added charge. Both pass the averaged one-record test. On a momentum representation with diagonal $k$ and unit translations the periodic addition commutes with the mark, hence with all its phase filters. No number of such probes can see it through their added charge.

The value, slope and curvature also agree at all integer nodes. Yet

$$
k_m''(w)=1+\tfrac14(\cos(\omega w)-\cos(2\omega w)).
$$

It lies between $1/2$ and $41/32$ by maximizing a quadratic in the cosine. At $w=j+1/(2m)$ for integer $j$ the curvature is exactly half the quadratic prediction. Both laws have the same speed there because the correction to the first derivative vanishes. Thus a between-node clock measurement in the [fixed-transfer model](README.md) can distinguish a difference that is invisible in *every* integer cost. An absolute kinetic measurement away from the nodes could also distinguish the two.

There is no conflict with R132's phase argument for a bounded scalar chart. A unit shift in momentum uses multiplication by a periodic phase in the conjugate coordinate. That phase fails to separate the whole coordinate line. Here it hides the translation symmetries of the extra term.

## Two steps on a bounded interval

There is an alternative to adding a new clock observable. Let a continuous scalar law $k$ be defined on a closed interval of length $L$. Suppose two independently repeatable increments $a,b>0$ have irrational ratio. For either increment $h$, whenever the four consecutive positions are available, require

$$
\Delta_h^3 k(x)=k(x+3h)-3k(x+2h)+3k(x+h)-k(x)=0.
$$

This is exactly equality of the adjacent symmetric costs at the two interior points. If $L\ge3(a+b)$, the law is a polynomial of degree at most two on the whole interval. This sufficient length is not claimed optimal.

The whole-line result is the classical Montel finite-difference theorem. See [J. M. Almira, 2013](https://arxiv.org/abs/1303.4089) for the statement and an extension to distributions. Here is a reduction from the bounded window.

1. Extend continuously to the right one strip of width $a$ at a time, solving the $a$ recurrence for its fourth value. The endpoint agrees by the recurrence on the preceding strip. Extend left by solving for the first value. This gives a continuous function $K$ on the line with $\Delta_a^3K=0$.
2. The function $H=\Delta_b^3K$ still satisfies $\Delta_a^3H=0$ because translations commute. It vanishes on the initial interval with its last $3b$ removed. The remaining length is at least $3a$. Extending the zeros by the same recurrence gives $H=0$ everywhere.
3. To see the whole-line step directly, write $K(x)=A(x)x^2+B(x)x+D(x)$. Take $A=\Delta_a^2 K/(2a^2)$, $B=\Delta_a K/a-(2x+a)A$ and $D=K-Ax^2-Bx$. The first difference of each coefficient at step $a$ vanishes by substitution. All three are continuous, bounded and periodic.
4. Evaluate the $b$ recurrence at $x+na$ as a polynomial in the integer $n$. Its leading coefficient implies $\Delta_b^3 A(x)=0$. On each $b$ progression $A$ is a bounded quadratic sequence and hence constant. The two periods generate a dense subgroup, so $A$ is constant by continuity. Subtract the resulting quadratic, repeat with the linear coefficient and then the constant term.

The hypothesis requires all starting positions in the stated interval. Two pulses on one state cannot certify it. A finite instrument cannot establish exact irrationality. Indeed the example above differs in value from $k_0$ by at most $1/(2\omega^2)$. Its third difference for **any** step is bounded in magnitude by $4/\omega^2$ even though the curvature discrepancy remains one half. A quantitative claim about local curvature needs control of short-scale variation or an independent response measurement. This is why the clock test and the record test belong together.

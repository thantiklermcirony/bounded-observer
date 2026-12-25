[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Scale/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can an internal meter distinguish a square root from a logarithm?

**Daniel John Murray · R128 · Independent extension · 25 December 2026**

[Lean proofs](../../../../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean) · [Dependency reports](../../../../papers/signal-2026-12-25/Inside-R128/Scale/Scale-log.txt) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R128/Scale/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R128/Scale/check.txt)

Three exact, strictly monotonic readings determine the exponent within a family of curvature laws. A fourth can contradict the whole family. The background's zero, scale and common meter gain can stay unknown. **The spacing of the background settings must be trustworthy.** This extension requires an adjustable background and a stable relation between phase and curvature. The fixed cell alone does not supply them.

## What the measurement must give

Suppose a two-level echo gives intervals $[L_i,U_i]$ for the positive phase magnitude $m_i$ at ordered settings $t_i$. The ideal click probability at count $n$ is $\sin^2(nm_i)$. An unambiguous branch such as $`0<m_i<\pi/2`$ must be justified independently. Every integer count is blind to sign and the addition of multiples of $\pi$. Allow for count fitting, imperfect preparation and readout, finite pulse corrections and sampling error in the intervals. In a statistical test they should cover all settings simultaneously.

Assume the underlying relation

$$
m(t)=K|F''(u_0+g t)|,\qquad K>0,\quad g\ne0 .
$$

For example the central mixed difference of $F$ over a rectangle divided by its area is the average of $F''(u+s+r)$ over $|s|\le h$, $|r|\le d$. If $|F''''|\le M$ throughout, Taylor's theorem bounds the absolute error from $F''(u)$ by $M(h^2+d^2)/6$. This illustrates a finite-load correction. An actual echo needs its own error budget including any changes with background. The gain includes pulse shape and duration. Terms affine in $F$ are invisible.

## The finite test

Test the family

$$
m(t)=(a+b t)^{-1/x},\quad a+b t>0,\qquad x\ne0 .
$$

At $x=0$ use $m(t)=\exp(-a-b t)$ with unrestricted real exponent. An unknown fixed gain can be absorbed into $a,b$. For a generator proportional to a power $p$ of a positive affine argument, $x=1/(2-p)$. The integrated curvature gives a square root for $x=2/3$, a logarithm for $x=1/2$ and an argument times its logarithm for $x=1$. All admit affine additions and an overall sign. Constant curvature admits a constant signal and carries no shape information. This interpretation assumes smooth nonzero curvature of constant sign over the interval.

For the square root alone, **draw the intervals $[U_i^{-2/3},L_i^{-2/3}]$ at their settings. One straight line must meet every interval.** The logarithm uses the power $-1/2$ instead.

For the whole family put $v=-\log m$ and define $T_x(v)=(\exp(vx)-1)/x$ with $T_0(v)=v$. This transform is continuous and strictly increasing in $v$. The model is equivalent to a straight line through the transformed readings $T_x(v_i)$. Indeed $1+xT_x(v_i)=m_i^{-x}$ is positive, and stays positive by linear interpolation between observed settings. At $x=0$ the transformed reading is already affine.

For any triple $`i<j<k`$ write $w=(t_k-t_j)/(t_k-t_i)$ and form

$$
R(x)=wT_x(\log(m_j/m_i))+(1-w)T_x(\log(m_j/m_k)).
$$

The interpolated transformed endpoints minus the middle reading equal $\exp(v_j x) R(x)$. For exact readings the line condition is $R(x)=0$. Each $T_x(c)$ for fixed $c\ne0$ is strictly increasing in $x$ by strict convexity of the exponential, including at zero. For strictly monotonic readings the two arguments have opposite signs, so $R$ ranges continuously from negative to positive with a unique root. A triple can therefore *always* be fitted within this expanded family. It cannot validate the chosen family by itself. A fourth setting supplies a prediction.

For intervals, compute $R_{\min}$ with $(U_i,L_j,U_k)$ and $R_{\max}$ with $(L_i,U_j,L_k)$. The exact feasibility criterion is

$$
\boxed{\text{Every triple satisfies }\quad R_{\min}(x)\le0\le R_{\max}(x).}
$$

The feasible set of $x$ is an interval, possibly empty, since each residual is nondecreasing. The test allows each reading anywhere inside its own bounds. Additional correlations between errors could narrow the answer.

**Why the triples suffice together.** Let $[l_i,h_i]$ be the transformed intervals. Among all $`i<j`$ choose the largest lower bound on slope $(l_j-h_i)/(t_j-t_i)$. Draw the line through $h_i$ and $l_j$ achieving that slope. By maximality, the line lies above or on every lower bound to the right of $i$ and below or on every upper bound to the left of $j$. If a remaining lower bound left of $i$ were too high, interpolation from it to $l_j$ would exceed $h_i$. If an upper bound right of $j$ were too low, interpolation from $h_i$ to it would fall below $l_j$. Both would violate a triple. This constructs one fit for all settings.

## A five-setting falsification exercise

Take $t=0,1,2,3,4$ and synthetic readings **1200, 424, 231, 150, 107 milliradians**, each with radius 1 milliradian. Their intervals contain $1200(1+t)^{-3/2}$ in those units. The ten triples admit every $x$ from 0.655 through 0.676, including $2/3$. All fits require $`0.654<x<0.677`$, corresponding to $`0.470<p<0.523`$. A logarithm and an exponential both fail. The fifth reading changed from 107 to **114** breaks the entire family. At $x=0.8$ the first three settings require a smaller exponent parameter while the last three require a larger one. Monotonicity excludes every $x$.

How stable must the common gain be? Allow independent multipliers $1/D\le d_i\le D$ with $D\ge1$ on top of the common scale. Divide the intervals by these possible factors to give $[L_i/D,D U_i]$. In the original five-setting example a logarithm still fails at $D=1.0558$ and fits at $D=1.0559$. These are synthetic design tolerances. Unrestricted background-dependent gain makes every positive pattern reproducible by any nonzero curvature, by setting $d_i=m_i/(K|F''(u_i)|)$. An arbitrary nonlinear background redefinition can also imitate the square root by choosing its positive argument proportional to $m_i^{-2/3}$.

Even exact agreement at finitely many settings leaves other smooth laws. Add a small multiple of $\prod_i(u-u_i)^3$ to $F$ to preserve the curvature at every sampled point. This example concerns the assumed curvature readings. Finite-width probes may see the difference. No test here identifies a unique fundamental interaction or fixes a physical clock.

[Lean](../../../../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean) checks the line criterion, monotonicity, uniqueness conditional on a root, and the equivalence of transformed interval feasibility and the triple signs. The measurement assumptions, transformation to physical powers, limiting signs and interpretation are written arguments. [Python](../../../../papers/signal-2026-12-25/Inside-R128/Scale/check.py) certifies signs at the stated rational parameter values using integer bounds on powers. The numerical example contains no physical observations.

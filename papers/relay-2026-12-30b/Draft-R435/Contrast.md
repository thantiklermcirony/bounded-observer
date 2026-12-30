# The price of changing a single probability

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Supporting theorem**

[Guide](README.md) · [Long inspection windows](Window.md) · [Formal inequality](Deficit.lean) · [Checks](window.py) · [Output](window.txt)

Keep the initial density $\rho$ and final yes/no measurement fixed. Only the evolution changes. What initial order is necessary for the two yes probabilities to be $p$ and $q$ in one scheduled comparison? The law being tested may affect the evolution but cannot be written into the initial record.

Write
$$
 F(p,q)=p\log_2\frac{2p}{p+q}+q\log_2\frac{2q}{p+q}
$$
with zero terms omitted. For two arbitrary unitaries on this common space and any common effect,

```math
 J=\log_2 d+\mathrm{Tr}\,\rho\log_2\rho
 \ \ge\ \max\{F(p,q),F(1-p,1-q)\}.
```

This is the sharp infimum over finite dimensions, arbitrary launches, evolutions and effects. A perfectly dark matched instrument with red probability $p$ on one wrong law needs at least $p$ bits, attainable in the infimum. A 95% detection target can therefore cost 0.95 bits at a scheduled comparison under free design. The [window theorem](Window.md) concerns the stronger demand of reliable detection over a long interval and a specified family of errors.

## Proof

Diagonalize $\rho$ with eigenvalues $r_i$. Write $u_i,v_i$ for the diagonals of the two pulled-back effects. Both lie in $[0,1]$ and have equal unweighted sums by trace invariance. Their $r$-weighted sums give $p,q$. Assume $p\ge q$. For $0\le a<1$, put $z_i=1+a(u_i-v_i)$. Concavity of log and $(1+au_i)(1-av_i)\le z_i$ give
$$
 u_i\ln(1+a)+v_i\ln(1-a)\le\ln z_i .
$$
Since $\sum z_i=d$, sum $x\ln(x/z)\ge x-z$ at $x=dr_i$ and divide by $d$. Hence $J\ln 2\ge p\ln(1+a)+q\ln(1-a)$. Set $a=(p-q)/(p+q)$, using a limit when $`q=0<p`$ and the trivial bound for $p=q=0$. Exchange the two hypotheses if needed. Apply the same argument to the complementary effect. [Deficit.lean](Deficit.lean) checks the full finite weighted inequality in natural units, including the zero cases.

## Sharpness

When $`0<p+q\le1`$, let two disjoint subspaces each have dimension fraction $c$ approaching $(p+q)/2$ through positive rationals at most $1/2$. Put masses $p,q$ on the respective subspaces and $1-p-q$ on the remainder, uniformly within each. A missing remainder at $p+q=1$ is harmless. Choose the readout to be the first subspace and compare identity with the exchange of the two spaces. The outcome probabilities are exact. The deficit
$$
 p\log_2(p/c)+q\log_2(q/c)+(1-p-q)\log_2\frac{1-p-q}{1-2c}
$$
tends to $F(p,q)$. The proved lower bound then forces the complementary expression to be no larger. For $p+q>1$ apply this construction to $1-p,1-q$ and invert the outcome. Equal extreme probabilities require no deficit. Each unitary is implementable at a chosen time by a Hermitian logarithm. This gives no promise about its values at other times.

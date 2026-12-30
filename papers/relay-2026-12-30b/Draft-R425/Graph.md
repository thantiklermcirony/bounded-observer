# How fast can equilibrium move a marked particle?

**Daniel John Murray · Bounded Observer R425 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [A matching reader](Reader.md) · [Numerical controls](ramp.py) · [Output](ramp.txt)

A [five-qubit comparison](../Draft-R424/Degree.md) breaks the free equilibrium error floor when the interactions change. What still follows from conservation, order and bounded exchanges? There is a distance cost that survives occupancy-dependent interactions and needs no free-particle formula.

## 1. Start with a graph, a state and a question

Use a finite graph with one empty or occupied bit at each vertex. Write $n_i$ for its occupation and $N_f=\sum_i f_i n_i$ for any real weights. The reference state $\rho$ is independent occupancy with the same probability $`0<p<1`$ at each site. Put $w=p(1-p)$. Let $H(t)$ be a piecewise continuous Hermitian generator preserving the total count. Allow arbitrary diagonal energies. Each nonzero off-diagonal matrix entry exchanges one occupied and one empty endpoint of one edge $e$. Its **total** amplitude, possibly dependent on the rest of the configuration, has magnitude at most $J_e$. Parallel terms producing the same move must be combined. We do not assume that arbitrary distant controls are physically local.

Because $\rho$ is constant within each total-number sector, every propagator preserves it. Draw an initial configuration in this ensemble and measure the terminal configuration at time $t$. Define $Q_g$ as the change in $N_g$ between those two records. Then for every real comparison vector $f$,

```math
 \boxed{\sqrt{\mathbb E Q_g^2}\le \sqrt w
 \left(2\|g-f\|_2+
 t\sqrt{2\sum_{ij\in E} J_{ij}^2(f_i-f_j)^2}\right).}
```

**Proof.** Use $`\|A\|_\rho^2=\mathrm{tr}(\rho A^\dagger A)`$, invariant under unitary conjugation by the dynamics. Expanding the two squared terms and the cross term in the occupation basis gives

```math
 \mathbb E Q_g^2=\|U(t)^\dagger N_g U(t)-N_g\|_\rho^2 .
```

Indeed a pair of configurations contributes its launch weight times transition probability times the square of the difference of their two readings. This needs no classical trajectory through intermediate times.

Subtract $p\sum_i(g_i-f_i)$ from $N_{g-f}$ at both endpoints. The two terms together have norm at most $`2\sqrt{w}\|g-f\|_2`$ by independence. For the rest integrate the Heisenberg derivative. The squared norm of $[H(s),N_f]$ sums the squared matrix entries of the generator times the squared change of the weight and the initial configuration probability. A given ordered pair determines at most one edge. On that edge opposite occupations have probability $2w$. Thus the squared norm is at most $2w\sum_{ij}J_{ij}^2(f_i-f_j)^2$. Integrate its square root and apply the triangle inequality.

The weights $f$ are free to choose and need no physical implementation. The sum of squares comes from the variance of the specified independent ensemble. It introduces no spatial coordinates. For example, let $L$ be the graph Laplacian with edge weights $J_{ij}^2$. Squaring the bound with $(a+b)^2\le2(a^2+b^2)$ and minimizing the resulting quadratic gives

```math
 \mathbb E Q_g^2\le
 8w\, g^\mathsf T[I-(I+t^2 L/2)^{-1}]g .
```

The minimizer solves $(I+t^2L/2)f=g$ by completing the square. This bound can be tested on an irregular graph including disconnected components.

## 2. On a line, apply it to a threshold

Order the sites on a path, put $g_i=\mathbf1_{i\ge1}$, and take $J_e\le J$. Write $Q=Q_g$ for net transfer to the right. For integer $m\ge1$ use a linear ramp from zero at site zero to one at site $m$, constant beyond. If necessary, extend the chain by inert independent sites, or just restrict the ramp to it. Since $\sum_{i=1}^{m}(1-i/m)^2\le m/3$ and the sum of squared slopes is at most $1/m$,

```math
 \sqrt{\mathbb E Q^2}\le\sqrt w\left(2\sqrt{m/3}+\sqrt{2/m}\,Jt\right).
```

Choose $m=\max(1,\lceil Jt\rceil)$. Both $Jt\le m$ and $m\le1+Jt$, giving
$$
 \mathbb E Q^2\le 7w(1+Jt).
$$
The rough coefficient uses $(2/\sqrt3+\sqrt2)^2<7$. A count at an equilibrium cut has fluctuations much smaller than the largest possible movement of an individual disturbance. This is a second-moment statement.

## 3. From transfer to the mark

Force initial occupancy at any one fixed $x\le0$ and mark that rank. Occupations elsewhere remain independent at density $p$. Require the uncolored evolution to be unchanged by the tag and its blank flag. On a line with adjacent particle-vacancy exchanges, order fixes the tagged rank as in [R423](../Draft-R423/Flow.md). The physical implementation must intertwine the uncolored motion in each rank sector. The flag indicates that the mark is at or beyond site $D\ge2$ on inspection. The calculation concerns the final side, not the probability it has ever crossed.

First work under the unforced product law. Let $N$ count final particles on sites $1,\ldots,D-1$, and put $l=D-1$. Stationarity makes $N$ binomial at density $p$ even with the interactions. On a configuration with $x$ initially occupied, a tag beyond the cut requires $Q\ge1+N$ because at launch every particle on the right is ahead of it. Therefore

```math
 \begin{aligned}
 p\Pr_{\rm tag}(\text{across})
 &\le\Pr(N<pl/2)+\Pr(Q\ge pl/2)\\
 &\le\frac{4w}{p^2l}+\frac{28w(1+Jt)}{p^2l^2}.
 \end{aligned}
```

This only uses the union bound, Chebyshev and the second moment of $Q$. In particular, a fixed positive probability of reaching a reader at distance $D$ needs $Jt=\Omega_p(D^2)$ as $D$ grows. The same holds uniformly for $p$ in compact subintervals of $(0,1)$.

The bound is robust to extra diagonal interactions and arbitrary occupancy dependence of allowed exchange amplitudes. Passing, particle creation, motion of a label separately from particles, an initial density difference or sensing anything besides the marked side changes the comparison. This is no universal speed limit on signals.

## 4. Sharper finite constants

There are two ways to improve the constants without assuming more physical structure. For $a=Jt>0$ take $s=\sqrt{1+2a^2}$ and $r=(s-1)/(s+1)$. On the infinite index set put $f_j=r^{1-j}/(1+r)$ for $j\le0$ and $f_j=1-f_{1-j}$ for $j\ge1$. Restricting this trial vector to a finite interval can only decrease the nonnegative sums. The full sums are geometric,

```math
 \|g-f\|_2^2=\frac{2r^2}{(1+r)^2(1-r^2)},\qquad
 \sum_j(f_{j+1}-f_j)^2=
 \left(\frac{1-r}{1+r}\right)^2\left(1+\frac{2r^2}{1-r^2}\right).
```

Adding the second with weight $a^2/2$ to the first gives $a^2/(2s)$. The squared comparison in Section 1 yields

```math
 \mathbb E Q^2\le 4w a^2/\sqrt{1+2a^2}\le 2\sqrt2\,w a.
```

At zero elapsed time the result holds directly.

For the tagged event of probability $c$ conditional on initial occupancy, the unforced variable $Q-N+pl$ is centered. It is at least $1+pl$ on the event, which has unforced probability $pc$. Its standard deviation is bounded by the sum of the individual standard deviations. Therefore

```math
 \boxed{\sqrt{pc}(1+pl)\le \sqrt{2\sqrt2\,wJt}+\sqrt{wl}.}
```

Squaring after subtracting the background term requires taking the positive part. This form can be used without a large-distance approximation. The proof uses a common uncolored evolution for every rank. Reading the tag or flag to control the dynamics would remove the reason that the unforced ensemble stays stationary.

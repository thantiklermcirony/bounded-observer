# How close can a coherent reference come to being returned?

[Guide](README.md) · [Population optimum](OneWalk.md) · [Certificate generator](pure.py) · [Numerical enclosures](pure.txt)

Energy measurements can miss phase information. Suppose both the initial and returned reference are pure. They live on the **same** ladder, with no uncounted exchange. Require exact pure output on $n$ elementary inputs. Put $m=L-2n\ge1$ for the number of available return sites. Write $K=K_m$ for the restricted walk. The incoming populations on those sites are $Kq$, while $q$ is the return distribution. Incoming tails matter in the normalization.

## Sharp finite answer

The best overlap of the two pure reference states is

```math
 A_*=\max_{q\ge0,\;\sum q_i=1}\sum_i\sqrt{q_i(Kq)_i}
 =\inf_{t_i>0}\frac12\max_j\left(t_j+\sum_i\frac{K_{ij}}{t_i}\right).
```

The smallest trace distance is $`\sqrt{1-A_*^2}`$. The first equality uses phase alignment within every level and the sector isometry from [the main proof](OneWalk.md). No other phases or choices in a degenerate eigenspace increase the overlap. The formula for distance follows by diagonalizing the difference of the two pure projectors on their span.

For the upper bound use $2\sqrt{ab}\le ta+b/t$ on each site, then collect the coefficients of $q_j$. For the converse a maximizing distribution exists by compactness. It is positive everywhere. Otherwise move a small fraction toward a missing site adjacent to a populated one. The gain there is of square-root order and the old terms decrease by at most linear order, by homogeneity and monotonicity. Nearest-neighbor weights are positive. At an interior maximum the partial derivatives agree. They are precisely the half-coefficients above for $`t_i=\sqrt{(Kq)_i/q_i}`$. This choice attains the bound. The overlap is concave since the geometric mean is concave on nonnegative pairs. The argument applies also to the one-site return.

The [calculation](pure.py) uses numerical optimization only to propose inputs. It then evaluates a rational feasible distribution and a positive rational dual vector using integer square-root rounding. Their bounds enclose the optimum without trusting convergence of the optimizer. All 67 reported instances before decimal display have enclosure width under $10^{-12}$.

| Levels | Exact outputs | Minimum energy TV | Minimum pure trace distance |
|---|---|---|---|
| 3 | 1 | 0.5 | 0.707107 |
| 11 | 1 | 0.02 | 0.088438 |
| 11 | 3 | 0.137519 | 0.369778 |
| 11 | 5 | 0.753906 | 0.868278 |
| 41 | 1 | 0.001250 | 0.007384 |

These are separately optimized columns. A trace distance $d$ gives optimal equal-prior identification probability $(1+d)/2$ with unrestricted measurement. Access to suitable phase-sensitive measurements is an additional resource.

## A threshold independent of how fast the experiment grows

Write $\delta$ for the best energy TV and $`d_*`$ for the best pure reference trace distance. For absolute constants $c,C>0$,

```math
 c\min(1,n/m^2)\ \le\ \delta\ \le\ d_*\ \le\ C\min(1,n/m^2).
```

**Lower bound.** Use the cosine centered on the return interval with angular frequency $1/m$. Under $q$ its mean is at least $\cos(1/2)$. Convolution multiplies this by $\cos^{2n}(1/(2m))\le\exp(-n/(4m^2))$, since $\tan x\ge x$ for $0\le x\le1/2$. The difference of means of a function bounded by one is at most twice TV. Apply $1-e^{-v}\ge(1-e^{-1})\min(1,v)$. Energy readout cannot increase trace distance.

**Upper bound.** Use $q_i=f(i)/Z$ on $1\le i\le m$, $f(i)=i^4(m+1-i)^4$, zero elsewhere. Its sum $Z$ is bounded above and below by positive constants times $(m+1)^9$, by the middle half of the interval and direct inspection for small $m$. Write $b=m+1$ and $r=\min(i,b-i)$. For the full one-step convolution $P$,

```math
 |(Pq)_i-q_i|\le C_1 r^2 b^4/Z,\qquad q_i\ge r^4 b^4/(16Z).
```

Indeed the centered second difference of $f$ is bounded by the maximum of $|f''|$ on the neighboring unit interval on each side. Each product-rule term is bounded by a constant times $(r+1)^2 b^4$ on their union, and $r\ge1$. The boundary uses $f(0)=f(b)=0$. Summing the squared differences divided by $q_i$ costs $O(m^{-4})$, and the two new exterior masses total $O(m^{-5})$.

Thus $`\|\sqrt{Pq}-\sqrt q\|_2=O(m^{-2})`$. This distance contracts under stochastic maps by applying Cauchy–Schwarz to each output bin. The triangle inequality gives at most $n$ times this bound for $P^n$. For aligned pure amplitudes the trace distance is at most the same Euclidean norm of their difference. Cap by one, as required.

**Consequence.** Exact production with vanishing return disturbance along a sequence is possible precisely when $L-2n$ grows faster than $\sqrt n$. The statement optimizes over allowed preparations and interactions. It does not say that a given thermal state has useful phase coherence. The scaling also bounds the optimized full trace distance if mixed batteries are permitted under the same accounting, by the population lower bound and pure construction. The finite pure-state formula above makes no claim of an exact mixed-state optimum.

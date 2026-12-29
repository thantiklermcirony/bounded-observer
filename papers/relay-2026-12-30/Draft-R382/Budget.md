# Driven response beyond the derivative

Daniel John Murray · Bounded Observer · R382 · 29 December 2026

The time bound in [Onset.md](Onset.md) uses a weak patterned drive and predicts the work of a finite uniform pulse. Can increasing the patterned drive itself evade the delay? Here is a separate bound valid at any strength in a closed finite system.

## The work that is actually available

Let $H$ be the reference Hamiltonian. Put $E_{\min}=\min_U\mathrm{Tr}(U\rho_0U^\dagger H)$ on the unitary orbit, and $e(t)=\langle H\rangle_t-E_{\min}$. The minimum exists by compactness. Initially $e(0)$ is the maximum energy extractable by unitary operations. Passivity means $e(0)=0$. For any Hermitian operator $A$ define

```math
J_A(t)=i\langle[H,A]\rangle_t,\qquad K_A=\|[A,[H,A]]\|.
```

$K_A$ is a norm, generally larger than the initial curvature of the linear response. Rotate the current state by $e^{izA}$. Its excess energy stays nonnegative, has derivative $J_A(t)$ at zero, and second derivative bounded in absolute value by $K_A$. Taylor expansion at zero thus gives, for every real $z$,

$$
0\le e(t)+z J_A(t)+K_A z^2/2,\qquad |J_A(t)|^2\le2K_A e(t).
$$

The second statement follows by minimizing the quadratic, including the constant or linear case when $K_A=0$.

Drive with $H-h(t)A$. Then $\dot e=h(t)J_A$. Differentiate $\sqrt{e+\epsilon^2}$, integrate the upper bound and let $\epsilon$ decrease to zero. For a piecewise continuous real control,

```math
\sqrt{e(t)}\le\sqrt{e(0)}+\sqrt{K_A/2}\int_0^t |h(s)|\,ds.
```

For a constant $h\ne0$, conservation of the driven energy gives $e(t)-e(0)=h\Delta\langle A\rangle$. From a passive preparation this yields the exact finite-drive bound

$$
0\le \frac{\Delta\langle A\rangle}{h}\le\frac{K_A t^2}{2}.
$$

The response can oscillate. Its scale at a chosen time is what the inequality bounds. The norm cost need not vanish merely because the population-weighted curvature vanishes.

## A separate pointer

For any fixed $B$, $`|\partial_t\langle B\rangle|\le\sqrt{2K_Be(t)}+|h|\|[A,B]\|`$. On a constant drive this gives

```math
|\Delta\langle B\rangle|
\le t\sqrt{2K_Be(0)}+|h|t\|[A,B]\|+
|h|t^2\sqrt{K_A K_B}/2.
```

For arbitrary time-dependent interaction $V$ in $H+V$, use instead
$`|\Delta\langle B\rangle|\le \int_0^t\|[V(s),B]\|ds+t\sqrt{2K_B\bar e}`$ with $\bar e$ an upper bound on $e$ throughout the interval. For a controller include all its degrees of freedom in the orbit, and specify the reference Hamiltonian. A prepared controller can supply energy or directly move the pointer. A reset, measurement or change in subsystem spectrum needs a model of its own. An initial excess permits motion even at zero drive.

## Two different costs on a graph

Assume uniformly bounded strengths, support sizes and participation counts. Let $p\downarrow0$ label normalized profiles, $\sum f_i^2\le1$. Suppose that $\sum_{i\sim j}(f_i-f_j)^2=O(p)$ for all pairs used below, counting bounded repetitions. All constants in these estimates are independent of size.

**Conserved on-site charges.** Write $A=\sum f_i q_i$, $H=\sum_X H_X$ with commuting on-site $q_i$ and $[H_X,\sum_{i\in X}q_i]=0$. In both nested commutators with $H_X$ discard outside terms and subtract $c_X\sum_{i\in X}q_i$. Jacobi and commutation of the charges justify the outer subtraction too. Hence

```math
K_A\le4\sum_X\|H_X\|
\left(\sum_{i\in X}|f_i-c_X|\|q_i\|\right)^2=O(p)
```

by taking $c_X$ equal to a weight in $X$ and applying Cauchy-Schwarz. A finite-drive ratio $\Delta\langle A\rangle/h\ge a/p$ takes at least order $1/p$ time, if attainable.

**Overlapping energy densities.** For $H=\sum_i h_i$ and $A=\sum_i f_i h_i$, without assuming commuting densities,

```math
[H,A]=\sum_{i<j}(f_j-f_i)[h_i,h_j].
```

Retain overlapping pairs only. In the second commutator keep $k$ meeting at least one member of the pair. Each term has norm at most $`4\|h_i\|\|h_j\|\|h_k\||f_j-f_i||f_k|`$. The triple sum is $O(\sqrt p)$ because each pair and each $k$ occurs a bounded number of times and $\sum f_k^2\le1$. Thus the same target needs at least order $p^{-3/4}$ time, still slower than $p^{-1/2}$. This argument loses a power compared with the passive linear result. It supplies no matching realization at the weaker exponent.

These are restrictions on the specified gain under a fixed passive preparation. A finite-dimensional observable can run out of range first, since $`|\Delta\langle A\rangle|\le 2\|A\|`$. A constrained force law or a source-dependent pointer need not be such a gain.

[Budget.lean](Budget.lean) checks the quadratic inference, square-root estimate and its constant-drive consequences assuming the scalar derivative and rotation inequalities. The operator arguments above remain written proofs. [heat.py](heat.py) tests the finite-strength inequalities on small noncommuting rings. [Run log](heat.txt).

# What a ceiling on mean energy buys

**R222 · A stronger upper bound under a trajectory constraint**

[Guide](README.md) · [Feedback theorem](Feedback.md) · [Cost of the example](Echo.md)

The passive energy $E$ in the feedback theorem concerns the port inputs. Once the excitation is hidden, later controls may transfer far more energy, as the reflection experiment shows.

Use [Feedback](Feedback.md) with $T$ as the unit of time and $B=ET$. Add a bound $A=WT\ge B$ on the mean dimensionless free energy of the **actual trajectory in each of the two worlds**, including just before and after each control. Include passive storage as a zero-energy bypass. Let $C=\sqrt{AB}$, $Q=\min(C,NB)$. We obtain

```math
 |\Delta\Pr|\ \lesssim\
 \min\{1,\ C,\ NB,\ N^2\sqrt{rDP},\ N^{4/3}(DP Q)^{1/3}\}. \tag{6}
```

As before omit the frequency term when unbounded. The new constraint concerns the free system energy throughout, not the full cost of a control apparatus. The estimate is an upper bound. The stronger treatment in [Ceiling](Ceiling.md) settles the threshold for a nonvanishing effect at fixed positive budgets with unrestricted frequencies. The full rate for small effects is open.

For $A=B$, the last bound is $N^{4/3}(BDP)^{1/3}$. At fixed $A,B,D$ and $P$ of order $N^{-5}$, the difference must now tend to zero. The perfect-contrast construction of [Echo](Echo.md) does not have a bounded peak mean energy.

## 1 · A projected speed limit

The change of the visible projection in any free interval of length $s$ is at most $Cs$. Pair the change with any unit port vector, including memory. In the spectral integral use $|e^{-is\lambda}-1|\le s\lambda$ and Cauchy–Schwarz with one mean energy bounded by $B$, the other by $A$. Consequently the final visible vector in either world differs from the identity path by at most $C$. Absence probability is then at most $2C$. This proves the bound by a constant times $C$. The terms $1,NB,N^2\sqrt{rDP}$ are already available. If $C\ge NB$, the remaining claim is the previous theorem. We may assume $`0<C\le NB`$ and $P>0$.

## 2 · Smooth both paths, keeping the physical injections

Keep the notation $x_i^b$ from Feedback, now for each world $b$. For $`0<h\le1`$ take the symmetric average $S_b$ of the free propagator over $[-h/2,h/2]$. This is a self-adjoint contraction with spectral multiplier $\mathrm{sinc}(h\lambda/2)$. Put $J_b=S_b V_b$. The new return kernels $K_b^h(t)=J_b^\dagger U_b(t)J_b$ are triangular averages of the old ones, with total integration support $[-h,h]$ relative to the evaluation point. Write $R^h=K_1^h-K_0^h$.

At every instant the filtered physical state is $S_b\psi_b$ with the same injections $x_i^b$ now entering through $J_b$. Its visible coordinate $J_b^\dagger S_b\psi_b$ differs from the unfiltered projection by at most $hC$, by the same spectral inequality applied to the triangular average. For any auxiliary contraction, the difference between its full expectations on filtered and unfiltered vectors is at most $hA$ since $0\le I-S_b^2\le hH_b$ in dimensionless units and the auxiliary contraction commutes with the filter.

Even though $J_b$ need not be isometric, the update

$$
 F_{b,j}=I+J_b(C_j-I)J_b^\dagger
$$

is contractive. Indeed it is the compression of $C_j\oplus I$ under the isometry $`v\mapsto(J_b^\dagger v,\sqrt{I-J_bJ_b^\dagger}\,v)`$. On the filtered physical path this contractive update has error at most $2hC$ per step. Filtering only one side without this correction would compare a forced state with unknown high-energy occupation.

Construct the world 1 filtered path forced by the unfiltered world 0 injections. Its visible coordinate differs from filtered world 0 by

```math
 e_j^h=\sum_{i<j}R^h(t_j-t_i)x_i^0 .
```

Thus its update under $F_{1,j}$ has error at most $`2(\|e_j^h\|+hC)`$. Comparing the two filtered paths in world 1 and using contractivity bounds their final norm difference by $`2\sum_j\|e_j^h\|+4NhC`$.

For the final visible vectors also include $e_N^h$ and two projection errors. The auxiliary double-sum argument of Feedback section 2 holds with $K_b^h$ for the forced versus comparison expectation. This time the diagonal terms contribute at most $`4N\|R^h(0)\|`$. Norms of the forced state are bounded by two whenever the previous error sum is at most one, and otherwise use the trivial outcome bound. Including the two unfiltering errors and $A\le NC$ gives

```math
 |\Delta\Pr|\lesssim NC h + N\|R^h(0)\|+\sum_j\|e_j^h\| . \tag{7}
```

## 3 · Bound smoothed rows on irregular grids

Split the earlier lags in a row into cells of length $h$, clipping the last cell at one. Every consecutive partial sum of injections within such a cell has norm at most $2+Ch$, by the projected speed limit and telescoping visible coordinates. Therefore summation by parts bounds one cell's contribution by $2+Ch$ times the sum of the supremum of $`\|R^h\|`$ and the integral of $`\|(R^h)'\|`$ on that cell.

For a cell $I$, enlarge it on both sides by $h$ to $I^+$. Its contribution after removing the $2+Ch$ factor is at most

```math
 \frac{3}{\sqrt h}\left(\int_{I^+}\|R(t)\|_{\rm HS}^2\,dt\right)^{1/2}.
```

Indeed the triangular kernel is bounded by $1/h$ and its weak derivative by $1/h^2$, both supported on an interval of length $2h$. Cauchy–Schwarz gives the bound since $2\sqrt2<3$. The enlarged cells overlap at most threefold except on endpoints. They lie inside $[-2,2]$. Cauchy–Schwarz over at most $N$ nonempty cells bounds each row by $O((2+Ch)\sqrt{DNP/h})$. The same local estimate bounds $`\|R^h(0)\|`$ by $O(\sqrt{DP/h})$.

It suffices to treat the regime $N^{4/3}(DPC)^{1/3}\le\min(1,C)$ by the earlier bounds. Choose $h=(NDP/C^2)^{1/3}$. The regime gives $h\le1$ and $Ch\le1$. Inserting in (7) proves (6). This argument does not restrict the dimension of the unobserved sector and does not require that the filtered propagator be experimentally realizable.

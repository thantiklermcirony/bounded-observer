# What a local volume clock loses when cells are merged

**R53 · Independent clocks, variance and refinement**  
[Guide](../README.md) · [Checks](check.py) · [Results](results.txt)

Averaging the energy before taking a square root gives a different answer from adding local square roots. In this model **the exact difference is set by the spatial variance of the local expansion rates**. It vanishes on homogeneous energy histories. On a coherent pair of cells the two prescriptions can predict almost perfect visibility and almost none, even though their local mean launch densities agree.

One extra number per group repairs composition at a given reading. For freely varying cell densities, no fixed number of smooth scalar summaries per group suffices to predict all later readings exactly. The distinction is between summarizing a snapshot and evolving the summary.

## 1. A strictly causal comparison with no intercell transmission

Divide the initial material volume into $N$ cells, initially equal. Write $A_j=6K_g H_0 V_{i,j}>0$, $A=\sum_j A_j$ and $w_j=A_j/A$. Unequal weights allow grouping. Take a finite Hilbert space per cell and positive semidefinite matter Hamiltonian $H_j(y_j)$ in units of $H_0$, acting on that cell only. The total matter Hamiltonian on any chosen slice is their sum. No term crosses a cell boundary.

Give each cell its own log volume clock $y_j=\tfrac13\log(V_j/V_{i,j})$, $s_j=e^{-3y_j}$. Apply the R52 homogeneous constraint **separately** to each cell, choosing the expanding sign. With $D_j=H_j/A_j$, the classical relation and the postulated quantum generator are
$$
 p_j^2=4A_j^2 s_j^{-2}\left[(1+s_j)^2+s_jD_j\right],
 \qquad
 i\partial_{y_j}\Psi=G_j(y_j)\Psi,\qquad
 G_j=\frac{2A_j}{s_j}h_j,\quad
 h_j=\sqrt{(1+s_j)^2 I+s_j D_j}.
$$
Here $G_j$ represents $-p_j$. The finite-dimensional square root is the positive spectral one. Assume continuous coefficients, allowing piecewise continuous local controls. The partial evolutions commute across cells since their operators have disjoint supports and their coefficients depend only on their own clock. Their solution is the tensor product of the individual time-ordered propagators. The Hamiltonian within one cell need not commute with itself at other clock values.

The reduced state of any selected group at given **local** readings is obtained from its own initial reduced state and its own propagator. A trace-preserving operation elsewhere leaves this reduced state unchanged, even for initially entangled cells. This follows by taking the partial trace and using that the adjoint exterior channel preserves the identity. Repeating the argument after each local operation handles arbitrary finite intervention sequences with no exchanged outcomes.

This comparison has zero propagation between cells. Strict no-signalling is claimed only across their boundaries. There is no asserted light cone for substructure within a cell. Choosing $y_j=y$ labels a family of comparisons. It requires no instantaneous synchronization and generally corresponds to different elapsed proper times. An observer assembling the reports would need actual communication.

## 2. The exact price of pooling

At equal labels put $s=e^{-3y}$, $a=(1+s)^2$, $\bar D=\sum_j w_jD_j$. The pooled R52 prescription applies one square root to the sum of the energies. The clock derivative along the diagonal of the local evolution instead adds the local generators.

```math
 h_*=\sqrt{aI+s\bar D},\quad
 \mu=\sum_j w_j h_j,\qquad
 G_{\rm pool}=\frac{2A}s h_*,\quad
 G_{\rm cells}=\frac{2A}s\mu .
```

All operators in these expressions commute at fixed $y$. The following identities can therefore be read as scalar equalities on every joint energy eigenvector, or as operator identities.

```math
 V_h=\sum_j w_j(h_j-\mu)^2
     =h_*^2-\mu^2
     =\sum_{i<j}w_iw_j(h_i-h_j)^2 .
```

Consequently

```math
 \boxed{\Delta=G_{\rm pool}-G_{\rm cells}
     =\frac{2A}{s}\frac{V_h}{h_*+\mu}\ \ge0 .}
```

In particular the pooled rate is the root mean square of the local rates. For a joint eigenvector the gap vanishes exactly when the energy densities $D_j$ all agree. This is spatial variance on a configuration. It differs from the quantum variance of the energy at one site.

There is a direct density bound. If all $h_j$ on a configuration lie in $[l,u]$, $`0<l\le u`$, let $V_D=\sum_j w_j(D_j-\bar D)^2$. Substituting $h_i-h_j=s(D_i-D_j)/(h_i+h_j)$ in the identity gives
$$
 \boxed{\frac{As}{4u^3} V_D\le \Delta\le\frac{As}{4l^3} V_D.}
$$
The constants coincide to leading order as all rates approach one value. For uniform spectral bounds the inequalities hold in operator order. The exact expectation uses the expectation of the full ratio.

If a solution stays in the equal-density subspace at every reading, it solves both equations, with identical scalar generators on each homogeneous energy history. Equal initial mean densities alone do not suffice. With moving eigenbases, instantaneous agreement at launch need not persist. For a common initial state and possibly noncommuting histories, variation of constants bounds the vector difference at $Y$ by

```math
 \|\Psi_{\rm pool}(Y)-\Psi_{\rm cells}(Y)\|
 \le\int_0^Y\sqrt{\langle\Delta(y)^2\rangle_{\rm cells}}\,dy .
```

## 3. A change visible in one cell

First suppose each cell has a fixed energy basis over the interval. For a configuration $\alpha$ let $`\Phi_\alpha=\int_0^Y\Delta_\alpha(y)\,dy`$. In the frame that removes the independent cell evolution, the pooled prescription multiplies each density-matrix entry by
$$
 \rho_{\alpha\beta}\longmapsto
 e^{-i(\Phi_\alpha-\Phi_\beta)}\rho_{\alpha\beta}.
$$
Thus populations survive exactly. A coherence survives unchanged precisely if its extra phase is zero modulo $2\pi$. Its global magnitude is preserved. Local visibility can be lost on tracing out the other cells. For instance a local superposition of levels $r,t$ initially in product with an exterior state of diagonal probabilities $p_z$ has its coherence multiplied by $\sum_z p_z e^{-i(\Phi_{rz}-\Phi_{tz})}$.

**Explicit test.** Take two equal cells with $A_1=A_2=160$, each with static $D=\mathrm{diag}(0,1)$. Prepare $|+\rangle|+\rangle$, with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Read at $Y=\log 2$. On $00,11$ the extra phase is zero. Both $01,10$ acquire the same extra phase $\beta$. Write

```math
 h_0=1+s,\quad h_1=\sqrt{(1+s)^2+s},\quad
 h_*=\sqrt{(1+s)^2+s/2}.
```

The gap formula and $dy=-ds/(3s)$ give

```math
 \beta=\frac{160}{3}\int_{1/8}^1
 \frac{ds}{(h_0+h_1)^2\big(h_*+(h_0+h_1)/2\big)} .
```

The integrand decreases with $s$. On 4,096 equal subintervals, right and left endpoint sums with outward rational rounding give $1.572<\beta<1.576$. The [check](check.py) brackets each square root by integer squaring on a $10^{-12}$ grid. Using $3.14<\pi<22/7$ yields $|\cos\beta|<0.006$.

In the local phase frame the pooled state is $(1,e^{-i\beta},e^{-i\beta},1)/2$ in binary order. Tracing out the second cell gives first-cell off-diagonal element $\cos\beta/2$. The independent state remains $|+\rangle|+\rangle$. The local read projects onto the **same** calibrated state in the two laws, namely the independent evolution of $|+\rangle$ on the first cell.

| Model | Probability of that local outcome |
|---|---:|
| Independent volume clocks | $1$ |
| One pooled volume clock | $(1+\cos\beta)/2$ between $0.497$ and $0.503$ |

The two laws agree on each fully homogeneous component. A single overall phase cannot reconcile their actions on this input. This is an interference forecast under prescribed state preparation and a phase-sensitive read, with no experimental claim.

## 4. One extra label repairs regrouping at a snapshot

Suppose a block carries only its size $A$, mean density $\bar D$ and the rule to take a fresh root. Any split with different densities strictly lowers its summed generator. Repeating the argument at every node shows that a finer partition can only decrease the sum of fresh roots. A partition-independent rule that also assigns the fresh root to every heterogeneous merged block is impossible. Even discarding global phases fails by §3.

There is a precise alternative. Keep the extra label $\mu$, the mean rate of the constituent cells. Combine two summaries by adding the triples
$$
 (A,\ A\bar D,\ A\mu).
$$
The block generator is $2A\mu/s$. This is associative, commutative and unchanged by arbitrary regrouping of the fixed elementary cells. Homogeneous subdivision also leaves it unchanged. Equivalently keep $V_h$ as the second intensive label, since
$$
 \mu=\sqrt{a+s\bar D-V_h},\qquad
 V_{h,12}=t V_{h,1}+(1-t)V_{h,2}
       +t(1-t)(\mu_1-\mu_2)^2,\quad t=\frac{A_1}{A_1+A_2}.
$$
These are identities for commuting observables within a slice. They can be used coherently as operator identities, without measuring the labels. Substituting ensemble means in place of the operators generally loses relative phases. Reading a block summary and feeding it back immediately into remote cells would be a different, potentially signalling, law. The causal implementation simply evolves the constituents independently.

For equal sizes any exact scalar summary predicting the diagonal generator must determine $\mu$ at the current reading, since $\mu=sG_{\rm cells}/(2A)$. Mean density alone fails. For example densities $(0,1)$ and $(1/2,1/2)$ have identical means and different $\mu$. The variance of **density** in place of the variance of **rate** can fail too. The triples $(0,3/4,3/4)$ and $(1/4,1/4,1)$ have identical first and second moments. Their mean rates at launch are $(2+\sqrt{19})/3$ and $(\sqrt{17}+\sqrt5)/3$, respectively. Equality would require $1+4\sqrt{19}=2\sqrt{85}$ after squaring, which is impossible by squaring again.

## 5. Why two labels do not usually evolve by themselves

Even for static scalar densities, knowing $\bar D$ and $\mu$ now need not predict $\mu$ later. Consider three equal cells. At launch $s=1$, specify their local rates by the two lists
$$
 u=(2,43/20,43/20),\qquad v=(41/20,41/20,11/5).
$$
Take $D_i=h_i(0)^2-4$ constant in each history. All lie in $[0,1]$. Both lists give
$$
 \bar D=83/200,\qquad \mu(0)=21/10,\qquad V_h(0)=1/200 .
$$
Even the first derivatives agree. Differentiating $h_i=\sqrt{(1+s)^2+sD_i}$ at $y=0$ gives $h_i'=-3h_i/2$ and $h_i''=9(h_i/4+1/h_i)$. The means of $1/h_i$ differ by $1/38786$, so
$$
 \mu_u''(0)-\mu_v''(0)=9/38786.
$$
At $b=2$ the rates are approximately 1.1477116754 and 1.1477085195. These are two static branches that a deterministic update from the two launch labels would have to treat identically. The missing information also affects the phase of a superposition of these branches.

**A dimension bound.** For $N$ freely variable, distinct, ordered static densities in $(0,1)$, suppose a differentiable encoding into $m$ real scalars, with differentiable readout at each later scale, reproduces the mean rate on an open interval. Then $m\ge N$. Count every data-dependent real parameter of the model in $m$. The conclusion concerns continuous families of densities and smooth encoders and readouts.

Indeed divide the mean rate by $1+s$ and put $z=s/(1+s)^2$. This gives
$$
 F(z)=\sum_i w_i\sqrt{1+zD_i},\qquad
 \partial_{D_i} F(z)=\frac{w_i z}{2\sqrt{1+zD_i}} .
$$
As functions of $z$ the $N$ derivatives are linearly independent. A linear relation would extend analytically to a neighborhood of zero. After dividing by $z$ the first $N$ Taylor coefficients give a Vandermonde system in the distinct $D_i$, since all the binomial coefficients of $(1+t)^{-1/2}$ are nonzero. Thus some $N$ later readings have a Jacobian of rank $N$. Otherwise their gradient vectors would span a proper subspace and give just such a relation. Factoring that map through $m$ scalars forces rank at most $m$.

This bound is sharp for equal weights and static densities. Keep the first $N$ power sums, which add across groups and determine the unordered densities by Newton's identities. Equivalently keep the empirical distribution and add the unnormalized histograms. If the admissible densities come from a known finite alphabet, its occupancies suffice. No lower bound here excludes a code for a fixed finite list of possibilities. These summaries concern the summed generator. Recovering which site holds which value, or following moving noncommuting eigenbases, needs additional information.

## 6. Scope and reproduction

A local theory of gravity would still need spatial metric and momentum variables, compatible gravitational and matter constraints, boundary matching between neighboring regions, finite-speed propagation of disturbances, and a physical procedure for comparing local records. Independent cells supply none of that exchange. This comparison isolates what changes when the homogeneous reduction is imposed before or after dividing the source. It establishes no equivalence to local general relativity.

Run `python -B check.py` with standard Python 3 and assertions enabled. The [output](results.txt) records the 729 regrouping and variance checks, the rational phase enclosure, an independent four-component phase integration in $y$, and the exact three-cell collision.

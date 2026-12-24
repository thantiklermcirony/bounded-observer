[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Finite/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How many readings separate an interaction from the waves?

[R114](../README.md) · [Launch](../Replay/README.md) · [Moment calculation](../Moments/README.md) · [Density clocks](../History/README.md) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R114/Finite/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R114/Finite/results.txt)

## Statement

Count **cumulative early thresholds**. For density coordinate $s=\log(V/6)$, write $t(s)$ for inverse proper time near launch and set

```math
 H(w)=\int_0^w(w-s)^2\,t'(s)\,ds.
```

The [split clock](../History/README.md) gives these up to a known scale by addition. Retain the other material needed for the same mean stress. Only the indicated readings enter this theorem. An extra read of the late remainder or the other unsplit clock would be extra data.

Consider the calibrated initial conditions in [Launch](../Replay/README.md) with all of $\xi,\lambda,\eta$ and the spectral weights unknown. A spectrum is a positive measure $\nu=\sum v_i^2\delta_{k_i^2}$ after combining equal frequencies and discarding zero weights. Bound the number of distinct atoms by $r\ge1$, including a possible zero frequency. Bound $k_i^2\le L$ and impose $`P_0\ge p_*>0`$, $`M_1=\int z\,d\nu\ge m_*>0`$. All these bounds are fixed before comparing candidates. We may take a positive lower bound on the active fraction for physical implementation. Define

```math
 J_r=\{1,2,3,4,5\}\cup\{2n+2:2\le n\le2r-1\},
 \qquad N=2r+3,\qquad Q=\max(5,4r).
```

For **any** $N$ distinct positive thresholds sufficiently close to zero, the exact numbers $H(w_i)$ determine $\xi,\lambda,\eta$ and the **entire weighted spectrum** throughout that class. A single early interval works for all pairs. No minimum spacing between frequencies or positive lower bound per atom is needed.

**Sharpness for this design.** For each $r$ there are fixed finite bounds of the above kind, with integer wave numbers on one torus, on which *any* choice of $N-1$ distinct positive thresholds in a sufficiently small interval fails. Two preparations have exactly the same indicated readings and different couplings. The preparations can depend on the scale. For $r\ge2$ their coupling difference tends to zero. Adding unused thresholds extends the lower bound to any smaller number. Thus five readings for one frequency, seven for two, nine for three. This is a worst-case statement over admissible calibrations. A restricted menu of wave numbers, other observed variables, adaptive thresholds, or observations at later density can change the count.

## 1. From the field to independent coefficients

Write $a_j=[w^{j+2}]H$. For $t(s)=\sum t_j s^j$, integration gives $a_j=2t_j/[(j+1)(j+2)]$. Inverting $s(t)$ has a nonzero diagonal since $\theta_0>0$. For $j\ge2$ the coefficient of $[t^j]s(t)$ in $t_j$ is $-\theta_0^{-j-1}$ with the other terms determined by lower orders. Thus [the first five derivatives](../Replay/README.md) recover, in sequence, $\xi,\lambda,P_0$ (equivalently $M_0$) and the two entries $(M_1,\eta)$. The last pair uses the fourth and fifth terms jointly. In particular the derivative of the recovered $\eta$ with respect to $a_5$ holding $a_1,\ldots,a_4$ fixed is nonzero. This follows from the nonzero determinant, $M_1>0$ and the positive derivative of the fourth-order source with respect to $M_1$.

For $n\ge2$ the next independent entry $M_n$ appears first at $j=2n+2$ with [nonzero multiplier](../Moments/README.md). To see the dependency also for **skipped** orders, normalize each wave to unit launch velocity, $x_z(0)=0,\dot x_z(0)=1$. Write $B=(1-\alpha)/b^2$, $R=P-\theta$. The recurrence $\ddot x_z=R\dot x_z-Bzx_z$ gives degree at most $\lfloor (j-1)/2\rfloor$ in $z$ at order $j\ge1$ for a given background. Both $K$ and $W$ at orders $2n,2n+1$ involve at most $M_n$. In the background equations with $m=(1+\eta W/a^2)P$, $W$ enters $P$ algebraically, $F$ one integration later and $a$ later still. The expansion source has $W$ directly and the expansion coordinate requires two integrations. Recursion therefore introduces no $M_{n+1}$ at the intermediate expansion order $2n+3$.

Consequently for $j\le Q$ outside $J_r$, $a_j$ is a smooth function of **earlier selected** entries wherever the inverse pivots stay nonzero. Its differences on the class are bounded by a constant times the sum of differences of those entries. Indeed the inverse recursions are smooth on open neighborhoods of the compact attainable input sets, including the closure at zero active fraction if used. Close pairs use the derivative bound on a finite cover and distant pairs use boundedness. Likewise the parameter differences in $(\xi,\lambda,\eta,M_0,\ldots,M_{2r-1})$ are bounded by a constant times the differences of the selected entries. These claims use no division by a frequency separation.

## 2. Why the unobserved tail stays under control

Take **both** candidates at once. Form one monic polynomial of degree $2r$ vanishing on the union of their supports, padding with zero roots if necessary. Its coefficients are bounded in terms of $r,L$. For each candidate evolve the following three lists for $0\le l<2r$ as follows.

```math
 A_l=\int z^l x_z^2\,d\nu,\quad
 B_l=\int z^l x_z\dot x_z\,d\nu,\quad
 C_l=\int z^l\dot x_z^2\,d\nu .
```

Their initial values are $0,0,M_l$. Differentiation gives

$$
 \dot A_l=2B_l,\qquad
 \dot B_l=C_l+RB_l-B A_{l+1},\qquad
 \dot C_l=2R C_l-2B B_{l+1}.
$$

At the upper boundary replace the index $2r$ by the same linear combination of lower indices for both candidates, using the polynomial. Then $K=C_0$, $W=A_1/b^2$. This is a finite exact system even if the two spectra nearly coincide. The polynomial is a device for estimating a difference. It is never supplied to the observer.

Use $s$ as independent variable, divide evolution by $\theta$ and append $dt/ds=1/\theta$. Before $w_1$ the right-hand side is analytic on a neighborhood of the compact launch data and bounded polynomial coefficients. All denominators are uniformly separated from zero there. Hence a common positive existence interval follows from bounded speed and local Lipschitz bounds. For each pair the polynomial is fixed, so the difference of the two solutions on this interval is at most a constant times the initial parameter difference by the differential inequality for the norm of the difference. Treat $\eta,\lambda$ as constant components. Repeated differentiation of the same smooth vector field gives the same type of bound for every fixed derivative order. Since $H'''=2t'$, Taylor's formula through $Q+2$ gives a **difference** remainder bounded by

$$
 C w^{Q+3}\sum_{j\in J_r}|\Delta a_j|.
$$

A bound on each remainder separately would be insufficient for arbitrarily close candidates.

## 3. An elimination argument that survives thresholds coming together

Take a finite list of smooth functions $f_j(w)=w^{e_j}g_j(w)$ with distinct integer exponents and $g_j(0)\ne0$. Suppose the normalized functions have uniformly bounded derivatives of sufficiently many orders and the leading constants are bounded away from zero. On a sufficiently small positive interval, a nontrivial combination of $m$ such functions has at most $m-1$ distinct zeros. Moreover, if there are $m-1$ zeros below $\delta$, all coefficients $u_j$ are nonzero and for **any** $`e_i<e_j`$,

$$
 |u_i/u_j|\le C\delta^{e_j-e_i}.
$$

To eliminate term $l$, divide the whole relation by $f_l$ and differentiate. Each remaining term becomes

$$
 w^{e_j-e_l-1}\left[(e_j-e_l)g_j/g_l+w(g_j/g_l)'\right].
$$

The new leading constants are nonzero and exponent differences are preserved. Negative powers cause no problem on the open positive interval. Each elimination loses at most one zero by Rolle's theorem. The last remaining term cannot vanish, proving the first assertion, including for any subset. For the ratio bound eliminate all **except the two entries being compared**. At a surviving zero of the resulting two-term relation, take the ratio. Only finitely many elimination orders are needed, so a common small interval works. No lower bound on the distance between samples is used.

## 4. The upper bound

For a pair of preparations let $d_j=\Delta a_j$, $j\in J_r$. If they all vanish we already know the parameters and moments match. Otherwise write the exact difference as

$$
 \Delta H(w)=\sum_{j\in J_r}d_j w^{j+2}g_j(w),\qquad g_j(0)=1.
$$

Here is a construction with uniform derivative bounds. Start with each selected monomial. Allocate each skipped term to an earlier selected term with largest absolute coefficient difference among those preceding it. Division by that difference costs at most a constant by Section 1. If all those differences vanish, so does the skipped term. Allocate the Taylor remainder to the largest absolute selected difference overall. Its quotient after removing $w^{Q+3}$ has uniformly bounded derivatives after this division by Section 2 and the integral Taylor remainder, using enough derivatives there. Each allocation adds only positive powers of $w$ to a normalized function. This construction is per pair and need not be continuous in the pair.

Apply Section 3. The difference cannot have $N$ distinct zeros in the common interval unless every selected difference vanishes. Equal moments through $2r-1$ force equality of measures by ordinary interpolation on the union of supports.

For fixed relative positions $w_i=\delta c_i$ one obtains a stability estimate. Write $y_j=\delta^{j+2}d_j$, $V_{ij}=c_i^{j+2}$. Then $\Delta H=Vy+e$ at the sample points with $`\|e\|_\infty\le C'\delta\|y\|_\infty`$. The generalized Vandermonde matrix is invertible by the same elimination on pure powers, which works on the entire positive axis. For small enough scale,

```math
 \|y\|_\infty\le2\|V^{-1}\|_\infty\|\Delta H\|_\infty .
```

This is stability for **scaled coefficients**. For the coupling alone the inverse uses the first five entries, so its error bound costs at most order $\delta^{-7}$ for fixed $r$ and fixed relative positions. The worst power for all entries is $\delta^{-(Q+2)}$, and the constant can deteriorate when thresholds cluster. No comparable uniform claim about individual peak locations follows when weights can vanish. The proof supplies existence of a common interval, with no numerical safe scale inferred from it.

## 5. Why one fewer can fail, even for the coupling

First let $r\ge2$. Use $2r$ distinct nodes $z_i=i^2$, $i=1,\dots,2r$. Set

$$
 h_i=\frac1{\prod_{j\ne i}(z_i-z_j)} .
$$

Interpolation of monomials and comparison of their leading coefficients gives $\sum h_i z_i^l=0$ for $0\le l\le2r-2$ and $1$ for $l=2r-1$. Split positive and negative parts into the two spectra. Each has $r$ positive weights. Normalize them together to $M_0=89/6000$ and take $\xi=0,\lambda=1/2,\eta=6$, giving $P_0=3/20$. The two curves agree through all selected orders below $Q$ but $D=\Delta a_Q\ne0$.

Allow small **independent** variations of the positive weights on each side. The differences of moments up to $2r-2$ are independent coordinates after fixing one of the $2r$ weights. Their Jacobian is a signed Vandermonde with one column deleted. Adjust $P_0$ on each side by the constraint. Allow also independent changes in $\xi,\lambda,\eta$ of one preparation. The differential from these variables to the differences

```math
 d_j=\Delta a_j,\quad j\in J_r,\quad j<Q
```

is invertible. At the matched point the same smooth triangular map from the lower moments and parameters applies on each side. The derivative on differences is therefore the common invertible derivative from Section 1 applied to the difference of the input differentials. The inverse function theorem gives analytic preparations as functions of the $d_j$ near zero. All weights and calibrated quantities remain inside suitable fixed bounds.

For $r=1$ take the same launch energy, shift and active fraction. Put $k_A=21,\eta_A=1$, $k_B=20$ and choose $\eta_B$ by

$$
 (F_0+\eta_B E_0)20^2=(F_0+E_0)21^2,\qquad E_0=P_0^2/a_0^2.
$$

Both couplings lie strictly between 0 and 12. The first four coefficients match, while the fifth differs by the launch theorem. On side B vary $\xi,\lambda,M_0,\eta$ at fixed frequency. The first four coefficients have invertible derivative since the fourth has nonzero partial in $\eta$ at fixed lower inputs. Again the $d_j$ below $Q$ are local coordinates.

**Turn the close curves into exact aliases.** In either case denote the difference of readings by $T(d,w)$. On a small closed ball in the coordinates just constructed,

```math
 T(d,w)=T(0,w)+\sum_{j<Q,\ j\in J_r}d_j A_j(d,w),\qquad
 A_j=w^{j+2}(1+O(w)),
```

with $T(0,w)=w^{Q+2}(D+O(w))$ and smooth normalized factors. To justify this factorization uniformly, take care that **common** lower entries may also vary.

Write out the selected terms explicitly. For each skipped index $`l<Q`$, write its difference as $`\sum_{j<l} d_j L_{lj}(d)`$ over earlier selected indices by integrating the derivative of the **same coefficient function of the earlier entries** along the segment between the two lists of those entries. Near the matched point this segment lies in its smooth domain. Allocate $L_{lj}(d)w^{l+2}$ to $A_j$. For the remaining terms $R(d,w)$ of order $Q+2$ or higher, allocate $`\int_0^1\partial_{d_j}R(\tau d,w)\,d\tau`$ to column $j$, and include the selected monomial in each column. This gives the required identity with the stated leading powers.

Fix any $N-1$ distinct positive thresholds below $\delta$. For each $d$ solve the linear system for $u$ making $T(0,w)+\sum u_j A_j(d,w)$ vanish at all these thresholds. Its matrix is invertible by Section 3. The map $d\mapsto u$ is continuous for the fixed thresholds. Applying the ratio bound to this vanishing combination, with coefficient 1 on $T(0,w)$, gives $|u_j|\le C\delta^{Q-j}$. Hence for sufficiently small $\delta$ the map takes the closed ball into itself. Brouwer's fixed point theorem gives $d=u$, which means **exact equality** of every indicated reading. The constants are independent of threshold separation.

For $r=1$ the coupling difference stays nonzero by continuity. For $r\ge2$ Section 3 also gives $d_5\ne0$ and $|d_j/d_5|\le C\delta^{5-j}$ for $j<5$. Since the recovered coupling depends only on the first five entries,

$$
 \Delta\eta/d_5 \longrightarrow \partial\eta/\partial a_5\ne0
$$

at the shared lower coefficients as $\delta\to0$. Thus the indistinguishable preparations really differ in their interaction. A dimension count alone would leave that question unanswered.

## 6. What was counted

Each threshold corresponds to an exact cumulative phase duration, equivalently an increment if all earlier increments are retained. Mean stress is held fixed **as a law of density when splitting a given material**. In the lower bound the competing preparations may have different active fractions and initial expansion rates. The design uses preselected early thresholds. Fixed late readouts, independent knowledge of launch parameters, a continuously sampled trajectory and calibration experiments are different data. In particular a last rate extending to $w_2$ has to be budgeted even if its reading is discarded.

The comparison concerns exact phase parameters. Reading a quantum register once does not return an arbitrary real number. Exact identifiability does not imply that any prescribed register size, observation time or material supply will resolve two nearby cases.

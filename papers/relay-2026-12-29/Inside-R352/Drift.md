# How long does an almost certified motion predict the readings?

**R352 · A bound without dividing by a small singular value**

[Short-time theorem](Pulse.md) · [Coefficient intervals](Intervals.md) · [Replay](drift.py) · [Output](drift.txt)

Use the measured $g,b,c,Z$ of [Pulse](Pulse.md) for common finite Hermitian generators and upper bounds $\Lambda_s$ on spectral widths. Write $`\|\cdot\|`$ for vector or operator norm and $`\|\cdot\|_F`$ for Frobenius norm. Choose positive nominal scales $a_{si}$, with $a_{0i}=1$, separating every pair. They need not equal the fitted ratios.

**Result.** There exists a single coupling $V$ whose two-sector generators $H_s^\circ$ predict every named transition after arbitrary switching up to total time $T$ with absolute error at most

```math
\min\{1,\ T\max_s(\delta_s+E_s)
+\tfrac12 T^2(\max_{s,i}a_{si})\max_s R_s\}.
```

All budgets below use the listed data and vanish at an exact pass. The comparison is with a member of the common two-sector family. Learning its entries and recognizing a graph are further steps. Diagonal energies on weakly connected regions can stay far apart.

## 1. Bound direct transitions

Use $D_{si}$ from Pulse with the chosen scales. Put $D_{0i}=0$ by identity. Write $E_s=(\sum_i D_{si})^{1/2}$. For distinct $i,j$, the [tangent inequality](Tangent.lean) bounds the absolute baseline entry by

$$
B_{ji}=\min_{s:a_{si}\ne a_{sj}}
\frac{\sqrt{D_{si}}+\sqrt{D_{sj}}}{|a_{si}-a_{sj}|}.
$$

One valid choice is

$$
\delta_s^2=\sum_{i}\sum_{j\ne i}(a_{si} B_{ji}+\sqrt{D_{si}})^2 .
$$

This bounds the squared Frobenius norm of all off-diagonal direct port entries in $H_s$. Indeed the velocity errors at $i,j$ bound the baseline entry times the profile difference by Hermiticity. Each other entry follows by applying the velocity error at $i$.

Write $X_i=H_s-d_{si}I$ for the current setting. Split $X_i e_i=h_{si}+w_{si}$ into direct named and hidden vectors. Let $W_s$ have hidden columns $w_{si}$ and **choose $V=W_0$**. Write $v_i=w_{0i}$, $G=V^\ast V$, $S_s=(\sum_i g_{si})^{1/2}$. Then $`\|W_s-VA_s\|_F\le E_s`$ and $`\|W_s\|_F\le S_s`$. Also $`\|X_i\|\le\Lambda_s`$.

## 2. Bound the hidden part with one pooled reading

Use the notation

```math
\begin{aligned}
u_{si}&=12b_{si}-4g_{si}^2=\|(I-e_i e_i^\ast)X_i^2 e_i\|^2,\\
L_s&=\sum_i u_{si}/a_{si}^2,\quad
U_s=\sum_i a_{si}^2 u_{0i},\quad
B_i^\circ=\sum_{j\ne i}|G_{ji}|^2,\\
r_{si}&=(K_s-d_{si}I)v_i,\qquad \rho_s^2=\sum_i\|r_{si}\|^2,\qquad
A_s^+=\max_i a_{si},\quad A_s^-=\min_i a_{si}.
\end{aligned}
```

The baseline pooled coefficient may include interference with direct transitions. For each ordered pair its contribution to $Z$ is

```math
|(X_i^2)_{ji}|^2-\tfrac43\mathrm{Re}(\overline{(X_i)_{ji}}(X_i^3)_{ji}) .
```

This follows from the first three terms of the exponential. Cauchy-Schwarz bounds the sum of the correction terms by $4\delta_0\Lambda_0^2 S_0/3$ since $`\|X_i^3 e_i\|\le\Lambda_0^2\sqrt{g_{0i}}`$. In the named off-diagonal part of $X_i^2 e_i$ the error relative to $G$ is the projected $X_i h_{0i}$. Its stacked norm is at most $\Lambda_0\delta_0$. Therefore, with $`[x]_+=\max(0,x)`$,

```math
M=\left[\sqrt{[Z-4\delta_0\Lambda_0^2 S_0/3]_+}-\Lambda_0\delta_0\right]_+^2
\ \le\ \sum_i B_i^\circ .
```

Stack the vectors defining $u_{si}$ after dividing each by $a_{si}$. Compare their named parts to $a_{sj}G_{ji}$ for $j\ne i$, and their hidden parts to $r_{si}$. Discarding $X_i h_{si}$ costs at most $\Lambda_s\delta_s$ before division. Replacing $W_s^\ast W_s$ by $A_s G A_s$ costs at most $(S_s+A_s^+ S_0)E_s$ by expanding the difference of products. Replacing the hidden action on $w_{si}$ by its action on $a_{si}v_i$ costs at most $\Lambda_s E_s$. Thus

$$
\left|\sqrt{L_s}-\sqrt{\rho_s^2+\sum_j a_{sj}^2 B_j^\circ}\right|
\le J_s=\frac{\Lambda_s\delta_s+(S_s+A_s^+ S_0+\Lambda_s)E_s}{A_s^-}.
$$

At baseline take $`R_0^2=[(\sqrt{L_0}+J_0)^2-M]_+`$. For other settings use the baseline comparison again, now multiplying column $i$ by $a_{si}$. It gives

```math
\begin{aligned}
M_s&=\left[\,[\sqrt{U_s}-A_s^+ J_0]_+^2-(A_s^+ R_0)^2\,\right]_+
\le\sum_i a_{si}^2 B_i^\circ,\\
R_s^2&=[(\sqrt{L_s}+J_s)^2-M_s]_+ .
\end{aligned}
```

Hence $\rho_s\le R_s$ for every setting. For simultaneous coefficient intervals use upper bounds on costs and $L_s$, lower bounds on $Z,U_s$, and outward rounding. Enforce exact baseline identities where given. Nonnegative quantities may be intersected with the nonnegative half-line. Inconsistent intervals require rejection, never a silent repair.

## 3. Compare later readings without inverting anything

Use the interaction picture of the actual block diagonal $\mathrm{diag}(d_{si})\oplus K_s$ along the chosen schedule. Denote its propagator by $\mathrm{diag}(e^{-i\phi_i(t)})\oplus Q(t)$. It preserves all individual named probabilities. During a segment with setting $s$,

$$
\frac{d}{dt}(Q(t)^\ast v_i e^{-i\phi_i(t)})
=iQ(t)^\ast r_{si}e^{-i\phi_i(t)} .
$$

Its stacked norm of derivatives is at most $\max_s R_s$. Integrate through each switch. The transformed hidden coupling has columns $Q^\ast w_{si}e^{-i\phi_i}$ and differs from $VA_s$ in Frobenius norm by at most $E_s+A_s^+t\max_r R_r$. The norm of an off-diagonal self-adjoint block with coupling $B$ is $`\|B\|`$. Add the direct named error $\delta_s$. Integrating this generator bound between the two unitary evolutions gives the advertised norm estimate. For pure states the change in any one event probability is bounded by the trace distance, itself bounded by their vector distance.

The proof avoids dividing by the smallest nonzero overlap or a singular value. Very weak control contrast can still make the first step uninformative. The duration for which the result is useful must be computed. [The replay](drift.txt) compares this bound with the actual probability differences on synthetic switched systems. It uses exact generator formulas evaluated numerically. It does not claim that these tolerances have been attained in a laboratory.

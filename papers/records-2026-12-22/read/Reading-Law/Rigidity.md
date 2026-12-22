[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Rigidity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When the expansion minimum forces a shape

[Guide](README.md) · [The bound](Budget.md) · [Separator argument](Band.md) · [Counterexample](Local.md#7-even-the-sharp-expansion-budget-allows-nonhomogeneous-geometry)

**Proposed theorem for review.** Assume [Budget](Budget.md) with equality in (1), positive uniform injectivity radius, and uniform bounds on the curvature tensor and all its covariant derivatives. Require the same derivative bounds, including order zero, for the oriented field $B$ and defect $D$ of that paper.

* There exist centres escaping to infinity with smooth pointed limit **hyperbolic three-space** of curvature $-k^2$, where $`k=|s|/(2\sqrt{t_*})`$. On balls of every fixed radius about these centres all nonnegative costs in $D$ tend uniformly to zero.
* Suppose also that whenever the scalar defect $F$ below is nonzero somewhere, there exist $r,\eta>0$ such that every radius-$`r`$ ball contains a point with $F\ge\eta$. This holds for transitive data, for instance. Then the **whole** spatial metric has that constant curvature, all stretches equal $a$, and the material metric has curvature $-k^2/a^2$ on the image. We allow global identifications on the original slice. No isotropy hypothesis is needed.
* Without the recurrence condition there are smooth localized changes of curvature compatible with the exact optimum. See the [radial shell](Local.md#7-even-the-sharp-expansion-budget-allows-nonhomogeneous-geometry). A single best global number cannot detect every local distortion.

## 1. A square and a metric variation

Identify fields and one-forms with the original metric $h$. Put

```math
 V=\beta_* B^\flat/\sqrt6,\qquad \lambda=\mathrm{div}\, V^\sharp
 =\beta_*|s|/\sqrt6=2k^2,\qquad \beta_*=\max(1,t_0/T).
```

The equality case of [Budget §3](Budget.md) gives

```math
 \mathcal R=6(|V|^2-\lambda)+D,\qquad
 Q_h(v)=\int(6|dv|^2+\mathcal R v^2)
 =6\|e\|_2^2+\int Dv^2,\quad e=dv+vV .
```

Take smooth compactly supported real $v$ normalized by $\int v^2=1$. Define

```math
 P=-\mathrm{Ric}-2\mathrm{sym}\,\nabla V-2V\otimes V
       +(2|V|^2-\lambda+D/2)h,\qquad
 F=D+|P|^2+|dV|^2 .
```

Symmetrization includes a factor $1/2$. Use fixed units for $F$. Fixed positive weights to match dimensions would give the same vanishing and recurrence tests.

For a smooth symmetric tensor $A$ uniformly bounded with two derivatives consider the geometric test $h_t=h+tA$. There is no requirement that the varied metric solve the field equations. The [scalar curvature variation formula](https://web.math.utk.edu/~afreire/teaching/m668s23/Curvature_linearization.pdf#page=3) and volume variation give

```math
\begin{aligned}
 Q'_h[A]\,(v)=\int\big[&-6 A(\nabla v,\nabla v)\\
 &+(\mathrm{div}\,\mathrm{div}\, A-\Delta\mathrm{tr}\, A
       -\langle\mathrm{Ric}, A\rangle)v^2\\
 &+\tfrac12\mathrm{tr}\, A(6|dv|^2+\mathcal R v^2)\big] .
\end{aligned}
```

Insert $dv=-vV+e$. Against $A$, the weak Hessian of $v^2$ can be replaced by
$`(4V\otimes V-2\mathrm{sym}\,\nabla V)v^2`$ with integrated error $`O(\|e\|_2)`$. Differentiate $d(v^2)=-2v^2V+2ve$, integrating the derivative of $ve$ onto the test tensor. The trace undergoes the same replacement. Consequently

```math
 Q'_h[A]\,(v)=\int\langle P,A\rangle v^2+O(\|e\|_2+\|e\|_2^2).
```

In particular the trace coefficient includes $-4|V|^2+2\lambda$ from the Laplacian and $6|V|^2-3\lambda+D/2$ from volume variation. Constants are independent of support. For sufficiently small $t$, the Taylor remainder is bounded by $`C t^2(1+\|e\|_2^2)`$ since the curvature, metric variation and its first two derivatives are uniformly controlled and $`\|dv\|_2\le\|V\|_\infty+\|e\|_2`$.

## 2. Finding tests that see all three defects

Choose $A=P$ and $t>0$. The varied metric is complete and uniformly equivalent to $h$, with scalar curvature bounded below. For $`j_t=d{\rm vol}_{h_t}/d{\rm vol}_h`$, the field $B/j_t$ remains bounded and its divergence in $h_t$ is $|s|/j_t$, uniformly positive. Thus [Band (2)](Band.md) applies after variation. Choose tests outside an increasing compact exhaustion with $Q_{h_t}(v)\le t^2$ and normalization in the original metric, using uniform volume comparison. Take $t\downarrow0$. Then

```math
 6\|e\|_2^2+\int Dv^2+t\int |P|^2v^2
 \le t^2+Ct(\|e\|_2+\|e\|_2^2)+Ct^2(1+\|e\|_2^2).
```

Absorbing the linear term by the square inequality gives $`\|e\|_2^2+\int Dv^2=O(t^2)`$ and $\int |P|^2v^2=O(t)$. Also $`de+V\wedge e=v\,dV`$. Pair with $`v\,dV`$ and integrate the derivative of $e$ by parts. The codifferential of $`v\,dV`$ has $L^2$ norm at most $`C(1+\|e\|_2)`$ by the derivative bounds. Thus $\int v^2|dV|^2=O(t)$.

## 3. Why the limit is on arbitrarily large balls

For each centre $x$ let $m(x)=\int_{B_1(x)}v^2$. Put $`a_j=2^{-j}/\sup_x\mathrm{Vol}\, B_j(x)`$ for integers $j\ge1$ and set
$$
 N(x)=\sum_{j=1}^\infty a_j\int_{B_j(x)}
 \left[v^2+t^{-1}(|e|^2+Fv^2)\right].
$$
By Fubini and the uniform volume bounds at each radius, $\int m\ge c>0$ and $\int N\le C$. Choose centres with $m>0$ and $N/m\le 2C/c$ by averaging. They escape since the supports escape.

Use [smooth pointed compactness for bounded geometry](https://www.cmat.edu.uy/~lessa/resource/these.pdf#page=86) and the bounds on derivatives of $V,D$. Divide each $v$ by $\sqrt m$ at its selected centre. On every fixed ball the rescaled functions are bounded in $H^1$ since $N/m$ controls their mass and their squared error there. In convergence charts take a diagonal subsequence converging strongly in local $L^2$ by Rellich compactness. The limit $u$ is nonzero since the unit mass lies inside any slightly enlarged unit ball. It satisfies $du=-uV$ weakly. Iteration gives smoothness, and transport along paths makes $u$ nowhere zero on the connected limit. Thus $V=-d\log|u|$ is globally exact there. The normalized error on every fixed ball tends to zero, so $\int F u^2=0$ locally implies $F=0$ everywhere on the limit. Smooth convergence makes the suprema of $F$ on original balls of any fixed radius about these centres tend to zero. The recurrence condition therefore forces $F=0$ on the original slice as well.

## 4. Identifying the geometry

Where $F$ vanishes on an open set, $D=0$, $dV=0$ and $P=0$. The trace identity

```math
 \mathrm{tr}\,P=\lambda-2|V|^2+D/2
```

forces $|V|^2=k^2$. Locally $V=df$ with $\Delta f=2k^2$ and $\mathrm{Ric}=-2\nabla^2 f-2df\otimes df$. The Hessian kills $\nabla f$ by constant norm. Bochner's identity gives
$$
 |\nabla^2 f|^2=-\mathrm{Ric}(\nabla f,\nabla f)=2k^4 .
$$
The other two eigenvalues have sum $2k^2$ and sum of squares $2k^4$. They both equal $k^2$. Hence $\nabla V=k^2h-V\otimes V$ and $\mathrm{Ric}=-2k^2h$, which in dimension three fixes every sectional curvature to $-k^2$. The norm also fixes $`|B|^2=t_*`$.

On the complete pointed limit $f$ is global. The complete unit gradient flow of $f/k$ gives a product $`\mathbb R\times\{f=0\}`$ since the function increases at unit speed. The Hessian formula makes the metric on the levels scale by $e^{2kz}$ along flow time $z$. Every loop can be deformed into the zero level and then shrunk to arbitrarily small length by flowing backwards. The positive uniform injectivity radius inherited by the limit makes such loops contractible. Thus the limit is simply connected and is hyperbolic space. We did not obtain a global potential on the original manifold.

Wherever $D=0$ on the original slice, equality of stretches gives $`\phi^*G=a^2h`$, and the remaining energies and extrinsic shear vanish. Constant scaling gives the stated material curvature on open sets of equality. Convergence of stretch values alone gives no convergence theorem for derivatives of the material metric.

## 5. Near the minimum

For a family with fixed parameters write $`\delta=6(H_*^2-H_{\min}^2)\ge0`$. Then $\mathcal R=6(|V|^2-\lambda)+D-\delta$ and $Q_h$ gains $-\delta$ on normalized tests. The variation gains $-\delta h/2$ in its coefficient. With uniform geometry and field bounds across the family take $t=\sqrt{\delta}$ in fixed units for small $\delta>0$. The same absorption gives tests with

```math
 \|e\|_2^2+\int Dv^2=O(\delta),\qquad
 \int (|P|^2+|dV|^2)v^2=O(\sqrt{\delta}).
```

Thus a sequence approaching the optimum cannot sustain a positive defect of fixed strength within fixed distance of every point. The estimates weight defects with specially selected functions. They give no guarantee for a laboratory chosen in advance.

# A finite clock for any specified finite number of visits

**R69 · Bounded Observer programme · Daniel John Murray**  
[Worked example](README.md) · [Contact](../Contact/README.md) · [Estimates](check.py) · [Lean](Counter.lean)

**Theorem within the homogeneous model.** Choose $R\ge2$ possible visit labels, from launch through return $R-1$, and $0<\epsilon\le1/10$. There exists an apparatus with a clock qubit and an $R$-dimensional pointer whose probability of giving the wrong visit at any one of the corresponding read windows is at most $\epsilon^2$. Its coupling is fixed. All parameters are finite. If $R\epsilon^2<1$, no smaller pointer is sufficient for that task when the reader receives only the pointer.

This is an existence and dimension result. We make no optimality claim for mass, bandwidth, energy, contact width or number of particles.

## 1. Take the limit in the right order

Use the same homogeneous Einstein and square-root wave model as in the [worked example](README.md). Put

```math
 w=\frac{\epsilon}{32R},\quad d=w/2,\quad
 P\ge\frac{2^{20}R^5}{\epsilon^3},\qquad
 0<D=\frac{NP}{L^2}\le\left(\frac{\epsilon}{64R^2}\right)^2 .
```

For example choose finite $P$ at the lower bound and any positive integer $N$, then set $L=\sqrt{NP/D}$. The spacing of periodic momenta remains $2\pi$. The compact initial state can be modulated by a noninteger multiple of this spacing. The dimensionless momentum $P$ is a product of physical momentum and circumference. It is not itself a total energy.

Use the fixed potential $v(1)b_w\pi J/2$. For each $`0\le i<R-1`$ interchange $|-,i\rangle$ and $|+,i+1\rangle$. Fix the two ends. Choose the mass offset $`m_*`$ so $k(1)=\pi/2$, about 9.67968 in the dimensionless convention. The initial state, free drift and encoding are those of the worked example.

## 2. Keep expansion and dispersion under control

Bootstrap $0\le\alpha,\beta\le0.01$ and positive log-scale rates through $s=R$. Since $`\|g'\|\le5/w`$, the commutator bound gives $M\le5/w+3R/w^2$. The error in central energy or stress, divided by $P$, is at most $76R/(Pw^2)<0.01$. Indeed the free part costs at most $4M+40$ and the potential at most $2/w$. Thus $\rho>p>0$ and
$$
 A,B \le \sqrt{3.67D/3}+2.5DR<2\sqrt D.
$$
Hence $\alpha,\beta\le2R\sqrt D\le w<0.01$. This closes the bootstrap. The path speed lies in $[v(1)e^{-2w},v(1)]$ because $|\partial_\alpha\log v|\le2$. Each $`0\le n<R`$ has a common time window
$$
 \frac{n+3w/2}{v(1)e^{-2w}}\le s\le\frac{n+1-3w/2}{v(1)}.
$$
It is nonempty since $1-3w>2Rw$, and ends before $R$. The observer need not be told $n$ to read the pointer. This guarantee applies in the windows. It allows transitions between them.

For the fixed strength, the ratio $\gamma=v(1)/v(a)$ differs from one by at most $3w$. Comparing the transported internal state to the one with unit ratio costs at most $(3w)(\pi/2)R<5Rw$. For the kinetic estimate on the actual smooth transport, the bounds for $T_1,T_2$ have a factor $\gamma\le1.03$. In particular $T_1<4R/w$ and $T_2<11R/w^2$. The compact packet has $`\|g''\|<90/w^2`$. Thus
$$
 E_{\rm kin}\le \frac{200R^3}{Pw^2}\le\frac{200}{1024}\epsilon .
$$
Here we used $90+40R+16R^2+11R+100w^2\le200R^2$. The uniform operator norm of $J$ is one, regardless of the number of memory levels.

## 3. Count the turns and include the error

On this log-scale interval $k<1.65$ and $|\partial_\alpha k|<2$ by [direct bounds](results.txt). Thus the rotation error in one full free interval is below $2w$. The possible initial displacement adds at most $`1.65d<w`$ once. The smooth departure and subsequent pulse error bounds from the worked example cost less than $4w$ and $2w$ per full passage respectively. For $n\le R-1$ these errors total at most $(4+1+4n)w\le5Rw$. Adding the fixed strength and kinetic terms leads to
$$
 \mathcal E\le\frac{200R^3}{Pw^2}+10Rw
 \le(200/1024+10/32)\epsilon<\epsilon.
$$
The ideal pointer after $n$ returns is exactly $n$ by induction. The norm of the wrong component is at most $\mathcal E$, proving the claimed probability. This is a worst-case guarantee for a single question at an unknown visit within the stated set. It assumes a prepared coherent clock and a pointer with controllable degenerate levels. No environment or cost of fabricating those levels is included.

## 4. Why the memory dimension matters

For any fixed decoder of a $d_{\rm mem}$-dimensional pointer, let $F_n$ be its positive effects and $\rho_n$ the states at the $R$ candidate visits. Since $\rho_n\le I$,
$$
 R(1-\epsilon^2)
 \le\sum_n {\rm tr}(\rho_n F_n)
 \le\sum_n {\rm tr}(F_n)
 \le d_{\rm mem}.
$$
If $R\epsilon^2<1$, integrality forces $d_{\rm mem}\ge R$. The constructed pointer attains this dimension. Access to the clock, the metric, a previous reading or an external time would change the discrimination task.

The ideal reversible transition returns to its initial joint state after $2R$ steps. The theorem guarantees the physical count through $R-1$ returns. It does not extrapolate a finite error estimate to arbitrarily late steps at fixed parameters. In particular the construction changes the world and its resources as $R$ changes.

[The Lean theorem](Counter.lean) named **finiteCounter** connects the exact permutation and the resource-to-error implication given the analytical norm estimate. **dimensionLimit** checks the finite sum once the trace inequalities are supplied. The propagation and trace arguments themselves are written proofs.

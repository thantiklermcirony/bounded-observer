# Error from finite pulse windows under one square root

**R47 · Bound on the final joint state**  
[Background model](../Sky/Model.md) · [Two moments](../Sky/Bound.md) · [Inverse expansion estimate](../Sky/Distance.md)

For the specified four pulses the joint output is within $9.6\cdot10^{-6}$ in vector norm of the reference output with instantaneous gates and continuous diagonal phases. This includes the change to the background from putting the pulses inside the same square root. The estimate assumes the pulse Hamiltonians, their timing and the prepared background.

## 1. Two evolutions to compare

Propagate forward in $\alpha$ from $-\log 2$ to zero, with $y=e^{-\alpha}$. Use $s=18$, $P=10^{90}$, $N=17393\cdot10^{42}$ and $k=N^2\sqrt C/(2sP)<0.156$. Here $C=0.00034124$ in coefficients, and the ket $|C\rangle$ labels the middle level. Define

```math
 R_b^2=A_\mu+D+1/s,\qquad H_b=R_b/(12KV),\qquad
 H_*(y)=\sqrt{A_0+C y^3},\qquad A_0=0.00080594.
```

The symbol $V$ denotes physical volume. The background at $y=2$ is the packet obtained by propagating the specified present state backwards with $R_b$. Evolving that state forwards with $R_b$ retraces the unperturbed packet $\psi_y$. The initial finite system is $|B\rangle$ with a blank degenerate tag.

In level order $B,C,A$, take the following positive energy operator, acting independently of the background coordinate,

```math
 M_d=k y\,\mathrm{diag}(1+2y^2,9,3y^2),\qquad
 M=M_d+\sum_{j=1}^4 {\bf1}_{I_j}\frac{\pi H_*(y_j)}{w}\Pi_j,\qquad
 \Pi_j=\frac{I-U_j}{2},\qquad w=10^{-10}.
```

Each $U_j$ is a Hermitian involution extended by the identity on unaffected states. Thus $\Pi_j$ is a projection and $\exp(-i\pi\Pi_j)=U_j$ exactly. The diagonal term acts trivially on the tag.

| Gate | Window in $\alpha$ | Reference $y_j$ |
|---|---|---:|
| Hadamard on $B,C$ | $[-\log 2,-\log 2+w]$ | $2$ |
| Swap $C,A$ | $[-\log\sqrt3-w/2,-\log\sqrt3+w/2]$ | $\sqrt3$ |
| Hadamard on $B,A$ | $[-2w,-w]$ | $1$ |
| Flip tag conditional on $A$ | $[-w,0]$ | $1$ |

Shared endpoints can be assigned to either adjacent interval. The **exact** generator is $R_{\rm ex}=(R_b^2+24 K V M)^{1/2}$, with identity tensor factors implicit. The **reference** uses $`R_b+M_d/H_*`$ continuously and applies the four instantaneous gates at the indicated $y_j$, in table order. In particular the final pair acts as $U_4U_3$.

## 2. Linearizing the root on the reference packet

First compare the exact generator with $`R_{\rm lin}=R_b+M/H_*`$. The latter evolves a product $\psi_y\otimes v_y$, with $`\|v_y\|=1`$. The [inverse estimate](../Sky/Distance.md) on this background gives

```math
 H_b\ge\sqrt{A_0}\,I,\qquad
 \|(H_b^{-1}-H_*^{-1})\psi_y\|<10^{-7}/\sqrt{A_0}.
```

At each time decompose the **whole** finite operator $M$ into its spectral subspaces. For eigenvalue $m\ge0$, rationalizing the positive square root gives
$$
 \sqrt{R_b^2+24 K V m}-R_b
 =m H_b^{-1}\frac{2}{1+\sqrt{1+u_m}},\qquad
 u_m=24 K V m/R_b^2 .
$$
On $1\le y\le2$, $`0.028<\sqrt{A_0}\le H_*<0.060`$ and $\sqrt C<0.019$. At most one pulse acts almost everywhere, so

```math
 m\le\|M\|\le24 k+\pi\cdot0.060/w<2\cdot10^9.
```

Using $`12KV=P/(\sqrt C\,y^3)`$ gives

```math
 0\le u_m\le\frac{2m\sqrt C\,y^3}{P A_0}\,I<10^{-78}I .
```

The factor multiplying $mH_b^{-1}$ differs from one by at most $u_m/4$ in absolute value. By orthogonality of the spectral components of $v_y$,

```math
 \|(R_{\rm ex}-R_{\rm lin})(\psi_y\otimes v_y)\|
 \le \frac{\|M\|}{\sqrt{A_0}}\left(10^{-7}+\frac{10^{-78}}4\right).
```

No diagonalization at successive times is being matched. Neither the pulse nor its spectral projections need commute with $M_d$. Both generators differ from $R_b$ by bounded, piecewise continuous perturbations, so variation of constants applies on the interval. It requires the displayed estimate only on the linear evolution.

The integrated energy obeys

```math
 \int_{-\log2}^{0}\|M\|\,d\alpha
 \le\int_1^2 12 k y\,\frac{dy}{y}+4\pi\cdot0.060
 <2.63 .
```

Consequently the norm difference between the exact and linear outputs is bounded by
$$
 \frac{2.63}{0.028}\left(10^{-7}+\frac{10^{-78}}4\right)<9.4\cdot10^{-6}.
$$

## 3. Replacing the four windows by instantaneous gates

Factor out the common background evolution in the linear comparison. Temporarily omit $`M_d/H_*`$ on the four windows. By variation of constants the resulting error is at most $4w\cdot134$, since $`\|M_d/H_*\|\le24k/0.028<134`$.

The remaining generator on window $j$ is $`\pi\Pi_j H_*(y_j)/(w H_*(y))`$. The logarithmic slope satisfies

```math
 |\partial_\alpha\log H_*|=\frac{3 C y^3}{2(A_0+C y^3)}\le\frac32 .
```

The distance to the nominal gate time is at most $2w$, including the third window. Hence $`|H_*(y_j)/H_*(y)-1|\le e^{3w}-1<4w`$. Replacing each generator by $\pi\Pi_j/w$ costs at most $4\pi w$ per window. Each resulting propagator is exactly $U_j$.

With the diagonal term absent inside the windows, the first two gates can be placed at their nominal times without error. The last two windows are adjacent, so the ordered pair can be placed at the final endpoint without moving either gate through any diagonal evolution. Restore the diagonal term over all omitted intervals, now with the instantaneous gates fixed. The additional error is at most $4w\cdot134$ by the same estimate on the intervals between gates. Unitary factors preserve all preceding norm bounds.

Thus for the final joint vectors,

```math
 \boxed{\displaystyle
 \|\Psi_{\rm ex}(0)-\Psi_{\rm ref}(0)\|
 <9.4\cdot10^{-6}+(8\cdot134+16\pi)w
 <9.6\cdot10^{-6}.}
```

Any common final measurement, including reading only the tag, changes its event probabilities by at most this much because pure-state trace distance is bounded by vector distance. The estimate concerns the stated preparation and controlled evolution. It supplies no mechanism to generate the controls autonomously.

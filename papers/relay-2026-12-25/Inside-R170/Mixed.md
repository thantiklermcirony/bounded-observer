# When equal wave speeds conceal unequal costs

[Guide](README.md) · [Calculation](mixed.py) · [Output](mixed.txt) · [Earlier classification, §§1–3](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Together.md)

**At fixed undifferentiated fields, a nonlinear energy can pass every active comparison while its full Hessian has a negative direction.** The wave speeds can stay fixed while one perturbation grows arbitrarily cheap and another grows arbitrarily expensive. An additional finite test below separates the nonlinear energies from a quadratic one.

## A mixed example

Use two scalar momenta $q,p$, their spatial gradients $u,v$, and one gauge pair $D,B$. Take

$$
r=q+v\cdot B,\qquad s=p-u\cdot B,\qquad W=D+u\times v,
$$

$$
2H=r^2+s^2+|u|^2+|v|^2+|W|^2+|B|^2.
$$

This is the earlier mixed family with $L_{12}=(1,0)$. The vector triple product gives $ru+sv+W\times B=qu+pv+D\times B$. Choose a frame with the tested direction along axis one. The active coordinates are $x=(q,p,u_1,v_1,D_2,D_3,B_2,B_3)$. The other entries are passive. The change to primed variables $(r,s,u,v,W,B)$ holds the transformed passive entries fixed as $x$ varies. It acts linearly on $x$ by an invertible matrix $T$.

The directional momentum is $x^TKx/2=qu_1+pv_1+D_2B_3-D_3B_2$. Its conservation gives $T^TKT=K$. Since $K^2=I$, inversion gives $TKT^T=K$. On each slice the energy is a constant plus $x^TPx/2$ with $P=T^TT>0$. Thus $PKP=K$, giving both the directional flux law and $(KP)^2=I$. Rotation covers every direction. The same argument applies to the full earlier family because its alternating products contain exactly one active factor in each term of the active output.

Set $u=a e_2,\ v=a e_3$ and $q=p=D=B=0$. The four independent squares that mix active coordinates come from $q+aB_3$, $p-aB_2$, $D_2-au_1$, $D_3-av_1$. Each pair has stiffness eigenvalues

$$
\lambda_\pm=\frac{2+a^2\pm |a|\sqrt{4+a^2}}{2},\qquad \lambda_+\lambda_-=1.
$$

At $a=3/2$ those eigenvalues are $4$ and $1/4$. On the very same background vary both gradients to $(a+t)e_2,(a-t)e_3$. This uses two different spatial directions and lies outside every one of the active slices. Then

$$
\Delta H=(1-a^2)t^2+t^4/2.
$$

At $t=1$ this gives $-3/4$. Excluding every negative direction in all joint variables would discard a law that passes the active comparisons.

## What stronger evidence would eliminate the nonlinearity?

Assume the R170 conclusions hold on all loads. On each of three axes $i$, write the energy as $c_i(w)+x^TP_i(w)x/2$ for active $x$ and passive $w$. Use a **single** fixed normalization with $P_i(0)=I$ and $K_i$ symmetric involutive, as in the earlier vacuum calculation. Keep undifferentiated fields fixed. Write $N_i$ for the active dimension.

The energy is polynomial of degree at most six. Indeed, partition the variables into $(q,k_1,V_2)$, $(k_2,V_3)$, $(k_3,V_1)$, now using $q$ for all scalar momenta, $k_i$ for gradients and $V_i=(D_i,B_i)$. Each group is contained in one active slice. Quadratic interpolation in each group in succession proves the bound. Hence $P_i$ is polynomial of degree at most four in $w$. The identity $K_iP_iK_i=P_i^{-1}$ pairs the eigenvalues by reciprocals.

* **Uniform cost.** If $P_i(w)\ge\delta I$ for some $\delta>0$ on all passive backgrounds of the three axes, then $P_i(w)\le I/\delta$. A bounded polynomial on a full real vector space is constant. Each $P_i$ is therefore $I$. Every variable is active on at least one axis, so the energy is the normalized quadratic plus a constant. Equivalently, any surviving higher term forces arbitrarily soft and hard active directions.
* **Finite exact test.** For each axis with $m$ passive coordinates choose one nonzero scale $h$ and use the $m(m+1)$ settings

```math
w=\pm h e_j,\qquad w=\pm h(e_j+e_k)\quad(j<k).
```

Sum $`\mathrm{tr}\,P_i(w)-N_i`$ over these settings and the three axes. This single total vanishes **if and only if** the energy is the normalized quadratic plus a constant.

To prove sufficiency, suppress $i$ and write $`g=\mathrm{tr}\,P-N`$. Reciprocal pairing gives

$$
2g=\mathrm{tr}\big[(P-I)^2P^{-1}\big]\ge0
$$

with equality only at $P=I$. If the total vanishes, every term vanishes. On each sampled line $g(td)$ has degree at most four and three distinct minima of value zero at $0,h,-h$. These are double roots or higher, so the polynomial vanishes identically there. Thus $P(td)=I$ on those lines. The coordinate lines kill the linear and pure quadratic coefficients of $P-I$. The pair sums kill the remaining quadratic coefficients by polarization. Consequently $P-I=O(|w|^3)$ near zero, giving $g=O(|w|^6)$ by the trace identity. Its degree bound forces $g$ to vanish everywhere. This proves the claim independently of the full earlier classification.

The [exact replay](mixed.txt) obtains a total gap of $120$ on one axis of the mixed example at $h=1$. Coordinate lines alone can miss an entire interaction. For four scalars with $`q'_A=q_A+\epsilon_{ABCD}k_1^Bk_2^Ck_3^D`$, a single nonzero passive coordinate leaves the shift zero. Pair sums give a gap of $48$ on one axis. The script builds the active Hessians directly from energy differences. Each diagonal entry can likewise be read by a centered second difference of any nonzero step under the exact slice law.

## If the measured excess is small

For the earlier mixed family there is also a quantitative bound. Order the active slots as longitudinal gradients, transverse gauges, then scalar momenta. The shear is unit lower triangular and has the form $T(hz)=I+L(z)+Q(z)$ with homogeneous linear and quadratic parts. Thus $`g(hz)=\|L(z)+Q(z)\|_F^2`$ in Frobenius norm. Let $S$ bound the sum of gaps on one axis, including measurement uncertainty. Pairing opposite signs bounds the sum of squared norms of $L(d)$ and $Q(d)$ over the sampled directions by $S/2$.

Put $b_j=z_j^2-\sum_{k\ne j}z_jz_k$. Interpolate $L$ on the coordinate vectors with weights $z_j$. Interpolate $Q$ on the coordinate vectors and pair sums with weights $b_j$ and $z_jz_k$ respectively. Cauchy–Schwarz gives

```math
g(hz)\le\frac{S}{2}\left(\sum_j(z_j^2+b_j^2)+\sum_{j<k}z_j^2z_k^2\right).
```

This bound grows with extrapolation distance. The finite test presupposes the global slice law, a fixed calibration and access to all specified directions. Field-dependent coefficients and potentials remain free. These are written deductions and synthetic checks.

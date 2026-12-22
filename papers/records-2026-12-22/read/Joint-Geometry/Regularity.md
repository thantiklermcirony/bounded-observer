[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Regularity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A twice differentiable local action for a complete ten-bit schedule

**21 December 2026 · Conditional construction**  
[Original material model](../Clock-Sky/Material.md) · [Register protocol](../Clock-Sky/Device.md) · [Checks](../../collection/Joint-Geometry/regularity.py) · [Run record](../../collection/Joint-Geometry/regularity.txt)

The cubic endpoint pulse in the original example has a twice continuously differentiable extension by zero. This suffices to compute the principal matrices on the homogeneous trajectory. A further step needs care. The coefficient of the spatial correction to the action already contains the second derivatives of the energy. The original regularity alone does not ensure a twice continuously differentiable action on an open set of inhomogeneous data.

Here the pulses have four continuous derivatives. Explicit inequalities cover the entire schedule, including every switching point and every classical group momentum in a stated ball. The signal strength is $10^{-5}$ and the register has 1,024 basis states. At one spectator setting the two ideal positive readout probabilities lie **above 87% and below 38%**, respectively. This separation follows from inequalities. The more precise values below come from quadrature.

## 1. A specified programme

Use volume $V$ as time, $s=1/V$, $c=2/\sqrt3$, $\delta=10^{-5}$ and the zero extension of
$$
b(t)=1024[t(1-t)]^5,\qquad 0\le t\le1,\qquad \int b=256/693.
$$
Every derivative through order four vanishes at both ends. With $u=t(1-t)$, the first derivative is $5120u^4(1-2t)$ and the second is $20480u^3(1-9u/2)$. Maximizing their absolute values gives bounds $5$ and $40$. The interior candidates for the first and second derivatives occur at $u=2/9$ and $1/6$, respectively, with endpoints also checked.

Write the reduced density operator as
$$
\hat\rho=S^2 s^2[(1+V+k)I+\textstyle\sum_i f_i(V)P_i].
$$
The spectator is a separate free circle scalar $\chi$ of period $2\pi$, with Lagrangian $`-g^{\mu\nu}\partial_\mu\chi\,\partial_\nu\chi/(4S^2)`$. A conserved total momentum $n=0$ or $1$ supplies $k=n^2$. Its speed is exactly one. There is no direct coupling to the register. Both candidate laws use the same spectator.

In $1\le V\le2$ let $x=1+V$ and $z=\delta b(V-1)$. The additive signal uses $f=z$ with $P=N$, the sum of the two occupation projectors on bits $A,B$. The second law adds
$$
f_{\rm pair}=\frac{2z^2}{(\sqrt x+\sqrt{x+z})^2},\qquad P=\Pi_{11}.
$$
This pair term is fixed at both spectator settings. Outside the signal interval both terms vanish. Let $a_k,b_k,d_k$ be the positive roots of $x+k,x+z+k,x+2z+k$. Use

```math
I_k=c\int_1^2\frac{a_k-2b_k+d_k}{V}\,dV,\qquad
S=-\frac{\pi}{2I_0},\qquad
\phi_k=cS\int_1^2\frac{b_k-a_k}{V}\,dV.
```

The additive mixed phase is $S I_k$. In the second law replace $d_k$ by $\sqrt{d_k^2+f_{\rm pair}}$ in that phase. All single phases remain $\phi_k$. Rationalization gives
$$
a_k-2b_k+d_k=\frac{-2z^2}{(a_k+b_k)(b_k+d_k)(a_k+d_k)}.
$$
At $k=0$ the denominator exceeds 16 and $c<2$. Consequently $0<-I_0<\delta^2(256/693)/4$ by $b^2\le b$. **The exact scale exceeds $10^{11}$.** Its numerical value is about $1.1788744466\times10^{12}$.

For a gate starting at $L$ with area $0\le\alpha\le 2\pi$ take

```math
q=4\alpha(693/256)b(4(V-L)),\quad T=q/(cS),\quad
f=2V\sqrt{1+V+k}\,T+V^2T^2 .
```

Here $P$ is a projector. The full generator $c\sqrt{\hat\rho}$ has relative term $qP$ exactly. A real orthogonal involution $U$ uses $P=(I-U)/2$ and area $\pi$. A phase of $e^{-i\alpha}$ on occupation uses the corresponding occupation projector. All pulses are disjoint in their interiors. The device is programmed separately for each known $k$. This requires recalibrating its gates, including the preparation. Within a setting the same gate coefficients work for both hypotheses.

Start with ten zeros, ordered as two sources, three copies of each source, then two destinations. Use the two quarter-width intervals from $1/2$ to 1 for preparation and fourteen consecutive quarter-width intervals starting at 2 for the other gates. The last ends at $11/2$. The following order fixes every slot.

| Slots | Equal-label reading | Sign-sensitive reading |
|---|---|---|
| Before signal, 1–2 | Hadamard on $A$, then on $B$ | Flip $A$ to one, then Hadamard on $B$ |
| After signal, 1–2 | Correct $A$ then $B$ with area $(-\phi_k)\bmod 2\pi$ each | Same |
| 3–4 | Zero area, then Hadamard on $B$ | Area $\pi/2$ on occupation of $B$, then Hadamard on $B$ |
| 5–10 | Controlled flips from $A$ to its three copies in order, then from $B$ to its three | Same |
| 11–12 | One optional flip on an indicated copy of $A$, then one on an indicated copy of $B$ | Same |
| 13–14 | Toggle each destination on a majority of its three copies, $A$ first | Same |

An omitted flip has zero area. The error slots model prescribed bit flips with their energy included. Each triple tolerates any one such flip. The two destination labels then reproduce the source labels. With mixed phase $D$ the first reading reports equality with probability $(1+\sin^2(D/2))/2$. In the second reading the corrected state of $B$ is $(1,e^{-iD})/\sqrt2$ up to a common phase. The extra turn and Hadamard route the $(1,i)/\sqrt2$ outcome to destination zero with probability $(1-\sin D)/2$. Its sign depends on a calibrated convention.

## 2. Uniform bounds on the classical material

Use a shift circle of charge one and a group scalar with target $SU(d)$, $d=1024$. Write $C=(d^2-1)/d$ and decompose $P_i=m_i I+r_i\cdot T$ in traceless Hermitian generators with $\mathrm{tr}(T_a T_b)=\delta_{ab}$. The normalized classical energy of these fields is
$$
E=e/S^2=s+\tfrac34s^2+\frac{|\xi|^2}{4C}+\tau(s)+g(s)\cdot\xi,\qquad
\tau=\sum_i m_i s^2 f_i(1/s),\quad g=\sum_i r_i s f_i(1/s).
$$
Here $\xi$ is group momentum per volume. On a row of the defining representation the reduced operators are $\xi_a=sT_a$ and $\sum_a T_a^2=CI$. Thus the first three terms give $s+s^2$ and the last two give the specified programme. Adding the independent spectator supplies the displayed reduced density. This uses quantization **after** homogeneous reduction.

The classical domain is $1/6\le s\le2$, $|\xi|\le32s$. In homogeneous motion the total group momentum evolves by the coadjoint action, preserving its invariant norm. The ball accommodates the defining representation's Casimir radius $\sqrt C<32$. A classical momentum in that ball is not a simultaneous assignment to the noncommuting quantum operators.

Put $p=(s,\xi)$, $v=\partial_p E$, $H=\partial_p^2 E$. Derivatives of $g,\tau$ below are with respect to $s$. The group block of $H$ is $I/(2C)$. Its Schur complement and the normalized strict gap are
$$
\sigma=\tfrac32+\tau''+g''\cdot\xi-2C|g'|^2,\qquad
\gamma=\frac{p\cdot v-p^T H p}{s}
=1+\tau'-s\tau''+(\xi/s)\cdot(g-sg'-s^2g'').
$$
We require $\sigma,\gamma,v_0>0$. For each term $0\le m_i\le1$. Use $R_i=23$ for $N$ since its traceless squared norm is $d/2$, and $R_i=16$ for any projector since a rank-$`j`$ projector has squared traceless norm $j-j^2/d\le d/4$. Thus $|r_i|\le R_i$.

In a window $\ell\le V\le h$ bound $|f_i|,|\partial_V f_i|,|\partial_V^2 f_i|$ by $A_i,B_i,D_i$. Direct differentiation gives $(s f)'=f-V\partial_V f$, $(s f)''=V^3\partial_V^2 f$ and $(s^2 f)''=2f-2V\partial_V f+V^2\partial_V^2 f$. Both combinations in the gap reduce to $\partial_V f-V\partial_V^2 f$ times their respective scalar or vector coefficient. Hence

```math
\begin{aligned}
v_0 &\ge 1-\sum_i [2A_i/\ell+B_i+32R_i(A_i/\ell+B_i)],\\
\sigma &\ge \tfrac32-\sum_i [2A_i+2h B_i+(1+32R_i)h^2D_i]
 -2048\left[\sum_i R_i(A_i+hB_i)\right]^2,\\
\gamma &\ge 1-\sum_i(1+32R_i)(B_i+hD_i),\\
(E-s)/s^2 &\ge \tfrac34-32\sum_i R_i A_i.
\end{aligned}
```

The last bound uses nonnegative profiles and traces. The cross term in the Hessian is squared **after** summing the contributions from all active terms.

| Profile | Window used for bounds | Bound triple $(A_i,B_i,D_i)$ |
|---|---|---|
| Signal | $[1,2]$ | $\delta(1,5,40)$ |
| Extra pair energy | $[1,2]$ | $\delta^2(1,11,155)$ |
| Any gate | $[1/2,6]$ | $(3100,62000,2000000)/10^{11}$ |

For the pair term, $U=\sqrt x+\sqrt{x+z}\ge2$ has $|U'|,|U''|\le2$ in $V$ by $x\ge2$, $|z'|\le5\delta$ and $|z''|\le40\delta$. The triple for $2/U^2$ is bounded by $(1,1,5)$. Multiplication by $b^2$ gives the stated bounds. For a gate, $ST$ is bounded through two derivatives by $(84,1680,53760)$ since $2\pi<7$, $693/256<3$ and $c>1$. The triples for $2V\sqrt{1+V+k}$ and $V^2$ are bounded by $(36,12,5)$ and $(36,12,2)$. Apply the product rule to both terms of $f$, using $S>10^{11}$.

| Strict lower bounds, rounded down | $v_0$ | $\sigma$ | $\gamma$ | $(E-s)/s^2$ |
|---|---:|---:|---:|---:|
| Additive signal | 0.955 | 0.307 | 0.373 | 0.742 |
| Signal including pair term | 0.955 | 0.307 | 0.373 | 0.742 |
| All gate windows at either setting | 0.999 | 1.130 | 0.938 | 0.749 |

The inactive intervals satisfy the baseline inequalities immediately. These are conservative bounds on the whole domain, obtained with rational arithmetic. The Schur complement is a positivity test. It is not the minimum eigenvalue of the full Hessian.

## 3. Why the local action now has two continuous derivatives

Restore physical units in the following definitions. Write $`v_*=\partial_p e`$, $A=(\partial_p^2 e)^{-1}$, $`n_*=p\cdot v_*`$ and

```math
R=A-pp^T/n_*,\qquad
K=pp^T/n_*+\tfrac12\left[R-\frac{(Rv_*)(Rv_*)^T}{v_*^T Rv_*}\right].
```

The strict margins extend by continuity to a slightly larger open convex neighbourhood of the compact domain. There the gradient map is injective by strict convexity and has a $C^3$ local inverse since $e$ is $C^4$. These inverses agree on overlaps. In velocity coordinates $A$ is $C^2$. The gap gives $R>0$ since $`p^T A^{-1}p<n_*`$. The bracket is positive semidefinite with kernel spanned by $`v_*`$. Since $`p\cdot v_*>0`$ we have $`0<K<A`$, $`Kv_*=p`$ and $K$ is $C^2$.

For the pulled back circle and group coframe $\theta^a_\mu$, form $X_{ab}=-g^{\mu\nu}\theta^a_\mu\theta^b_\nu/2$, $w_0=\sqrt{2X_{00}}$, $w_a=2X_{0a}/w_0$ for $a\ne0$. The positive shift velocity places homogeneous data in this timelike patch. With $\mathcal L_0$ the Legendre transform of $e$, the local action density
$$
\mathcal L(X)=\mathcal L_0(w)+\tfrac12 K(w):(2X-ww^T)
$$
is now $C^2$ in an open neighbourhood, including at gate boundaries. At homogeneous data $`2X=v_*v_*^T`$ and the first variation is $K:dX$ by $`Kv_*=p`$. The temporal principal matrix is $A$ and the spatial one is $K$ in an orthonormal frame. Thus the material squared characteristic speeds, the eigenvalues of $A^{-1/2}KA^{-1/2}$, lie strictly between zero and one there. The free spectator adds a separate luminal block. This argument does not establish nonlinear stability, global causality or quantum closure of the spatial constraint algebra.

## 4. A sign test with no numerical integration in the guarantee

At $k=0$ abbreviate $a=a_0$, $`b_*=b_0`$, $`d_*=d_0`$ and set $`w=2b_*-a`$. Then $`w^2=d_*^2+f_{\rm pair}`$ and $w>0$. The pair term cancels the mixed phase exactly. At $k=1$ the magnitude of the additive integrand is multiplied by

```math
R_1=\frac{(a+b_*)(b_*+d_*)(a+d_*)}
{(a_1+b_1)(b_1+d_1)(a_1+d_1)}.
```

The positive correction is multiplied by

```math
T_1=\frac{w+d_*}{\sqrt{w^2+1}+\sqrt{d_*^2+1}} .
```

Each ratio of sums lies between the smallest and largest individual ratios. For a positive root of squared size $y$ that ratio is $\sqrt{y/(y+1)}$. All three additive squared sizes lie in $[2,3+2\delta]$, and $w^2\le3+2\delta+\delta^2$. Thus $`0.54<R_1<0.65`$ and $`0.81<T_1<0.87`$. Averaging with the normalized positive magnitude of the original additive integrand gives
$$
D_{\rm add}=-(\pi/2)\langle R_1\rangle,\qquad
D_{\rm pair}=(\pi/2)\langle T_1-R_1\rangle .
$$
Both are inside the monotone half of the sine curve. Using $\sin x\ge x-x^3/6$ for positive $x$ here gives $p_{\rm add}>0.87$ and $p_{\rm pair}<0.38$.

For **24 independent preparations** with at most 0.02 absolute displacement of either probability, select the additive example for **16 or more positive outcomes**. The binomial upper tail at 0.40 is 0.00750975 and the lower tail below 16 at 0.85 is 0.00587349, rounded. These assumptions require calibrated controls and independently reset copies. A residual angular error of 0.04 radians alone can move the ideal probability by up to 0.02. The single phase at $k=1$ is about 906,017 radians. No physical calibration or noise budget has been demonstrated.

| Spectator | Law | Mixed phase | Equal labels | Positive sign reading |
|---:|---|---:|---:|---:|
| 0 | Additive | −1.57079633 | 0.75000000 | 1.00000000 |
| 0 | With pair term | 0 | 0.50000000 | 0.50000000 |
| 1 | Additive | −0.94553378 | 0.60367246 | 0.90540474 |
| 1 | With pair term | +0.38070971 | 0.51789971 | 0.31421027 |

These numbers use the new pulse. [The replay](../../collection/Joint-Geometry/regularity.py) checks the analytic bounds with rational arithmetic, then separately compares two quadrature resolutions and propagates occupied amplitudes through all 128 combinations of settings, laws, readings and correctable error patterns. Run it with Python 3.12 and the standard library. The construction relies on a fixed pair interaction, control over the independent spectator and a chosen homogeneous quantization. An interaction that senses the spectator could change this prediction.

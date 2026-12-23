# Zero mean at every station, including outside the code

[Device geometry](../Recorder.md) · [Exact arithmetic](check.py) · [Output](results.txt)

Each station can cancel its coupling to a spatially uniform direct term individually. Changing the signs independently can still enlarge the **local** perturbation considerably. The following bound holds pointwise for every sign assignment.

Use side $L=1/5$, radius $r=1/50$, spacing $\ell=r/m$, and $u=x/r$ relative to the receiver center. Put $t=|u|^2$, $`p=(1-t)_+^6`$ and
$$
 S=Cp,\qquad C=\frac{(L/r)^3}{4\pi(1024/45045)}<3503.
$$
For $`j\in\{-m,\ldots,m\}^3`$ set

```math
 W_j=\prod_{i=1}^3 H(|mu_i-j_i|),\qquad S'_j=-r^2\Delta_x(S W_j)=-C\Delta_u(p W_j).
```

Here $H(s)=1-126s^5+420s^6-540s^7+315s^8-70s^9$ for $0\le s\le1$, zero thereafter. Its first four derivatives vanish at both joins and $H(s)+H(1-s)=1$ on the unit interval. Hence $W_j$ is $C^4$, with support within $\sqrt3\ell$ of its station. Each $`S'_j`$ is $C^2$ and in $H^2$ on the torus. There are no distributional surface sources. Periodicity gives $`\langle S'_j\rangle=0`$ **for each $j$**. The partition of unity over the ball gives $`\sum_j S'_j=-r^2\Delta_x S`$, which is $C^3$. Thus a spatially constant coefficient multiplying the linear source contributes zero even for unrelated station signs. Products of sources or a spatially varying coefficient need not cancel.

## Absolute sum

In the following bounds use $u$ derivatives. The identity $H'=-630s^4(1-s)^4$ implies $2\sup|H'|<5$. With $w=1-2s$, $|H''|=(2520/64)|w|(1-w^2)^3$ is maximal at $|w|=1/\sqrt7$, giving $2\sup|H''|<19$. At most two weights in each coordinate contribute. In the other coordinates they are nonnegative and sum to one. Consequently, on the ball
$$
 \sum_j|\partial_i W_j|\le5m,\qquad
 \sum_j|\Delta W_j|\le57m^2.
$$
Also $|\nabla p|=12\sqrt t(1-t)^5\le9/4$ and $|\Delta p|=|(156t-36)(1-t)^4|\le36$, by checking the endpoints and respective interior extrema $1/11,5/13$. The product rule and $`\|\nabla p\|_1\le\sqrt3|\nabla p|`$ now yield

```math
 \boxed{\sup_{x}\sum_j |S'_j(x)|\le C(36+39m+57m^2).}
```

The bound is below **14,000,000** at $m=8$. The same bound controls the operator norm of $`\sum_j S'_j Z_j`$ on the entire register space. The quadratic order in $m$ is necessary for the worst case. At $u=(1/(4m),0,0)$ the central patch has a leading term $-Cm^2 H''(1/4)\ne0$ with remainder $O(1)$. On the unanimous code the sum is instead bounded by $36C$, independent of $m$.

## Pressure at fixed labels

Write $R=h^2 U$, $h=1+2/v$, $`U=q f(z-z_*)\sum_j \sigma_j S'_j/(2\sqrt{\mathcal A})`$ with signs $\sigma_j=\pm1$. In the original undifferentiated sender, replace $`S'_j`$ by $SW_j$. Let $U_0$ be $|q|$ times the corresponding profile bound divided by $2\sqrt{\mathcal A}$. The original pulse obeys $|f|\le1$, $|f'|\le14$, $|f''|\le96$. On $1\le v\le13$, $|z_v|\le1$ and $|z_{vv}|\le2/3$. Thus bounds on $|R|,|R_v|,|R_{vv}|$ are respectively
$$
 (R_0,R_1,R_2)=U_0\left(9,\ 12+9\cdot14,\ 32+24\cdot14+9(96+28/3)\right).
$$
From $P=-R-vR_v$ use $P_0=R_0+13R_1$ and $P_1=2R_1+13R_2$. Even at $m=8$, $\mathcal A=10^{44}$, the [replay](results.txt) checks $|a'|\le1$ for the differentiated receiver and $|b'|\le10^6$ for the original sender. Even applying strength $10^6$ to the differentiated profile alone gives
$$
 R_0+P_0<4/13,\quad P_0<4/13^2,\quad
 R_1+P_1<4/13^2,\quad P_1<8/13^3.
$$
These are the margins for the matter curves $\rho=4/v+4/v^2$, $p_{\rm mat}=4/v^2$ above the vacuum. They preserve positive pressure, density above pressure, and $`0<d(p_{\rm mat}+P)/d(\rho+R)<1`$ at fixed labels. The two signal windows are disjoint. This check concerns the assigned constitutive curves and excludes carrier stress and higher-order field corrections.

At fixed gains the worst-case perturbation bound scales as $O(m^2/\sqrt{\mathcal A})$. The device family $\mathcal A=10^{44}(m/8)^{14}$ makes it decrease as $O(m^{-5})$. Fixed $\mathcal A$ does not give an unlimited resolution guarantee.

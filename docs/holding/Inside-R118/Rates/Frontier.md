[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Frontier.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A single accuracy law for reading, writing and preserving a signal

[Signal and apparatus](README.md) · [Sharp coefficient](Sharp.md) · [One and two copies](Two.md) · [Recorded information](../Information/README.md) · [Rotation tests](../../../../papers/records-2026-12-25/Inside-R118/Rates/rotate.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Rates/rotate.txt)

The selective return problem protects one input perfectly. Drop that condition and test both inputs. Use exactly the same energy width, independent preparation, degenerate labels and energy-conserving dilation. The observer may spend its clock. No interaction-range restriction is imposed in this part.

## 1. The attainable boundary

Let $e_H,e_G$ be the two squared-overlap infidelities with the desired pure outputs $H\alpha,G\beta$, including their labels, with $0\le\lambda=|\langle\alpha|\beta\rangle|<1$. Use the order $k$, coefficient $a$ and constant $C_k$ of the [sharp law](Sharp.md). Put $L=(1-\lambda)|a|\sqrt{C_k}$.

**For any sequence of clocks and operations**
$$
                 \liminf_{W\to\infty}W^k(\sqrt{e_H}+\sqrt{e_G})\ \ge\ L .
$$
**Every split of the leading cost is attainable.** For $0\le t\le1$ there exist designs with
$$
             W^{2k}(e_H,e_G)\longrightarrow L^2(t^2,(1-t)^2).
$$
At either endpoint the protected input can be returned exactly for every $W$. Consequently the least worst-case error and the least equal-prior average error have the same leading coefficient $L^2/4$. For weights $p,1-p$ with $`0<p<1`$ the least average coefficient is $p(1-p)L^2$, attained at $t=1-p$. Minimize $p x^2+(1-p)y^2$ for $x+y\ge L$ to obtain the last assertion.

## 2. Lower bound when both outputs may change

Write the joint outputs as
$$
 U=H\alpha\otimes v+R_H,\qquad V=G\beta\otimes\eta+R_G,
$$
where each leading term is the projection onto its desired signal and label with all waste allowed. Write $U_0,V_0$ for these terms. The residual norms are $\sqrt{e_H},\sqrt{e_G}$. Let $A$ be a real smooth function $f$ of the total energy divided by $W$. Total energy conservation fixes $`\|AU\|^2=\|AV\|^2=U_f=\sum_n w_n f(n/W)^2`$. The following subtraction counts the cross residual only once,

```math
 |\langle U|AV\rangle-\langle U_0|AV_0\rangle|
 \le \sqrt{e_G}\sqrt{U_f}+\sqrt{e_H}(\sqrt{U_f}+\|f\|_\infty\sqrt{e_G}).
```

Indeed use $\langle U|A R_G\rangle+\langle R_H|A V_0\rangle$ and $`\|A V_0\|\le\|AV\|+\|A R_G\|`$. It suffices to bound $f$ on a fixed neighborhood of the interval containing the projected and actual scaled energies for large $W$.

As in [the energy identity](README.md), the left side is
$$
 \left|\sum_{i,u} c_i(r_u-\lambda h_u) f((u+e_i)/W)\right|,
 \quad h_u=\langle v_u|\eta_u\rangle .
$$
Both projected waste distributions now need to be compared with $r$. For $`d^H_u=\|v_u\|^2`$ we have $`\|P*(d^H-r)\|_1\le2\sqrt{e_H}`$ and likewise for $G$. Thus the average of $g=f^{(k)}$ against either differs from that against $r$ by at most $O_f(\sqrt{e_H}+\sqrt{e_G}+W^{-1})$. Use $`2\mathrm{Re}\, h_u\le d^H_u+d^G_u`$. When the scaled sum of root errors stays bounded, their product is negligible at scale $W^{-k}$. Taylor cancellation and the positive dual test $2g-f^2\ge m>0$ now give
$$
 W^k(\sqrt{e_H}+\sqrt{e_G})\sqrt{U_f}
      \ge |a|(1-\lambda)(m+U_f)/2-o(1).
$$
The argument with subsequences in [the sharp bound](Sharp.md) proves Section 1. If the scaled sum diverges there is no lower bound left to check along that subsequence. The same argument shows that the optimal weak limits of the clock populations in [the first two orders](Two.md) apply to every split of the cost.

## 3. Matching rotations

Use the same clock on the desired outputs as initially. Divide each pair of vectors by $\sqrt{w_n}$ in each occupied total energy. Rephase the second input and corresponding target by the same phase so that the normalized input overlap is $`x_n=|[Z*r]_n|/w_n`$. The target overlap is then $\lambda x_n$. Rephase back when assembling the output.

In the real plane of the two rephased targets reduce their separation angle by
$$
              \delta_n=\arcsin x_n-\arcsin(\lambda x_n).
$$
Move the first target toward the second by $t\delta_n$, and the second toward the first by $(1-t)\delta_n$. The resulting pair has exactly the original input Gram matrix, including when $x_n=1$. An energy-sector isometry implements it. The actual infidelities obey
$$
 e_H\le1-\left(\sum_n w_n\cos(t\delta_n)\right)^2,\qquad
 e_G\le1-\left(\sum_n w_n\cos((1-t)\delta_n)\right)^2 .
$$
For small $x$, $2[1-\cos(t\delta)]/x^2\to t^2(1-\lambda)^2$. On the full interval this numerator is at most $2[1-\cos\delta]\le2(1-\lambda)x^2$. The grid construction and endpoint estimates of [the sharp bound](Sharp.md) therefore give the two upper coefficients. For the infimum over profiles one can take a sequence of smooth densities approaching $C_k$ and increase the width threshold for each to make its approximation error tend to zero. The lower bound on the sum forces equality in both coefficients. The estimate addresses all allowed output waste even though this explicit construction aims for a product with the original clock.

## 4. Reading the answer on the same trial

Let the labels be orthogonal, $\lambda=0$, and choose $t=1/2$. In sector $n$ the two targets live in distinct label spaces. Measuring the label after the rotation gives each hypothesis conditional error $\sin^2(\delta_n/2)$. This is the optimal decision at that clock state,
$$
       P_{\rm err}(r)=\frac12\sum_n w_n(1-\sqrt{1-x_n^2}).
$$
Indeed any energy-conserving read into a degenerate classical pointer has an invariant effect, so it can only exploit the separate total energy sectors. The two normalized pure states there have overlap $x_n$, hence the difference of their projectors has eigenvalues $\pm\sqrt{1-x_n^2}$ on their span in the nondegenerate case. Projection onto its positive part is the optimum binary test. A pure clock realizes the bound. Granting access to an inert purification gives a mixed clock the same upper limit on success at its energy weights.

The **decision** optimum also has sharp leading coefficient $|a|^2 C_k/4$. To prove the lower bound without presuming signal return, use $P_{\rm err}\ge\sum_n w_n x_n^2/4$. Cauchy–Schwarz bounds

```math
 \left|\sum_n [Z*r]_n f(n/W)\right|^2\le
                    4 P_{\rm err}\sum_n w_n f(n/W)^2 .
```

Taylor expansion and the same dual test yield $\liminf W^{2k} P_{\rm err}\ge |a|^2 C_k/4$. The half-angle rotation achieves this coefficient while also passing the harder joint test of the correct label **and** restored signal with the same leading error. Dephasing the final label to make a readable copy preserves the target projection probability.

Thus under these assumptions the best leading decision cost already pays for returning the original signal. This is a large-width result. Exact nondisturbing readout at finite width is forbidden for these phase pairs, and at finite width the two error probabilities can be different. The [finite criterion](Joint.md) decides when the two rates coincide. A [local reader](../Gate/README.md) and a [time bound](../Gate/Speed.md) describe the cost of writing. Recharging the clock and erasing the record remain separate tasks.

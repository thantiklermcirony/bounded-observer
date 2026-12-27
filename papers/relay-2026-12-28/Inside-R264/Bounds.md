# What a Bell recovery score certifies

**R264 · A sharp upper bound from one scalar and a check on disjoint holders**

[Guide](README.md) · [Calculation](bounds.py) · [All ten rows](bounds.txt)

In a reported ten-qubit example, the old outputs become better at supplying a Bell partner between the fourth and fifth prior releases. That ordering survives optimization over all local decoders **if the quoted scores are accurate to their displayed precision**. A change of phase can still change what one fixed decoder sees.

## Two calculations of the same score

Let $A$ be the newly released qubit, $X$ the held system and $Y$ everything else, including any purification. Write $\rho=\rho_{AX}$, $\tau=I_A/2$, and $\Phi$ for the normalized Bell projector. The best deterministic recovery probability is

```math
p_X=\max_{\mathcal D}\mathrm{Tr}\big[\Phi\,(\mathrm{id}_A\otimes\mathcal D)(\rho)\big],
```

where the channel maps $X$ to a qubit. Write $`F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1`$ for root fidelity. By purification overlap, $p_X=\max_{\sigma_Y} F(\rho_{AY},\tau\otimes\sigma_Y)^2$. Indeed, dilate the decoder to an isometry and maximize the overlap with a Bell pair times a residual pure state. Varying that residual state varies its marginal $\sigma_Y$. The first branch of the reported `pair()` calculation fixes $\sigma_Y=\rho_Y$, giving

$$
q_X=F(\rho_{AY},\tau\otimes\rho_Y)^2\le p_X .
$$

The second branch reshapes $\rho$ as $H_{x,(a,b,x')}=\rho_{ax,bx'}$. Then $`HH^\dagger=R=\mathrm{Tr}_A(\rho^2)`$ and

```math
q_X=\tfrac12\|H\|_1^2=\tfrac12(\mathrm{Tr}\,\sqrt R)^2 .
```

To see the equality, apply $I_{AX}\otimes\sqrt{\rho_Y}$ to the pure state. By Schmidt decomposition this gives the same vector as applying $\sqrt{\rho_{AX}}\otimes I_Y$. Its two marginals across $X$ and $AY$ have equal nonzero spectra. They are $R$ and $(I_A\otimes\sqrt{\rho_Y})\rho_{AY}(I_A\otimes\sqrt{\rho_Y})$. This is the order-$`2`$ and order-$`1/2`$ case of [Tomamichel, Berta and Hayashi, Theorem 2](https://arxiv.org/pdf/1311.3887#page=7).

## How good could any decoder be?

$$
\boxed{q_X\le p_X\le U(q_X)=\frac{1+\sqrt{3(4q_X-1)}}4 .}
$$

Work on the support of $R$ on $X$, which equals the support of $\rho_X$. Put $`\sigma=\sqrt R/\mathrm{Tr}\,\sqrt R`$ and $S=\tau\otimes\sigma$. For any decoder pull the Bell test back to $E=(\mathrm{id}\otimes\mathcal D^\dagger)(\Phi)$. Then $0\le E\le I$, $`\mathrm{Tr}_A E=I_X/2`$ and $`\mathrm{Tr}\,ES=r=1/4`$. For $`p=\mathrm{Tr}\,E\rho`$, weighted Hilbert–Schmidt Cauchy–Schwarz gives

```math
\begin{aligned}
(p-r)^2
&\le\mathrm{Tr}[(E-rI)^2 S]\,
      \mathrm{Tr}[(\rho-S)^2 S^{-1}]\\
&\le r(1-r)(4q_X-1).
\end{aligned}
```

Here $E^2\le E$ and $`\mathrm{Tr}\,\rho^2 S^{-1}=2\mathrm{Tr}\,R\sigma^{-1}=4q_X`$. In particular $q_X\ge1/4$. The upper bound is sharp with unrestricted finite dimensions. For $\rho=p\Phi+(1-p)(I-\Phi)/3$ and $1/4\le p\le1$, the identity decoder reaches $p$, while $q_X=p^2+(1-p)^2/3$.

[Renes, equation 9](https://arxiv.org/pdf/1707.01114#page=2) uses the same binary Bell test. [Equation 13](https://arxiv.org/pdf/1707.01114#page=3) has the same quadratic for pretty good recovery. The proof above establishes it directly for the particular $q_X$ computed here. An arbitrary achievable lower score in place of $q_X$ would give no such upper bound.

For disjoint holders $X,Y$, [Renes, equation 18](https://arxiv.org/pdf/1707.01114#page=4) also gives

$$
p_X\le M(p_Y),\qquad
M(y)=\tfrac14\big(\sqrt y+\sqrt{3(1-y)}\big)^2 .
$$

If $q_X\in[l_X,h_X]$ and $q_Y\ge l_Y\ge1/4$, the certified interval is $[l_X,\min(U(h_X),M(l_Y))]$ because $U$ increases and $M$ decreases on this range.

## Reading the reported numbers

These inputs are transcribed from the first two score rows of a ten-qubit calculation starting in a known pure state. They concern the newly released qubit at each step. The two holders have the previously released qubits and the remaining qubits respectively. We assume nearest-thousandth rounding, widen each score by $0.0005$ and intersect with $[1/4,1]$. The bounds below round outwards again.

| Prior releases | Old score | Remaining score | Old optimum | Remaining optimum |
|---|---|---|---|---|
| 4 | 0.424 | 0.788 | 0.4235–0.6118 | 0.7875–0.8856 |
| 5 | 0.805 | 0.415 | 0.8045–0.8955 | 0.4145–0.6024 |
| 7 | 0.989 | 0.261 | 0.9885–0.9948 | 0.2605–0.3429 |

The [check](bounds.py) uses integer comparisons for the rounded ceilings. It also tests the two formulas numerically on small pure states and the equality family. It does not reproduce the ten-qubit evolution or bound errors in its original numerical calculation. The ordering is conditional on those inputs and says nothing universal about the halfway point.

At seven prior releases, a reported fixed Bell test fell from $0.989$ to $0.004$ after a unitary on the old outputs. Any such unitary preserves both $q_X$ and $p_X$. An optimized decoder can first apply the inverse, and the reduced state of $A$ alone is unchanged. The change in the joint test concerns a chosen phase reference. It cannot by itself establish a loss of recoverability or a signal to an observer restricted to $A$.

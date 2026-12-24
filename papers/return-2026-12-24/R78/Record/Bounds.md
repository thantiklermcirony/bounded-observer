# How much unequal response can a noisy three-cycle hide?

**R78 · Daniel John Murray · Bounded Observer programme**  
[Record, section 6](README.md#6-what-becomes-of-the-signed-response) · [Reproducible calculation](bounds.py)

In the ball model, the same unknown rotation appears twice in the data, once in the forward matrix and once in its algebraic inverse. **Their ratio cancels the angle.** A three-cycle is useful because it makes both entries large. The gate need not turn through exactly the commanded angle.

In the synthetic example below, the observed cycle misses by 0.001 in one row. With simultaneous errors of 0.003 per table entry, the allowed response ratio is between **0.98589 and 1.01027**. A factor of 1.05 in either direction would require a visible miss above **0.01298**.

## 1. Separate the ball hypothesis from the test

Assume a normalized three-dimensional preparation ball with coordinates $x$ and a fixed detector. Allow the observed word coordinates to be distorted. Otherwise the exact symmetry conclusion of Record would already fix the answer. In the row order $s,t,st$ write the three means as
$$
h(x)=d+Mx,\qquad M=\mathrm{diag}(a,v,b)
$$
in orthonormal preparation coordinates $Z,X,Y$. The gains may be signed. This model assumes those three response axes, with no cross terms. Section 5 gives a weaker result without that assumption. A deterministic reversible gate of a ball fixes its center and has orthogonal matrix $R$. The same detector must act after the gate, with the same sign labels and no extra input from the gate controller.

Target the cycle $P(h_1,h_2,h_3)=(h_3,h_1,h_2)$, equivalent to $(s,t)\mapsto(st,s)$. Put $`\alpha_i=\|M_{i:}\|_2`$. For the centered means there is a sharp all-preparation threshold,

```math
\min_{R\in SO(3)}\ \max_{\|x\|\le1}
\|(MR-PM)x\|_\infty=\max_i\alpha_i-\min_i\alpha_i.
```

Each row error is at least the difference in the two row lengths by the reverse triangle inequality. The three directed edges cover all three unordered pairs. Equality follows with $R=SPS$, where $S$ holds the signs of the gains on its diagonal. This has determinant one. If the gate set is smaller the lower bound still holds. The uncentered test must also check $d-Pd$. Paired differences below remove offsets, so by themselves they cannot certify that check.

## 2. Two tables, six probe settings

Prepare three pairs of states $x_j^+,x_j^-$, $j=1,2,3$. They need neither be pure nor antipodal. Repeat each setting with and without the gate on separate trials. Keep procedures matched and randomize the order. Use half the difference of the two means in each pair as a column of a table. With $X_0$ having columns $(x_j^+-x_j^-)/2$, the ordinary and encoded tables are
$$
H=MX_0,\qquad G=MRX_0.
$$
Axes and purities of the probes may be unknown. The same $X_0$ must describe both experiments, up to errors included in the budget. Suppose first that the tables are invertible. Define

```math
Q=GH^{-1},\qquad
u=Q_{13}=\frac ab R_{13},\qquad
w=(HG^{-1})_{31}=\frac ba R_{13}.
```

The second identity uses $R^{-1}=R^T$. Computing $HG^{-1}$ uses the two tables already taken. It requires no assertion that two more applications realize the inverse gate. Thus if $R_{13}\ne0$,
$$
\boxed{\quad r=\left|\frac ba\right|=\sqrt{\frac wu},\qquad uw=R_{13}^2\le1.\quad}
$$
For the target orientation $u,w$ are positive. If one entry is indistinguishable from zero, the ratio test may be uninformative. Opposite resolved signs or a product definitely greater than one falsify the stated model. A nonideal rotation alone cannot cause either failure.

## 3. Absolute error and a rejection threshold

Hats denote observed tables. Assume **simultaneous** entrywise errors at most $e_H,e_G$. Include detector drift and differences in the preparation procedures. For example, a bound $\zeta$ on the norm of each encoded half-difference's preparation drift adds at most $\zeta$ to $e_G$, since each mean has range in $[-1,1]$.

Define
$$
g_H=\sigma_{\min}(\widehat H)-3e_H,\qquad g_G=\sigma_{\min}(\widehat G)-3e_G.
$$
Require both positive for this certificate. The operator error of a three-by-three table is at most its Frobenius error, hence at most three times its entry budget. One may replace each observed least singular value by a lower bound. For example use $`\|\widehat H\|_2/\kappa_2(\widehat H)`$ with a certified lower bound on the numerator and upper bound on the condition number. A condition number alone cannot set an absolute signal scale.

For the first row let

```math
D=\|\widehat G_{1:}-\widehat H_{3:}\|_2,\qquad
E=D+\sqrt3(e_G+e_H).
```

Subtracting the target row before inversion gives $|u-1|\le E/g_H$ and $|w-1|\le E/g_G$. Indeed $u-1$ is entry 3 of $(G_{1:}-H_{3:})H^{-1}$, with reversed roles for $w-1$. Since $|u|\le1/r$ and $|w|\le r$, for $E<\min(g_H,g_G)$,
$$
1-E/g_G\ \le r\le\ (1-E/g_H)^{-1}.
$$
Equivalently, a rival predicting $r\ge K$ or $r\le 1/K$, $K>1$, requires the following **observed** discrepancy,
$$
\boxed{\quad D\ \ge\ \min(g_H,g_G)(1-1/K)-\sqrt3(e_H+e_G).\quad}
$$
If the right side is negative the test gives no exclusion. A large discrepancy alone cannot establish unequal response because a misdirected gate can also miss.

### Tighter intervals from individual entries

For one entry $`(AB^{-1})_{ij}`$, use $Z_0=\widehat B^{-1}$, $z=\widehat A_{i:}Z_0$, $`l_j=\sum_k|(Z_0)_{kj}|`$ and $L=\sum_j l_j$. If $e_B L<1$, the true $B$ is invertible because $`\|(B-\widehat B)Z_0\|_\infty<1`$ in maximum row sum norm. Then

```math
|(AB^{-1})_{ij}-z_j|\le
l_j\,\frac{e_A+e_B\|z\|_1}{1-e_B L}.
```

For proof put $y=A_{i:}B^{-1}$. From $`y-z=[(A-\widehat A)_{i:}-y(B-\widehat B)]Z_0`$ one gets $`|y_j-z_j|\le l_j(e_A+e_B\|y\|_1)`$. Sum over $j$ and use $`\|y\|_1\le\|z\|_1+\|y-z\|_1`$.

Apply this twice to obtain positive intervals $[u_-,u_+]$ and $[w_-,w_+]$. Intersect the two constraints from section 2,

```math
r_-\equiv\max\{w_-,\sqrt{w_-/u_+}\}\le r\le
\min\{1/u_-,\sqrt{w_+/u_-}\}\equiv r_+.
```

An empty intersection rejects the fit. A nonempty interval is an outer bound, with no guarantee every value in it is attainable.

## 4. A numerical example with a sampling budget

Use the synthetic tables

```math
\widehat H=0.5 I,\qquad
\widehat G=\begin{pmatrix}0&0&0.501\\0.5&0&0\\0&0.5&0\end{pmatrix},
\qquad e_H=e_G=0.003.
```

Then $g_H=g_G=0.491$, $D=0.001$. Section 3 gives $`0.97679<r<1.02376`$ and a residual floor of $0.0129886\ldots$ for $K=1.05$. The individual entries tighten the ratio to $`0.98589<r<1.01027`$.

There is also an absolute gain bound. Let $E_{\max}$ be the largest of the three row budgets $E$ using the corresponding target rows. Put $\delta=E_{\max}/\max(g_H,g_G)$. Since $H=MX_0$ and $G=MRX_0$, one has $\sigma_{\min}(X_0)\ge\max(g_H,g_G)/\alpha_{\max}$ for orthogonal rows. Applying the row threshold of section 1 gives
$$
\alpha_{\min}\ge(1-\delta)\alpha_{\max}.
$$
For this detector $a^2+v^2+b^2\le1$. Indeed a word with character vector $c=(s,t,st)$ has probability $(1+c^T h)/4$, requiring $`\|M^Tc\|_2\le1+c^Td`$. The left side is the same for every word and the offsets average to zero. Consequently for $\delta<1$,

```math
\big||b|-|a|\big|\le
\frac{\max(1-r_-,\,1-1/r_+)}{\sqrt{1+2(1-\delta)^2}}.
```

The example gives an absolute gap below **0.00830**.

For an illustrative sampling budget, take $n$ independent shots per setting, six preparations times two gate choices. Each half-difference combines two independent averages of signs. The bounded-sum Hoeffding inequality gives failure probability at most $2\exp(-ne^2)$ for one entry. Union over 18 entries gives $36\exp(-ne^2)$, without assuming that $s,t,st$ from the same shot are independent. With $n=10^6$ and $e=0.003$ the total sampling failure bound is below 0.00445, assuming no systematic error. This is twelve million trials. Shared drift or serial dependence calls for a different error analysis.

## 5. Which assumptions can fail?

- **Oblique response axes.** For arbitrary rows of $M$ the same radius argument uses $`\|M\|_2\le\sqrt3\,\alpha_{\max}`$. Replace $\delta$ by $`\sqrt3\,\delta`$. If this is below one, $\alpha_3/\alpha_1$ lies between $`1-\sqrt3\,\delta`$ and its reciprocal. The synthetic interval becomes $(0.95981,1.04188)$ after outward rounding. These are half-ranges of the means. Identifying them with coefficients along independently named physical axes requires checking those axes. One exact cycle does not do that. For example $M=(I+\mathbf1\mathbf1^T/4)/4$ commutes with $P$ and gives positive word probabilities, yet its rows are oblique.
- **A dissipative gate.** For an affine ball map, its linear part is a contraction by comparing antipodal inputs. For diagonal $M$ the forward inequalities $|Q_{i,\pi(i)}|\le\alpha_i/\alpha_{\pi(i)}$ still hold, with $\pi=(3,1,2)$ in row order. If $c_i$ are positive lower bounds on those entries' magnitudes, $c_2c_3\le r\le1/c_1$. The inverse-angle cancellation may fail. With $M=I/2$ and gate $0.9P$, it returns $10/9$ even though $r=1$. The product $uw$ still equals one. A successful cycle alone does not certify reversibility.
- **Unresolved probes.** With $M=\mathrm{diag}(0.4,0.5,0.6)$ choose all probe differences on the line proportional to $M^{-1}(1,1,1)^T$. The identity gate passes the cycle test there despite $r=1.5$. Small perturbations can make the table invertible while leaving the miss arbitrarily small. Conditioning matters.
- **A change of labels.** Relabelling the detector output gives $G=PH$ for any gains, even on perfect probes. The pre-readout gate and common detector must be established independently. An unobserved communication path can have the same effect.

These bounds address the three terminal contrasts in an assumed ball. They cannot establish the sign orientation, the action on every later measurement, the absence of hidden memory, or the exact group and composition premises from a finite list of trials.

Run **python -B bounds.py** for the synthetic calculation, a nonaligned probe example and failure controls. The interval and gap checks use rational arithmetic and outward square-root bounds. The sampling probability is displayed numerically. No laboratory measurements enter the example.

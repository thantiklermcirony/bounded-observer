# Three scales can expose a hidden recoil

[Main study](README.md) · [Verification](Checks.md) · [Checks](loop.py) · [Transcript](loop.txt)

**R149 · Conditional calculation [D] · Exact rational example**

A meter's zero and an apparatus taking momentum are different problems. Swapping two meters can address the first. The second depends on whether the impulse is reproducible. Here is a test that even allows arbitrary relabelling of the waves between runs.

## 1. What must be repeated

In one observer's calibrated readings write $\sigma=p/E$ for signed momentum per energy. At each scale $t$ let the two daughters have total energy $t$ and energy ratio 7 to 1. Assign the left daughter, parent and right daughter to three distinct entries $l,z,u$ of

```math
S=\{-3/2,-3/4,3/4,3/2\}.
```

Suppose the unobserved apparatus gains **the same** energy $\mu$ and momentum $\nu$ on all three trials. Total energy then puts the incoming energy at $t+\mu$. Total momentum requires

$$
\nu=q_i(\mu),\qquad q_i(\mu)=z_i\mu+t_i d_i,\qquad
d_i=z_i-\frac{7l_i+u_i}{8}.
$$

This is a within-observer test. The second observer applies it to their own readings of the same trials. Neither observer has to know the other's apparatus offsets. The 7 to 1 result below concerns the observer seeing that ratio at all three scales.

Allow deviations $|\nu-q_i(\mu)|\le\eta t_i$. For example, if actual gains are $\mu+e_i,\nu+p_i$ then the deviation is $|z_i e_i-p_i|$. A separate bound on this combination is needed to exclude a varying recoil. Uncertainty in $t_i$, ratio and line assignments must also be propagated. A common rescaling of energy and momentum leaves this test unchanged.

## 2. Two scales can always be fooled

At any positive scales $`a<b`$, choose $(l,z,u)=(3/2,3/4,-3/2)$ on the first run and reflect all three signs on the second. Set $\mu=(a+b)/4,\ \nu=3(b-a)/16$. Both equations hold exactly. This works because we permit different labels on the two trials. With fixed, independently tracked lines, differencing two runs instead gives $(b-a)d=0$ under exact balance, which is impossible at ratio 7.

Even the three scales $1,2,3$ allow exact agreement. In units of one quarter, use the ordered triples $(-3,6,3),(3,6,-6),(-6,3,-3)$ and take $\mu=47/8,\ \nu=87/8$.

## 3. Three different scales force a positive residual

**For scales $1,5,15$ the smallest possible $\eta$ is exactly $21/128$**, about 0.1641 in signed momentum-per-energy units. This allows every relabelling and arbitrary common $\mu,\nu$ with positive incoming energies. It is a sharp algebraic bound for the stated residual model. A particular mechanical reservoir may satisfy additional constraints.

Here is a finite certificate. For each of the $24^3$ assignments, put $w=(z_2-z_3,z_3-z_1,z_1-z_2)$. The weights sum to zero and their scalar product with the parent readings vanishes. If the weights are nonzero, eliminating both apparatus parameters gives

$$
\eta\ \ge\ \frac{|\sum_i w_i t_i d_i|}{\sum_i |w_i|t_i}.
$$

Also $\mu\ge-1$ from the unit row. For every pair with $z_i\ge z_j$, including ties,

$$
\eta\ \ge\ \frac{t_i d_i-t_j d_j-(z_i-z_j)}{t_i+t_j}.
$$

This follows by subtracting the two balances and minimizing the difference at the lower energy boundary. It works even when all weights vanish. Take the largest of zero and the applicable bounds for each assignment, then the smallest over assignments. [The exact enumeration](loop.py) gives $21/128$. Equality is attained with triples $(-6,-3,3),(6,3,-3),(6,3,-6)$ in quarter units and $\mu=155/64,\ \nu=-345/256$. The three signed residuals $(\nu-q_i)/t_i$ are $0,-21/128,21/128$.

Only the scale settings changed between the successful and failed three-trial tests. Isolated readings and a pair of readings could have let the apparatus absorb the discrepancy indefinitely in the fit.

## 4. Calibration and a decisive failure control

Suppose two meters have stable responses $M_j(E)=g_j E+b_j$ with $g_j>0$. Subtract each blank reading. Route a matched repeat through the opposite assignment of the two meters. The product of the two measured left-to-right ratios equals the true ratio squared. Relative total scales can be obtained by comparing the same daughter on the same meter across scales when the ratio stays fixed. This relies on matched repeats, linearity, stable routing and no additional energy transfer by the swap. Without those checks a detector gain ratio of $7/3$ alone can make 3 look like 7.

A setting-dependent impulse can defeat the entire test. Keep $l=-3/2,z=-3/4,u=3/2$ fixed, choose $\mu_i=0$ and let $\nu_i=3t_i/8$. Every balance holds. This is an algebraic alternative, with no claim about its realization by a free mass. An independent apparatus model or an observed bound on drift is indispensable. If the apparatus can take a proportional share, increasing the number of scales alone cannot distinguish the explanations.

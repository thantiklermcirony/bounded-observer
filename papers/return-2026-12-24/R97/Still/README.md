# Six stationary readings predict the shape of four transitions

[R97 overview](../README.md) · [Lean](Still.lean) · [Log](Lean-log.txt) · [R96 apparatus](../../R96/Exchange/README.md) · [R96 daughter fractions](../../R96/Lines/README.md) · [Numerical check](check.py) · [Results](results.txt)

**No stopping law is needed if one can prepare the dressed eigenstates.** Six yes/no frequencies, one for each of two branches in three sectors, specify all four external gaps up to a single common factor. The two lists can even arrive separately with their labels removed. Keeping the six ensembles separate is essential.

This is a compatibility test for the specified apparatus. A correct ratio alone can miss an inconsistency that the full shape detects.

## 1. The stationary experiment

Use $c=1$. In the R96 bare basis of empty mediator and normalized image $V|s\rangle/\sqrt{\xi_s}$, write

```math
H_s=M_* I+\begin{pmatrix}0&g\sqrt{\xi_s}\\g\sqrt{\xi_s}&\Delta\end{pmatrix},
\qquad \Omega_s=\sqrt{\Delta^2+4g^2\xi_s},
\qquad M_s^\pm=M_*+(\Delta\pm\Omega_s)/2 .
```

Take $\Delta,g>0$. Positive detuning is an input. Reversing its sign, shifting $`M_*`$ by the original detuning and reversing the detector endpoints preserves the paired masses and all six readings. The sectors $G,A,B$ have $\xi_G>\xi_B>\xi_A>0$. The full R96 apparatus also contains a sector at $\xi_{\max}$.

| Model | $\xi_G$ | $\xi_A$ | $\xi_B$ | $\xi_{\max}$ | $r=(\xi_G-\xi_A)/(\xi_G-\xi_B)$ |
|---|---:|---:|---:|---:|---:|
| Real | 1672 | 1648 | 1656 | 1680 | $3/2$ |
| Complex | 2172 | 2064 | 2148 | 2208 | $9/2$ |

On each trial prepare a single eigenstate $s^\pm$, isolate it, then measure the bare occupied projector $n=\mathrm{diag}(0,1)$ once. The spectral projectors are

```math
\Pi_s^\pm=\tfrac12\left[I\pm \frac{2H_s-(2M_*+\Delta)I}{\Omega_s}\right].
```

They commute with $H_s$, so $P_s^\pm=\mathrm{tr}(n\Pi_s^\pm)=(1\pm\Delta/\Omega_s)/2$ at every delay. Delays can differ across preparations. The trigger must leave the state unchanged until readout and cannot select trials according to their outcomes.

Suppose the recorded probability is $y_s^\pm=\alpha+\beta P_s^\pm$, with a common nonzero gain $\beta$ of either sign. Require both detector endpoints $\alpha,\alpha+\beta$ in $[0,1]$. Write $D_s=y_s^+-y_s^-=\beta\Delta/\Omega_s$ and $d_s=|D_s|$. Each pair has midpoint $\mu=\alpha+\beta/2$, and $`0<d_G<d_B<d_A`$. Consequently, after sorting the six numbers, the outermost pair is $A$, the next $B$, and the innermost $G$. This removes any need to know the sign of the gain.

Define $\eta_s=d_G/d_s=D_G/D_s=\Omega_s/\Omega_G$. Immediately,

$$
\boxed{R=\frac{1-\eta_A^2}{1-\eta_B^2}
=\frac{\xi_G-\xi_A}{\xi_G-\xi_B}=r}.
$$

No absolute calibration, coupling expansion, elapsed time or fourth sector enters the ratio.

## 2. A sharper comparison than the ratio

Assume the external experiment sees the same Hamiltonian, with all four parents $A^\pm,B^\pm$ decaying to the same daughter $G^-$ of mass $m=M_G^->0$. As in R96, let $\rho_s^\pm=m/M_s^\pm$ and $h_s^\pm=1/\rho_s^\pm-1$. Put $C=\Omega_G/(2m)$. Then

$$
\boxed{h_s^\pm=C(1\pm\eta_s)},\qquad
\boxed{\frac{h_s^-}{h_s^+}=\frac{D_s-D_G}{D_s+D_G}} .
$$

In increasing order the four $h$ values are $B^-,A^-,A^+,B^+$. Their mean is $C$. Thus the stationary data alone predict **each gap divided by the mean of the four gaps**. They cannot predict $C$ or the absolute daughter fractions without additional information. Conversely, the observed $h$ list supplies $C$ without a mass unit.

The product relation $h_A^-h_A^+/(h_B^-h_B^+)=R$ follows, as do equal sums for the two pairs. Both weaker checks can survive a change in $g/\Delta$ between experiments. The normalized shape detects that change because $\eta_s^2=(1+4(g/\Delta)^2\xi_s)/(1+4(g/\Delta)^2\xi_G)$ decreases strictly with $g/\Delta$ for $s=A,B$.

## 3. Exact compatibility in both directions

Fix a row of the table. Given six unordered exact readout probabilities in $[0,1]$ and four unordered fractions in $(0,1)$, the following conditions are necessary and sufficient **for an algebraic realization by this positive-spectrum model and a common affine detector**.

1. The three sorted pairs have the same midpoint $\mu$ and widths $`0<d_G<d_B<d_A`$.
2. Their inverse squares lie on one line $d_s^{-2}=c_0+c_1\xi_s$ with $c_0,c_1>0$ and $c_0^{-1/2}\le 2\min(\mu,1-\mu)$. This last inequality checks that the detector is physical even for bare ports never visited in the six measurements.
3. Divide the sorted $h$ list by its mean $C$. The result must equal $(1-\eta_B,1-\eta_A,1+\eta_A,1+\eta_B)$.
4. With $\kappa=\tfrac12\sqrt{c_1/c_0}$ require

$$
C\left(\sqrt{\frac{1+4\kappa^2\xi_{\max}}{1+4\kappa^2\xi_G}}-1\right)<1 .
$$

The final condition enforces positive mass even in the unmeasured lowest sector. If only the three selected blocks are required to be positive it can be dropped.

**Proof.** The stationary formula gives $c_0=1/\beta^2$ and $c_1=4g^2/(\beta^2\Delta^2)$. The endpoint condition is exactly the stated bound. The lowest mass in the entire model is $m-(\Omega_{\max}-\Omega_G)/2$, giving condition 4. Conversely choose any $\Delta>0$ and construct

```math
\beta=c_0^{-1/2},\quad\alpha=\mu-\beta/2,\quad
g=\kappa\Delta,\quad m=\Omega_G/(2C),\quad
M_*=m+(\Omega_G-\Delta)/2.
```

These parameters reproduce all ten entries. The scalar parameters in this model are fixed up to an overall energy unit and detector orientation. The construction says nothing about uniqueness among other apparatuses or whether the decays occur. Any additional physical requirements such as the R93 mass bound must be imposed separately.

## 4. What the stationary route costs

The six readings use fresh dressed preparations, including upper states. R96 supplies nonzero transition amplitudes. Selectively loading a branch and isolating it from decay remain experimental tasks. During the internal run any radiative coupling must be suppressed or its effects controlled. The bare projector does not commute with $H_s$ when $g\ne0$. It generally disturbs the state. A stationary input does not make repeated reads on one copy equivalent to independent trials or supply the physical switching and measurement resources.

**Mixed-state option.** Instead launch either bare port $i=0,1$ and apply complete dephasing in the dressed basis, $\mathcal D_s(\rho)=\sum_{\nu=\pm}\Pi_s^\nu\rho\Pi_s^\nu$. This creates stationary mixtures. Their occupied probabilities are $\sum_\nu P_s^\nu\langle i|\Pi_s^\nu|i\rangle$. The observed contrast is

$$
T_s=y_s(1)-y_s(0)=\beta(P_s^+-P_s^-)^2=\beta\Delta^2/\Omega_s^2 .
$$

Use $\eta_s^2=T_G/T_s$ in the ratio and shape formulas. This replaces branch selection with an energy-dephasing channel. One exact mathematical implementation randomizes equally between identity and the reflection $\Pi_s^+-\Pi_s^-$. Building that reflection requires additional control. An arbitrary unresolved finite delay need not implement it.

**Failure cases.** At $\Delta=0$ all pure-state populations are $1/2$ even though the gaps differ. At $g=0$ all widths are identical, and at $\beta=0$ all readings are identical. Unknown sector gains or a coherent off-diagonal component of the detector can change the shape. For a binary effect $E$, the signed difference is $`[(E_{11}-E_{00})\Delta+4g\sqrt{\xi_s}\mathrm{Re}\,E_{01}]/\Omega_s`$. A common midpoint alone does not remove this extra term.

## 5. Finite precision and replay

A simple sign test avoids division by a small difference. In either table row,

```math
r<\frac{d_A-d_G}{d_B-d_G}
=r\left(\frac{d_A}{d_B}\right)^2\frac{d_B+d_G}{d_A+d_G}
<r\,\frac{\xi_B}{\xi_A}.
```

Indeed $d_A>d_B>d_G>0$ makes the multiplier greater than one, and $d_A^2/d_B^2=\Omega_B^2/\Omega_A^2<\xi_B/\xi_A$. Hence $S=d_A-3d_B+2d_G$ is negative for the real row and positive for the complex row. Sorting changes each order statistic by at most the maximum individual error. If each frequency is within $\epsilon$ of its value, the score error is at most $12\epsilon$. With $n$ independent Bernoulli trials per setting, a union bound using the [Hoeffding inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the wrong-sign probability by $12\exp(-nS^2/72)$.

For $g/\Delta=0.02$, $\alpha=0.03$, $\beta=0.9$, the following are synthetic calculations. The sufficient counts are conservative, with no guarantee against systematic error.

| Row | Predicted sorted gaps divided by their mean | $S$ | Sufficient trials per setting for 1% sign error |
|---|---|---:|---:|
| Real | 0.003489, 0.005238, 1.994762, 1.996511 | −0.002459 | 84,426,698 |
| Complex | 0.004300, 0.019496, 1.980504, 1.995700 | +0.002948 | 58,731,870 |

Run **python -B check.py** with the standard library. The [script](check.py) constructs eigenvectors by rotation, checks their equations and recovered parameters across 96 shuffled examples, and tests dephased launches. The [replay](results.txt) also preserves failures, including external coupling drift that passes both weaker checks. These are numerical tests of the derivation. No observed photon or mass data are used.

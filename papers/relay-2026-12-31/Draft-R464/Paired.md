# Can the observer run the test without a ruler for the components?

**R464 · An extension to unknown inertia · Written theorem for review**

[Six columns](Erasure.md) · [Wave model](Finite.md) · [Numerical checks](paired.py) · [Results](paired.txt)

The original tests assume that the same internal vector means the same thing at each site and that the kinetic term is the identity. We can remove the second assumption and even hide the internal coordinates from the reader. We still need a physical way to repeat a direction across the comparisons.

## What the observer must compare

Let $W$ be an unknown positive definite real symmetric inertia matrix, independent of site and wave direction. Let $A_s$ be symmetric positive semidefinite stiffness forms in the same uncalibrated labels. The equation on vertices has $W\ddot f$ on the left and the negative stiffness operator on the right. For any retained pair of labels, the three projected column sums in [Erasure](Erasure.md) are written $C_e$. Take the six selected there.

Draw a nonzero internal vector $u$ from a repeatable source. The reader does not need to know its coordinates. Measure two scalar quantities on the same direction
$$
 X(u)=u^\mathsf T W u,\qquad Y_e(u)=u^\mathsf T C_e u.
$$
One implementation measures twice the kinetic energy of velocity $u$ and a cross term of two clamped displacements in the same direction, using consistent time units. In detail, let $a$ displace the origin by $u$, and $b$ the two column neighbours by $u$. For potential energy $\mathcal E(f)=\frac12\sum_{x,s}(f_x-f_{x+s})^\mathsf{T}A_s(f_x-f_{x+s})$, the difference $\mathcal E(a)+\mathcal E(b)-\mathcal E(a+b)$ is $Y_e$. Interactions among the neighbours cancel. This assumes access to the mechanical quadratic realization. It is additional to the quantum amplitude detector in [Return](Return.md).

Independent fixed positive gains on each reading do not affect the following decision. Assume finite fourth moments and a source that **determines quadratic forms**. That is, $u^\mathsf T L u=0$ almost surely for a symmetric $L$ implies $L=0$. Any distribution positive on an open set works. A finite list works if its matrices $uu^\mathsf T$ span the symmetric matrices. One such list comes from each vector of any basis and the pairwise sums. A finite source needs at least $d(d+1)/2$ directions by dimension counting.

## A gain-independent test

Take independent draws $u,v$, with paired readouts within each. For each of the six columns measure

```math
 D_e=\tfrac12\mathbb E\!\left[\big(X(u)Y_e(v)-X(v)Y_e(u)\big)^2\right]
 =\mathbb E[X^2]\,\mathbb E[Y_e^2]-(\mathbb E[XY_e])^2.
```

Here the expectation on the left is of the squared difference. **All six $D_e$ vanish exactly when every component shares the same acoustic geometry relative to the true inertia.**

Indeed the expression is $\mathbb E[X^2]$ times the minimum of $\mathbb E[(Y_e-cX)^2]$ over real $c$. Since $X>0$, vanishing gives $C_e=c_e W$ by the source condition, including the case $C_e=0$. The converse is direct. In coordinates $g=W^{1/2}f$ the transformed stiffness matrices are $W^{-1/2}A_sW^{-1/2}$. All six transformed columns are scalar precisely in this case. [The tree result](Erasure.md) now gives
$$
 Q(p)=(p^\mathsf T G p)W\quad\text{for every }p.
$$
Assume the usual strict acoustic positivity to interpret this as a nondegenerate cone. The coordinate change is used to prove the theorem. It is not an operation the observer must perform.

With common relative calibration the six ratios recover the geometry. In the edge order of [Erasure](Erasure.md), $c_e=\mathbb E[X Y_e]/\mathbb E[X^2]$, and expansion gives

```math
 G=
 \begin{pmatrix}
 c_1+c_5&c_4&c_5\\
 c_4&c_2+c_4&c_6\\
 c_5&c_6&c_3+c_6
 \end{pmatrix}.
```

A single common unknown ratio of gains leaves one overall scale. Independent gains retain the test of a common form while losing this reconstruction. Replacing $u$ by an invertible change of labels and transforming every form by the corresponding congruence preserves the physical readings. No uniform distribution on a prescribed sphere enters.

## What would fool the reader?

* **Insufficient directions.** With $W=I_2$, perturb one singleton stiffness by a small symmetric off-diagonal entry. The two coordinate inputs always report the old ratios. Their sum sees the split.
* **Unknown inertia with no kinetic comparison.** Identical static data from scalar springs permit either $W=I_2$ or $W=\mathrm{diag}(1,2)$. The latter splits speeds. A static survey alone cannot distinguish these worlds.
* **Unpaired readings.** In two components use $W=\mathrm{diag}(1,2)$ and $C=\mathrm{diag}(2,1)$ with a source invariant under swapping the two labels. The two scalar readings have identical distributions. Their paired ratios differ. Matching histograms can accept the wrong cone.
* **Unknown coverage.** Exact determination does not imply a useful error bound if the only informative direction occurs arbitrarily rarely. If $`\mathbb E[(u^\mathsf TLu)^2]\ge\gamma\|L\|_F^2`$ with known $\gamma>0$, then $`\|C_e-c_eW\|_F^2\le D_e/(\gamma\mathbb E[X^2])`$ in calibrated units. Without a lower bound on coverage, quantitative control of all components is lost.

For a finite source a direct check of proportionality at all the inputs suffices. With noisy observations it is necessary to account for correlations and calibration. A small observed determinant alone cannot establish an exact identity. The result explains which physical comparisons can replace an assumed internal ruler. It does not make kinetic and stiffness responses agree by mathematical necessity.

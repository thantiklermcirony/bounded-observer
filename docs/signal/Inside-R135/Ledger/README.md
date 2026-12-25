[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Ledger/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# From a table of costs to a test of geometry

**R135 · Finite reconstruction · Synthetic checks**

[Back to three observers](../Frame/README.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger-log.txt) · [Solver](../../../../papers/signal-2026-12-25/Inside-R135/Ledger/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R135/Ledger/check.txt)

One observer records the energy needed to match the motion of another body's rest frame. Swap roles and repeat. Keep the direction of every reading until reciprocity has been checked. This note asks two separate questions.

1. When do the readings have to lie on a quadratic surface?
2. When can the measured costs be represented by one massive hyperboloid of specified dimension, and how can we test a reading we have deliberately left out?

## 1. How the quadratic surface arises

Let $z_j$ be a signed vector of independent additive transfers from reference state $0$ to state $j$. Let $g_i$ value a net transfer by observer $i$'s energy reading, linearly on the tested differences. Write $e=g_0$, $K_j=e(z_j)$, $D_{ij}=g_i(z_j-z_i)$ and $b_i=e-g_i$. Only an affine ledger and its dual have been used. At this stage there is no length, space dimension, invariant speed or common time.

The equality $D_{0i}=D_{i0}$ gives $b_i(z_i)=2K_i$. After this check, $D_{ij}=D_{ji}$ means exactly $b_i(z_j)=b_j(z_i)$. Choose independent measured transfer vectors $z_a$ spanning all those of interest. Check the equality among the anchors and between them and each additional state. Define $C_{ab}=b_a(z_b)$. It is symmetric. If $x$ is the coefficient vector of $z_i$ in the chosen basis, the anchor checks say that the entries of $b_i$ in the dual basis are $Cx$. Consequently

$$
2K_i=x^\top Cx,\qquad D_{ij}=K_i+K_j-x^\top Cy
=\tfrac12(x-y)^\top C(x-y).
$$

This predicts symmetry and the value for pairs never compared. **Ledger.extend** and **predicted** check the coordinate identities for an arbitrary finite index type, given the rest and basis equations. Linearity and independently accessible basis states are physical inputs. A nonzero antisymmetric part on an untested subspace could evade the measured comparisons.

## 2. Determine a scale from the costs alone

Suppose the data have passed reciprocity. Test whether their symmetric nonnegative table with diagonal zero can be represented as

$$
D_{ij}=M(T_i T_j-X_i\cdot X_j-1),\quad
T_i^2-X_i\cdot X_i=1,\quad T_i\ge 1,\quad M>0,
$$

with $X_i$ in $d$ real coordinates and the reference at $(1,0)$. The dot now specifies a candidate positive spatial factor, which is tested, not inferred by calling the inputs positions. Equivalently $D/M+1$ entry by entry is the hyperbolic cosine of a rapidity distance. The raw entries are kinetic costs. They are not distances on a spatial slice of the universe.

Form $H_{ij}=K_i+K_j-D_{ij}$ and $K_i=D_{0i}$. Then

$$
H_{ij}=M X_i\cdot X_j-K_iK_j/M .
$$

For any proposed $M$, a **necessary and sufficient** condition is that $Q=H+KK^\top/M$ be positive semidefinite of rank at most $d$. Indeed its Gram factor gives $\sqrt M X_i$, and $T_i=1+K_i/M$ completes the construction by the diagonal entries. These operations do not supply physical uniqueness of the coordinates. A common orthogonal change of the factor preserves the entire table.

Choose $d+1$ anchor indices $A$ such that $C=H_{AA}$ is invertible and put $k=K_A$. There must be a missing direction in $Q_{AA}$. For any nonzero such $v$ we must have $k^\top v\ne0$, otherwise $Cv=0$. Solve $Cr=k$ and multiply the null equation by $r^\top$. Symmetry gives

$$
\boxed{M=-k^\top C^{-1}k .}
$$

**Ledger.forced**, **unique** and **witness** verify the scalar necessity, uniqueness and a null witness. The scale must be positive and the entire positive-factor and consistency tests must still be made. If the anchors are singular the formula is unavailable. For example, one nonzero cost alone can be represented with any positive $M$. If a larger dimension is permitted a larger rank may fit other scales. In particular, smaller positive $M$ increases the Gram matrix by a positive rank-one term. Dimension control is essential.

For three states in one dimension write $a=D_{01},b=D_{02},c=D_{12}$. This gives $M=2abc/[(a+b-c)^2-4ab]$ when the denominator is nonzero. The two equal opposite legs give $M=2a^2/(c-4a)$. A zero or tiny denominator is an identification failure or a source of high sensitivity.

## 3. Predict a withheld pair

For each further state let $h_i=H_{Ai}$ and solve $x_i=C^{-1}h_i$. Check $k^\top x_i=K_i$ and $h_i^\top x_i=2K_i$. Require $C+kk^\top/M$ positive semidefinite of rank $d$. Then impose on all measured pairs and predict on withheld ones

$$
\widehat D_{ij}=K_i+K_j-h_i^\top C^{-1}h_j.
$$

Necessity follows because the full $H$ has rank at most $d+1$ and contains an invertible block of that size. Sufficiency follows by extending the positive Gram factor by the same coefficients $x_i$. With independently measured transfer coefficients, the fitted coefficients must agree with them. A fitted hyperboloid on its own cannot identify the hardware that generated the table.

The [exact solver](../../../../papers/signal-2026-12-25/Inside-R135/Ledger/check.py) withholds 36 pairs in each dimension from one through six, for 216 comparisons. All are recovered and a deliberately modified pair is rejected in every dimension. The examples were generated from the model. This is a test of the solver. A flat example, a table with the wrong sign and an incompatible fourth point are retained as failures. The solver uses fractions. It is not a fit for noisy data.

### A measurement budget for the inverse

Using compatible Euclidean vector and operator norms just for numerical error analysis, assume $`\|\Delta C\|\le e`$, $`\|\Delta k\|\le f`$, $`b=\|C^{-1}\|`$ and $be<1$. The perturbed inverse has norm at most $b/(1-be)$ by the geometric series. The resolvent identity bounds the change in inverse by $b^2e/(1-be)$. Thus the inferred scale can move by at most

```math
\frac{b^2 e\|k\|^2+b(2 f\|k\|+f^2)}{1-be}.
```

Shared rows of $K$ affect every column. Their error must enter both budgets. A near-singular anchor choice can make an apparently precise result worthless.

## 4. What makes a geometry common to different kinds of matter?

Use a shared signed momentum space, paired with displacement readings $X$ in its dual. Suppose $D_{ij}=T_i(K_j-K_i)-X_i(P_j-P_i)$ and suppose enough measured reflected anchors span all momentum directions. The sum and difference of the comparisons in the [one-coordinate argument](../Frame/README.md) give $T_i=1+\alpha K_i$ and $X_i(P_a)=X_a(P_i)$ for each such anchor. Thus $X_i=G P_i$ for a symmetric linear map $G$ from momentum to its dual. Symmetry follows on basis vectors and then by linearity. Values of the quadratic expression only on a few directions cannot establish positive definiteness.

For each species with $\alpha>0$ and positive definite $G$, define $M=1/\alpha$ and $A=\alpha G^{-1}$. Rest reciprocity now gives

$$
T^2-X^\top A X=1,\qquad P=M A X,\qquad
(M+K)^2=M^2+P^\top A^{-1}P .
$$

Assume the *same* calibrated $T,X$ for different species at a set of matched motions. If their $XX^\top$ span symmetric matrices, then every difference of two $A$ matrices pairs to zero against a basis. The matrices must be identical. This needs $d(d+1)/2$ linearly independent quadratic readings in the unconstrained case, six in three dimensions. With fewer directions choose a nonzero symmetric perturbation orthogonal to all of them. A sufficiently small coefficient preserves positivity and every one of those unit readings. Momentum comparisons or an independent spatial calibration can add constraints. The earlier ten-direction test in R134 concerned a third difference of an unknown scalar function, a different question.

This is a common local geometry of motion, conditional on the specified observations. It fixes no transport law between separate events and no curvature equation. Prior work on the related embedding problem includes [Hyperbolic Distance Matrices](https://arxiv.org/abs/2005.08672) and [landmark hyperbolic embedding](https://arxiv.org/abs/2207.06775). Here the measured variable is an energy table at unknown scale. No priority claim is made.

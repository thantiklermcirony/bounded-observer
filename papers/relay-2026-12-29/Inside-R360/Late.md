# What must be prepared before anyone asks?

**R360 · Review draft · Exact for unbiased planar factorizations**

[Resource assumptions](Early.md) · [A third question](Three.md) · [Lean reductions](Late.lean) · [Axiom log](Late-log.txt) · [Checks](late.py) · [Results](late.txt)

Use the split, product start and integrated interaction norm of [Early](Early.md). Now both questions are independently chosen **after the last interaction between the two sides**. Operations after the choices are local. All state preparation, including any shared randomness, is charged from the initial split. We take ordinary finite-dimensional quantum mechanics as input.

Write $m_x,n_y$ for the means of the two signs and $C_{xy}=\mathbb E[ab|xy]-m_xn_y$ for their covariance. These means are local by the protocol. Define $\gamma_2(C)$ as the smallest product of the two maximum vector lengths in a real factorization $C_{xy}=u_x\cdot v_y$. Rescale the two lists to equal maximum length. Their finite span and compactness for bounded lengths give attainment.

**Result.** Every such protocol satisfies

$$\gamma_2(C)\le\sin(2\min(\theta,\pi/4)).$$

When all means vanish and an optimal factorization fits in a plane, the exact least action is $\tfrac12\arcsin\gamma_2(C)$ for $\gamma_2(C)\le1$. This includes every table with at most two rows or at most two columns. A value greater than one is impossible at any price.

## 1. Lower bound in all finite dimensions

Purify the initial local states locally. Keep the environments of all local operations. The state before the questions has a largest Schmidt amplitude $c$, the greatest absolute overlap with a product vector. Deleting the interaction as in [Early](Early.md) gives $c\ge\cos\theta$ for $\theta\le\pi/2$. Let $t=\sqrt{1-c^2}$. For $\theta<\pi/4$ use $k=2ct\le\sin 2\theta$.

Every binary local expectation is a Hermitian contraction $A$. We may replace all such operators by involutions using the same local auxiliary in state zero. Use the block matrix with diagonal blocks $A,-A$ and both off-diagonal blocks $\sqrt{I-A^2}$. This preserves the joint tables and adds only zero Schmidt entries. Pad the two local spaces as needed and take Schmidt bases. Put $R=\mathrm{diag}(s_i)$ for the Schmidt amplitudes and $\rho=R^2$.

Use the real Hilbert space of Hermitian matrices with inner product $\mathrm{tr}(UV)$. Put

$$U_x=R^{1/2}(A_x-m_x I)R^{1/2},\qquad
V_y=R^{1/2}(B_y^T-n_y I)R^{1/2}.$$

Multiplying gives $\mathrm{tr}(U_xV_y)=C_{xy}$. The squared norm on either side is $F-m^2$ with $F=\mathrm{tr}(RARA)$ and $m=\mathrm{tr}(\rho A)$ for the corresponding sign. Always $F\le1$ by Cauchy–Schwarz. This proves the bound for $\theta\ge\pi/4$.

For smaller action let $P_\pm=(I\pm A)/2$. Form the real matrix of block Frobenius norms

```math
Q_{ij}=\|P_iRP_j\|_F,\qquad Q=\begin{pmatrix}a&z\\z&b\end{pmatrix}.
```

Its squared Frobenius norm is $a^2+b^2+2z^2=1$. Also $m=a^2-b^2$ and $F=a^2+b^2-2z^2$. On a vector with block norms $w_j$, the output block norms of $R$ are bounded componentwise by $Qw$, by the triangle inequality and the Frobenius bound on operator norm. Thus $`L=\|Q\|_{\rm op}^2\ge c^2\ge 1/2`$. The determinant gives

$$(ab-z^2)^2=L(1-L)\le c^2(1-c^2)=k^2/4.$$

Square $2ab\le 2z^2+k$. The identity

$$m^2-(1+k)(F-k)=(2z^2+k)^2-(2ab)^2$$

yields $F-m^2\le k-km^2/(1+k)\le k$. Applying this to every sign proves the claimed factorization bound, including biased records. The [Lean file](Late.lean) checks the scalar reductions. The operator and protocol arguments are written proofs.

## 2. Exact construction for planar factors

For zero means put $h=\gamma_2(C)$. If $h=0$ use independent fair signs. Otherwise choose real planar factors of lengths at most $\sqrt h$. With at most two rows, projecting the other list onto their span preserves every dot product and cannot increase lengths. The column case follows by interchange.

Prepare $\cos\theta|00\rangle+\sin\theta|11\rangle$ by the single plane rotation of [Early](Early.md), with $\sin 2\theta=h$. Measure the contractions $(u_1 X+u_2 Y)/\sqrt h$ and $(v_1 X-v_2 Y)/\sqrt h$ on opposite sides, with $X,Y$ the two off-diagonal Pauli matrices. Use the binary effects $(I\pm A)/2$ for short vectors. Means vanish. The correlations are precisely the dot products, which fix the whole unbiased binary table.

For computation with two rows take their vectors to have length one, padding them in private orthogonal directions if necessary. Write $\eta$ for their mutual inner product. For a column $(a,b)$ the smallest squared length on the other side is

$$\frac{a^2+b^2-2\eta ab}{1-\eta^2}.$$

This is obtained by inverting the two-row Gram matrix. At $\eta=\pm1$ require $b=\pm a$ and use $a^2$. A trial bound $h>0$ is feasible precisely when $|a|,|b|\le h$ for every column and the intervals with endpoints

$$\frac{ab\pm\sqrt{(h^2-a^2)(h^2-b^2)}}{h^2}$$

intersect in $[-1,1]$. This gives a scalar bisection with the collinear cases included.

## 3. A timing difference one can calculate

For two questions each, write $S_C=C_{11}+C_{12}+C_{21}-C_{22}$. Bound the two dot products with $v_1+v_2,v_1-v_2$ by Cauchy–Schwarz and use the parallelogram identity. Then $`|S_C|\le2\sqrt2\,\gamma_2(C)`$. For $`C=q\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)`$ with zero means and $q\ge0$, the lower bound $\sqrt2 q$ is attained using orthogonal unit row vectors with the columns of $C$ as the second list. Therefore

| When the questions arrive | Least interaction in radians |
|---|---|
| Before contact ends, with joint control | $\tfrac12\arcsin q$ |
| After the last contact | $\tfrac12\arcsin(\sqrt2 q)$ for $q\le1/\sqrt2$ |
| After the last contact, $q>1/\sqrt2$ | Impossible for this model |

At $q=1/\sqrt2$ the two costs are $\pi/8$ and $\pi/4$. The records alone cannot tell a reader which experiment was performed. Timing information changes the inference. Free common randomness would invalidate the small-action bound even though the usual quantum ceiling would remain.

## 4. Equality below the endpoint

Suppose $`0<k<1`$ with $c^2>1/2$ and an unbiased sign attains $F=k$. Then $a=b$, $z>0$, $ab-z^2=k/2$ and $L=c^2$. The positive leading eigenvector of $Q$ has both entries nonzero. Apply the block norm proof to a top eigenvector $v$ of $R$. Equality forces its block norms to be this leading vector and forces equality in every Frobenius bound, since all the entries are positive. Each block therefore has rank one and maps only along the normalized input and output components of $v$. Hermiticity, or equality in the triangle inequalities, fixes the output directions. Thus $R$ is supported in the span of $P_+v,P_-v$ and has rank two. The sign preserves that plane. There its eigenvalues are opposite and the zero mean with unequal Schmidt weights forces zero diagonal in Schmidt coordinates. Every saturating unbiased sign therefore lies in one common real two-dimensional off-diagonal space on the support. [Three](Three.md) turns this into a dimension-independent gap for a three-question example.

## 5. A finite-data version

For raw product means let $S$ be the ordinary CHSH sum. If each local mean has absolute value at most $\delta$, then $|S-S_C|\le2\delta^2$ by $|n_1+n_2|+|n_1-n_2|=2\max|n_i|$. In an independent identically prepared experiment with 20,000 launches for each question pair, estimate the two signs and their product in each pair. For these twelve estimates in $[-1,1]$, Hoeffding and a union bound give simultaneous error at most $\epsilon=0.03$ except with probability at most $24e^{-9}<0.003$. Put $\hat\delta$ equal to the largest absolute estimated local mean. Then

```math
\theta\ge\tfrac12\arcsin\left(
\frac{(|\hat S|-4\epsilon-2(\hat\delta+\epsilon)^2)_+}{2\sqrt2}\right).
```

An argument above one rejects the joint assumptions or falls in the confidence failure set. These are prospective thresholds. They require independent preparation, independently assigned local questions and the stated resource accounting. Shared drift can generate correlations whose estimated local means are small. The calculation alone cannot certify the absence of such drift, the time of last contact or interaction strength.

## Connections and scope

[Cleve, Høyer, Toner and Watrous](https://arxiv.org/abs/quant-ph/0404076) discuss vector representations for quantum XOR games. [Pozsgay and colleagues](https://arxiv.org/abs/1710.02445) study covariance Bell inequalities. [Popp and colleagues](https://arxiv.org/abs/quant-ph/0411123) discuss connected correlations for spins. [Girolami and colleagues](https://arxiv.org/abs/1212.2214) study local quantum uncertainty related to the commutator with the square root of a state. The question here adds a cost for preparation across a specified cut. No claim of priority or measurement in nature follows.

# Four launch ports and three forward gates

**R352 · Finite experiment**

[Guide](README.md) · [Schedules and output](gate.txt) · [Replay](gate.py) · [Embedding lemmas](Share.lean)

Each launch port has its own detector. Can four such private return tables force an answer about transmission between ports? For this experiment the answer is **yes in dimensions four through seven**. In dimension eight the private tables can all be exact while a predicted certainty becomes an impossibility.

## The schedule

Use orthogonal unit launch states $\psi_i$ in a common complex space of known dimension $d$ and the same three repeatable unitary gates for every launch. Assume coherent composition without resetting between gates. The target gates $R_k$ act on coordinates $k,k+1$ by

```math
\frac{1}{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad k=1,2,3,
```

and fix the others. The eleven real targets are the axes $e_j$, six sums $(e_j+e_k)/\sqrt2$ for $`j<k`$ and $b=(1,1,1,1)/2$.

For each launch $i$ the [schedule table](gate.txt) lists two forward words per target. Read digits in time order. On the target system the first word $W_x$ carries $e_i$ to $x$ and the second $L_x$ carries $x$ to $e_i$. Digit $k$ used twice moves $e_k$ to $e_{k+1}$. Going left gives a minus sign corrected if necessary with four repeats. For a pair sum, move to the smaller index, rotate once and move the second component to the larger index. To read it, bring the first component next to the second and rotate them once. For $b$ start at axis one and play **12213**. To read $b$ play **13223** to reach axis four, then route home.

For every $x,y$ test the return at the launching port after $W_y$, optionally one gate $s$, then $L_x$. The target probabilities are $(x^\top y)^2$ and $(x^\top R_s y)^2$. The table contains $4\cdot11^2\cdot4=1936$ labelled probabilities. Repeated words need only one estimate. The longest run uses 22 gates. No inverse operation is requested.

## What makes the tables decisive

For a fixed launch, probability one at $x=y$ identifies the prepared ray with the read ray. The four prepared axes are orthonormal. Fix their phases so the prepared $b$ has all coefficients $1/2$. Each pair state lies on the two required axes with equal magnitudes. Its overlap with $b$ saturates the triangle inequality, fixing its relative phase.

After a gate the axes again determine the component magnitudes and leave no norm outside this four-dimensional space. The pair tests give the real parts of all pairwise products. For a real target vector these saturate their bounds on every nonzero pair, fixing that ray. Applying the gate to pair inputs then ties the individual column phases together. Thus each launch gives an isometry $T_i$ with $T_i e_i$ on its launch ray and physical gates $U_s$ satisfying

$$
U_s T_i=z_{si}T_iR_s,\qquad |z_{si}|=1.
$$

For $C=T_i^\ast T_j$, each $R_s^\ast C R_s$ equals a phase times $C$. Hence $C^\ast C$ commutes with all three gates. The calculation below forces $C^\ast C$ scalar. In $d<8$ the two copies must intersect, so $C$ has a unit singular value and is unitary. Now each gate is similar to a phase times itself. The trace $2+\sqrt2$ forces every relative phase to be one. Thus $C$ itself is scalar and the two isometries agree up to phase. The [Lean argument](Share.lean) checks the embedding step under its stated hypotheses.

## Exact gap on complex matrices

For the Frobenius norm, write

```math
\gamma^2=\min_{\mathrm{tr}\,X=0,\ \|X\|_F=1}
\sum_{s=1}^3\|R_s^\ast X R_s-X\|_F^2.
```

The quadratic form has operator $\sum_s(2I-\mathcal A_s-\mathcal A_s^\ast)$ with $\mathcal A_s X=R_s^\ast X R_s$. On diagonals this is the four-vertex path Laplacian with eigenvalues $0,2-\sqrt2,2,2+\sqrt2$. Each $E_{jk}\pm E_{kj}$ is an eigenvector of the summed operator. A gate touching neither index contributes zero. Touching just one contributes $2-\sqrt2$. Touching both contributes two on the symmetric vector and zero on the antisymmetric vector. These vectors and the diagonals span also over the complex numbers.

Consequently $\gamma=\sqrt{2-\sqrt2}=0.76536686\ldots$ with multiplicity three. The only zero direction is the identity. The distance of an arbitrary $X$ to the scalar matrices is at most the square root of the displayed sum divided by $\gamma$. This estimate starts with matrix residuals. It does not assign a tolerance to noisy return probabilities.

## The eight-dimensional failure

Use two copies with $U_s=R_s\otimes I_2$ and $\psi_i=e_i\otimes b_i$ for unit labels $b_i$. Every private return probability for **any** word is unchanged. But **11** sends axis one to axis two and the probability at port two is $|\langle b_2,b_1\rangle|^2$. Orthogonal labels give zero. Unobserved dimensions may be appended and a common complex unitary may change the entire basis.

The [NumPy replay](gate.py) checks 15,488 table entries across eight realizations in dimensions four through nine, the two-step transmission and the complex singular gap. It includes arbitrary sampled gate phases, independent copy phases with basis labels, and superposed labels with common phases. The numerical checks are examples. The dimension threshold follows from the argument above.

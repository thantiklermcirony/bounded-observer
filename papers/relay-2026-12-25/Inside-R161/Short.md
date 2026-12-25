# Three preparations in three dimensions, with bounded settings

**R161 · A stronger return measurement**

[Main theorem](README.md) · [Counterexample](Tip.md) · [Exact arithmetic](short.py) · [Transcript](short.txt) · [Lean steps](Reach.lean) · [Testing affinity](Echo.md)

There is a way to expose the hidden state in [the four-pulse example](Tip.md) **after three pulses**. Keep the same single return projector. Change the question asked of it. Measure the curvature and the next two even derivatives of the probability at zero time. They preserve a contribution which disappears at high settings.

This version needs no energy zero, uniform population, phase-sensitive readout or large momentum. It replaces those resources with extremely accurate short-time information. Exact derivatives are mathematical data. Estimating a sixth derivative from bits can be expensive.

## 1. Experiment and conclusion

Use the finite affine model, seed and reachable space $\mathcal U$ of the [paper](README.md). Take $d\ge3$. Prepare the seed in exactly the ordered settings

$$
0,\ e_1,\ldots,e_{d-1}.
$$

There are $d$ control intervals. Leave the last spatial axis out of the preparation. Choose generic durations once as in the paper and use this **one** prepared vector $\phi$ throughout. The readout is projection onto $\phi$ after free evolution at a chosen final setting. For $d=2$ also choose the common ordered coordinate basis generically with a density on invertible changes of coordinates, before this experiment. We explain that qualification below.

Use all individual axes and both sums and differences of distinct pairs. On each ray read the three even derivatives at zero of the return probability for seven distinct bounded radii, for example $r=0,1/6,\ldots,1$. Set

```math
D_{2k}(r)=(-1)^k\left.\frac{d^{2k}}{dt^{2k}}S_n(r,t)\right|_{t=0},\qquad k=1,2,3.
```

Write $[j]$ for extraction of the coefficient of $r^j$ in the following polynomial. For each ray form the numbers

$$
a=[2]D_2,\quad b=[4]D_4,\quad c=[6]D_6.
$$

Require $a>0$, $b>0$ and $ac=b^2$. Put $\lambda=b/a$ and take the squared half-gap $g_n=\lambda/4$. Construct and check the common positive table $G$ as in Section 1 of the main paper.

For each axis and each pair direction also form the quadratic in a free real parameter $u$,

$$
P(u)=[4]\left(D_6-2(\lambda r^2+ur)D_4+(\lambda r^2+ur)^2D_2\right).
$$

Require its minimum to equal zero. The leading coefficient in $u$ is $a>0$, so this is a single explicit check. Extracting the [4] coefficient here needs the lower powers as well as the highest ones. A common unknown conversion of all times into physical units merely changes the overall energy scale. Unknown changes between settings are different.

**Result.** With the stated ideal data and generic preparations these conditions are necessary and sufficient for the shifted Clifford form on $\mathcal U$ in the main paper. In $d=3$ there are at most $1+6d^2=55$ settings including the common origin. The worst-case preparation depth $d$ is sharp against the class of single final return measurements after free evolution. This is distinct from a claim of 55 shots or an experiment of zero duration.

## 2. The reason the coefficient test works

Use a product with a conjugate copy as a mathematical representation of a probability. The apparatus need not build the copy. Put

$$
\Phi=\phi\otimes\bar\phi,\qquad
L=A(n)\otimes I-I\otimes\overline{A(n)},\qquad
K=B\otimes I-I\otimes\bar B .
$$

Then $S_n(r,t)=\langle\Phi,e^{-it(K+rL)}\Phi\rangle$ and $`D_{2k}=\|(K+rL)^k\Phi\|^2`$ is a polynomial of degree at most $2k$. Seven distinct radii determine all these polynomials. The coefficients $a,b,c$ are the second, fourth and sixth moments of the difference of two independent draws from the slope distribution of $\phi$.

The norm $`\|(L^3-\lambda L)\Phi\|^2=c-2\lambda b+\lambda^2a`$ vanishes exactly at the stated equality. All visible nonzero absolute differences are therefore $\sqrt\lambda$. There are exactly two visible slopes since $a>0$. The polynomial inside $[4]$ is the squared norm of

$$
\left[(K+rL)^3-(\lambda r^2+ur)(K+rL)\right]\Phi .
$$

Its cubic vector coefficient has just vanished. Consequently

```math
P(u)=\|(L^2K+LKL+KL^2-\lambda K-u L)\Phi\|^2 .
```

Thus its minimum tests an identity of vectors in the **whole** product space. This includes components with no weight in the early slope test.

## 3. Read the mixed relation, including unseen slopes

Fix a tested direction $n$, abbreviating its slope by $A_i$ even for a pair direction. Use slope projections $P_j$ of $A_i$ and let $\alpha_+>\alpha_-$ be its two visible slopes. Set $\gamma=\alpha_+-\alpha_-=\sqrt\lambda$, $C=A_i-(\alpha_++\alpha_-)I/2$ and $\xi_\pm=P_\pm\phi$. Put $f(x)=x^3-\lambda x$.

In the expression $L^2K+LKL+KL^2-\lambda K$, a block of $K$ from difference $\omega$ to difference $\eta$ is multiplied by

$$
\eta^2+\eta\omega+\omega^2-\lambda .
$$

This is the divided difference of $f$, with derivative at equality. Between distinct members of $0,\gamma,-\gamma$ it is zero. On equal members it is $-\lambda$ or $2\lambda$.

**Two visible blocks.** Project the zero vector for $P(u)$ to $P_j\otimes\bar P_j$ for $j=+,-$. Only the same input block remains since $K$ changes at most one factor. Thus

$$
(P_j B\xi_j)\otimes\bar\xi_j
=\xi_j\otimes\overline{P_j B\xi_j}.
$$

This forces $P_jB\xi_j=\beta_j\xi_j$ for a real scalar $\beta_j$. The $+,-$ block gives $u=2\gamma(\beta_+-\beta_-)$.

**Every invisible block.** Let $\alpha_h$ be a different slope. Choose $j=+$ or $-$ so $\eta=\alpha_h-\alpha_j$ is outside $`\{0,\gamma,-\gamma\}`$. This is always possible. In the output block $h,j$ only changes of the first factor contribute. The incoming differences are $\omega_k=\alpha_k-\alpha_j$ for $k=+,-$. Their weights in the divided difference are $f(\eta)/(\alpha_h-\alpha_k)$. Cancelling the nonzero common factor and the nonzero second vector gives

$$
\frac{P_h B\xi_+}{\alpha_h-\alpha_+}
+\frac{P_h B\xi_-}{\alpha_h-\alpha_-}=0.
$$

Clearing the denominators gives precisely $`P_h\{B,C\}\phi=0`$. This is the component that a leading asymptotic reading can miss. Together with the visible blocks it yields

```math
\{B,C\}\phi=(\beta_++\beta_-) C\phi+
(\gamma/2)(\beta_+-\beta_-)\phi .
```

Conversely these projected equations kill every block of the vector defining $P(u)$ for the specified $u$. In an invisible block with $f(\eta)=0$ the divided differences already vanish, since $\eta\ne\omega_k$. Blocks with two invisible indices receive no input.

## 4. Why the omitted direction is covered

Write $S=S_{d-1}$ for the span of possible preparations in this order as in the main paper. Analyticity lets us transfer the observations on $\phi$ to identities on $S$. There are only finitely many possible visible slopes and corresponding intercepts. Spectral projections, and the linear map in the last anticommutator with each of those fixed choices, either vanish on $S$ or fail to vanish on almost every draw. The variable $u$ has already been eliminated. In particular, letting $C_i$ denote each centered slope, we have on $S$

```math
C_i^2=G_{ii}I,\qquad \{B,C_i\}=v_i C_i+w_i I
```

for real $v_i,w_i$.

Every pair contains an axis $i$ used in the preparation. Its compression to $S$ is nonscalar, by the seed argument in Section 5 of the [main paper](README.md). The other axis has nonscalar **restriction as a map to the whole space**, since both its slopes occur. This is enough for the same independence proof. If the two centered maps were dependent modulo identity, express the second as $aC_i+cI$ on $S$ using the prepared axis first. The varying expectation of $C_i$ and the norm comparisons again contradict a positive minor. Hence on $S$ all spatial anticommutators are $2G_{ij}I$.

The first $d-1$ induction steps in the main paper give invariance of $S$ under $B,C_1,\ldots,C_{d-1}$. Now form $V=S+C_dS$. It is invariant under $C_d$ by the square, under all earlier $C_j$ by the mixed spatial relations, and under $B$ by $`\{B,C_d\}=v_d C_d+w_d I`$ on $S$. Thus $V=\mathcal U$.

The identity for $C_d^2$ extends to $V$ by commutation. For $X=C_j$ with $`j<d`$ or $X=B$, the operator $`\{C_d,X\}`$ commutes with $C_d$ on $V$, since $C_d^2$ is scalar there. Its prescribed value also commutes with $C_d$. Therefore the spatial and temporal relations involving $C_d$ extend from $S$ to $V$. Earlier spatial products extend by moving $C_d$ rightward twice. For example, on $S$,

```math
C_i^2 C_d=C_d C_i^2,\qquad
\{C_i,C_j\}C_d=C_d\{C_i,C_j\}
```

for earlier indices, using the now global scalar spatial relations with $C_d$.

There is a further issue. Different $v_i$ would spoil the common centering of $B$. This is why the coefficient test is required on pair directions too. On $S$, the sum direction gives

$$
v_i C_i+v_j C_j+(w_i+w_j)I=v_{ij}(C_i+C_j)+w_{ij}I.
$$

Independence modulo identity forces $v_i=v_j=v_{ij}$. Put $\mu=v_d/2$ and $D=B-\mu I$. Then $`\{D,C_i\}=w_i I`$ on $S$ and $`\{D,C_d\}=w_d I`$ throughout $V$. Moving $C_d$ rightward twice now extends all the other mixed relations too. With $G(e_i,z)=w_i/2$ and $M=D-C(z)$ this is the claimed law.

**Conversely**, under the law, both signs are visible on $S$ for all tested directions when $d\ge3$. If only one sign of $C(n)$ occurred, $\psi$ and all $C_i\psi$ for prepared axes would lie in that eigenspace. Some prepared axis is not collinear with $n$. Subtract its parallel component. The remaining generator is invertible and anticommutes with $C(n)$, so it must send $\psi$ to the opposite eigenspace. This contradicts the single sign. For $d=2$ a fixed seed in a model satisfying the law can be an eigenvector on at most one line of directions, by the same perpendicular argument. A generic choice of basis avoids that line on all tested rays simultaneously. The generic preparation then sees both signs. Equal scalar compressions on each sign group and the global anticommutator give all the vanishing coefficients in Section 3.

## 5. Sharpness and experimental limits

Use $d+1$ anticommuting signed toggles $\Gamma_0,\ldots,\Gamma_d$ on subsets as in [Tip.md](Tip.md). Let $F$ be the full subset, the seed the empty one, and use

$$
H_\eta(p)=\Gamma_0+\sum_i p_i\Gamma_i+\eta |F\rangle\langle F|
$$

with $0<\eta<1$. Each preparation interval raises the maximum subset size by at most one until size $d$ is reached. From a vector supported through size $d-1$ the unperturbed orbit stays through size $d$, so the last term is never used. Consequently after at most $d-1$ preparation intervals **even the full return curve at every final setting** is unchanged. The cyclic space is full by applying distinct toggles, and the anticommutator of the shifted intercept with any spatial toggle has a different entry on the edge incident to $F$ than on a disjoint edge. No scalar recentering removes both. This is the obstruction in the earlier single-seed moment experiment. It proves sharpness for the present return menu.

The method replaces the large-setting limit with short-time derivatives. A nonunitary switch, a change in timing between settings, a poorly prepared starting state or uncontrolled errors in polynomial coefficients can all invalidate it. See the [exact arithmetic](short.py) and [examples](short.txt) for finite calculations. The [echo comparison](Echo.md) explains how one can test the affine premise separately.

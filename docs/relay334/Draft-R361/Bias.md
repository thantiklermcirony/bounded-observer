[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Bias.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# How much of the next question was already known?

**R361 · Late binary questions with a shared classical past**

[Shared past without prediction](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) · [Independent checks](../../../papers/relay-2026-12-29/Draft-R361/bias.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/bias.txt)

The two questions can be individually fair, jointly uniform in the observed trials, and still cost the observers nothing to answer with perfect CHSH correlations. The distinction is what their shared past tells them about the **pair**. When the conditional distribution factors, one can compute a nonzero price.

## 1. What the past can contain

The observed question pair $X,Y$ is uniform on four cells. The answers are signs with zero conditional means and $\mathbb E[AB\mid x,y]=q(-1)^{xy}$, $0\le q\le1$. Use the late protocol of R360. A classical variable $L$ is known on both sides before contact. Conditional on $L$, initial hardware is product across the cut. The preparation and any private randomness used for the answers must be independent of the questions given $L$. No quantum side information or further advance hint of the settings is allowed. Questions arrive after all interaction, followed by local measurements. Every branch pays at most $\theta$ in integrated interaction norm divided by $\hbar$. The classical information in $L$ is free.

Write $\beta_X(l)=|\Pr(X=0\mid l)-\Pr(X=1\mid l)|$, and likewise for $Y$. A cap $b$ on this bias bounds the optimal conditional guess probability by $(1+b)/2$. If bias means the excess above $1/2$, double that excess in these formulas. Use $k=\sin(2\min(\theta,\pi/4))$.

## 2. One predictable question

Suppose $\beta_X(l)\le b$ on every branch and $Y$ is fair independently of $(X,L)$. Put $p=(1+b)/2$. The exact ceiling and least action are

```math
Q_b(\theta)=\sqrt{p^2+(1-p)^2 k^2},\qquad
\theta_{\min}=
\begin{cases}
0&q\le p,\\
\tfrac12\arcsin(\sqrt{q^2-p^2}/(1-p))&p<q\le\sqrt{p^2+(1-p)^2}.
\end{cases}
```

Above the ceiling at $\pi/4$ the table is impossible. At $p=1$ only the first case is needed. For the usual target $q=1/\sqrt2$, a bias $b\ge\sqrt2-1$ suffices to remove all contact cost.

**Proof of the ceiling.** Let $p$ first be a branch's actual best guess probability and relabel its more likely row as zero, compensating the CHSH sign locally. The weighted signed product is

$$
\tfrac p2\langle A_0(B_0+B_1)\rangle+
\tfrac{1-p}2\langle A_1(B_0-B_1)\rangle .
$$

Dilate binary measurements locally and split each pair of signs into simultaneous blocks of size at most two as in [Seed](../../../papers/relay-2026-12-29/Inside-R360/Seed.md). On a pair of genuine qubit blocks put the normalized state in Schmidt form with largest squared coefficient $s$. Its Pauli correlation matrix has singular values $1,\ell,\ell$ with $\ell=2\sqrt{s(1-s)}$. Half the sum and half the difference of Bob's two unit vectors are orthogonal, with squared lengths adding to one. Optimizing Alice and applying Cauchy–Schwarz bounds the score by

```math
f_p(s)=\sqrt{p^2+(1-p)^2\,4s(1-s)}.
```

Indeed the larger weight $p^2$ can go on the longitudinal direction and the other on a transverse one. Those directions and half lengths in ratio $p:(1-p)\ell$ attain the bound. Commuting blocks on either side are local models and score at most $p$.

The function $f_p$ is decreasing and concave on $[1/2,1]$. If the block weights are $w_j$ and their top squared Schmidt coefficients $s_j$, the full state's top squared Schmidt coefficient is at most $\sum_jw_js_j$ by the block operator-norm estimate in Seed. For $\theta\le\pi/4$ it is at least $\cos^2\theta$ by deleting the interaction. Jensen gives the stated ceiling. For larger action use $s=1/2$. The bound increases with $p$. The observed average signed product is $q$, so averaging over $L$ preserves the bound.

**Attainment requires a biased setting generator.** A fixed branch strategy scores $Q$ under the product law $\mu(x,y)$. Choose uniform shared bits $u,v$, draw the actual questions with conditional law $\mu(x\oplus u,y\oplus v)$ and use the strategy with these shifted questions. Multiply the local answers by $(-1)^{vx+uv}$ and $(-1)^{uy}$, respectively. The observed question pair is uniform. Given any observed pair, the shifted questions have law $\mu$, so the signed correlation is $Q$ in every cell. A further independent shared fair flip of both answers erases the local means. One local random flip can reduce the visibility. This proves sharpness over all allowed joint laws. The relabelling does not imply that every fixed source of leaked information is equally useful.

## 3. Average guesses and the parity exception

Suppose now $X,Y$ are independent conditional on $L$, with only the **average** bias budgets $\mathbb E\beta_X\le b_X$, $\mathbb E\beta_Y\le b_Y$. Then, with $B=\min(1,b_X+b_Y)$, the exact answer is

$$
Q_{\rm avg}=B+(1-B)\sqrt{1+k^2}/2 .
$$

For $B<1$ apply the fair-setting inverse from Seed to $(q-B)/(1-B)$, taking zero cost below the free threshold $(1+B)/2$. For $B=1$ every visibility is free. The one-sided average budget is $b_Y=0$.

To prove the formula, the optimal weighted score at fixed action is separately convex in the two question probabilities since each fixed strategy has a separately affine score. It is invariant under flipping a local question and compensating the sign. Interpolate in each probability between $1/2$ and one. At every corner except the fair pair the score one is possible. Hence the improvement over the fair pair is bounded by the remaining headroom times $\beta_X+\beta_Y-\beta_X\beta_Y$. Average this bound. Conversely spend the two budgets on disjoint classes of branches with one question known exactly, and use the fair strategy on the remaining branches. Apply the conditional relabelling above. If the budgets sum to more than one, it suffices to spend a total of one.

**Without conditional independence even zero marginal predictability allows $q=1$ at zero action.** Let $L$ contain $X\oplus Y$ for otherwise independent fair questions. Each individual question is still conditionally fair. Alice knows both questions upon receiving her own bit. She outputs $(-1)^{XY}$ and Bob outputs $+1$, followed by the shared fair flip. In this example the fair marginal for $Y$ does not make it independent of $(X,L)$.

## 4. Two pointwise caps

For a bias cap on each question **in every branch**, keep conditional independence and put $p=(1+b_X)/2$, $r=(1+b_Y)/2$. There is an exact finite criterion even for unrestricted finite apparatus. It uses at most **four levels per side**. The following is a variational formula rather than an elementary evaluation.

Set $p_0=p,p_1=1-p,r_0=r,r_1=1-r$ and

$$
W=\sum_{x,y}p_xr_y(-1)^{xy}A_x\otimes B_y,\qquad
C=\cos^2(\min(\theta,\pi/4)).
$$

Optimize over two Hermitian involutions on each four-dimensional side and unit vectors $a,b$ on those sides. For each such choice maximize $\mathrm{tr}(W\rho)$ subject to

```math
\rho\ge0,\quad\mathrm{tr}\,\rho=1,\quad
\langle a\otimes b|\rho|a\otimes b\rangle\ge C.
```

The largest value over all choices is the exact ceiling. Equivalently optimize a single pure vector with squared product overlap at least $C$. To decide the least action, maximize that squared overlap subject to the requested score, then take the arccosine of its square root. Infeasibility means no action suffices.

**Proof.** Separate convexity and reflection symmetry maximize at the two caps. Fix a pure dilation of a strategy and a product vector of squared overlap at least $C$. For $\theta>\pi/4$ one can first keep only a highest-scoring Jordan block pair, whose top squared Schmidt coefficient is at least $1/2$. For smaller action the product witness exists by deletion. Decompose Alice's space into her Jordan blocks and write the state as $\sum_i\sqrt{w_i}\psi_i$ for unit vectors on their respective rows. Holding Bob's product factor $b$ fixed, the best squared overlap on optimizing Alice's factor is exactly

```math
\sum_iw_i\|(I\otimes\langle b|)\psi_i\|^2.
```

The row projections are orthogonal. The score is linear in the same weights. On the probability simplex intersected with the single overlap inequality, an optimum uses at most two rows. Keep these weights, choose the best Alice product factor and hold it fixed. Apply the same argument on Bob's columns. This leaves at most two blocks of size at most two on each side, without losing either feasibility or score. All unused levels may be padded.

Conversely a feasible pure vector can be reached from its product witness by one rotation of angle at most $\arccos\sqrt C$. The mixed-state optimization above has a pure optimum. Any rank at least two admits a nonzero Hermitian perturbation within its support preserving trace and the indicated overlap, so it cannot be extreme. Compactness supplies a maximizing extreme point. The conditional relabelling obtains the required table.

**A finite decision in real coordinates.** Each noncommuting two-level block may use $Z$ and $uZ+vX$ with $u^2+v^2=1$, since a local phase removes the imaginary part of the second sign's off-diagonal entry. A one-dimensional block can be padded to two by adding a spectator with both signs reversed. Thus four real circles specify all needed measurement pairs, two on each side. Express the pure state and product witness in real and imaginary parts. Unit norms, the overlap inequality, and a lower bound on the score are polynomial conditions in a fixed number of real variables. The criterion does not require truncating an unknown apparatus or extrapolating from low-dimensional numerics. The [script](../../../papers/relay-2026-12-29/Draft-R361/bias.py) checks the reduction on random examples. It does not claim a numerical global maximization.

## 5. Why two levels can fail

Set $p=r=3/5$, $k=5/13$ and $\cos^2\theta=25/26$. The best deterministic score is $Q_c=1-2(1-p)(1-r)=17/25$. No pure two-qubit strategy at this action improves it. Yet three levels per side can score

$$
\frac{25}{26}\frac{17}{25}+\frac1{26}\frac{13\sqrt2}{25}>\frac{17}{25}.
$$

To verify the qubit obstruction, write $u,v$ for the dot products of the two unit measurement axes per side. Let $\mu_1\ge\mu_2$ be the two largest singular values of the real matrix $\sum p_xr_y(-1)^{xy}a_x b_y^T$. It has rank at most two. The Schmidt correlation matrix bounds the score by $\mu_1+k\mu_2$ by singular-value pairing. Commuting or trivial signs obey the classical bound. Put $P=p(1-p)$ and $R=r(1-r)$. Direct expansion and the area formula give

$$
\mu_1^2+\mu_2^2=Q_c^2-2P(2r-1)(1-u)-2R(2p-1)(1-v),\qquad
\mu_1\mu_2=2PR\sqrt{(1-u^2)(1-v^2)} .
$$

Hence $(\mu_1+k\mu_2)^2\le Q_c^2$ whenever $4k^2PR\le(2p-1)(2r-1)$, by the arithmetic–geometric mean inequality and $1-u^2\le2(1-u)$. The example meets this inequality strictly.

For the improvement, rotate $|00\rangle$ into $\sqrt{25/26}|00\rangle+(|11\rangle+|22\rangle)/\sqrt{52}$. On the first block answer deterministically. On the second use optimal biased CHSH axes on the maximally entangled pair. The two blocks are part of the paid quantum preparation. A free classical lottery that exceeded the action cap on one branch would not be allowed.

## 6. Endpoints and earlier work

For $p,r\ge1/2$ the unrestricted quantum ceiling is $Q_c$ when $pr\ge1/2$ and otherwise

$$
Q_\infty=\sqrt{2[p^2+(1-p)^2][r^2+(1-r)^2]}.
$$

This is the biased CHSH game of [Lawson, Linden and Popescu](https://arxiv.org/abs/1011.6245). For example fix the Bob axis inner product $v$. Optimizing Alice bounds the score by $p\sqrt{R_0+2Rv}+(1-p)\sqrt{R_0-2Rv}$ with $R_0=r^2+(1-r)^2$. Maximizing over $-1\le v\le1$ gives the two cases, realized by coplanar axes on a maximally entangled pair or by classical signs. Conditional information about settings is also studied under a different resource measure by [Hall and Branciard](https://arxiv.org/abs/2007.11903).

**When $Q_\infty>Q_c$, reaching $Q_\infty$ requires the full $\pi/4$ action.** More generally $Q\le Q_c+k(Q_\infty-Q_c)$. For each pair of Jordan blocks the score as a function of its Schmidt parameter $\ell$ is bounded by $(1-\ell)Q_c+\ell Q_\infty$ since the Pauli correlation matrix interpolates linearly from a product state to a Bell pair. Average using concavity of $\ell=2\sqrt{s(1-s)}$ and the block overlap estimate. Conversely for every positive action a third level allows some improvement over $Q_c$ by the preceding paid construction whenever the unrestricted quantum advantage is positive.

For a quick bracket between those endpoints write $z=(q-Q_c)/(Q_\infty-Q_c)$ for $Q_c\le q\le Q_\infty$. Then

$$
\tfrac12\arcsin z\ \le\ \theta_{\min}\ \le\ \min(\arcsin\sqrt z,\pi/4).
$$

The lower bound follows from the interpolation. The upper bound uses a coherent weight $z$ on the Bell block or a full Bell pair and local output noise, whichever costs less. The finite criterion in section 4 applies in the gap.

The formulas concern a stipulated causal and resource model. The distribution of observed questions alone cannot certify its independence assumptions. The calculations neither test a real source nor establish historical priority.

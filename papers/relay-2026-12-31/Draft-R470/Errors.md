# Finite errors and a test for a common geometry

[Exact classification](Records.md) · [The two-pass comparison](Paired.md) · [Arithmetic](bounds.txt)

Fix $n\ge2$ declared controls and the same positive rail representation as in the exact theorem. Let $\bar F_i$ be the mean of the two single quarter turns and $\bar F_{ij}$ the mean over all four signed pair settings. Let $L_{ij}$ be the signed contrast of [Records](Records.md). For some nominal amplitude $c\in(0,1)$ assume the following inequalities in operator norm.

* $F(0)$, each half-turn return and each $\bar F_i$ are within $\epsilon$ of $c^2 I$.
* $`\|L_{ij}\|\le\epsilon`$ for each pair.
* For each $i$ there exists a $j\ne i$ with $\bar F_{ij}\succeq(c^2+g)I$, where $g>3\epsilon$.

The last test rules out controls visible only to a proper subset of states. It does not require all the pair values to be known in advance. The following bounds are sufficient and conservative.

## What these tolerances buy

Define

```math
 c_*=\frac1{2n-1},\quad b=\frac{\epsilon}{g-3\epsilon},\quad
 a=\frac{2n}{2n-1}b,\quad
 v=2\epsilon+b^2+a(2c_*+a),\quad
 D=\frac{v+(n-1)\epsilon/2}{c_*^2}.
```

In this note $`c_*`$ is the ideal amplitude for this device, unrelated to the cubic threshold of R469. Then

```math
 \|C-c_*I\|\le a,\quad \|W_i-c_*I\|\le a+b,\quad
 |c-c_*|\le \epsilon/c+a .
```

For every real vector $q$ the first-order odd response $B(q)=\sum q_jB_j$ obeys

```math
 (1-D)c_*^2 |q|^2 I\preceq B(q)^2\preceq(1+D)c_*^2 |q|^2 I .
```

In particular, this bounds the spread of the measured squared response in every direction, including directions never sampled.

**Proof.** Expanding the signed settings gives the exact identities
$$
 \bar F_{ij}-\bar F_i-\bar F_j+F(0)=W_iW_j+W_jW_i,\qquad
 L_{ij}=B_iB_j+B_jB_i .
$$
The first left side is bounded below by $(g-3\epsilon)I$ for the selected partner. Test on a unit eigenvector of $W_i$ of smallest eigenvalue and use $0\le W_j\le I$. Thus $W_i\succeq(g-3\epsilon)I/2$.

Put $H_i=C-W_i$. From $F(0)-F(\pi e_i)=2(H_iW_i+W_iH_i)$ the norm of the anticommutator is at most $\epsilon$. Testing in turn on each eigenvector of $H_i$ gives $`\|H_i\|\le b`$. Since $(2n-1)C=I+2\sum H_i$, the first two bounds follow. Any eigenvalue $\lambda$ of $C$ satisfies $||\lambda|-c|\le\epsilon/c$ and $`||\lambda|-c_*|\le a`$.

Finally $B_i^2=\bar F_i-H_i^2$, so $`\|B_i^2-c_*^2I\|\le v`$ by comparison with $C^2$. Use the second pair identity and $`\sum_{i<j}|q_iq_j|\le(n-1)|q|^2/2`$. This proves the bound without diagonalizing all the controls together.

## Robust winding for a two-state input

Suppose $D<1$. Then every $B(q)$ for $q\ne0$ is invertible. On a connected sphere of dimension $n-1\ge1$, its numbers of positive and negative eigenvalues are constant. Antipodal reversal swaps them, so they are equal. In dimension two write $B(q)=u(q)I+w(q)\cdot\sigma$. Thus $|u(q)|<|w(q)|$ and the real linear map $w$ is injective. In particular $n\le3$.

For $n=3$, assume in addition

```math
 a+2n(a+b)<c_*\sqrt{1-D}.
```

Then the selected block is everywhere invertible and has absolute winding one. Indeed compare it to

```math
 T(k)=c_*(1-\sum_j(1-\cos k_j))I+i B(\sin k).
```

Here $\sin k$ is componentwise. The operator discrepancy is at most the left side of the strict test. The least singular value of $T$ is at least the right side, since $`(1-\sum a_j)^2+\sum\sin^2 k_j=1+2\sum_{i<j}a_i a_j`$ for $a_j=1-\cos k_j$. Therefore linear interpolation preserves invertibility. The scalar tilt $u$ can be continuously reduced to zero by the strict eigenvalue inequality, also at the corners where $B=0$ and the scalar real term is nonzero. The remaining quaternion has one positive preimage of the north pole and sign $`\mathrm{sgn}\,\det w`$ by the same corner argument as [Selection](Selection.md). This proves a degree statement about its polar part and is independent of the performance optimum. In the noisy case the returned block need not act as a scalar times its polar part on every input.

For example $n=3$, $c=1/5$, $\epsilon=0.0001$, $g=0.07$ give $D<0.025$, a block discrepancy below $0.021$ and a comparison margin above $0.197$. These are assumed operator tolerances. They are not per-shot error bars.

## Translating confidence regions

With known $d$, the one- and two-return counts in [Records](Records.md) give the normalized trace of $H^2$ for any tested Hermitian difference. An upper confidence bound $t$ on this quantity gives $`\|H\|\le\sqrt{dt}`$. A conservative way to certify the pair enhancement is to bound $`\|\bar F_{ij}-3c^2 I\|\le 2c^2-g`$. To propagate errors, estimate all required averages and cross averages simultaneously. For $H=\sum_l h_l F_l+h_0 I$, individual absolute errors bounded by $\beta$ cost at most $\beta(\sum_{l\ge0}|h_l|)^2$ on the normalized squared trace by expansion. For $J$ separately estimated probabilities, at least $\log(2J/\alpha)/(2\beta^2)$ independent bounded shots per probability give simultaneous coverage $1-\alpha$ by Hoeffding and the union bound, absent systematic bias. This method can be extremely expensive. Without a bound on the input dimension, small mean-square error need not rule out a hidden exceptional state.

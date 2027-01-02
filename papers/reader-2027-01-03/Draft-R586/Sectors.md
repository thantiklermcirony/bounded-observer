# How many visits does a pair of moving directions need?

**Bounded Observer R586 · One spin under quadratic dynamics**  
[Calculation](sectors.py) · [Transcript](sectors.txt)

Five modes can require **nine** visits to distinguish two stationary preparations. Turning on one arbitrarily small boundary field can lower this to **five**. With bounded continuous contact the first power of elapsed time is **45 in both cases**. The visit count and the time exponent measure different features of the same observable overlaps.

We derive both quantities from two real directions per visit. The calculation permits mixing creation and annihilation operators. It assumes linear evolution of the Majorana operators, a fixed port and a specified preparation difference. It does not derive those assumptions from parity conservation.

## 1. What the laboratory can do

Take $n$ spins in occupation order. With $X,Y,Z$ the Pauli matrices, put

$$
 \gamma_{2j-1}=Z_1\cdots Z_{j-1}X_j,\qquad
 \gamma_{2j}=Z_1\cdots Z_{j-1}Y_j,\qquad
 \gamma(w)=\sum_a w_a\gamma_a .
$$

The prefixes give $`\{\gamma(w),\gamma(z)\}=2(w\cdot z)I`$ for real rows. Define

```math
 \Pi=\prod_j Z_j=(-i)^n\gamma_1\cdots\gamma_{2n},\qquad
 H=\frac{i}{2}\sum_{a<b}K_{ab}\gamma_a\gamma_b,\quad K^T=-K
```

with constant real $K$ and $\hbar=1$. This drift preserves parity. Direct commutation gives $i[H,\gamma_a]=\sum_b K_{ab}\gamma_b$. The first spin in the interaction picture therefore supplies

$$
 u(t)=e_1^T e^{tK},\quad v(t)=e_2^T e^{tK},\quad
 X(t)=\gamma(u(t)),\quad Y(t)=\gamma(v(t)),\quad Z(t)=-iX(t)Y(t).
$$

The orthogonal action of quadratic fermion dynamics is standard. See [Bravyi, Eq. 5](https://arxiv.org/pdf/quant-ph/0404180#page=2). Here the physical interface is a spin. Its controls may use $X$ and $Y$ even though these change system parity. The conclusions requiring these controls need separate justification for a parity-superselected interface.

Use states with $G-L=\alpha\Pi$ for $\alpha>0$. For example, take $G$ Gibbs and $0<\alpha<\lambda_{\min}(G)$. Then both states are faithful and stationary. Their mean energies agree for $n\ge2$ by the degree argument below. An independent laboratory with arbitrary finite memory may apply joint gates on the first spin and its memory. The payoff $D$ is the trace distance of the laboratory outputs, with no uncounted final spin read and with all outcomes included. Visit times are classical and fixed for a given protocol. In continuous contact the drift runs throughout.

## 2. The signed volume law

Any product of Majoranas reduces to a sum of products on distinct indices. Every nonempty product on distinct indices is traceless. For even length, conjugate by a factor present, and for odd length by a factor absent. Consequently only the full product survives tracing against $\Pi$. In particular, for a square stack $W$ of $2n$ rows,

```math
 \mathrm{tr}\!\left(\Pi\,\gamma(w_1)\cdots\gamma(w_{2n})\right)
 =2^n i^n \det W .
```

Indeed anticommuting two factors exchanges them with a minus sign plus a contraction of degree two lower. The highest degree therefore multiplies by the exterior product.

At exactly $n$ visits stack $u(t_j),v(t_j)$ in that order at each visit to form $W$. Let $\Phi_{j,b}$ be the lab channel from the $`j`$th gate with a hypothetical fresh spin in occupation $b$, discarded afterwards. The actual spin is retained. The output difference on lab input $\sigma$ is

```math
 \boxed{\Delta_{\rm lab}=\alpha\det W\,
 (\Phi_{n,0}-\Phi_{n,1})\cdots(\Phi_{1,0}-\Phi_{1,1})(\sigma).}
```

To see this, pull a lab observable backwards. At the current time use orthonormal coordinates starting with $u,v$. A port conjugation can add at most two distinct indices. A term of degree $2j$ can reach $2j+2$ only if it contains neither port index. Its even word commutes with both port operators. For lab coefficient $B$ the coefficient of $Z(t)$ after conjugation is $`(\Phi_{j',0}^*-\Phi_{j',1}^*)B/2`$ at visit $j'$, by taking the difference of diagonal blocks. Repeating this top-degree step gives $2^{-n}$ times the channel factors. The product of the $Z(t_j)$ has top part $`\det W\,\Pi`$. Its parity trace cancels $2^{-n}$.

For instantaneous gates with respective action budgets $a_j\ge0$ (integrals of generator operator norm), the optimum is

```math
 D_n=2^{n-1}\alpha|\det W|
 \prod_j\sin(\min\{2a_j,\pi/2\}).
```

For a purified lab input compare the pulse and its conjugate by a spin flip on the same initial spin zero. These give the two channels after discarding the spin and reference. Each ray moves by at most $a_j$, since its angular speed is the generator's standard deviation. Their distance is at most the displayed sine factor. By positive and negative decomposition the channel difference multiplies Hermitian trace norm by at most twice that factor. Equality follows with a single pointer initially in $|+\rangle$ and pulses $\exp(-i\min(a_j,\pi/4)Z_1\otimes Z)$. The channel difference multiplies its upper coherence by $-2i\sin(\min(2a_j,\pi/2))$. Free lab-only controls can be absorbed into the lab frame.

The signed determinant can reverse the contrast. In the number-conserving case each row pair is the real representation of one complex row, so $\det W=|\det V|^2$ for the complex stack $V$. The square in that special case hides the orientation.

## 3. The first informative visit

For any fixed schedule, allowing arbitrary instantaneous gates, **some contrast is possible exactly when all the sampled rows together span $\mathbb R^{2n}$**. In a proper subspace no word reaches degree $2n$. This also kills each branch of an adaptive classical schedule if every allowed branch has deficient span.

Conversely, pick $2n$ independent rows. At each visit use $I,X,Y$ or $Z$ according to whether neither, the first, the second or both rows were picked. Apply this product $B$ in time order on one branch of a pointer superposition while leaving the other branch idle. The complex contrast of twice the pointer coherence is $\alpha\mathrm{tr}(\Pi B)$. The volume identity makes it nonzero, with a known phase. One can read either quadrature on fresh preparations. This establishes existence without a lower bound on its resolvability.

If the full orbit spans, let $p$ be the greatest number of visits whose **complete pairs** are independent together. Then the first visit count permitting nonzero contrast is

$$
 \boxed{m=2n-p,\qquad n\le m\le 2n-1.}
$$

A basis chosen from $k$ visits contains at most $p$ complete pairs and hence at most $k+p$ rows. Conversely extend the $p$ pairs by single rows from additional visits until a basis is reached. The times can be sorted after the selection. Every nonzero minor is real analytic in the times, so a witnessing choice exists in any open time interval. These counts concern exact zeros.

## 4. The exponent for continuous contact

Write $u=u(0),v=v(0)$ and let

```math
 F_k=\mathrm{span}\{uK^j,vK^j:0\le j<k\}.
```

The union spans the orbit by the exponential series and differentiation. If deficient, every contact protocol has zero contrast. Otherwise there are integers $1\le r\le s$, $r+s=2n$, with

$$
 \dim F_k=\min(k,r)+\min(k,s).
$$

Indeed multiplication by $K$ maps $F_k/F_{k-1}$ onto $F_{k+1}/F_k$, so the increments start at two and cannot increase. Call $r,s$ the two controllability indices. The first $r$ pairs of derivatives are independent. Evaluating at $r$ nearby distinct times gives $r$ independent pairs by finite differences, so $p\ge r$ and $m\le s$.

Allow arbitrary time-dependent Hermitian port and lab interaction of norm at most a fixed $J>0$, with free lab-only controls and duration $T$. The supremum obeys

```math
 \boxed{
 D_{\rm cont}(T)= C T^Q+O(T^{Q+1}),\quad 0<C<\infty,\qquad
 Q=\binom r2+\binom{s+1}2=n^2+(s-n)(s-n+1).}
```

The coefficient depends on the drift, preparation and strength. We give its positivity and the exact exponent, without a formula for the optimal coefficient in general.

### Why no laboratory can start earlier

Rotate the two port rows together so that $vK^r\in F_r$ when $`r<s`$. This is possible because the next increment has rank one. Multiplication by $K$ gives $vK^j\in F_j$ for every $j\ge r$. Keep the names $u,v$ after this rotation. Orthonormalize the derivatives by increasing order $j$, taking $vK^j$ first for $`j<r`$ and $uK^j$ for $`j<s`$. Denote the resulting unit rows by $f_j$ and $`e'_j`$ respectively. This is a full basis.

For $0\le t\le T$ both moving rows have component $O(T^j)$ on an order-$`j`$ basis vector. On every $`e'_j`$ the component of $v(t)$ is even $O(T^{j+1})$ by the ordering and the dependence just proved. The order sum over the full basis is

$$
 d=\binom r2+\binom s2 .
$$

In the interaction picture expand the state in time-ordered nested commutators. Each of $q$ insertions supplies one of $I,X(t),Y(t),Z(t)$ with a lab matrix of norm at most $J$, by the normalized Pauli expansion. Every contributing word must use every basis index at least once after expansion. Select one occurrence of each. This costs at least $T^d$ in the power count. Each contact supplies at most one $u(t)$. Of the $s$ selected $`e'_j`$ indices, at least $\max(0,s-q)$ must therefore come from $v(t)$, costing an extra power each. Time integration costs $T^q$. The combined order is at least

$$
 d+q+\max(0,s-q)\ \ge\ d+s=Q.
$$

This argument is uniform in lab size. Up to $q=Q$ there are finitely many scalar choices and all lab products on the initial state are bounded in trace norm by the product of their operator bounds. The rest is bounded by the input trace norm times the tail of $\exp(2JT)$. Rescale time to $t=Tx$. The allowed bounded lab coefficient functions on $[0,1]$ are independent of $T$ in this frame. Expanding only the moving rows through order $Q$ thus gives a uniform $O(T^{Q+1})$ remainder. The trace norm is Lipschitz in that remainder, so the supremum has the stated expansion with a finite coefficient.

### Why the power is attained

Divide the interval into $s$ equal cells. On the pointer's one branch couple with strength $\eta_j J$ to the rotated $Z$ for the first $r$ cells and the rotated $X$ for the rest. Use signs $\eta_j=\pm1$ and leave the zero branch idle. Consider the average of the complex contrasts weighted by $\prod_j\eta_j$ over all sign choices. Some fixed sign choice must give at least the modulus of this average.

Only terms using every cell an odd number of times survive. The first possible term uses one insertion in each cell. Higher terms have $q>s$ and contribute $O(T^{Q+1})$ by the same power count. With one insertion per cell there are exactly $2n$ rows. Apart from fixed phases and the nonzero factor $2^n\alpha J^s$, the integrand is the determinant using all $s$ rows $u(Tx_i)$ and the first $r$ rows $v(Tx_i)$.

Group the $u$ rows first. In each group, repeated derivative orders give repeated rows. At total order $d$ the determinant is therefore

```math
 T^d \det B_0\,
 \frac{\prod_{i<j\le s}(x_j-x_i)\ \prod_{i<j\le r}(x_j-x_i)}
 {\prod_{j=0}^{s-1} j!\ \prod_{j=0}^{r-1} j!},
 \qquad
 B_0=\begin{bmatrix}u\\ \vdots\\uK^{s-1}\\v\\ \vdots\\vK^{r-1}\end{bmatrix}.
```

The basis construction gives $\det B_0\ne0$. Both products of differences are positive in the interiors of the ordered cells. The integral cannot cancel, and the cell measures contribute $T^s$. Trace distance of this pointer is half the modulus of the complex contrast. This proves $C>0$.

## 5. A boundary field changes the visit count

For each $r,s$ take disjoint real skew paths of lengths $s,r$ starting at the two port rows, with unit forward entries and negative reverse entries. The endpoint derivatives on a path are independent through order length minus one, by triangularity. Each visit contributes at most one row per path, so $m=s$ and the upper bound is sharp. In particular every first count from $n$ to $2n-1$ occurs.

Now take $n\ge2$, $r=1$, $s=2n-1$. The long path has coordinate order $1,3,4,\ldots,2n$ and coordinate 2 is isolated. Add $K_{21}=g$, $K_{12}=-g$. This modifies the first spin field only. The link from 1 to 3 gives a term proportional to $Y_1 X_2$, which changes occupation number. At $g=0$ the first informative count is $2n-1$. For every $g$ the derivatives of $u$ keep advancing along the long path and $vK=g u$, so $(r,s)$ is unchanged.

For $g\ne0$, $v'(t)=g u(t)$. Put $t_i=T x_i$ for fixed distinct ordered $x_i$. The $n$ paired samples now have

```math
 \det W=
 \frac{(-1)^{n+1}g^{n-1}\prod_{i<j}(x_j-x_i)^4}
 {\prod_{k=0}^{2n-1}k!}\,T^{2n(n-1)}
 +O(T^{2n(n-1)+1}).
```

Indeed $vK^k$ for $0\le k<2n$ form a triangular stack in order $2,1,3,\ldots,2n$ with determinant $-g^{2n-1}$ in the original order. The first available Taylor orders are $0,\ldots,2n-1$, with $n$ differentiations lowering their total by $n$. The determinant of monomial values and first derivatives at the $x_i$ is the fourth-power product. Take ordinary Vandermonde rows at $x_i,x_i+h$, subtract the first from the second, divide by $h$ and let $h$ tend to zero. Swapping each pair into derivative-first order contributes $(-1)^n$, and $u=v'/g$ contributes $g^{-n}$.

Thus $m=n$ as soon as $g\ne0$, while $Q=n(2n-1)$ throughout. In five modes the new five-visit contrast at short times scales as $|g|^4 T^{40}$ at fixed pulse strengths away from zero. A mathematical change in first count can be hard to see in finite data.

## 6. Which geometry is observable?

Let $w_1=u,w_2=v$ and $C_{ab}(\tau)=w_a(0)\cdot w_b(\tau)$. Two sequential projective sign readings of the corresponding $X,Y$ axes with the Lüders state update have mean sign product $C_{ab}(\tau)$ on every input. The signed update on an observable $Q'$ is $(P Q'+Q' P)/2$, a scalar here. By stationarity of the rows the pairwise Gram entries of arbitrary samples are $C_{ab}(t_j-t_i)$. Derivative Gram entries for orders $k,l$ at zero are $(-1)^k C_{ab}^{(k+l)}(0)$. Consequently the two rank tests for $p$ and $(r,s)$ use this kernel alone. With full span the kernel determines the row orbit up to a common orthogonal transformation, since matching Gram matrices define a linear isometry of spans. Shifting the spanning rows fixes the dynamics in those coordinates. Exact all-time data allow differentiation. A single sampled clock generally fixes only its discrete time step.

There is a distinct question if the only supplied data are **differences between preparations**. For an informative product $B$ from Section 3 ending at time $t$, write $c=\alpha\mathrm{tr}(\Pi B)$. Choose axes $P$ at $t$ and $Q'$ at $t+\tau$. Apply both after $B$ on the same pointer branch, or both on the opposite branch. The contrasts are $\alpha\mathrm{tr}(\Pi Q' P B)$ and $\alpha\mathrm{tr}(\Pi P Q' B)$, because the opposite branch enters as an adjoint. Their sum divided by $2c$ is $C_{ab}(\tau)$. Merge $P$ with the last controlled gate of $B$. This costs only **one additional visit** for each contrast.

One extra can be necessary for contrast-only data. Use two complex modes of frequencies $1,2$ with port weights $p,1-p$. At separation $\tau$ the two-visit volume is $4p(1-p)\sin^2(\tau/2)$, so every two-visit lab contrast is identical for $p=1/4$ and $3/4$ at common $\alpha$. Yet $C_{11}(\pi/2)=p-1$ differs. Individual preparation records can already distinguish these overlaps.

This geometry consists of inner products between accessible directions. It neither fixes hidden site labels nor implies a spatial metric. If the orbit has a missing direction, all parity contrasts vanish, even though ordinary two-reading data can reveal the visible span.

## Checks and limits

Run `py -3.11 -B sectors.py` with NumPy and assertions enabled. The [calculation](sectors.py) compares the retained spin system to the channel identity for signed, zero and generic volumes. It recovers a discrete evolution from the contrast ratios in three examples and checks the paired Taylor determinant with rational arithmetic through six modes.

For the continuous test the [transcript](sectors.txt) reports coefficients of the signed average of $\mathrm{tr}(\Pi U_0^\dagger U_1)$, with no factor $\alpha$ or trace-distance factor. Here $U_b$ is the full spin evolution on branch $b$. Cell length is $z=T/s$, $J=1$ and the example skew matrices are doubled to make the spin generators Gaussian integers. Products of Taylor derivatives are evaluated in exact integer arithmetic. The script checks every lower derivative vanishes and compares the first coefficient to the integrated determinant above. These are example checks of an attainable protocol. The optimal exponent and the all-laboratory upper bound are written arguments.

# How many frequencies reveal the phase gain?

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Proofs](Inverse.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

**Result.** Consider the [one-terminal model](../Frequency/README.md). If the terminal reaches $r\ge1$ distinct hidden eigenvalues, then **$r+1$ distinct positive regular frequencies suffice** to recover the real phase gain or certify that the port is completely insensitive to it in linear response. In the worst case $r$ such frequencies leave a continuum of compatible gains. No prior count of hidden states is needed in exact arithmetic.

The data at $n$ frequencies include ordinary values **and slopes**, and an entire Hermitian table of complex signed responses between settings. Counting frequencies counts neither individual measurements nor samples. We assume a calibrated joint phase convention. The result allows a hidden sign that does not commute with the dynamics and arbitrarily many inaccessible states. For wider context on identifying dynamics through limited access see [Burgarth and Maruyama](https://arxiv.org/abs/0903.0612). The result below concerns this particular response law.

## 1. Recover the visible part

Use the notation of [Frequency](../Frequency/README.md). The terminal gives access to $`f_i,f'_i,T_{ij}`$, hence $N=K^\dagger K$ and $M=U-zT$. Put $X=\mathrm{diag}(x_i)$. We have
$$
KX=DK+W\mathbf1^T,\quad M=(1-i\lambda)GX+(1+i\lambda)XG,\quad G=K^\dagger P K,\quad P=(I-zZ)/2.
$$
Let $p_a$ be the distinct eigenvalues of $D$ whose spectral projections $E_a$ satisfy $E_a W\ne0$. Their number is $r$. On the orthonormal basis $`E_a W/\|E_a W\|`$ the lift columns have coordinates $`\|E_a W\|/(x_i-p_a)`$. Every square minor of this Cauchy matrix is nonsingular. Indeed a linear combination of $k$ simple fractions vanishing at $k$ regular settings has a numerator of degree at most $k-1$ with $k$ roots, forcing all residues to vanish. So $N$ has rank $\min(n,r)$.

Add frequencies until the first rank defect. At $n=r+1$ there is a unique real null vector $c$ up to scale, and every component is nonzero. Appending a constant row to the Cauchy matrix is nonsingular by the same numerator argument, now of degree at most $r$. Thus normalize $\sum_i c_i=1$. The case $r=0$ gives $W=0$ and complete blindness immediately.

The ordinary data determine the visible dynamics up to a change of orthonormal basis. Factor $N$ as a Gram matrix on its range to obtain representative columns $K$. Since $Kc=0$,
$$
A=\sum_i c_i f_i,\quad W=KXc,\quad
Dk_i=x_i k_i-W,\quad
K^\dagger D K=NX-(f-A\mathbf1)\mathbf1^T .
$$
Here $f$ is a real column. These columns span the accessible space. A repeated eigenvalue contributes at most one direction to it.

## 2. The first nonzero reading

For $0\le j\le r$ define $v_j=X^j c$. Compute the scalars

```math
R_j=v_{j+1}^\dagger M v_j,\qquad 0\le j<r.
```

Initially $PKv_0=0$. Whenever $PKv_j=0$ the second term of $M v_j$ vanishes, so

```math
R_j=(1-i\lambda)\|PKv_{j+1}\|^2 .
```

If its real part is zero the same null condition propagates to the next step. Otherwise the first signal has positive real part and gives

```math
\boxed{\lambda=-\mathrm{Im}\,R_j/\mathrm{Re}\,R_j.}
```

All $v_0,\ldots,v_r$ form a basis by the Vandermonde determinant and the nonzero components of $c$. Hence all readings vanish exactly when $P$ kills the accessible space. In this case $M=0$ at every regular frequency for **every** gain. A hidden opposite sign elsewhere cannot help this measurement.

When detected, divide each $M_{ij}$ by $x_i+x_j+i\lambda(x_i-x_j)$ to recover $G$. The real part of the divisor is strictly positive. The compressed sign is determined by $K^\dagger ZK=z(N-2G)$. Its extension to inaccessible directions is undetermined. A negative first real signal or a violation of $0\preceq G\preceq N$ rejects the model with exact data.

## 3. Why one fewer can fail

Fix $r$ visible poles and $r$ regular positive settings. Then $N$ is positive definite. Take an opposite-sign projection with compression $I/2$ on the accessible space using $r$ extra decoupled levels. Thus $G=N/2$. Keep all ordinary data and $M$ fixed. For any nearby real $l$, put

```math
G(l)_{ij}=M_{ij}/[x_i+x_j+i l(x_i-x_j)] .
```

Hermiticity persists. Both $G(l)$ and $N-G(l)$ stay strictly positive by continuity. The [projection construction](../Frequency/README.md) realizes every such choice with $D,W$ unchanged. Even an exact ordinary spectrum cannot rescue these particular signed readings. The same construction works for fewer settings by restriction. This lower bound concerns the stipulated data with an unknown sign and no prohibition on extra levels. Known signs, further observables or special systems can change it.

## 4. A shortcut on the actual relay model

Open one end of the [R76 relay](../../R76/Relay/README.md). In gap units set

```math
D=\begin{pmatrix}0&1+i/2\\1-i/2&0\end{pmatrix},\quad W=(1/100,0)^T,\quad
A=0,\quad Z=\mathrm{diag}(-1,1),\quad z=-1,\quad\lambda=1 .
```

For $x=(1/4,1/2,3/4)$ the ordinary data give $c=(-19/2,16,-11/2)^T$. The first two readings are $0$ and $(1-i)/8000$. The terminal couples directly to its own sign. The next step reaches the opposite one. With exact weights and known first zero, component errors in $M$ of at most $10^{-9}$ give gain error below $0.001786$ by multiplying them by $`\|v_2\|_1\|v_1\|_1`$ and bounding the ratio.

**Two positive settings suffice here, even without those exact weights.** Below the first positive pole both components of $k_x$ are proportional to $(x,1-i/2)$ with a real factor of fixed sign. Put $d_x=M_{xx}/(2x)$, $c_x=N_{xx}-d_x$ and similarly at $y$. For this table
$$
N_{xy}=\sqrt{d_x d_y}+\sqrt{c_x c_y}.
$$
The two disks $|G_{xy}|\le\sqrt{d_x d_y}$ and $|N_{xy}-G_{xy}|\le\sqrt{c_x c_y}$ touch. Every compatible model gives $G_{xy}=\sqrt{d_x d_y}>0$, so $`\lambda=\mathrm{Im}\,M_{xy}/[(x-y)\sqrt{d_x d_y}]`$. The opposing frequencies of the earlier counterexample fail this test.

### A bound that allows both tables to move

Take $x=3/4,y=1/4$, so $x+y=1$ and $x-y=1/2$. Use nominal weights $d_s=1/[8000(5/4-s^2)^2]$, $c_s=4s^2 d_s/5$, $D_0=\sqrt{d_x d_y}$ and $M_{xy}=D_0(1+i/2)$. Allow every entry of both nominal tables $N,M$ to change by **modulus** at most $\epsilon=10^{-9}$. Set $e_s=\epsilon/(2s)$ and
$$
U^2=(d_x+e_x)(d_y+e_y),\quad
L=D_0+\sqrt{c_xc_y}-\epsilon-\sqrt{(c_x+\epsilon+e_x)(c_y+\epsilon+e_y)}.
$$
Every compatible $G_{xy}$ has modulus at most $U$ and real part at least $L$. Write a trial gain as $\sigma u$, $u\ge0$, $\sigma=\pm1$. The two constraints require
$$
(D_0\sqrt5/2-\epsilon)^2\le U^2(1+u^2/4),\qquad
L(1+u^2/4)\le D_0+\epsilon+u(\sigma D_0/2+\epsilon)/2 .
$$
The first excludes $u\le0.99990$. For negative sign the second fails at that endpoint and its left minus right increases thereafter. For positive sign this occurs at $1.00034$. The [exact arithmetic check](check.py) compares the radicals and slopes at both endpoints. Thus
$$
\boxed{0.99990<\lambda<1.00034.}
$$
This local certificate permits arbitrary hidden dimension. It assumes accurate final tables. Detuning, phase, slopes and raw instrumental errors would have to be propagated into those tables. A free calibration factor on the odd response can imitate a different gain.

## 5. Evidence and limits

[Lean](Inverse.lean) proves the propagation, uniqueness, blind case, two-disk tangency and its gain formula, entrywise cancellation and ratio stability under the response and Gram hypotheses. The spectral rank, projection and noise arguments are written proofs. [The checks](results.txt) cover 60 exact rational examples including complete blindness, 192 complex simulations with repeated eigenvalues, the three shortcut pairs and exact strict-interior alternatives through five visible poles. These examples test the algebra. No general noisy-rank guarantee, infinite-dimensional identification or physical measurement follows. The [finite-strength experiment](../Port/README.md) uses different controls on a specified motif.

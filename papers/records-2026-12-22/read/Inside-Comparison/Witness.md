[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Witness.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Verify the whole answer block without assuming independent signs

[Comparator controls](Control.md) · [Gap calculation](Gap.md) · [Direct check](../../collection/Inside-Comparison/witness.py) · [Results](../../collection/Inside-Comparison/witness.txt)

Two neighbouring answers can expose correlations that escape a one-site test. **A positive test on each edge, followed by a few averaged readings on fresh blocks, can certify the predicted count law even for an arbitrary entangled input.** An additional pair of parity measurements certifies the full quantum state without requiring exponentially precise single-site readings.

We assume reproducible preparations of the same ready block of $k\ge2$ two-level systems. Inside a block allow any density matrix $\rho$. The classification is for this fixed length. It neither extrapolates to longer blocks nor establishes how the source made them.

## 1. The pair test

Fix the proposed unequal sizes independently of the verification data. Relabel so $m>n$. Use the sum and difference of the two answer labels as basis states $|0\rangle,|1\rangle$. In this basis the original sign measurement is Pauli $X$. Let

$$
v=\frac{2mn}{n^2+m^2},\quad d=\sqrt{1-v^2},\quad
a=\sqrt{(1+v)/2},\quad b=\sqrt{(1-v)/2},
$$

$$
p=a|0\rangle+b|1\rangle,\qquad q=a|0\rangle-b|1\rangle.
$$

Then $\langle p|q\rangle=v\in(0,1)$ and the two label means are $\pm d$. Set $P=p^{\otimes k}, Q=q^{\otimes k}, t=v^k$. The target is $`\rho_*=(|P\rangle\langle P|+|Q\rangle\langle Q|)/2`$. For equal sizes both branches coincide and measuring each site for the pure sum state suffices. We exclude that singular basis change below.

Use the two-qubit projector

$$
h=|u\rangle\langle u|+|w\rangle\langle w|,\quad
u=\frac{|01\rangle-|10\rangle}{\sqrt2},\qquad
w=\frac{b^2|00\rangle-a^2|11\rangle}{\sqrt{a^4+b^4}}.
$$

Its two vectors are orthonormal and orthogonal to $p\otimes p,q\otimes q$. Those products are linearly independent, so they span the kernel. For $H=\sum_{i=1}^{k-1}h_{i,i+1}$ on the open chain,

```math
\ker H=\mathrm{span}\{P,Q\}.
```

Indeed, positivity makes the kernel the intersection of all pair kernels. Apply the invertible one-site change of coordinates taking $p,q$ to the two coordinate vectors on every site. Each constraint then forbids unequal adjacent letters. Only the two constant strings survive. This coordinate change is a proof device. No physical filter is required. If $E=\mathrm{tr}(\rho H)=0$, the spectral decomposition of $\rho$ puts all its support in this kernel.

This is case 2 in [Bravyi and Gosset, Appendix, Theorem 3](https://arxiv.org/pdf/1503.04035#page=33). Energy-based certification has precedent in [Cramer et al.](https://www.nature.com/articles/ncomms1147) and [Hangleiter et al.](https://arxiv.org/abs/1602.00703). Here the zero-energy space has two dimensions. More readings are needed to identify a particular mixture inside it.

## 2. What one site fixes

Let $\sigma$ be supported in the kernel. With columns $L=[P,Q]$, write

```math
\sigma=L\begin{pmatrix}r&c\\ \bar c&s\end{pmatrix}L^\dagger,
\qquad r+s+2t\mathrm{Re}\,c=1.
```

The coefficient matrix is uniquely defined and positive since $L$ has a left inverse. For any site, let $x,y,z$ denote the means of the usual Pauli matrices, with $Y|0\rangle=i|1\rangle$. Direct contraction gives

```math
x=d(r-s),\qquad
y=2d v^{k-1}\mathrm{Im}\,c,\qquad
z-v=2d^2v^{k-1}\mathrm{Re}\,c.
```

The off-diagonal single-site matrix elements between $q$ and $p$ are $0,-id,1$ respectively. Each unmeasured site contributes $v$. Thus $x=y=0,z=v$ force $`\sigma=\rho_*`$. Testing only $x=0,z=v$ leaves imaginary coherence free, but fixes every measurement with real symmetric effects, including the complete $X$-sign histogram.

**Why local precision becomes expensive.** The coherent state $(P+Q)/\sqrt{2(1+t)}$ passes every pair test. Its $x,y$ vanish and $z-v=d^2v^{k-1}/(1+t)$. Yet its trace distance from the mixture is $(1-t)/2$ by diagonalizing in the sum and difference directions. At $v=0.8,k=64$ the local shift is about $2.8\times10^{-7}$ and this distance is about $0.50$. At fixed $v<1$ the local signal decays exponentially. For adjacent sizes at $k=n(n+1)$, $v=2k/(2k+1)$ varies and $t\to e^{-1/2}$, so that particular sequence has a different scaling.

## 3. Two ways to avoid the exponential loss

### Count law using one-site means

Let $A,B$ be the binomial count laws with parameters $(1+d)/2,(1-d)/2$, $M=(A+B)/2$ and $F$ the fair binomial, all with $k$ trials. On each individual $X$ string the product of the two real branch amplitudes is $(v/2)^k$. Hence the count distribution is exactly

$$
\boxed{\displaystyle
M_\sigma=M+\frac{x}{2d}(A-B)+\frac{v(z-v)}{d^2}(F-M).}
$$

The factor $v^{k-1}$ lost in the single-site reading cancels against the interference in the histogram. Using total variation distance $V$ gives

$$
V(M_\sigma,M)\le
\frac{|x|}{2d}V(A,B)+\frac{v|z-v|}{d^2}V(F,M)
\le \frac{\sqrt{k}}{2}|x|+kv|z-v|.
$$

For the first term $`V(A,B)\le\sqrt{1-t^2}\le\sqrt k\,d`$ by measuring the two pure states. For the second, under independent fair signs $s_i$ the mixture likelihood ratio is the average of $\prod_i(1\pm d s_i)$ over the two choices of common sign. Its variance is

$$
\frac{(1+d^2)^k+(1-d^2)^k}{2}-1\le\cosh(kd^2)-1
$$

by comparing even powers in the expansions. For $kd^2\le1$ this is at most $(kd^2)^2$ and Cauchy–Schwarz bounds variation by half the standard deviation. Above one, $V\le1$ suffices.

### Full state using products of local outcomes

Measure $J=Y_1 Z_2\cdots Z_k$ and $R=Z_1\cdots Z_k$ on separate fresh blocks, recording the product of all signs. Write $j=\langle J\rangle_\sigma$ and $u_R=\langle R\rangle_\sigma$. Since $Zp=q$ and $Zq=p$,

```math
j=2d\mathrm{Im}\,c,\qquad u_R-t=2(1-t^2)\mathrm{Re}\,c .
```

The trace distance $`T=\frac12\|\cdot\|_1`$ of two states obeys the exact identity

```math
\boxed{\displaystyle
T(\sigma,\rho_*)=\frac12
\sqrt{\frac{1-t^2}{d^2}(x^2+j^2)+(u_R-t)^2}.}
```

The difference has trace zero on a two-dimensional space. Its squared distance is minus its determinant there. This determinant equals $\det(L^\dagger L)=1-t^2$ times the determinant of the coefficient matrix minus $I/2$, with the subtraction taken inside the second determinant. Substitution gives the formula. The coefficient $(1-t^2)/d^2=\sum_{\ell=0}^{k-1}v^{2\ell}\le k$. The parity readings require consistent phase conventions and complete strings. An independently flipped outcome with probability $e$ on each site attenuates each parity mean by $(1-2e)^k$.

## 4. Robust verification for arbitrary correlated blocks

Let $\Pi$ project on the two-dimensional kernel. Take the [gap bound](Gap.md) for this normalization,

$$
H\ge\gamma(I-\Pi),\qquad
\gamma=1-\frac{2v}{1+v^2}\cos(\pi/k)>0.
$$

Given an upper bound $E_+$ on $E$, put $\eta=\sqrt{E_+/\gamma}$. If $\eta\ge1$ the following test gives only the trivial distance bound one. Otherwise $\sigma=\Pi\rho\Pi/\mathrm{tr}(\Pi\rho)$ exists and $T(\rho,\sigma)\le\eta$. Projecting any purification and normalizing gives overlap $\sqrt{\mathrm{tr}(\Pi\rho)}$, hence pure-state distance at most $\eta$. Discarding the purifying system cannot increase it.

For each observable $O$ let $e_O$ upper bound the absolute deviation of its mean on $\rho$ from the target. Include sampling and calibration errors. Put $b_O=e_O+2\eta$, since each observable has norm one. The two conclusions are

$$
\boxed{\displaystyle
V(M_\rho,M)\le\eta+\frac{\sqrt k}{2}b_X+kv b_Z,}
$$

```math
\boxed{\displaystyle
T(\rho,\rho_*)\le\eta+\frac12\sqrt{k(b_X^2+b_J^2)+b_R^2}.}
```

Cap either bound at one. The sharper count coefficients from section 3 may be used directly. A predicted difference between two bin masses survives if it exceeds twice the variation bound. At the [first central dip](Control.md#3-how-delicate-is-the-first-dip) the *absolute* difference uses the centre probability times its relative excess. A failed precision target leaves the verdict open.

**Measurement design.** On each fresh ready block choose the test at random. A uniformly chosen edge gives a binary rejection of mean $E/(k-1)$. With zero rejections in $L$ independent edge trials, $E_+=(k-1)(1-\alpha^{1/L})$ is the one-sided binomial upper limit at error probability $\alpha$. Alternatively expand $h$ into Pauli products and bound its mean from separate settings. The zero-rejection formula applies only to the actual binary test. One-site means can use a fixed or uniformly sampled site, since the projected state is symmetric. For $L_O$ independent observations in $[-1,1]$ the two-sided Hoeffding radius is $\sqrt{2\log(2/\alpha_O)/L_O}$. Add radii to observed deviations and allocate error probabilities across tests by a union bound.

Only cross-block independence is used for these sampling statements. Readiness must select the same population for every setting. Record every erasure and address missing parity outcomes explicitly. The observables require trusted two-level systems, calibrated axes and access before irreversible recording in the label basis. The witness certifies the reduced block state or counts conditional on readiness. It does not identify an underlying dimension uniquely, certify source restoration or exclude a different device preparing the same state.

## 5. Why the extra test matters

At $v=4/5$ and $k=4$, take the normalized symmetric sum $W_2$ of the six basis strings of weight two. Prepare

```math
\sqrt v\,|0000\rangle+e^{i\phi}\sqrt{1-v}\,W_2,\qquad
\cos\phi=\frac{[1-v^2-2(1-v)/3]\sqrt6}{2\sqrt{v(1-v)}}.
```

All one-site means equal the target $(0,0,0.8)$. Every pair has $\langle X_i X_j\rangle=0.36$. Thus the [conditional-copy contrast identity](Control.md#4-a-check-before-revealing-the-assignment) saturates. But $\langle X^{\otimes4}\rangle=0.2$ instead of $0.1296$, and the count distance is $0.0352$. This correlated state has $E=56/1025$ and fails the new pair test. It shows exactly where dropping the earlier independence premise changes the inference.

Run **python -B witness.py** with NumPy. The [calculation](../../collection/Inside-Comparison/witness.py) assembles the projectors on all sites through length seven at three overlaps, diagonalizes the sum, checks the distance and count identities on coherent states, adds coherent leakage and evaluates the counterexample. [Output](../../collection/Inside-Comparison/witness.txt) includes longer-block analytic values. These are mathematical and numerical checks with no experimental data.

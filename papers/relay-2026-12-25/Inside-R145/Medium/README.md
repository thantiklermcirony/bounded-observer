# Two return times in one connected medium

**Bounded Observer · R145 · Written derivation [D]**

[Calculation](check.py) · [Replay](check.txt) · [Earlier spin echo](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R144/Echo/README.md)

Send two different patterns along the same chain, using the same coupling, clock units and remote switch. One answer comes back twice as quickly as the other. The difference persists even for the best final measurement on the entire launch region. The patterns inhabit the same spins. No fixed internal change of basis separates the propagation and on-site matrices into independent sectors.

This result concerns specified preparations under passive propagation. An observer allowed to drive the laboratory during flight could launch a faster record. The time of the final measurement in this section is supplied.

## 1. One chain and one switch

Set $J=\hbar=1$. Give each layer two qubits and four Hermitian Majorana operators $\gamma_{j,p}$, with distinct operators anticommuting and each squaring to identity. On each successive qubit in the chain take the product of all preceding $Z$ matrices followed by $X$ or $Y$. Number the four strings ending in a layer from 1 to 4. Their even products between successive layers are supported in those two layers.

For distance $d\ge2$ take integer $w\ge6$ and layers $-4w,\ldots,d+1$. For the asymptotics require $w=o(d)$ and $d/w^3\to0$. Layers through zero form the laboratory. Compare a first missing site $m=d+1$ with $m=d+2$. The extra site stays on the chain in both descriptions, disconnected in the first. Set

```math
C=\frac1{12}
\begin{pmatrix}
4&0&1&0\\
0&2&0&1\\
1&0&3&0\\
0&1&0&3
\end{pmatrix},
\qquad
H_m=-i\sum_{j=-4w}^{m-2}\gamma_j^T C\gamma_{j+1}
-\frac i2\sum_{j=-4w}^{d+1}\gamma_{j,3}\gamma_{j,4}.
```

The two principal blocks on pairs of coordinates $(1,3)$ and $(2,4)$ have positive diagonals and positive determinants, so $C$ is positive definite. Rotate the strings within each layer by the same orthogonal matrix that diagonalizes $C$. Each bond becomes a sum of four commuting Hermitian involutions on disjoint pairs of Majoranas, with coefficients the eigenvalues of $C$. All four positive eigenvalues can be added. Indeed the product of the four positive spectral projections has normalized trace $1/16$ because every nonempty product of the four involutions is traceless. The bond therefore has norm $`\mathrm{tr}\, C=1`$. Only the bond from $d$ to $d+1$ differs.

Write $\Gamma(x)=\sum_{j,p}x_{j,p}\gamma_{j,p}$ for a real coefficient vector. On the active chain, ordinary unitary evolution of this density perturbation closes on

$$
\dot x_j=2C(x_{j-1}-x_{j+1})+Ax_j,
\quad
Ae_1=Ae_2=0,\quad Ae_3=e_4,\quad Ae_4=-e_3,
$$

where $e_i$ are the four coordinate vectors and the boundary values are zero. The isolated site has only the on-site term and its coefficient stays zero. This follows from $-i[H_m,\Gamma(x)]$ by pairwise anticommutation. The real generator is skew symmetric and preserves the Euclidean norm of coefficients. This norm arises from the trace inner product of strings.

### No common internal block

Both $A$ and $C$ are normal. The orthogonal projection onto any common invariant internal subspace over the complex numbers would commute with both. Commutation with $A$ separates its kernel and its orthogonal complement, so the projection has blocks $U,V$. The upper diagonal block of $C$ forces $U$ diagonal. Its cross block forces $U=V$. A diagonal matrix commuting with the rotation on the lower pair is scalar. Only zero and identity remain.

This rules out a fixed internal splitting common to the layers. Momentum-dependent bands still exist. The underlying model is quadratic, with no claim about generic scattering or a universal speed in nature.

## 2. Where the speeds come from

For plane waves $e^{i(qj-\omega t)}$, the Hermitian frequency matrix is $4C\sin q+iA$. At $q=0$ it has two zero and two nonzero frequencies. Let $P$ project onto $\ker A$. The first-order frequencies on the zero pair have slopes given by $4PCP$ restricted to this kernel. To see this, the lower block of the frequency equation near zero is invertible after subtracting a small frequency. Eliminate the lower components. Each cross block is of order $q$, so their correction to the upper block is of order $q^2$. Dividing by $q$ gives the stated two limiting slopes.

Here $v_1=4/3$ and $v_2=2/3$. A slope calculation alone does not show a usable signal. We next exhibit the actual launch, readout, time of return and a bound before that time.

## 3. Two preparations with the same shape

Define $F(s)=\cos^4(\pi s/2)$ on $|s|\le1$, extended by zero. Put $f(y)=F(y/w)/\sqrt{35w/64}$. Its integer samples have squared norm one since averaging the cosine expansion of the eighth power over $2w$ samples kills all nonconstant frequencies.

For mode $i=1,2$, set

$$
x_j(0)=e_i f(j+2w),\qquad
b_j=-(-1)^{j-d-1}e_i f(-j-2w),\qquad
T_i=\frac{2d+3+4w}{v_i}.
$$

Both vectors have support in the laboratory. The initial density matrix is $(I+\Gamma(x(0)))/N$, with $N$ the full Hilbert dimension. The final effect $(I+\Gamma(b))/2$ reports the short end. These are legitimate because $\Gamma(y)^2=\Vert y\Vert^2 I$ and each string has trace zero. Only one bit of entropy deficit relative to maximal mixing is used. The same phase convention for preparation and readout is assumed. There is no fermion parity restriction on the qubits.

### An approximate solution with controlled error

Use corrections

$$
g_1=-e_4/3-e_2/6,\qquad g_2=e_3/3-e_1/6,\qquad
k_1=e_3/18,\qquad k_2=-e_4/18 .
$$

Direct substitution gives

$$
Ag_i=(4C-v_i I)e_i,\qquad Ak_i=(4C-v_i I)g_i .
$$

For $y=j+2w-v_i t$ put $z_j=e_i f(y)+g_i f'(y)+k_i f''(y)$ and use the signed reflection $u_j=z_j-(-1)^{j-m}z_{2m-j}$ on the active chain. It vanishes at $m$. The alternating reflection commutes with both the skew spatial difference and the on-site operator. For times through $T_i+(w-3)/v_i$, the missing site on the left also has zero candidate value. In fact the image centre never goes left of $-3w+2$ and its radius is $w$.

For any scalar function $r$ write $Dr(y)=r(y-1)-r(y+1)$. The three bounds

$$
|Df+2f'|\le \sup|f'''|/3,\qquad
|Df'+2f''|\le \sup|f'''|,\qquad
|Df''|\le 2\sup|f'''|
$$

follow by integration or Taylor expansion. The extension of $F$ is three times continuously differentiable. The correction identities cancel the first and second derivative terms of the evolution residual. Its remaining norm at each site of the direct packet is at most

$$
\left(\frac{2\Vert Ce_i\Vert}{3}+2\Vert Cg_i\Vert+4\Vert Ck_i\Vert+
 v_i\Vert k_i\Vert\right)\sup|f'''|
 \le \frac45\sup|f'''| .
$$

For the last inequality use $\Vert C\Vert\le5/12$ by row sums, $\Vert g_i\Vert=\sqrt5/6$ and $\Vert k_i\Vert=1/18$. The residual occupies at most $2w+3$ sites. The norm after signed reflection and restriction is at most $\sqrt2$ times the full direct norm because the contributing half-lines are disjoint.

With $C_w=\sqrt{64(2w+3)/(35w)}$, define

```math
B_w=C_w\left(\frac{\sqrt5}{6}\frac{3\pi}{4w}
                   +\frac{\pi^2}{18w^2}\right),\qquad
D_w=\sqrt2\,C_w\frac45\frac{3\pi^3}{2w^3}.
```

The envelope obeys $\sup|F'|\le3\pi/4$, $\sup|F''|\le\pi^2$, $\sup|F'''|\le3\pi^3/2$ by the cosine expansion. The two added derivative terms cost at most $B_w$ in norm without reflection. There is no image term initially. Unitary norm preservation and integration of the residual therefore give

$$
\Vert x(t)-u(t)\Vert\le B_w+tD_w .
$$

This is an estimate for the pure coordinate launch in the preceding section. No gradient correction must be built into the source.

## 4. Sharp return for each of these inputs

At $t=T_i+\delta$, with $v_i|\delta|\le\sqrt w$, the direct term is beyond both ends. The reflected packet has returned to the laboratory. Its overall sign is $s=1$ for $m=d+1$ and $s=-1$ for $m=d+2$. Its centre differs from the common target by at most $1+v_i|\delta|$ sites. Dropping the corrections and integrating the target shift derivative gives

$$
\Vert x(t)-s b\Vert\le
R_i(t)=2B_w+tD_w+C_w(1+v_i|\delta|)\frac{3\pi}{4w}.
$$

Thus the probability of a correct answer in each case is $`(1+s\,b\cdot x(t))/2\ge1-R_i(t)^2/4`$. The error bound in norm is $O(1/w+d/w^3)$ at the midpoint, and vanishes uniformly over the growing time interval. The same argument also applies whenever $1+v_i|\delta|\le w-2$. It gives convergence for any $v_i|\delta|=o(w)$.

For the converse, let $Q$ keep layers through zero. The reduced laboratory density matrix is $(I+\Gamma(Qx))/N_{\rm lab}$ with strings restricted to those qubits, because every other string has a traceless factor outside. The greatest possible probability difference over all final laboratory effects is exactly

$$
\frac12\Vert Q(x_{d+1}(t)-x_{d+2}(t))\Vert .
$$

Here the subscripts on $x_m(t)$ denote the two full solutions indexed by the first missing site. Indeed the difference of reduced states is proportional to a linear combination of Majoranas whose square is scalar. For $0\le t\le(2d+2+w)/v_i$, both reflected packets are still zero on the laboratory. Their direct parts agree, so this probability difference is at most $B_w+tD_w$. It tends uniformly to zero up to any fixed fraction below $2d/v_i$. Thus the leading useful return times are $3d/2$ and $3d$ in the same units.

This is a sharp statement about the two input families. Driving the chain or changing the encoding would define another problem. The final effect assumes a joint laboratory measurement, a time window, and known distance, interactions and reference basis.

## 5. When would the slopes agree?

For this class, both zero-frequency directions have the same first-order velocity exactly when the restriction of $PCP$ to $\ker A$ is scalar. A symmetry preserving $A$ and $C$ that acts irreducibly on that kernel would suffice, since each eigenspace of the compression is then invariant. Equality also occurs by tuning. For instance, replace the diagonal of $12C$ by $(3,3,2,4)$ and leave the cross entries fixed. Positivity and trace are unchanged. Both slopes are one. The lower block of $C$ now forces $V$ diagonal, so the same irreducibility argument survives. In particular, connectedness and lack of a fixed internal splitting are compatible with either outcome.

A single rescaling of distance or time leaves a ratio of two unchanged. If two signals in a physical medium share a speed, this example shows which further restriction would be required in this model at zero wave number. It supplies no derivation of that restriction in nature. A common tangent speed need not imply identical dispersion at finite wavelengths.

## 6. Numerical reproduction

Run **python -B check.py** with NumPy and SciPy. The code constructs full Pauli matrices for up to eight qubits and compares their density evolution against the four-component recurrence. For the longer chains, multiplying the coefficient at layer index $j$ by $i^{-j}$ reduces the spatial operator to an ordinary path. A sine transform and diagonalization of a four by four Hermitian matrix for each mode give the exact finite model up to floating point error.

The replay uses $w=\lceil4\sqrt d\rceil$. At 1,024 links and $w=128$, the two chosen times are 1,922.25 and 3,844.5. The smaller of the two success probabilities at each time exceeds 99.97%. The respective analytic guarantees exceed 99.40% and 98.46%. The last column of [the replay](check.txt) uses the specified slow detector at the fast time. Its probability difference is about 0.0000096. These results are simulations, with no human or hardware observations.

# An approximate three-step return forces nearly unitary motion

**Daniel John Murray · Bounded Observer R520 · 31 December 2026 · Written proof for review**

[Guide](README.md) · [The orientation lemma](Sign.md) · [Two clocks](Pair.md) · [Verification](Kernels.md)

## 1. Statement

Let $M$ be a positive trace-preserving real-linear map on the full Hermitian space $H_d(\mathbb C)$, $d\ge2$. Use the same map three times with no unobserved memory changing its action. For a trace-preserving map $N$ set

```math
s(N)=\mathbb E_P\mathrm{Tr}(P N(P))
=\frac{d+\mathrm{tr}_{\rm super}N}{d(d+1)} .
```

Here $P$ is a uniform pure state or a calibrated ensemble with the same second moment. The numerator follows by contracting $(I+\mathrm{Swap})/[d(d+1)]$. The two copies used for the comparison are independent conditional on the label. An alternative is computing the supertrace from a spanning table. The R518–R519 route supplies the four-level state space under its calibration assumptions. We do not assume complete positivity, unitality or reversibility of $M$.

**Theorem.** Suppose $s(M^3)\ge1-\delta$. In the explicit window below there exists a unitary $V$ with $V^3=I$ such that

```math
\|M-\mathrm{Ad}_V\|_{\rm F}\le\rho_d(\delta).
```

Here $`\mathrm{Ad}_V(x)=VxV^\dagger`$. The norm on maps is unnormalized Frobenius in a Hilbert–Schmidt orthonormal Hermitian basis. It bounds the induced Hilbert–Schmidt norm on **all** inputs. The estimate is $O_d(\sqrt\delta)$ and the power cannot be improved. Neither the period nor the dimension is deduced from boundedness. The return is a measured hypothesis about all records on average.

### Compute the guarantee

Set $N=d(d+1)$, $n=d^2-1$, $f=dn/2$ and require $0\le N\delta<1$. Use

```math
\begin{aligned}
k^2&=-\tfrac23\log(1-N\delta),&
b&=\sqrt{2N\delta}+(3+3k+k^2)k,\\
H&=(d+2)\max(3/2+k,3k)k^2,&
q&=12(1-4/d^2)H/f .
\end{aligned}
```

Take nonnegative roots. Require $q<1$, put $p=\sqrt{1-q}$, and require $3b+3\sqrt{2(1-p)}<2$. Finally set

$$
v^2=2[H/2+f(1-p)]/d<1,\quad a=\sqrt{2(1-\sqrt{1-v^2})},\quad
w=b+3a,\qquad w<2.
$$

Then with $\eta=2\arcsin(w/(2\sqrt2))$ use

$$
\boxed{\rho_d(\delta)=k+a+\frac{w}{1+2\cos(\eta/3)}.}
$$

Failure of a window check makes this certificate inconclusive. [Python implementation](bounds.py) uses equivalent stable formulas at small errors. A calibrated matrix can give much tighter bounds by checking a fitted unitary directly.

## 2. A small loss of volume

Every positive trace-preserving map contracts the trace norm on Hermitian inputs by their positive and negative parts. Its powers stay bounded, so every eigenvalue has modulus at most one. For the eigenvalues of $M^3$, counted with algebraic multiplicity,

```math
\sum_i(1-|\lambda_i|)\le d^2-\mathrm{tr}_{\rm super}M^3\le N\delta,\qquad
|\det M|^3\ge1-N\delta .
```

The last inequality is the product bound for numbers in $[0,1]$. The determinant records lost volume. Its sign alone cannot reliably exclude transposition. See [Wolf and Cirac, Theorem 2 and Corollary 3](https://arxiv.org/pdf/math-ph/0611057#page=7) for exact determinant results.

Write $P=I/d+x$ and $M(P)=I/d+y$ with $y=A x+c$ on the traceless space. In basis order $I/\sqrt d$ then traceless directions, the first row of $M$ is $(1,0)$ and its first column is $`(1,\sqrt d\,c)`$. Thus $\det A=\det M$. Since every density matrix has purity at most one, $\mathbb E x=0$ and $\mathbb E xx^T=I_n/N$ give

```math
N\|c\|^2+\|A\|_{\rm F}^2\le n .
```

In particular every positive trace-preserving map has squared Frobenius norm at most $d^2$. Taking $O$ the orthogonal polar factor of $A$, singular values $\sigma$ satisfy

```math
\begin{aligned}
\|A-O\|_{\rm F}^2+N\|c\|^2
&\le \sum_\sigma(\sigma^2-1-2\log\sigma)+N\|c\|^2\\
&\le -2\log|\det A|\le k^2.
\end{aligned}
```

Here $\log\sigma\le\sigma-1$ was used. Let $L$ fix the scalar direction and act by $O$ on the rest. Then $`\|M-L\|_{\rm F}\le k`$ and $`\|M\|_{\rm op}\le1+k`$. Also $`\|M^3-I\|_{\rm F}^2\le 2N\delta`$ by expanding the square. Telescoping three factors yields $`\|L^3-I\|_{\rm F}\le b`$. So far $L$ need not preserve positive matrices.

## 3. The shape of pure records controls a third moment

Take a Hilbert–Schmidt orthonormal traceless Hermitian basis $T_i$. Let $D_{ijk}=\Re\mathrm{Tr}(T_iT_jT_k)$ and $F_{ijk}=\Im\mathrm{Tr}(T_iT_jT_k)$. Write $`h=\|O^{\otimes3}D-D\|`$. We claim $h^2\le H$.

For this proof average over **all** pure states as a mathematical device. This adds no laboratory third-moment assumption to the measurement of $s$. The Haar moment $\mathbb E x^{\otimes3}=2D/[N(d+2)]$ follows by normalizing a vector of independent standard complex Gaussians. Pairing its components with their conjugates gives six permutations, and the radial sixth moment is $N(d+2)$. Tracelessness leaves the two three-cycles.

Since $L$ fixes trace and quadratic norm, expanding the cubic leaves only the traceless term in the difference. Thus

$$
1-\mathbb E\mathrm{Tr}(L(P)^3)
=\frac{2\langle D,D-O^{\otimes3}D\rangle}{N(d+2)}
=\frac{h^2}{N(d+2)} .
$$

Put $\rho=M(P)$, $Z=L(P)-\rho$, $`u=1-\mathrm{Tr}\,\rho^2`$. The volume estimate gives $`\|Z\|\le k`$, $`\mathbb E\|Z\|^2\le k^2/N`$ and $\mathbb E u\le k^2/N$. For the last step use $`n-\|A\|_{\rm F}^2\le-2\log|\det A|`$. Norms of matrices without a subscript are Hilbert–Schmidt. Because $`\mathrm{Tr}\,L(P)^2=1`$,

```math
2\mathrm{Tr}(\rho Z)=u-\|Z\|^2 .
```

The eigenvalues of $\rho$ are nonnegative and sum to one. Newton's identity gives $`1-\mathrm{Tr}\,\rho^3\le3u/2`$ since the third elementary symmetric sum is nonnegative. Also $0\preceq\rho-\rho^2$ has trace $u$. Use these facts in the trace of $(\rho+Z)^3$ with $`\mathrm{Tr}\,\rho Z^2\ge0`$ to get

```math
1-\mathrm{Tr}(L(P)^3)
\le (3/2+k)\|Z\|^2+3ku .
```

In fact the two error terms share a budget. By the polar decomposition and the singular-value tangent inequality,

```math
N\mathbb E(\|Z\|^2+u)=2(n-\sum_i\sigma_i)\le-2\log|\det A|\le k^2 .
```

Averaging proves the stated bound. Bounding the two terms separately also gives the looser $H=(d+2)(3/2+4k)k^2$. The cancellation of the term linear in $u$ prevents a second square root in the final rate. For the connection of Jordan products to third moments see [Wigner's Theorem for stabilizer states and quantum designs](https://arxiv.org/pdf/2405.17565#page=12).

## 4. Why an almost perfect reflection cannot pass

Let $\alpha=\langle F,O^{\otimes3}F\rangle/f$, where $`\|F\|^2=f`$. The [orientation lemma](Sign.md) gives

$$
(1-\alpha^2)f\le12(1-4/d^2) h^2,\qquad |\alpha|\ge p .
$$

If $\alpha\le-p$, the isometry $R=O^{\otimes3}$ takes $F$ within $`\sqrt{2(1-p)}\|F\|`$ of its negative. Three such steps still approximate reversal. Yet $`\|R^3-I\|_{\rm op}\le3\|O^3-I\|_{\rm op}\le3b`$ by telescoping the tensor factors. The triangle inequality forces $2\le3b+3\sqrt{2(1-p)}$, excluded by hypothesis. Hence $\alpha\ge p$. This argument uses the odd cycle. Transposition alone has a perfect two-step return.

## 5. A unitary from the cubic moment

Use the unnormalized Choi matrix $J=\sum_{i=0}^n T_i^T\otimes L(T_i)$ with $T_0=I/\sqrt d$. It is Hermitian. It is **not** assumed positive. Orthogonality gives $`\mathrm{Tr}\,J^2=d^2`$. Expand the trace of its cube. The trace on the transposed factors is the complex conjugate of the uninverted triple trace. Terms with at least one scalar factor are unchanged from the identity map because $O$ is orthogonal. On the remaining terms the real and imaginary parts contribute their separate tensor contractions, with cross terms zero by symmetry. At identity the Choi matrix is rank one of trace $d$. Thus

```math
\mathrm{Tr}\,J^3=d^3-h^2/2-f(1-\alpha).
```

The top eigenvalue $\lambda$ satisfies $`\lambda d^2\ge\mathrm{Tr}\,J^3`$ even with negative eigenvalues. For a top unit eigenvector $\psi$,

```math
\|J-d\psi\psi^\dagger\|_{\rm F}^2=2d(d-\lambda)
\le 2[H/2+f(1-p)]/d .
```

Reshuffling matrix indices is a Frobenius isometry. The rank-one replacement represents $x\mapsto KxK^\dagger$ with $K$ the reshaped $`\sqrt d\,\psi`$. One nearest orthogonal map to that operation is conjugation by a unitary $U$ from a polar decomposition of $K$, completing its null spaces if needed. Indeed the remaining operation $x\mapsto |K|x|K|$ is self-adjoint positive as a Hilbert-space operator. In its eigenbasis the trace pairing with an orthogonal map is maximized at identity. Since $L$ itself is orthogonal the triangle inequality gives a bound $2v$ on the distance to this conjugation.

For the sharper estimate undo this conjugation. We have an orthogonal map $Q$ and a positive semidefinite Hilbert-space operator $B$ with $`\|Q-B\|_{\rm F}\le v`$. Put $`x=\|I-B\|_{\rm F}\le v<1`$. Since $B\succeq(1-x)I$ and $2I-Q-Q^T\succeq0$,

```math
v^2\ge x^2+\mathrm{tr}[B(2I-Q-Q^T)]
\ge x^2+(1-x)\|Q-I\|_{\rm F}^2.
```

The identity $a^2(1-x)+x^2-v^2=(x-a^2/2)^2$ proves $`\|L-\mathrm{Ad}_U\|_{\rm F}\le a`$.

## 6. Close the cycle

Now $`\|\mathrm{Ad}_{U^3}-I\|_{\rm F}\le b+3a=w`$. This squared norm sums all ordered squared chord distances between eigenvalues of $U^3$. Every chord is at most $w/\sqrt2$, since each pair occurs twice. Hence the angles lie in an arc of width at most $\eta<\pi/2$. To see it, set any one phase to zero. The others lie in $[-\eta,\eta]$, of width less than $\pi$, so the extreme pair itself has separation at most $\eta$.

In the eigenbasis of $U$, rephase the cube by the arc midpoint and subtract one third of each remaining cubed phase from the corresponding eigenphase of the rephased $U$. This gives $V^3=I$. For a pair of adjustments with difference $t$, $|t|\le\eta/3$ and $|1-e^{3it}|=(1+2\cos t)|1-e^{it}|$. Sum squared chords to obtain $`\|\mathrm{Ad}_U-\mathrm{Ad}_V\|_{\rm F}\le w/(1+2\cos(\eta/3))`$. Adding the three errors proves the theorem.

**Why the square root is necessary.** Use $U_t=\mathrm{diag}(e^{it},1,\ldots,1)$ for small real $t$. Its cubic deficit is $2(d-1)(1-\cos 3t)/N$. Its Frobenius distance as a conjugation from identity is $\sqrt{4(d-1)(1-\cos t)}$. Every nonidentity cubic conjugation is separated from identity by at least one pair of distinct cube roots with chord $\sqrt3$. For small $t$ identity is therefore nearest. This family rules out a better power uniformly in the model.

**Boundary.** In a two-step version, transposition is a positive trace-preserving perfect return that is not a unitary conjugation. In a changing three-step device two transpositions followed by identity return every record, yet the first step is again a transpose. Thus both the odd order and repeatability matter. A small measured mean under a biased preparation list cannot replace the specified return test.

The accuracy here is uniform in records at fixed dimension. The constants depend on dimension. [Cuesta and Wolf](https://arxiv.org/abs/1812.10019) study approximation of maps of pure states preserving transition probabilities. Here linearity and a positive map on all mixed states are inputs. The certification proceeds from a return mean. For channels acting beside a quantum reference the [four-level Kraus argument](Kraus.md) gives a sharper, different norm guarantee.

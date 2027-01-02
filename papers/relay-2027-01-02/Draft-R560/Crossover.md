# How far can a finite stack preserve differences?

**R560 · Working paper · 2 January 2027**  
Mathematical analysis of the pair cost in [check_stack.py](reference/check_stack.py). Hand proof with reproducible calculations. Independent human review pending.

## Result in everyday terms

Two records can look different on every short trip we test. Would the proposed law still pay to keep them separate on longer trips? In this model the answer depends on how many layers are available. A stack can pass every short check in the log and still reward a loss of detail further out.

I repeated the original [23 checks](reference/check_stack.txt), including the 35,750 entries through ten returns on its 24-point-per-angle grid. They passed. That result concerns sampled coefficients. At **every fixed finite height** the exact continuous pair cost for five doors eventually has negative coefficients in every direction. [Proof for fixed height](tail-review/TailReview.md).

Here we also let the height grow. With the reference parameters, each further layer approximately **doubles** the harmonic scale at which the sign changes. The coefficient is calculable. Other choices of the residual factor change that multiplier. This makes a direct comparison possible between the resolution demanded and the resources put into the model.

The conclusions below concern an effective cost for commuting links with continuous phases. Its use near coincident phases needs a microscopic justification. A negative coefficient supplies a lower-cost rearrangement of a uniform density. It supplies neither a critical number of records nor a physical distance to collapse. For closely related high-frequency arguments see [Lohmayer and Narayanan](https://arxiv.org/pdf/1305.1279#page=6), [Bringoltz](https://arxiv.org/pdf/0911.0352#page=20) and the [literature note](sources/Prior.md).

## 1. What to compare

Take $D$ doors, $d=D-1$ independent phases with $\theta_D=0$, and $z_i=e^{i\theta_i}$. A return tally is an integer vector $N=(n,-\sum n_i)$ with $n\in\mathbb Z^d$. Its minimum return count is $`\|N\|_1/2`$. Its Euclidean norm below occurs because of the chosen permutation-symmetric spin tables. No distances in physical space have been measured.

Use the original tables $G_i$ of spin size $s$ from [spin_holds_it.py](reference/spin_holds_it.py). For $D=3,4,5,6$ the respective sizes are $2,2,2,4$. The tables satisfy $\sum G_i=0$ and, for real $v$,

$$
 G(v)=\sum_i v_iG_i,\qquad
 G(v)^\dagger G(v)=\frac{D\sum_i v_i^2-(\sum_i v_i)^2}{d}I_s .
$$

These properties follow by multiplying the listed Clifford matrices and using the regular simplex Gram matrix. They are inputs. Fix $`0<b<1`$, $r=\kappa D$ with $\kappa\ge1$, and an integer height $L\ge1$. The code calls $1-b$ the rest parameter and $r$ the price. Put $p=\sum z_i$, $M=\sum z_iG_i$, $J=\sum z_iG_i^\dagger$ and

```math
 B=\begin{pmatrix}(b+r)I&-\kappa p I\\-\kappa\bar p I&(b+r)I\end{pmatrix},
 \quad C=\begin{pmatrix}0&M\\-J^\dagger&0\end{pmatrix}.
```

With $S$ the open lower shift on the $L$ layers, set $H=I_L\otimes B-S\otimes I$ and

```math
 W_L=\begin{pmatrix}H&I_L\otimes C\\-I_L\otimes C^\dagger&H^\dagger\end{pmatrix}.
```

The whole-stack cost per phase difference used in the Fourier test is

$$
 V_L=(d-2)\log K-2\log|\det W_L|,\qquad K=D^2-|p|^2.
$$

For $d=2$ the first term is zero. To verify the formula, the signed triple rows in the gauge calculation are the three-row minors of $[\mathbf1,z,x]$ times unit phases when applied to a vector $x$. Their squared norms sum to $K$ times the squared length of the component of $x$ perpendicular to the first two columns. Thus $D-2$ eigenvalues are $K$ and the code subtracts one $\log K$. The [five-door details](tail-review/TailReview.md) apply in every listed size.

Eliminating one layer at a time gives the transfer matrix $T$ of the same note. In the homogeneous system, $B u_j+C v_j=u_{j-1}$ and $v_{j+1}=-C^\dagger u_j+Bv_j$, with $u_0=v_{L+1}=0$. For the determinant, retain $v_1$ and eliminate $u_j$ with pivot $B$, then $v_{j+1}$ with pivot $-I$ for $`j<L`$. The remaining map from $v_1$ to the last residual is $`(T^L)_{22}`$. Thus $`|\det W_L|=(\det B)^L\det (T^L)_{22}`$, exactly the whole transfer expression. This also shows why counting just the ends changes the calculation.

## 2. A joint limit in height and resolution

Use normalized Haar Fourier coefficients $`\widehat V_L(n)=\int e^{-i n\cdot\theta}V_L(\theta)\,d^d\theta/(2\pi)^d`$. Set

```math
 F_d(x)=\frac{1}{\Gamma(d/2)}\int_0^\infty t^{d/2-1}e^{-t-x^2/(4t)}\,dt
       =\frac{2^{1-d/2}}{\Gamma(d/2)}x^{d/2}K_{d/2}(x)
```

where $K_\nu$ denotes the modified Bessel function. The integral defines $F_d(0)=1$ and shows strict decrease to zero. The real part of the Fourier coefficient is the relevant one for a real density. The formula below also controls the complex coefficient.

**Claim.** Let $L$ tend to infinity with $`\|N\|_2 b^L`$ in a compact subset of $(0,\infty)$. Uniformly in direction,

```math
 \widehat V_L(n)=
 \frac{\Gamma(d/2)\sqrt D}{\pi^{d/2}\|N\|_2^d}
 \left[2s F_d(x)-(d-2)+o(1)\right],
 \qquad x=\sqrt{d/D}(1-b^2)b^L\|N\|_2 .
```

There is one sign change of the limiting profile for each listed $d>2$. The limit alone gives no first negative coefficient at a particular finite height. Even a positive high-frequency band can coexist with negative low frequencies. A direct example in the reference grid is the six-door model at price six.

| Doors | Independent phases | Spin size | Root of the bracket | Limiting $`\|N\|_2/2^L`$ at $b=1/2$ |
|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | none at finite $x$ | — |
| 4 | 3 | 2 | 2.692635 | 4.145582 |
| 5 | 4 | 2 | 2.026996 | 3.021668 |
| 6 | 5 | 4 | 2.870473 | 4.192594 |

For five doors the sign is that of $x^2 K_2(x)-1$ away from the root, to leading order. Along $N=(j,-j,0,0,0)$ the transition scale is $j/2^L\simeq2.13664$. Substituting $L=8$ suggests a test near 547. This is an extrapolation. The **exact** change at 237 in [the one-angle calculation](Slice.md) refers to holding three angles at zero instead of integrating them out.

For $\rho=1+\epsilon\cos(n\cdot\theta)$, $|\epsilon|<1$, the pair cost changes by $`\epsilon^2\mathrm{Re}\,\widehat V_L(n)/2`$. One can choose the perturbation to preserve any prescribed finite list of lower moments. For fixed $b$, delaying this particular high-frequency effect to scale $R$ requires height on the order of $\log R/|\log b|$ in this asymptotic regime. That does not ensure stability at every lower frequency. The derivation imposes no law tying the number of layers to the number of records.

## 3. The matrix stays invertible away from coincident phases

Rotate the phases together so $p$ is real and nonnegative. This is a unitary change of site basis. Write $\delta=D-|p|$, $`X=G(\mathrm{Re}\,z)`$ and $`Y=G(\mathrm{Im}\,z)`$ in that basis. The symmetric and antisymmetric combinations of the sites give

```math
 B=\mathrm{diag}(b+\kappa\delta,b+2r-\kappa\delta)\otimes I_s,
 \qquad C=\begin{pmatrix}iY&-X\\X&-iY\end{pmatrix}.
```

If $b+\kappa\delta\ge1.05$, the Hermitian part of $W_L$ is at least $0.05I$. Otherwise $\delta<1.05$. We have $`\|X\|\le\delta`$ by $\sum G_i=0$ and unitarity of each $G_i$. Also $Y^\dagger Y=y^2 I$ with

```math
 y^2=\frac{D}{d}\sum_i \sin^2\theta_i
 \ \ge\ \frac{D}{d}\,\delta(2-\delta).
```

Here the sines use the rotated phases, whose sum of sines vanishes. The inequality follows from $\sum(1-\cos\theta_i)^2\le\delta^2$.

Group hands within each site combination. The low block has diagonal $A_0=(b+\kappa\delta)I-S$ and $A_0^\dagger$ (spin identities suppressed), and off-diagonals $iY,iY^\dagger$. Squaring its singular values cancels the cross terms, so its minimum singular value is at least $y$. The high block has inverse norm at most $1/(b+2r-\kappa\delta-1)\le1/3.95$. The two linking blocks each have norm $`\|X\|`$. Eliminating the high block costs at most $\delta^2/3.95< y/2$ for $0<\delta<1.05$. This proves a uniform inverse bound $O(\delta^{-1/2})$ for the full matrix by block elimination.

Near zero, $K=\theta^TA\theta+O(|\theta|^4)$ with $A=DI_d-\mathbf1\mathbf1^T$, and $\delta=K/(D+|p|)$. Therefore $`\|W_L^{-1}\|=O(1/|\theta|)`$ there. In the original unrotated variables all fixed-order derivatives of the entries as operators have bounded norm independently of $L$. Differentiating the log determinant gives derivative bounds $O_j(L|\theta|^{-j})$ for $j\ge1$, by the trace of products of at most $j$ inverses with bounded matrices. The undifferentiated log determinant is $O(L(1+|\log|\theta||))$ by the singular value bounds.

## 4. The light contribution has a computable scale

At zero phase the low blocks are $bI-S$ and its transpose. Set $a_i=b^{L-i}$ and $c_i=b^{i-1}$ for $1\le i\le L$, and $`A_L=\|a\|^2=\|c\|^2=(1-b^{2L})/(1-b^2)`$. The lower triangular inverse has entries $b^{j-i-1}$ for $i\ge j$, zero otherwise. Thus

```math
 (bI-S)^{-1}=b^{-L}ac^T+E_0,\qquad \|E_0\|\le(1-b)^{-1}.
```

Indeed the omitted upper triangle has bounded geometric row and column sums. The other hand exchanges $a,c$. The inverse at zero is $E+b^{-L}UV^\dagger$ with $`\|E\|=O(1)`$, where $U$ inserts $a,c$ in the respective low hands tensored with spin identities, and $V$ inserts $c,a$. The high blocks are included in $E$.

Let $\Delta=W_L(\theta)-W_L(0)$ in the rotated basis near zero. Then $`\|\Delta\|=O(|\theta|)`$. The determinant ratio to zero factors by the matrix determinant lemma as

```math
 \det(I+E\Delta)
 \det\!\left(I_{2s}+b^{-L}V^\dagger\Delta(I+E\Delta)^{-1}U\right).
```

The first log modulus is $O(L|\theta|)$. The second matrix is

```math
 I_{2s}+i b^{-L} A_L
 \begin{pmatrix}0&Y\\Y^\dagger&0\end{pmatrix}
 +O(b^{-L}|\theta|^2).
```

The leading matrix has all singular values $\sqrt{1+b^{-2L}A_L^2y^2}$. The relative error is $O(|\theta|)$ uniformly, including when $|\theta|$ exceeds $b^L$. With $Q=\theta^TA\theta$, the identity $`d y^2=K-d\|X\|^2`$ follows from the simplex formula in the rotated basis. Hence $y^2=Q/d+O(|\theta|^4)$. Taking logarithms gives

```math
 \log|\det W_L|=c_L+s\log(Q+\lambda_L^2)+O(L|\theta|),\qquad
 \lambda_L=\sqrt d\,b^L/A_L,\qquad c_L=O(L).
```

This estimate is uniform in a fixed small neighborhood. The residual scale $\lambda_L$ comes from the open shifts in the specified matrix. It is a parameter of this model.

## 5. From a local estimate to the full Fourier coefficient

Subtract a fixed smooth cutoff times $(d-2)\log Q-2s\log(Q+\lambda_L^2)$ and subtract the resulting constant at the origin globally. Nonzero coefficients ignore that constant. Inside a ball of radius $2\rho$ the remainder has size $O(L|\theta|)$. Choose $\rho=b^{0.9L}$. Its integral against a smooth cutoff of radius $2\rho$ is $`O(L\rho^{d+1})=o(\|N\|^{-d})`$ since $2\le d\le5$.

For the rest, integrate $d+1$ times along an angular coordinate whose frequency has maximal absolute value. The derivative bounds of section 3 and the explicit derivatives of the logarithms give an integrated derivative bound $O(L^2/\rho)$, including the cutoff annulus. Thus this part is $`O(L^2/(\rho\|N\|^{d+1}))=o(\|N\|^{-d})`$. The constants can depend on fixed $b,r,D$.

In computing the transform of the two model logarithms we may remove the fixed cutoff on Euclidean space. The removed tail has uniformly integrable derivatives of order $d+1$, so this changes the result by $`O(\|N\|^{-d-1})`$ off zero frequency. In $y=A^{1/2}\theta$ coordinates, put $k=A^{-1/2}n$. The heat integral for $\log(|y|^2+\lambda^2)$, omitting frequency zero, gives the normalized transform

```math
 -\int_0^\infty (4\pi t)^{-d/2}
 e^{-\lambda^2t-|k|^2/(4t)}\,\frac{dt}{t}
 =-\frac{\Gamma(d/2)}{\pi^{d/2}|k|^d}F_d(\lambda |k|).
```

One can first test against a smooth frequency function supported away from zero, so constants vanish and both ends of the integral converge. The substitution $u=|k|^2/(4t)$ gives the right side, also for $\lambda=0$. Finally $\det A=D^{d-1}$, $`|k|^2=\|N\|_2^2/D`$, and $\lambda_L|k|=x/(1-b^{2L})$. Including the Jacobian and combining the two logarithms proves section 2.

## 6. How to challenge the result

[Joint checks](joint.py) compare the original transfer expression, the direct matrix and the exact one-angle reduction. They test the local log determinant change at heights 3 through 20, and repeat it in other dimensions. The [output](joint.txt) records the errors. These tests check ingredients. They do not integrate the full four-angle coefficient at winding 547.

The decisive comparison is now between the microscopic measure and its assumed pair description. Resolve phase differences of order $b^L$, vary the price of departing from commuting links, and compare the total response with the predicted change in a single Fourier moment. Where noncommuting fluctuations are of the same size as those differences, the derivation of the pair model must itself be checked. The [finite observer test](Checks.md) separately measures which records remain distinguishable. Neither test assumes that the number of independent phases is the dimension of our spacetime.

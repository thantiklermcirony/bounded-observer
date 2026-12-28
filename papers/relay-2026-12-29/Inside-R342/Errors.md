# How many states must a delayed signal occupy?

**Bounded Observer · R342 · A finite-error dimension test**

[Guide](README.md) · [Exact rational checks](errors.py) · [Results](errors.txt)

A clock repeats one step. An observer sees almost nothing at the chosen output for many ticks, then a fast oscillation as a control phase changes. How much hidden space does the clock need? At tick 60 a strong enough final oscillation can force at least **120 dimensions** even with imperfect earlier silence. The numerical thresholds below illustrate a conditional test. They are not observations of a device.

## 1. Observable inputs

Take a unit launch vector $x$ in dimension $D$, a unitary $U$, an orthogonal projection $Q$, and a fixed detection map $F$ of operator norm at most one. Repeat the same step with the same phase $z$ throughout a run,

$$
V(z)=U(I-Q+zQ)=A_0+zA_1,\qquad |z|=1.
$$

Use separate launches for the probabilities $`f_t(z)=\|FV(z)^t x\|^2`$. No earlier detection interferes with a later test. For $N\ge1$ let $L$ bound the **mean probability** over phase at every time $1,\ldots,N-1$. A uniform amplitude bound $\epsilon$ gives $L=\epsilon^2$. No constraint at time zero is needed. Let $c>0$ be a lower bound on the modulus of the coefficient of $z^N$ in $f_N(z)$. This is a complex Fourier coefficient. A pure cosine term of amplitude $a$ contributes $|a|/2$.

The degree promise follows from the stated model. Consequently $t+1$ equally spaced phases suffice for the mean at time $t$, and $2N+1$ equally spaced phases suffice for the final coefficient. These statements concern exact probabilities. With counts one needs simultaneous confidence bounds, using upper limits for $L$ and a lower limit for $c$. Changing the clock dynamics, preparing different launches across phases, or measuring a later time after conditioning on survival can invalidate the inference.

## 2. A bound without a perfect zero

For **every** real $h>0$ and $L>0$ the dimension must satisfy

$$
\boxed{
\left(1+\frac{(1+h)^N-1}{DL}\right)^D
\ \ge\
\left(1+\frac{2hc}{L}\right)^{2N}.}
$$

The left side increases in $D$ since $\log(1+s)>s/(1+s)$ for positive $s$. A single choice of $h$ therefore excludes a whole range of dimensions. The observer can compute the test with exact fractions and integer powers. It bounds the required dimension of this model, including internal clock space. It does not count particles or separately addressable qubits.

Examples for $N=60$ follow. Each cell gives a certified lower bound on $D$.

| Earlier probability cap $L$ | $c=0.250$ | $c=0.245$ | $c=0.200$ | $c=0.100$ |
|---|---:|---:|---:|---:|
| 0.000001 | 120 | 120 | 115 | 102 |
| 0.000100 | 119 | 115 | 103 | 80 |
| 0.000400 | 115 | 109 | 92 | 64 |
| 0.002500 | 93 | 84 | 64 | 38 |

The [calculation](errors.txt) gives one rational witness $h$ per entry. These are necessary conditions. Passing one row does not construct a model at the tabulated dimension.

## 3. Proof

For the two arms $\sigma=0,1$ set $v_{\sigma j}=A_\sigma^j x$ for $j\ge1$. They lie in the orthogonal ranges $R_0,R_1$ of $A_0,A_1$ respectively. Write $P_\sigma$ for the corresponding range projections. The arms satisfy

```math
\sum_\sigma\|v_{\sigma j}\|^2\le \sum_\sigma\|A_\sigma x\|^2=1.
```

They give the constant and highest coefficients of the vector polynomial $V(z)^j x$. The Fourier coefficient used at the terminal time is exactly the inner product of the two detected extreme vectors, up to conjugation. Choose the **same** unit output direction $`y=Fv_{0N}/\|Fv_{0N}\|`$ for both arms and put $p_\sigma=|\langle y,Fv_{\sigma N}\rangle|$. Thus $p_0p_1\ge c$. For every earlier positive tick $t$, Parseval gives

$$
\sum_\sigma|\langle y,Fv_{\sigma t}\rangle|^2\le L .
$$

These two coefficients are distinct only at positive times. The direction $y$ is a mathematical witness and need not be physically prepared or known.

At update $j$ use test vectors

$$
w_{\sigma j}=P_\sigma(A_\sigma^\dagger)^{N-j} F^\dagger y .
$$

Their squared norms sum to at most one. This follows from $A_\sigma^\dagger=A_\sigma^\dagger P_\sigma$, contraction on subsequent steps and the orthogonality of the two range projections. For $1\le i\le j$,

$$
|\langle w_{\sigma j},v_{\sigma i}\rangle|
=|\langle y,Fv_{\sigma,N-j+i}\rangle|.
$$

In particular these quantities are $p_\sigma$ on the diagonal. The off-diagonal terms for $`i<j`$ have sum of squares over $\sigma$ at most $L$.

Start with $G_0=L I_D$. At step $j$ add the two weighted outer products

$$
G_j=G_{j-1}+u_j\sum_\sigma v_{\sigma j}v_{\sigma j}^\dagger,\qquad
u_j=h(1+h)^{j-1}.
$$

The previous constraints give, with $d_\sigma=\langle w_{\sigma j},G_{j-1}w_{\sigma j}\rangle$,

```math
d_0+d_1\le L\left(1+\sum_{i<j}u_i\right)=L(1+h)^{j-1}.
```

Cauchy–Schwarz after inserting the square root and inverse square root of $G_{j-1}$ yields $\langle v_{\sigma j},G_{j-1}^{-1}v_{\sigma j}\rangle\ge p_\sigma^2/d_\sigma$. Both denominators are positive. A rank-one addition $u vv^\dagger$ multiplies a positive determinant by $1+u\langle v,G^{-1}v\rangle$, by factoring out $G^{1/2}$ and using the one possible nonzero eigenvalue of an outer product. The two updates multiply independently because $G_{j-1}$ is block diagonal on the two orthogonal ranges. Thus

$$
\frac{\det G_j}{\det G_{j-1}}
\ge\prod_{\sigma=0,1}\left(1+\frac{u_j p_\sigma^2}{d_\sigma}\right)
\ge\left(1+\frac{2u_j p_0 p_1}{d_0+d_1}\right)^2
\ge\left(1+\frac{2hc}{L}\right)^2 .
$$

The middle inequality uses $(1+a)(1+b)\ge(1+\sqrt{ab})^2$ and $2\sqrt{d_0d_1}\le d_0+d_1$. Finally $`\mathrm{Tr}\,G_N\le DL+(1+h)^N-1`$. The arithmetic-geometric mean inequality on its eigenvalues bounds $\det G_N/\det G_0$ from above by the left side of the claim. Multiply all $N$ lower bounds to finish.

## 4. Limits and attainment

If the earlier mean probabilities vanish exactly, the inequality holds with every positive $L$. Fix $h$ and take $L$ down to zero. Comparing powers gives $D\ge2N$. In any instance $c\le1/4$, since $`p_\sigma\le\|P_\sigma F^\dagger y\|\|v_{\sigma N}\|`$ and the squared norms in each of these two lists sum to at most one. If the coefficient attains $1/4$, comparing second derivatives of the logarithms at $h=0$ gives the simpler bound

$$
D\ge\frac{2N}{1+2(N-1)L}.
$$

For exact silence a clock of dimension $2N$ suffices. Take two arms of $N$ positions advancing cyclically on every tick. Apply phase $z$ on the entire second arm, launch the antisymmetric combination of the two position-zero states and detect the symmetric combination there. The output vanishes at times zero through $N-1$. At tick $N$ its probability is $|1-z^N|^2/4$, attaining the maximum coefficient magnitude. The example includes an engineered clock and a specific launch and detection. Early quietness by itself, without the oscillation, gives no such dimension bound.


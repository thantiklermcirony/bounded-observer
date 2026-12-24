# Two copies can serve as each other's reference

[R97](../README.md) · [Clock](../Clock/README.md) · [R96 Exchange](../../R96/Exchange/README.md) · [R96 Lines](../../R96/Lines/README.md) · [R96 Compare](../../R96/Compare/README.md) · [Code](check.py) · [Results](results.txt)

**Let two copies compete for one excitation.** Only the arm that received it has to be resolved. No access to the local change tags, no calibrated reference transition and no stopping distribution are required for the conditional comparison. Preparing opposite corners of the R96 rectangle even gives four settings with the same excitation probability at every delay. Their arm preferences still recover the coupling ratio.

The price is a second device, addressable arms, matched dynamics and an exact joint constraint. Simply putting two independent clocks beside each other fails.

## 1. Shared excitation

Let $V:\mathcal E\to\mathcal O$ be the R96 empty-to-occupied map. Use the three sectors

$$
(\mathcal E\otimes\mathcal E)\oplus
(\mathcal O\otimes\mathcal E)\oplus
(\mathcal E\otimes\mathcal O).
$$

The doubly occupied sector is **absent**. On this space set

```math
B=g\binom{V\otimes I}{I\otimes V},\qquad
H=M_*I+\begin{pmatrix}0&B^\dagger\\B&\Delta I\end{pmatrix},
\qquad g,\Delta>0.
```

The left and right excitations are orthogonal. Prepare $e=s\otimes r$ with each factor a normalized eigenstate of $V^\dagger V$ of positive strength $x_s,x_r$. These are independent launches of known preparations. Copying an unknown quantum state is unnecessary.

Since $B^\dagger B=g^2(V^\dagger V\otimes I+I\otimes V^\dagger V)$, put $S=x_s+x_r$ and let $L,R$ denote the normalized images in the two arms. Only $e$ and the bright direction

$$
b=\frac{\sqrt{x_s}L+\sqrt{x_r}R}{\sqrt S}
$$

evolve from this launch. The orthogonal combination $d=(\sqrt{x_r}L-\sqrt{x_s}R)/\sqrt S$ stays dark at energy $`M_*+\Delta`$. The exact bright splitting, ready yield and left fraction are

```math
\Omega_{sr}^2=\Delta^2+4g^2 S,\qquad
Y_{sr}(t)=\frac{4g^2 S}{\Omega_{sr}^2}
\sin^2\!\left(\frac{\Omega_{sr}t}{2\hbar}\right),\qquad
p_{sr}=\Pr(L\mid\text{ready})=\frac{x_s}{x_s+x_r}.
```

Indeed the two joint probabilities are $Yp$ and $Y(1-p)$. Any distribution of query times, even different for every pair, preserves the conditional ratio when that pair has positive yield. This assumes a fresh launch and a single query that treats the two arms alike. At a return to empty there is no result. Mixing strengths in either preparation can bias the selected ensemble.

This is the one-hop version of [Clock](../Clock/README.md) with the second copy supplying the reference. The same reversible record bits can label ready and left. Extending both arms down identical delay lines preserves the conditional result by the same invariant subspace argument. The two-level spectrum below applies to the one-hop device. No permanent record, instantaneous remote constraint or implementation of the shared exclusion is inferred.

## 2. What the arm records determine

**Relative strengths.** $O_{sr}=p_{sr}/(1-p_{sr})=x_s/x_r$. Thus $O_{sr}O_{ru}=O_{su}$ and $p_{ss}=1/2$. A connected graph of such comparisons fixes all positive strengths up to one scale. For stable multiplicative left/right bias $\widetilde O_{sr}=\kappa O_{sr}$, use

$$
O_{sr}=\frac{\widetilde O_{sr}}{\widetilde O_{ss}}
=\sqrt{\frac{\widetilde O_{sr}}{\widetilde O_{rs}}}.
$$

Fixed unequal port efficiencies or unequal squared arm couplings give this bias. Unequal couplings also change the spectrum and invalidate the equal-yield argument below. The correction does not cover arbitrary misclassification.

**Four preparations with a common yield.** Write $(x_G,x_A,x_B,x_{AB})=(x,x-a,x-b,x-a-b)$ with $a>b>0$ and all strengths positive. Compare the following ordered pairs.

| Index | Left | Right | Ideal left fraction |
|---|---|---|---|
| 1 | $G$ | $AB$ | $x/S$ |
| 2 | $A$ | $B$ | $(x-a)/S$ |
| 3 | $B$ | $A$ | $(x-b)/S$ |
| 4 | $AB$ | $G$ | $(x-a-b)/S$ |

Every row has $S=2x-a-b$. Thus even the entire bright energy spectrum populated by each launch is identical. The useful information sits in the *division between the two arms*. For a common affine reading $y=\alpha+\beta p,\ \beta\ne0$, let $D_1=y_1-y_4,\ D_2=y_3-y_2$. Then

$$
\frac{D_2}{D_1}=\frac{a-b}{a+b},\qquad
\boxed{\frac{D_1+D_2}{D_1-D_2}=\frac ab}.
$$

For this design alone the linear result also holds for raw left clicks per launch, including blanks in the denominator, **if** the mean ready yield is common and positive. The shared spectrum ensures this under identical sampling times or identical delay laws. Any common binary readout assigning fixed click probabilities to blank, left and right remains affine in $p$ then, provided the two arms have different responses.

**Loss and confusion.** Alternatively let a common two-by-two nonnegative matrix act on ready counts, allowing losses and incorrect labels, without false hits from blanks. Conditioning on retained counts gives a fractional linear function of $p$. For a nonsingular matrix and nonzero retained yields,

$$
\frac{(y_1-y_2)(y_3-y_4)}{(y_1-y_3)(y_2-y_4)}=(a/b)^2 .
$$

Indeed each difference acquires one common determinant divided by the two corresponding denominators, all of which cancel. This also holds if the second device is fixed at one preparation $r$ throughout and the first runs through $G,A,B,AB$, because $x_s\mapsto x_s/(x_s+x_r)$ is itself fractional linear. That version generally needs blanks separated.

**Counting cost.** With ideal conditional readings, use the sign of $2D_2-D_1$ to distinguish the R96 rows. For $n$ independent accepted trials per setting, the four coefficients have squared sum 10. A one-sided Hoeffding bound on the wrong sign is $\exp[-n(2D_2-D_1)^2/5]$.

| Branch | $S$ | $D_2/D_1$ | $2D_2-D_1$ | Sufficient $n$ for 1% |
|---|---:|---:|---:|---:|
| Real | 3304 | $1/5$ | $-0.007264$ | 436,389 |
| Complex | 4212 | $7/11$ | $+0.008547$ | 315,201 |

A fixed conditional bias of at most $\epsilon$ per row can move the score by $6\epsilon$. Counts here are accepted events. Launches can cost arbitrarily more at poor yield.

## 3. An external comparison on the same Hamiltonian

**Keep the second preparation $r$ fixed for spectroscopy.** The opposite pairs in the table are degenerate, so they alone cannot supply the gaps. The second register still participates in the dynamics. Only its input label is held fixed.

Use $c=1$ and assume the dressed energies are rest energies. For each first preparation $s$ the two bright masses are

```math
M_{sr}^\pm=M_*+\tfrac12(\Delta\pm\Omega_{sr}).
```

Take $`M_*`$ large enough for positive masses. If $x_{\max}$ bounds the single-copy strengths, $`2M_*>\sqrt{\Delta^2+8g^2 x_{\max}}-\Delta`$ suffices. With the same final mass $m_0=M_{Gr}^-$ and daughter fractions $\rho_s^\pm=m_0/M_{sr}^\pm$ for $s=A,B$, put $u_s^\pm=1/\rho_s^\pm-1$. Then

$$
u_s^++u_s^-=\Omega_{Gr}/m_0,\qquad
u_s^+u_s^-=\frac{\Omega_{Gr}^2-\Omega_{sr}^2}{4m_0^2}
=\frac{g^2(x_G-x_s)}{m_0^2}.
$$

The ratio of the $A$ and $B$ products equals $a/b$ from the arm test. The second device contributes the same shift to every squared splitting. Changing its preparation between lines would generally spoil that cancellation.

**Which levels can a probe see?** For each pair put $c_s^2=(1+\Delta/\Omega_{sr})/2,\ d_s^2=1-c_s^2$ with positive roots. The lower and upper vectors are $c_s e-d_s b$ and $d_s e+c_s b$. An empty-sector-only probe $P_0(X\otimes I)P_0$ with $\langle G|X|s\rangle\ne0$ has respective matrix elements $c_Gc_s\langle G|X|s\rangle$ and $c_Gd_s\langle G|X|s\rangle$ into the final state. It preserves the spectator label and annihilates the unpopulated dark subspace of occupied states. A probe resolving just the left port can couple bright and dark, since $\langle d|P_L|b\rangle=\sqrt{x_s x_r}/S$. Extra spectral lines then matter. Preparing and resolving the desired transitions, and any specific radiative channel as in [Lines](../../R96/Lines/README.md), are additional physical assumptions.

## 4. A counterexample that passes the odds test

Allow double occupation and use two uncoupled copies. At fixed time let $q_s,q_r$ be their separate occupied probabilities. Conditioning on exactly one excitation gives

```math
p^{\rm independent}_{sr}=
\frac{q_s(1-q_r)}{q_s(1-q_r)+(1-q_s)q_r}.
```

Its odds are still transitive at a common time, using weights $q_s/(1-q_s)$ instead of $x_s$. Even swapping and same-state checks pass. But taking $\hbar=\Delta=1,\ g=0.02,\ t=300$ gives $D_2/D_1\approx1.52305$ and $-0.99284$ for the real and complex examples. Postselecting one occupied copy at the end did not enforce one excitation during the evolution.

## 5. A finite energy penalty can approximate the comparison uniformly in time

Instead of removing double occupation, give it energy $E=2\Delta+U$ above the empty level, $U\ge0$. Put $l=g\sqrt{x_s},\ h=g\sqrt{x_r},\ \mu=\sqrt{l^2+h^2}$. In the order empty, left, right, double, the reduced Hamiltonian after removing the common offset is

```math
H_U=\begin{pmatrix}
0&l&h&0\\
l&\Delta&0&h\\
h&0&\Delta&l\\
0&h&l&E
\end{pmatrix}.
```

Write $f$ for the double state and $C=(h^2-l^2)/\mu=\langle f|H_U|d\rangle$. Let $Y>0$ be the **actual** probability of exactly one excitation at the query. The error of the conditional left fraction relative to $l^2/\mu^2$ is at most

$$
\frac{|\langle d|\psi(t)\rangle|}{\sqrt Y}.
$$

Indeed this is the trace distance of the normalized one-excitation state from the ideal bright direction, found by diagonalizing the difference of the two pure projectors.

**Short delays.** Conservation of $`\|H_U\psi\|=\mu`$ bounds the double amplitude by $2\mu/E$ using the last row. Integrate the dark component in the frame rotating at $\Delta/\hbar$ to get

$$
|\langle d|\psi(t)\rangle|\le\frac{2|h^2-l^2|t}{\hbar E}.
$$

**All delays.** Put $\rho=(\sqrt{\Delta^2+4\mu^2}-\Delta)/4>0$. If $E-\mu^2/\rho\ge\Delta+\rho$ then, uniformly in $t$,

$$
|\langle d|\psi(t)\rangle|\le
\frac{2|C|}{E-\Delta}\left(1+\frac{\mu}{\rho}\right).
$$

To prove it, let $H_3$ be the upper three-by-three block, with eigenvalues $-2\rho,\Delta,\Delta+2\rho$. Completing the square in the coupling to $f$ gives the operator bound

$$
H_U\ \ge\ (H_3-\rho I)\oplus (E-\mu^2/\rho).
$$

By the variational principle the third smallest eigenvalue is at least $\Delta+\rho$. The smallest is at most $-2\rho$ by restriction to the first three coordinates. Thus the spectral projector $P$ onto $|\lambda-\Delta|<\rho$ has rank at most one. For $Q=I-P$ and $\eta=C/(E-\Delta)$,

```math
\|(H_U-\Delta I)(d-\eta f)\|=|\eta|\mu,\qquad
\|Qd\|\le|\eta|(1+\mu/\rho).
```

The first identity follows by cancellation of the double component. The inequality follows by the spectral gap on $Q$. Since the launch $e$ is orthogonal to $d$, the $P$ contribution to the dark amplitude has modulus $`|\langle d|P|e\rangle|=|\langle d|Q|e\rangle|\le\|Qd\|`$ at all times. The $Q$ contribution is also bounded by $`\|Qd\|`$, proving the result.

Consequently a large finite penalty gives uniform accuracy at any fixed positive yield floor. The same all-delay bound divided by the square root of the **average** yield controls a time mixture, by weighting each conditional error by its yield and applying Cauchy–Schwarz. No such estimate guarantees usable data at a near-blank query. The exact two-line spectrum per pair still assumes strict exclusion.

**Example with finite penalty.** Set $\Delta=1,\ g=1/50,\ U=1000$ and require average exactly-one yield at least $0.1$ for each of the four opposite pairs. In both branches $\mu>1.14,\ \mu^2<2,\ 0.37<\rho<1$ and $|h^2-l^2|\le0.0528$. The gap condition holds. Thus the conditional bias per setting is below

$$
\frac{2(0.0528)}{1001(0.316)}\left(\frac{1}{1.14}+\frac{1}{0.37}\right)<0.0012.
$$

Six times this bound is below the smaller absolute score in the table. **Both population signs survive arbitrary timing at this yield floor.** Finite-count guarantees must use the remaining margin, which can be much smaller.

Run **python -B check.py** with NumPy. Exact fractions test both comparison designs and detector controls. A 64-state representative of the four strength eigenvectors per copy, with arbitrary orthonormal output images, checks the Hamiltonian evolution, dark subspace, transition selection and external products. A separate four-state check tests both penalty bounds. The single-copy strengths come from [R96](../../R96/Exchange/README.md). This simulation tests the composition and its limits.

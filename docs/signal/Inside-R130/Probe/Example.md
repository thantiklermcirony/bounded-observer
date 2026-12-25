[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Example.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What can nine rounded shifts exclude?

[Theorem](README.md) · [Lean count](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Count-log.txt) · [Errors](Errors.md) · [Exact interval script](../../../../papers/signal-2026-12-25/Inside-R130/Probe/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R130/Probe/check.txt)

## Finding

In one simulated cell, a single line at nine settings rules out every **constant plus four or fewer simple poles** compatible with the known starting pole and the stated error intervals. This includes any such positive finite spectral model. The test does not put an upper bound on the true number. The exact scalar cell already has infinitely many modes. The question is how small a substitute could match the finite measurements.

| Shift rounded to decimal places | Minimum distinct coupled levels certified, including the start |
|---|---:|
| 8 or 9 | 2 |
| 10 or 11 | 3 |
| 12 or 13 | 4 |
| 14, 15, 16, 18 or 21 | 5 |

These rows use exact knob ratios. At 18 decimal places on shifts, increasing the ratio uncertainty from $10^{-8}$ to $10^{-2}$ lowers the certificate from five to two. These counts belong to this example and these particular matrix tests. They need not be optimal. A clock with those capabilities has not been built here.

## Generating data without enormous phases

Use a single free direction with $g=1$ everywhere before applying the probe and $W=2^{20}$. There is an unloaded line $|E_0|<1$ since $k(E)L$ changes by more than $\pi$ across that interval, where $`k(E)=k_*\sqrt{1-E/(2P)}`$. At the interface the right solution is proportional to $\sin k(E)(L-r)$. Its angle is $\pi-k(E)(L-b)$ up to an integer number of full turns and an error below $1000/P$ from the factor $`k(E)/k_*`$ on the derivative. Indeed $|E|\le36$ on the branch and $`|k/k_*-1|\le36/P`$. Use the same angle bound as for the [probe](Errors.md).

For $\Delta=E-E_0$ the mean value theorem gives
$$
 |\delta-(L-b)\Delta/\sqrt2|\le40 L\Delta/P+2000/P
$$
since $|k'(E)+1/\sqrt2|\le40/P$. Combining with the probe estimate gives
$$
 |L\Delta/\sqrt2-\pi\rho|\le40L\Delta/P+2000/P+4D.
$$
First bound $L\Delta<16$, then substitute back to obtain a radius $5D$. The script encloses every possible shift at $\rho=i/10$ for $1\le i\le9$ and checks that each fits wholly inside one rounding bin. Here shift precision applies to the difference itself. Absolute energies and the identity of the integer mode are unnecessary.

## Testing rivals without assuming a free interior

Use the measured bins for $x_i=L\Delta_i$ and for $\rho_i$. Convert them to $m_i=\beta\cot\delta_i$ with the general probe estimate. The free interior now drops out. For any candidate
$$
 m(x)=C+\frac{w_0}{x}+\sum_{j=1}^{n-1}\frac{w_j}{x-u_j},
$$
let $G=xm(x)$ and $F(x)=(G(x)-G(x_5))/(x-x_5)$. The starting pole cancels in the subtraction and the unknown offset becomes a constant. Hence
$$
 F(x)=C-\sum_{j=1}^{n-1}\frac{w_j u_j}{(x_5-u_j)(x-u_j)}.
$$
Each term contributes a rank-one outer product to the matrix
$$
 M_{ij}=\frac{F(x_i)-F(x_j)}{x_i-x_j}
$$
for disjoint row and column sets omitting 5. An invertible matrix of size $k$ proves $n\ge k+1$. An additional free linear term in $m$ would cost up to one rank and weaken the conclusion. It is excluded by the [resolvent calculation](README.md) for a finite support response. Arbitrary frequency-dependent controls are outside the test.

For interval midpoint $M_0$ and entrywise radii $B$, compute $R=M_0^{-1}$ exactly and verify the product. When $`\||R|B\|_\infty<1`$, every enclosed matrix is invertible by the geometric series. With 14 decimals, rows 1, 3, 6, 8 and columns 2, 4, 7, 9 the bound is below 0.594. A failed bound gives no conclusion about singularity.

The replay uses rational outward rounding on a $10^{-28}$ mesh. It brackets $\sqrt2$ by squaring and $\pi$ by Machin's formula with alternating arctangent bounds. Sine and cosine use degree 44 Taylor polynomials with remainder $x^{45}/45!$ for positive arguments. Cotangent decreases between the two excluded endpoints. Only display values use floating point.

## Five levels also suffice

The count of **five is exact** in the finite response class at the finer precision. Even with unlimited precision on these same nine shifts, an observer cannot demand six. Keep the starting location fixed and allow its residue to vary. Do not include an extra shift measurement at the return itself.

More generally take $2k+1$ distinct positive settings strictly before the return, $k\ge1$, and a regular infinite coupled spectrum. Use the largest observed energy $h$ as anchor and the [folded measure](README.md) $\mu$ with known top atom $U=1/(h-E_0)>0$. Its support is compact since $h$ is separated from the spectrum. There is no atom at zero. Write $z_i=1/(h-E_i)$ for the other $2k$ readings. Divide the measure by the strictly positive polynomial $Q(x)=\prod_i(z_i-x)$ to obtain $\nu$. Integrating every polynomial of degree at most $2k-1$ against this new measure suffices, since $Q(x)/(z_i-x)$ is such a polynomial.

Retain any mass $`0<s<\nu\{U\}`$ at $U$. Apply $k$-node Gaussian quadrature to $\nu_s=\nu-s\delta_U$. Here is the finite argument. Let $p_{k,s}$ be the monic degree $k$ polynomial orthogonal to every lower degree. Positive definite moment matrices exist by infinite support. Its roots are simple and interior to the convex hull. Otherwise multiplying by the factors for just the interior sign changes would give a polynomial of lower degree whose product with $p_{k,s}$ has constant sign and nonzero integral. Interpolate the remainder after division by $p_{k,s}$ at those roots. Orthogonality kills the quotient term for every input of degree at most $2k-1$. Each quadrature weight is positive by applying this identity to the square of the corresponding interpolation cardinal polynomial.

A quadrature node at zero would mean an infinite physical energy. We can avoid it. Let $p=p_{k,0}$ and $K(x)$ represent evaluation at $U$ on polynomials of degree below $k$ under integration against $\nu$. For sufficiently small $s$ direct substitution gives
$$
 p_{k,s}(x)=p(x)+\frac{s p(U) K(x)}{1-s K(U)} .
$$
Here $p(U)\ne0$. If $p(0)=0$ and $K(0)=0$, orthogonality against $K(x)/x$ gives zero, whereas reproduction applied to $p(x)/x$ gives $p(U)/U\ne0$ for the same integral. Thus at most one small $s$ is excluded. Choose any other.

Restore the saved mass at $U$, multiply every weight by $Q$ at its node, map each node $x$ back to $\lambda=h-1/x$ and divide the restored weight by $x^2$ for the residue in energy. Choose the real constant by matching $m(h)$. This realizes the same sampled values with exactly $k+1$ poles, all outside the gap.

**No smaller exact model works for any such infinite source.** The $2k$ polynomials $Q(x)/(z_i-x)$ span all polynomials of degree below $2k$, by evaluating at the distinct $z_i$. Thus matching all readings forces equality of those moments for the reweighted measures. If a rival had at most $k-1$ nodes besides $U$, take $p_0$ to be the product of factors vanishing at them. The degree of $(U-x)p_0(x)^2$ is at most $2k-1$. Its rival integral is zero. Its true integral is strictly positive by infinite support. This proves the lower bound. The matrix test above makes one instance robust to rounding.

### The rival can carry the same probe

Keep the left scalar differential equation and the rotated trace. Couple it to a finite real vector $y$ by the operator component $A_f y+v_fD'$ with diagonal $A_f$ listing the poles and entries of $v_f$ the positive square roots of the residues. Impose
$$
 B'=C D'+v_f^T y.
$$
The two endpoint terms cancel in Green's identity. Conversely, testing the adjoint against arbitrary $D'$ and $y$ forces this same boundary condition and operator component, after interior and near-wall tests. Hence the extension is self-adjoint. Eliminating $y$ gives the stated $m$. At each pole a nonzero coupling and the simple diagonal entries exclude dark solutions. The right angle increases continuously from zero relative to its starting orientation through the gap because $m$ strictly decreases from positive infinity. It lies in $(0,\pi)$, so matching the sampled cotangents matches the rising branch on the same lift. The first return at $E_0$ depends only on the left turn. No extra structure of the true interior was used.

These are finite replacements for the **rest** of the system, still attached to the continuum probe. They need not be regular intervals or density profiles. Exact agreement on a list of settings says nothing about exact agreement at all intermediate settings.

## Predict a reading before using it

[Forecast code](../../../../papers/signal-2026-12-25/Inside-R130/Probe/predict.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R130/Probe/predict.txt) · [Interval theorem](../Interior/README.md)

For the prediction use settings 1, 2, 3, 5, 6, 7 and 8 in tenths of the first return. From shift 9 take only a lower bound on the gap length. Work in $x=L\Delta$ and center the interior calculation at $x=2$. Every pole is at or below zero or above the lower bound $x_{9,-}$. Thus its folded coordinate is in $[-1/(x_{9,-}-2),1/2]$. Use the seven measured rectangles with shift rounding to 15 places, exact ratios and the full phase allowance.

At a trial $x$ between readings 3 and 5, bound the right response using the rectangle test. Subtract the left response at ratio $0.4$. As the trial energy rises, the right angle increases and the left angle decreases. The left and right phases relative to the baseline are both in $(0,\pi)$ on the trial interval, by the phase estimate and the established gap. Hence right minus left cotangent response is strictly decreasing. Opposite strict signs for every allowed fit bracket the missing shift.

| Quantity | Interval in cell energy units |
|---|---|
| Predicted shift at 40% of the first return | 0.00000018830862830 to 0.00000018831922470 |
| Withheld rounding bin | 0.00000018831392650 to 0.00000018831392750 |

The program first uses a literal table with the fourth entry absent. It then checks the table and withheld value against the generator. The trial bracket is centered on the average of shifts 3 and 5. For this very uniform synthetic interior, simple interpolation is already excellent. The additional result is a guarantee for every admissible interior consistent with the readings. This is a synthetic consistency test using a known example, with no claim of a blinded discovery or of superior point accuracy. The [companion check](../../../../papers/signal-2026-12-25/Inside-R130/Interior/check.txt) reverses the question and bounds the missing knob ratio from its energy.

## The complete count for even samples

The same reasoning gives an exact rule for **every** positive sample count on a regular bright branch with infinitely many coupled modes, a known starting location and free residue and offset. All sampled settings here precede the return. A single reading requires just one pole since the offset is free.

For $2k$ readings including the anchor there are $2k-1$ remaining Cauchy measurements. The same product construction determines moments through degree $2k-2$. Let $q$ be the monic orthogonal polynomial of degree $k-1$ for $(U-x)d\nu$. For $k=1$ put $q=1$. Then the minimum number of finite poles is

```math
 n_{\min}=\begin{cases}
 k & q(0)\ne0,\\
 k+1 & q(0)=0 .
 \end{cases}
```

Indeed at least $k$ nodes are needed since the square of any nonzero polynomial of degree $\le k-1$ has strictly positive integral. At equality one node is $U$. The monic polynomial on the other nodes must be $q$, by testing it against $(U-x)$ times each polynomial of degree at most $k-2$. Conversely divide any degree $\le2k-2$ test polynomial by $(x-U)q(x)$. Orthogonality removes the product and interpolating the remainder at $U$ and the roots of $q$ is exact. Weights are strictly positive by testing squares of cardinal polynomials. This is the endpoint variant of Gaussian quadrature. A forced zero node makes a finite-energy realization with $k$ poles impossible. In that case include one arbitrary further true reading before the return and apply the odd result to the enlarged list. The argument needs just existence of such a reading.

For $k\ge2$ the exceptional case can be diagnosed from the measured moments. The matrix

```math
 J_{ij}=\int x^{i+j+1}(U-x)\,d\nu,\qquad 0\le i,j\le k-2
```

is singular exactly when $q(0)=0$. A null vector gives a polynomial $v$ of degree at most $k-2$ such that $xv$ is orthogonal to all lower degrees through $k-2$ in the weighted measure. Thus $xv$ is proportional to $q$. Conversely use $v=q/x$. The entries of the matrix use moments only through degree $2k-2$. Exact singularity is a mathematical condition. A determinant whose measured interval includes zero does not establish it.

The [four-reading calculation](../../../../papers/signal-2026-12-25/Inside-R130/Probe/even.py) gives two [exact examples](../../../../papers/signal-2026-12-25/Inside-R130/Probe/even.txt) at the level of the positive transform, with $U=1$ and sample coordinates 2, 3, 4 after subtracting the anchor. Differences 67, 42, 31 admit two nodes at $-1/4$ and 1. Differences 102, 63, 46 force the only two-node solution to use 0 and 1. A finite three-pole fit exists, so the second minimum is three. Both start from three positive atoms. No assumption about differentiated or noisy data is used.

# Testing a proposed law with records at positive times

**Bounded Observer R585 · Conditional finite-error estimate**  
[Exact identification](Balance.md) · [Numerical test](measure.py) · [Transcript](measure.txt)

Can two laboratories test the same proposed clock without resolving all its spectral lines? Here is one procedure and an error bound. The hypotheses are stronger than in the exact theorem. In particular, exact stationarity and a promise about the preparation are assumed in the error estimate. The procedure tests a candidate scale. It does not establish those promises.

## 1. Two orders of one observation

Choose a trial inverse temperature $\beta>0$ and measure time in units of $\beta$ with $\hbar=1$. Write $Y=\beta H$, $K=-\log\rho$ with $\rho>0$ and $[Y,K]=0$. For Hermitian Pauli words $A,B$ define

```math
 A(t)=e^{itY}Ae^{-itY},\qquad
 C_{AB}(t)=\tfrac12\mathrm{tr}\,\rho\{B,A(t)\}.
```

To obtain $C_{AB}(t)$, measure $B$ projectively with the two Lüders projectors, then $A$ after time $t$, and average the product of the two signs. The signed change of state at the first step is $(B\rho+\rho B)/2$. A measurement of all the factors of $B$ separately can destroy information within its eigenspaces and need not work. Swap the order on independent samples. Stationarity gives $C_{BA}(t)=C_{AB}(-t)$.

The residual in [Balance, section 3](Balance.md) obeys

```math
 R_\beta(A,B)=\int_0^\infty\frac{C_{AB}(t)-C_{BA}(t)}{\sinh(\pi t)}\,dt
       -\frac i2\mathrm{tr}\,\rho[B,A].
```

Indeed, $`\int_0^\infty\sin(ut)/\sinh(\pi t)\,dt=\tfrac12\tanh(u/2)`$. Expand the denominator's reciprocal as a sum of decaying exponentials and integrate. The resulting sum $\sum_{r\ge0}2u/((2r+1)^2\pi^2+u^2)$ is the logarithmic derivative of the usual product for $\cosh(u/2)$. The exchange is dominated using $|\sin(ut)|\le |ut|$ at zero. Applying this identity to each matrix entry proves the formula, including its sign. Compare [Pottier and Mauger on the fluctuation-dissipation theorem in time](https://arxiv.org/abs/cond-mat/0004068).

For the subtracted term, choose $r=\pm1$ uniformly, apply $e^{-ir\pi B/4}$ to a fresh specimen, then measure $A$ immediately. The average of $r$ times that outcome is $`i\mathrm{tr}\,\rho[B,A]/2`$. Only the second readout in each ordered experiment needs a delay. All protocols presume reproducible independent preparation, a calibrated clock and access to the specified operations.

## 2. How local errors constrain global interactions

For this estimate let both $Y$ and $K$ be sums of terms of order at most $k$. Ignore additive scalar terms. In each sum the sum of operator norms of terms containing any given site is at most $g$. At any site $i$ the union $S_i$ of all terms' supports meeting $i$ in either sum, including $i$ itself, has size at most $s$. We need no positions for the sites.

Test each one-site Pauli $A$ at $i$ against each Pauli word $B$ of weight at most $k$ containing $i$ and anticommuting with $A$. Assume every such residual has absolute value at most $\epsilon$. Define

$$
 L=2^{s/2}e^{sg},\qquad
 N=2\sum_{j=0}^{\min(k,s)-1}\binom{s-1}{j}3^j,\qquad
 D_m=sg(m!L)^{1/m}\quad(m=1,2,\ldots).
$$

**Bound.** For any nonidentity Pauli word $P$, the difference of its coefficients in $Y$ and $K$, in the unnormalized Pauli basis, satisfies

```math
 \left|2^{-n}\mathrm{tr}\,P(Y-K)\right|
 \le \sqrt{N}\,L^2\cosh^2(D_m)\,\epsilon .
```

The estimate is independent of the total number of sites for fixed local bounds. It can still be very large. Taking $m=\max(1,\lceil\log L\rceil)$ gives $`D_m\le e\,sgm`$. If all neighborhoods are known, only their words are needed. Without a neighborhood map one may have to try all the candidate supports. The conclusion is per coefficient, with no bound here on the extensive error of the whole Hamiltonian.

### Local conditioning

Set $B_A=i[Y-K,A]$ and $`X=\mathrm{tr}\,\rho B_A^2`$. Then $`\|B_A\|\le L\sqrt X`$. To see this, decompose $K=I_{S_i}\otimes K_0+V$ with $`\|V\|\le sg`$. For any unit vector on $S_i$, pair it with each eigenvector of $K_0$ in turn. Scalar Jensen applied to the spectral measure of $K$ gives a lower bound $`e^{-sg}\mathrm{tr}\,e^{-K_0}`$ on the summed diagonal elements of $e^{-K}$. The full partition function is at most $`2^{|S_i|} e^{sg}\mathrm{tr}\,e^{-K_0}`$ by eigenvalue ordering. Thus $\rho_{S_i}\ge L^{-2}I$. A directly established better lower eigenvalue bound can replace $L^{-2}$ throughout.

In the Pauli expansion of $B_A$ at most $N$ coefficients can occur. Each word in it anticommutes with $A$. Their squared sum is the normalized trace of $B_A^2$ and is at most $`\|B_A\|^2`$. By linearity and Cauchy-Schwarz,

$$
 |R_\beta(A,B_A)|\le \sqrt N L\epsilon\sqrt X.
$$

### Keeping high frequencies under control

Use the common eigenbasis and $w,u,v$ from [Balance](Balance.md). If $X>0$, give pair $ab$ probability $w_{ab}(u_{ab}-v_{ab})^2/X$. For $Z=Y,K$ the iterated commutator of order $m$ with $B_A$ has norm at most

```math
 \|\mathrm{ad}_Z^m B_A\|\le (2sg)^m m!\|B_A\|.
```

Expand over ordered chains of terms. At step $j+1$ each surviving chain touches at most $(j+1)s$ sites. Only terms meeting that support contribute, with summed norms at most $(j+1)sg$. Each commutator costs at most twice this factor. Squaring and averaging in the state bounds both $\mathbb E |u|^{2m}$ and $\mathbb E |v|^{2m}$ by $(2sg)^{2m}(m!L)^2$. For anti-Hermitian iterates use the adjoint times the iterate. The symmetric pair weights give the same average in either order.

Take $t$ independent and uniform on $[0,1]$. Power means and convexity of the square yield

$$
 \mathbb E[((1-t)u+tv)^2]\le\tfrac12\mathbb E[u^2+v^2]\le4D_m^2.
$$

The function $f(z)=\mathrm{sech}^2(\sqrt z/2)$ is decreasing and convex for $z\ge0$. For $x=\sqrt z/2>0$, $-f'(z)=\mathrm{sech}^2(x)\tanh(x)/(4x)$ decreases, with a continuous limit at zero. Integrating the exact divided difference of $\tanh$ and then applying Jensen gives

```math
 R_\beta(A,B_A)=\tfrac X2\,\mathbb E f(((1-t)u+tv)^2)
 \ge \tfrac X2\mathrm{sech}^2(D_m).
```

For a given $P$ choose $A$ anticommuting with it at a site in its support. The absolute coefficient of $P$ in $Y-K$ is at most $`\|B_A\|/2`$, since multiplication by $A$ maps distinct anticommuting words to distinct words up to phase. Combine the two estimates. If $X=0$ then $B_A=0$ by faithfulness and the conclusion follows directly.

## 3. A finite statistical protocol

Fix $`0<a<b`$ and integrate only over this interval. Let $W=\pi^{-1}\log(\tanh(\pi b/2)/\tanh(\pi a/2))$ be its kernel mass. Split into bins of length at most $\delta$. Draw a bin with probability equal to its own kernel mass divided by $W$, and probe at the midpoint. Sampling a bin anew on each specimen avoids having to estimate every time separately.

Estimate the two ordered products and the signed pulse separately, multiplying the difference of the first two averages by $W$ and subtracting the third. If $F$ pairs are prespecified and each of the three means per pair uses $r$ independent fresh trials, then except with probability at most $\alpha$ all the true absolute residuals are bounded by the largest measured magnitude plus

$$
 \frac{4ga}{\pi}+\frac2\pi\log\coth(\pi b/2)+2g\delta W+
 (2W+1)\sqrt{\frac{\log(6F/\alpha)}{2r}}\cdot 2 .
$$

Indeed $`\|[Y,A]\|\le2g`$, so the numerator is $4g$-Lipschitz, vanishes at zero and never exceeds two in magnitude. These give the two tails and the midpoint error. The last term uses the two-sided Hoeffding bound for signs in $[-1,1]$ and the union bound. One must budget additional systematic errors separately. Selecting a temperature from the same data also needs a uniform bound or a fresh validation sample.

A violation at fixed scale rejects the joint equilibrium hypothesis within the stated instrument assumptions. Small residuals only imply the coefficient estimate given the structural and stationarity promises. The [hidden-correlation example](Five.md) illustrates why assigning a maximum entropy state to incomplete data can be misleading.

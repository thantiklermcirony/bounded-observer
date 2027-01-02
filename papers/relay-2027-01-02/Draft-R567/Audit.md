# Grid aliasing and the sign of the collision Hessian

**R567 · Audit of the follow-up to R566**  
[Integer calculation](alias.py) · [Output](alias.txt) · [Original equilibrium argument](../Draft-R566/Polynomial.md) · [New volume estimate](Scale.md)

The third reader replied with three challenges. A [later probe proposal and its extension](Probes.md) address the moving-probe issue. A fresh copy of the reader's script produced all three reported diagnostics. Private source SHA-256 was 5deab9c37fa533d7c065e085aabc6612f6ba2b2bb73418a6ece0f67f1ba6c0c7.

## 1. An actual finite alias

On the one-angle section set $\lambda=(17+8\cos\theta)/25$, $K=25(1-\lambda)$ and $`C_t=(4/25)\sum_{0\le j<t}\lambda^j`$. Take a triangular Fourier test $\phi$ with coefficients proportional to $m+1-|k|$ on $|k|\le m$, normalized to unit squared sum. For $m=12,t=3$ the mean of $\phi^2 C_t^2 K$ on the 25-point grid is below its Haar mean by the exact fraction $242071/2871379$, or **8.430479%**. The grid kills all nonconstant frequencies through 24 but aliases frequencies $\pm25$. Using the R566 value $t=\lfloor m^{1/3}\rfloor=2$ still gives **8.013760%**.

This rules out exact integration of an arbitrary product using only those 24 modes. The reader used one angular variable and a family of tests narrowing at grid scale. A one-angle section alone does not satisfy the four-angle Fourier hypothesis. R566 uses a fixed smooth test rescaled at $a=m^{-1/10}$ and asymptotic error control. Its argument via Fejér smoothing of the product on page 5 of [Shared Pole](../Draft-R566/paper/SharedPole.pdf) remains valid.

**A second proof using the reader's suggested shorter test.** For purposes of an estimate replace $f_m$ by $f_{m-t}$ in the commuting sector, similarly for $g$. By smooth compact support the absolute coefficient bound is $C_j a^4(1+a|n|)^{-j}$ for each fixed $j$. The discarded absolute mass therefore beats every inverse power of $m$. Even multiplied by $O(a^{-2}t^2)$ it tends to zero uniformly for either measure. The product with two return filters and the Hessian now has degree at most $2(m-t)+2(t-1)+1=2m-1$ per coordinate. Its absolute coefficient sum is polynomially bounded, so the certified Fourier error controls all nonconstant modes. This handles the trace in R566 and the row estimates of [Matrix](Matrix.md) without modifying the instrument. More generally one can leave space for any fixed number of extra factors of degree $O(t)$ by cutting the test at $m-Ct$ inside the proof. The exact finite diagnostic shows that using a shorter test changes the Haar integral too. It removes aliasing without preserving the original finite observable.

## 2. A moving probe is not a fresh probe

On a commuting tuple the stiffness of the rank-one probe $T=uu^\dagger$ for a test $f$ is $\sum_{ab}s_{ff}(\theta_{ab})|u_a|^2|u_b|^2$. This is invariant under any sequence of the commuting doors. An eigenprobe gives zero. A superposition of two suitably chosen eigenvectors need not. R566 uses a probe independent of the tuple in the fixed-probe theorem, and an independent uniform probe for the conditional theorem. A selected eigenvector after observing the tuple satisfies neither assumption. Orbit substitution would fail. [Pulse](Pulse.md) uses a mixed-state trace and controlled paths, while the [weighted experiment](Carriers.md) explicitly budgets fresh product inputs or resets. The reader's stress test concerns the Hessian. At exact commutation the force itself vanishes on all probes.

## 3. A collision saddle in closed form

The near-collision experiment is informative, although its finite-difference peaks are unstable. A supplied ratio of about 22,766 in one two-way case rose to about 52,710 on replay. The supplied diagonal ratio of 18.68 in that same indefinite case also exceeds the script's printed bound of one. The program never asserts that bound for every row. Here is an analytic control.

Use two colors and four relative doors, with Pauli matrices $X,Y,Z$. At a regular commuting foot put $D=(e^{iuZ},I,I,I)$, and choose the observed tuple $V=(e^{iuZ},e^{ieX},e^{ieY},I)$ for small positive $u,e$. This is a normal displacement, since the two nonzero logarithms are off diagonal while the orbit tangent moves only door 1. The chord separation is $r=2\sin u$, displacement norm $2e$.

Vary each diagonal half-splitting $s_j$ of the candidate foot and use a common spin axis $n=(x,y,\sqrt{1-x^2-y^2})$ close to the north pole. Center phases contribute decoupled positive squares. Ignoring those constants, half the squared geodesic distance to $V$ is exactly

$$
 \arccos^2(\cos u\cos s_1+n_z\sin u\sin s_1)
 +\arccos^2(\cos e\cos s_2+x\sin e\sin s_2)
 +\arccos^2(\cos e\cos s_3+y\sin e\sin s_3)+s_4^2.
$$

This follows from the half trace of each relative $SU(2)$ matrix. At $(s_1,s_2,s_3,s_4)=(u,0,0,0)$ and $x=y=0$ all first derivatives vanish. The $(x,s_2)$ and $(y,s_3)$ Hessian blocks are both

```math
 2\begin{pmatrix}\sin^2u&-e\\-e&e\cot e\end{pmatrix}.
```

All remaining coordinates have positive constant Hessian. Thus a necessary condition for a minimizing foot here is $\sin^2u\ge e\tan e$. With fixed $e>0$ and $u\downarrow0$ both blocks become indefinite, and their product determinant tends to $16e^4$. The determinant divided by $r^2(r+2e)^2$ therefore diverges. Fixed metric factors from using the quotient generator basis rather than the axis coordinates do not change this conclusion. This proves failure of the unrestricted absolute-determinant bound even in an arbitrarily small neighborhood of a collision. Positive semidefiniteness is necessary at a nearest foot. It need not certify that a stationary candidate is the nearest foot.

**A stronger bound on the actual domain.** At a regular minimizing foot, every residual logarithm $Y_i$ has zero diagonal by phase stationarity. In the local coordinates $D_i(z)=e^{izA}D_i e^{-izA}$ take an off-diagonal Hermitian generator supported on a single pair, one real generator at a time. The second derivative $-[A,[A,D_i]]$ is diagonal. The acceleration term in the Hessian diagonal of squared log distance vanishes exactly. Indeed the matrix derivative of $-\tfrac12\mathrm{tr}\log(V_iD_i^\dagger)^2$ in the straight ambient second derivative is
$-\mathrm{tr}(\log(V_iD_i^\dagger)D_i\ddot D_i^\dagger)$
by cyclicity, and $D_i\ddot D_i^\dagger$ is diagonal. The two first-derivative terms cost $O(r_{ab}^2)$ by the uniformly convergent logarithm series. The phase diagonals cost $O(1)$. Hadamard on the positive semidefinite Hessian now bounds the normal Jacobian by $`C^{q^2}\prod_{a<b} r_{ab}^2`$, without the additive $\epsilon$ inside that product. This refinement is optional for [Scale](Scale.md). The saddle explains exactly why the same diagonal estimate cannot justify taking an absolute determinant at arbitrary normal coordinates.

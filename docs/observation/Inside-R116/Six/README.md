[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Six/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Six directions determine a shared cone, including its tilt

**R116 · One frozen background in three spatial dimensions**

[From directional data to an action bound](Stability.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R116/Six/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R116/Six/check.txt)

Six suitably chosen spatial covectors suffice to decide whether every polarization of a regular longitudinal system shares one cone. Five can miss a splitting even with perfect spectra. The tilt and the spatial quadratic form come from the same data. The result concerns the principal symbol, with no prescribed metric or propagation speed.

## 1. What to compare

For $n$ real fields take a spatial covector $e\ne0$. At a fixed background set

```math
 K_e=\begin{pmatrix}C_e&B_e^\top\\B_e&A\end{pmatrix}>0,\qquad
 J=\begin{pmatrix}0&I\\I&0\end{pmatrix},\qquad
 M_e=JK_e=\begin{pmatrix}B_e&A\\C_e&B_e^\top\end{pmatrix}.
```

Here $A=A^\top$ is constant, $B_e$ linear in $e$, and $C_e=C_e^\top$ homogeneous quadratic in $e$. For a first-gradient Hamiltonian density $F(\phi,\pi,k)$ these are the Hessian blocks $F_{\pi\pi}, F_{\pi k_i}e_i, F_{k_i k_j}e_i e_j$. The gradient perturbation has components $e_i r$ and momentum perturbation $p$. This uses only the longitudinal variables $(r,p)$. Assume positive energy $K_e>0$ in every direction unless explicitly relaxed below.

The matrix $M_e$ is similar to $K_e^{1/2}J K_e^{1/2}$. Hence its spectrum is complete, with $n$ positive and $n$ negative real eigenvalues $\lambda_j$. Define

```math
 u(e)=\frac{\mathrm{tr}\,M_e}{2n}=\frac{\mathrm{tr}\,B_e}{n},\qquad
 N_e=M_e-u(e)I,\qquad
 g(e)=\frac{\mathrm{tr}\,N_e^2}{2n}
 =\frac1n\mathrm{tr}\!\left[(B_e-u(e)I)^2+A C_e\right].
```

These are a linear form and a quadratic form. If $a,b$ denote the mean positive eigenvalue and mean magnitude of the negative eigenvalues, $u=(a-b)/2$. Averaging squares separately within each sign gives $g\ge(a+b)^2/4$, so $g-u^2\ge ab>0$.

**Test.** On each sampled ray compare all $|\lambda_j-u|$. Equality is equivalent to $N_e^2=g(e)I$ by diagonalizability. It is also equivalent to equal magnitudes *within each sign group separately*, since there are equally many modes of either sign. One can therefore measure those groups first and recover the tilt from their means. This requires signed propagation information, for instance the momentum labels of both traveling sectors. Unlabelled positive frequencies alone need not identify a tilt.

## 2. Why six suffice

Choose six nonzero $e_s$ such that the matrices $e_s e_s^\top$ span the symmetric three-by-three matrices. For instance take a basis and the three pairwise sums. Rescaling a ray makes no difference to equality. These six values determine any quadratic form, and the covectors themselves span the space.

Write $X_e=B_e-u(e)I$. The top row of $N_e^2-g(e)I$ consists of

$$
 D_e=X_e^2+A C_e-g(e)I,\qquad
 T_e=X_e A+A X_e^\top .
$$

These are quadratic and linear respectively. If the six tests pass, $D_e=T_e=0$ for **every** $e$. The bottom left block looks cubic but is already determined. Commuting $N_e$ with its square gives this block as $A^{-1}(D_e X_e-X_eD_e+T_e C_e)$. The bottom right block is $D_e^\top$. Thus $N_e^2=g(e)I$ everywhere.

Eliminating $p=A^{-1}(\lambda I-B_e)r$ from the eigenvalue equations gives the complete field pencil

$$
 Q(\lambda,e)=(\lambda I-B_e^\top)A^{-1}(\lambda I-B_e)-C_e
 = A^{-1}\big[(\lambda-u(e))^2-g(e)\big].
$$

The last equality uses $X_e^\top A^{-1}=-A^{-1}X_e$ and $D_e=0$. This is the full matrix factorization, stronger than a determinant identity. Completing the square displays a Lorentzian form since $g>0$ off zero. Both roots have multiplicity $n$. In this convention $\lambda$ is the eigenvalue of $M_e$. A Fourier convention reversing the time covector reverses the reported drift.

Even if positivity was initially known only on the six rays, the same algebra gives the factorization. The Schur complement of $A$ is then $(g-u^2)A^{-1}$. Checking that $g-u^2$ is positive definite is necessary and sufficient for positivity everywhere. Merely checking six positive values of this quadratic is insufficient.

## 3. Why fewer can fail

For $n\ge2$, a set of rays whose outer products fail to span admits a nonzero quadratic $h(e)$ vanishing on every sampled ray. Pick any positive definite quadratic $q$, linear tilt $u$ and sufficiently small nonzero $\zeta$ such that $`|\zeta h|<q`$ off zero. Set

$$
 A=I,\qquad B_e=u(e)I,\qquad
 C_e=(q(e)+u(e)^2)I+\zeta h(e)\mathrm{diag}(1,-1,0,\ldots).
$$

This is a positive system by the Schur complement and is realized by a quadratic Hamiltonian with those Hessian blocks. It agrees even as a matrix with the unsplit $\zeta=0$ model on every sample. Elsewhere two centered squared speeds differ by $2|\zeta h|$. The same construction defeats adaptive choices of five rays by first following the unsplit answers. This is a worst-case count for unrestricted coefficients at a point. With one scalar, a common polarization cone is automatic.

## 4. Finite errors

Fix coordinate units and use the corresponding ordinary vector and operator norms for conditioning. This choice sets a numerical error scale. It supplies no metric for the cone. Normalize the samples and evaluation covector to coordinate length one. Write

$$
 ee^\top=\sum_s L_s(e)e_s e_s^\top,\qquad
 \sum_s |L_s(e)|\le\Lambda .
$$

A computable bound is the sum of operator norms of the six symmetric matrices representing the interpolation quadratics $L_s$. For the coordinate axes and normalized pairwise sums, take $\Lambda=5$. Indeed the pair coefficients are $2e_i e_j$ and the axis coefficients $e_i^2-\sum_{j\ne i}e_i e_j$, where here $e_i$ denotes a coordinate. Use $`\sum_{i<j}|e_i e_j|\le1`$.

Suppose $\alpha I\le K_{e_s}\le\beta I$ on the six samples with $\alpha>0$. Set $\kappa=\beta/\alpha$. Let $\epsilon$ bound the spread, maximum minus minimum, of **squared** centered eigenvalues on each sample. A bound $\delta$ on the spread of the absolute centered eigenvalues gives $\epsilon=4\beta\delta$, since $|\lambda|,|u|\le\beta$. For a spread $\delta_0$ within each sign group, take $\delta=2\delta_0$ by comparison with the two group means.

For every unit $e$ and every eigenvalue, provided $K_e>0$, we have

```math
 \boxed{\left|(\lambda-u(e))^2-g(e)\right|\le E,\qquad
 E=\rho\sqrt{1+\Lambda\kappa},\qquad
 \rho=\Lambda\sqrt{\kappa}\,\epsilon.}
```

If $\alpha I\le K_e\le\beta I$ is known uniformly, the factor $\sqrt{1+\Lambda\kappa}$ improves to $\sqrt{1+\kappa}$.

**Proof.** On a sample the mean $g$ lies between the extreme squared values. The similarity to a symmetric matrix costs at most $\sqrt\kappa$, giving $`\|N^2-gI\|\le\sqrt\kappa\,\epsilon`$. Contracting the interpolation identity with $e$ gives $e=\sum_s L_s(e)(e_s^\top e)e_s$. Hence

```math
 [D_e,T_e]=\sum_s L_s(e)[D_{e_s},T_{e_s}]
 \mathrm{diag}(I,(e_s^\top e)I),\qquad
 \|[D_e,T_e]\|\le\rho ,
```

where brackets denote horizontal concatenation. For a real eigenvector $(r,p)$, multiply the first block equation by $p^\top$ and the second by $r^\top$. Cancellation gives $p^\top A p=r^\top C_e r$. Therefore $r\ne0$ and $`\|p\|^2\le\Lambda\kappa\|r\|^2`$ by quadratic interpolation of $C_e$. Uniform conditioning removes $\Lambda$ here. Apply the top row of $N^2-gI$ to this eigenvector and divide by $`\|r\|`$.

The distance of $|\lambda-u|$ from $\sqrt g$ is at most $E/\sqrt g$. If $`E<g-u^2`$, the centered eigenvalue has the same sign as $\lambda$, so this also bounds the error of the assigned traveling branch. Under uniform conditioning $|\lambda|\ge\alpha$ since $`\|M_e^{-1}\|\le1/\alpha`$. Then $g-u^2\ge\alpha^2$.

**Optional positivity check from the six samples.** Without assuming positivity elsewhere, let $S_e=C_e-B_e^\top A^{-1}B_e$. Direct multiplication gives

$$
 A S_e=(g-u^2)I+D_e-T_e A^{-1}B_e .
$$

The final two terms together have norm at most $\rho\sqrt{1+(\Lambda\kappa)^2}$ by the row bound and linear interpolation of $B_e$. Since $A S_e$ is similar to the symmetric $A^{1/2} S_e A^{1/2}$, a sufficient condition for positive energy everywhere is that the least coordinate eigenvalue of the quadratic $g-u^2$ exceed this error bound.

**Measurement uncertainty.** These bounds concern the true spectrum. If each signed eigenvalue is located to within $\eta$ on each sample, the sample mean error is at most $\eta$ and the absolute centered spread error at most $4\eta$. Inflate the observed spread accordingly. Linear interpolation as above bounds tilt error by $\Lambda\eta$ everywhere. Quadratic interpolation bounds the error in $g$ by $`\Lambda\,2\eta(4\beta+2\eta)`$, since a centered value changes by at most $2\eta$. Use lower confidence bounds for positivity margins and propagate calibration errors in the conditioning constants. Frequency precision alone does not establish the energy bounds.

These results concern six spatial rays at **one background**. They do not replace an open set of background tests, remove the assumption of first-gradient dynamics, or enforce the experimental ability to access all modes.

## Reproduction

Run **python -B check.py** with Python 3.12 and NumPy 2.3.5. The script checks a tilted example with exact fractions, a five-ray failure, and randomized perturbed symbols by direct diagonalization. The finite calculations illustrate the argument and do not formalize it.

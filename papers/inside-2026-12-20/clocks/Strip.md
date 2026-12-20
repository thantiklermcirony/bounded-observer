# A 320-site test of the Gaussian strip

**20 December 2026 · Independent numerical calculation · Entropies in nats**

For the stationary split described below, the response is **0.969791 times the response at a sharp cut** and **0.894566 times the direct linear reading**. These two comparisons use the same state. They differ because the two denominators differ. A nearly flat direction in the optimization makes the question of minimality important.

| Quantity | Weighted first change |
| --- | ---: |
| Direct linear reading on the right | −0.013250488345 |
| Entropy at the sharp central cut | −0.012222670766 |
| Entropy at the stationary split | −0.011853438966 |

The direct reading divided by the sharp response is 1.084091. The ratios use sums of the changes, with the division performed last. The table describes a finite lattice and a 12-node rule. It does not estimate a wall-free or continuum limit.

## 1. Model and clock

For sites $j=1,\ldots,320$ use coordinates $y_j=j-160.5$, zero displacement beyond either end, unit oscillator mass and unit springs. The stiffness $A$ has diagonal $2+m^2$ and off-diagonal neighbours $-1$. Perturb it by $\epsilon B$ with $B_{jj}=\exp[-((y_j-20)/4)^2]$, all other entries zero. The initial state is the ground state. Different masses label separate rows. No mixing between masses is allowed.

With $\hbar=1$ the covariances are $X=A^{-1/2}/2$ and $P=A^{1/2}/2$. The mixed covariance vanishes. See [Eisler, Di Giulio, Tonni and Peschel (2020), section 2.1](https://arxiv.org/pdf/2007.01804#page=4) for the harmonic chain and Gaussian entropy conventions. Here the finite Dirichlet sine basis has entries $V_{j\ell}=\sqrt{2/321}\sin(\pi j\ell/321)$ and frequencies $w_\ell=\sqrt{m^2+4\sin^2(\pi\ell/642)}$. Differentiating the square of the root gives

```math
R_{ab}=\frac{(V^TBV)_{ab}}{w_a+w_b},\qquad
\dot P=VRV^T/2,\qquad
\dot X=-Vw^{-1}Rw^{-1}V^T/2
```

with $w$ diagonal. The direct reading is the change of the expectation of a fixed observable,

$$
\pi\sum_{j=161}^{320}y_j(\dot P_{jj}+m^2\dot X_{jj})
+\pi\sum_{j=161}^{319}(j-160)(\dot X_{jj}+\dot X_{j+1,j+1}-2\dot X_{j,j+1}).
$$

This convention omits the final wall link in the reading while keeping it in the state preparation. Apply 12-point Gauss–Legendre integration on $z\in[0,1]$ to $`m\,dm`$ with $m=z^2/4$. For a node of weight $w_z$ on that interval the weight is $w_z mz/2$.

## 2. Varying the eight-site strip

Keep the first 156 sites and $k$ canonical pairs from sites 157–164. The remaining degrees of freedom go to the other side. The main calculation has $k=4$. In a real chart without position–momentum mixing the retained position and momentum rows are

$$
T=(I,U),\qquad Q=(I-ZU^T,Z),\qquad TQ^T=I,
$$

where $U,Z$ are $k$ by $8-k$. The sharp reference has $U=Z=0$. The complementary momentum rows $(-U^T,I)$ complete $Q$ to an invertible matrix $M$. The full position map is $M^{-T}$ on the strip. Both transformations act as the identity elsewhere.

The search uses purity to avoid taking the difference between a nearly pure symplectic eigenvalue and $1/2$. Split the transformed momentum covariance $MPM^T$ into diagonal blocks $LL^T$ and $RR^T$ with off-diagonal block $C$. Find the singular values $s_i$ of $L^{-1}CR^{-T}$. Since the full transformed position covariance is one quarter of the inverse momentum covariance, the Schur complement gives the retained symplectic eigenvalues $1/(2\sqrt{1-s_i^2})$ with extra pure modes if needed. For $d_i=\sqrt{1-s_i^2}$ compute occupations and entropy by

$$
n_i=\frac{s_i^2}{2d_i(1+d_i)},\qquad
S=\sum_i\left[\log(1+n_i)+n_i\log(1+1/n_i)\right].
$$

The summands vanish at $s_i=0$. The analytic derivative with respect to $s_i$ is $s_i\log(1+1/n_i)/(2d_i^3)$. The program differentiates the covariance blocks as well as the cross block. An independent check diagonalizes the projected covariance product using a Cholesky factor of the projected $X$. Only this second route uses a tangent continuation at squared symplectic eigenvalue $1/4+10^{-13}$. Both routes agree within $10^{-7}$ in each tested entropy response.

At zero perturbation, choose complementary position rows $(V_0,I)$ with $V_0=J U J$, where $J$ reverses four coordinates. This gives $Z^T=-V_0(I-UV_0)^{-1}$. The search starts at zero, minimizes in the 16 reflected parameters by BFGS and solves the stationarity equations nearby. **The reflection restriction selects a candidate.** The gradient check then frees all 32 parameters. The largest absolute component across all 12 modes was below $1.5\times10^{-14}$. This is a numerical residual in chart coordinates.

## 3. Trying to dislodge the candidate

At the sixth node, $m=0.0478260368490$, we tested three alternatives.

| Test | Result |
| --- | --- |
| Reoptimize all 32 parameters at both signs of the perturbation | Central slopes −1.55940402 and −1.55940265 at steps $2\times10^{-5}$ and $10^{-5}$. Holding the centre fixed gives −1.55940214. |
| Change the number of retained pairs | The $k=3$ and $k=5$ searches both give 0.13877883945. The reflected $k=4$ candidate gives 0.13877883707. The advantage is only about $2.38\times10^{-9}$ nats. |
| Difference the full gradient in every direction | The symmetrized Hessian at step $2\times10^{-7}$ ranges from about $4.4\times10^{-9}$ to 23.91. Halving the step from $4\times10^{-7}$ changed the matrix by about $6.3\times10^{-5}$ in operator norm. |

The apparent smallest curvature is below the discrepancy between the two matrices. A separate directional difference along the softest estimated eigenvector gives $4.80$, $4.56$ and $4.50$ in units of $10^{-9}$ at steps $2\times10^{-5},10^{-5},5\times10^{-6}$. The local slope comparison is encouraging, but the signs of all curvatures are not certified. The searches use local starts and provide no lower bound over other charts, asymmetric optima, other mode allocations or arbitrary purifications. Agreement of nearby slopes cannot rule out another minimizing branch.

## 4. What the split connects

The retained position projector on the strip is $\Pi=Q^TT$, with $\Pi^2=\Pi$. Its corner entries are $\Pi_{8,1}=Z_{1,4}$ and $`\Pi_{1,8}=(U-UZ^TU)_{1,4}`$. They have opposite signs and equal magnitudes for the reflected candidates. Thus their maximum absolute value is nonzero at every sampled mass. This identifies a dependence between the two ends of this specific strip. It gives no universal implementation time without specifying allowed gates and outputs.

| Node | $m$ | Signed $Z_{1,4}$ |
| ---: | ---: | ---: |
| 1 | 0.0000213 | 0.082258042828 |
| 2 | 0.0005746 | 0.082256246783 |
| 3 | 0.0033090 | 0.082199072623 |
| 4 | 0.0106442 | 0.081694275051 |
| 5 | 0.0249773 | 0.079668390947 |
| 6 | 0.0478260 | 0.074800836656 |
| 7 | 0.0791344 | 0.066675534545 |
| 8 | 0.1169352 | 0.056492016147 |
| 9 | 0.1574736 | 0.046315644743 |
| 10 | 0.1957847 | 0.037867618955 |
| 11 | 0.2266039 | 0.031973833895 |
| 12 | 0.2454114 | 0.028764468458 |

The extra digits identify the saved numerical frames for reuse. They do not quantify uncertainty in an optimum. Use the unrounded masses, coefficients and weights in [strip.json](strip.json).

## Reproduction

Run `python -B strip.py` with NumPy and SciPy installed. The [program](strip.py) uses one BLAS thread and no external input. It recomputes the search and compares the results to the saved record with numerical tolerances. The recorded run used NumPy 2.3.5 and SciPy 1.17.0. The optional `--record` flag replaces the local record. Optimizer stopping points can vary between platforms. The Hessian checks use broad tolerances on the soft direction for that reason.

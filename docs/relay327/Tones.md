[R331](README.md) · [R327–R333](../../papers/relay-2026-12-28c/README.md) · [Archived source](../../papers/relay-2026-12-28c/Inside-R331/Tones.md) · [Rebuild these reading pages](build.py)

# What someone inside could measure

[Overview](README.md) · [Derivation](Winding.md) · [Small checks](../../papers/relay-2026-12-28c/Inside-R331/tones.txt) · [Thirty webs](../../papers/relay-2026-12-28c/Inside-R331/survey.txt)

## The entire instrument can have finite dimension

For the unit case let $Q=[\sqrt a B,\sqrt b D]$ with the two blocks sharing the edge rows. Set

```math
\mathcal H=\begin{pmatrix}0&Q^t\\Q&0\end{pmatrix}.
```

This is a single Hermitian matrix on vertices, faces and edges. Its square on the vertex and face sector is block diagonal since $B^tD=0$. Its positive eigenvalues give the nonzero frequencies of the two wave equations together, with multiplicity. For a torus $E=V+F$. The matrix has four zero modes, two site constants and two harmonic edge modes. The weighted case uses $C^{1/2}B$ and $C^{-1/2}D$ with inverse square-root mass factors on the right.

Every $a,b>0$ gives a finite unitary dynamics, hence positive squared-norm round trips. Already on the regular triangular torus, $b/a=1$ and $b/a=6$ are allowed by that criterion. Only the second has common acoustic speed. Sharing edge degrees of freedom and having one Hermitian generator do not force the relative speed.

## Read the untwisted finite room

Assume both graphs have no self-loops, unit bond weights before the two overall multipliers and unit site masses. The two fields must be identifiable. An ideal observer who can prepare and compare returns at each site learns the two traces of the cosine propagators by summing those returns. Indeed the even powers of $\mathcal H$ on each site sector are powers of its scaled Laplacian. Complete traces as functions of time determine each frequency and multiplicity by linear independence of distinct exponentials. This assumes phase-sensitive returns and a common clock. There is no guarantee that one accessible site sees every mode.

List all positive squared frequencies $x_i,y_j$ on the original and dual sites. Count $E$ from the edges, or from the two lists since each omits one zero and $E=V+F$. Compute

$$
s_P=\frac{\sum_i x_i}{2E},\qquad s_D=\frac{\sum_j y_j}{2E},\qquad
K=\frac{\prod_j(y_j/s_D)}{\prod_i(x_i/s_P)}.
$$

The trace of each unscaled Laplacian is $2E$, so $s_P=a,s_D=b$. The product of nonzero eigenvalues of an ordinary connected Laplacian is its number of sites times its tree count. This follows by taking the coefficient of the linear term of the characteristic determinant at zero, a sum of equal principal cofactors. Thus $K=F\tau(D)/(V\tau(P))=k$. The observer obtains the physical squared-speed ratio in the model as **$K s_P/s_D$**. No actual infinitesimal twist, ruler or comparison with another universe is needed to infer that consequence of the specified dynamics.

The separate spring and inertia scales are not identifiable if they can change together. The formula for $K$ uses unit site and bond conventions and cannot be applied blindly to weighted webs. For arbitrary positive weights one could instead estimate the two small-twist forms using three common directions $(1,0),(0,1),(1,1)$ and extrapolation, given that control. Three quadratic readings determine three entries of a symmetric two by two matrix. Arbitrary local redefinitions of the two fields' directions invalidate the comparison.

### Finite accuracy

If each measured squared frequency including every multiplicity is accurate to a factor between $e^{-\epsilon}$ and $e^\epsilon$, each sum has the same bound. With fixed counts the error in $\log(Ks_P/s_D)$ is at most $[2(V+F-2)+2]\epsilon$. This conservative bound follows by adding absolute log errors. With 1,600 original sites it allows a log error of 0.009598 for $\epsilon=10^{-6}$. Missing a mode is outside the bound. Estimating long-time spectra from brief noisy records can be much harder than the algebra suggests. A test for a prescribed mismatch requires the entire error interval to exclude equality. No observation on physical matter has been made here.

### First tones are a different measurement

On a regular triangular torus put $s=|1+e^{ix}+e^{i(x+y)}|$. The original eigenvalue is $9-s^2$ from the six neighbors. The honeycomb dual has two sites per translational cell and off-diagonal modulus $s$, hence eigenvalues $3\pm s$. The ratio of the original to the lower dual branch is $3+s$ away from zero. It tends to six and is smaller at every nontrivial phase. This is an explicit finite-wavelength failure even in a case with exact agreement of acoustic slopes after calibration.

For 30 disordered examples the accompanying [survey](../../papers/relay-2026-12-28c/Inside-R331/survey.py) uses 1,600 uniform random positions on a square with periodic images, triangulates, and retains connectivity and winding labels. The Euclidean distribution is a model input for this survey only. The calculation repeats an exploratory choice of seeds 0 through 29 and sample size. It is not independent validation. The two harmonic costs and weighted tree sums were evaluated separately on each example.

| Quantity | Observed value |
|---|---:|
| Mean exact-limit coefficient from the graphs, floating point | 7.140990 |
| Sample SD | 0.035685 |
| Range | 7.058983 to 7.199567 |
| Ratio of mean first four positive squared frequencies | 7.114950 |
| Same estimator with the earlier diagonal shift of $10^{-6}$ | 7.114004 |
| Mean absolute relative discrepancy, per web without shift | 0.3633% |

The difference of the first and fourth rows includes different averaging as well as finite wavelength. The last row compares the quantities on each individual web. A factor of 7.11 was a useful estimate for that experiment.

## A failure no list of tones can catch

On a square-period triangular grid with edges in directions $(1,0),(0,1),(1,1)$, give the original bonds respective conductances $3,1,1$. The affine windings are harmonic by opposite pairs. Their energy matrix is

```math
G=\begin{pmatrix}4&1\\1&2\end{pmatrix},\qquad \det G=7.
```

With unit masses and reciprocal dual conductances the right multiplier is fourteen. Now interchange the first two conductance directions **only on the dual**. Swapping the coordinates is a permutation of that periodic graph, so every untwisted eigenvalue and multiplicity stays fixed in each field. The dual's new energy matrix is

```math
\widetilde G_*=\frac17\begin{pmatrix}2&1\\1&4\end{pmatrix}.
```

The two directional squared-speed ratios after the very same multiplier are now 2 and 1/2. Relative to the unchanged original field this is a physically different assignment of the dual bonds. This example goes outside the reciprocal-pair hypothesis. It demonstrates why one needs a test of how the fields are attached to common directions. Separate frequency catalogues cannot establish that fact. [Calculation](../../papers/relay-2026-12-28c/Inside-R331/tones.py)

## A second freedom in the observer law

Likewise two alternatives with the same finite internal generator $A$ admit

$$
I\otimes A+(g X+c|1\rangle\langle 1|)\otimes I,
$$

where $X$ exchanges the alternatives and $g>0$. Diagonalizing the two by two block gives a maximum transfer probability $4g^2/(4g^2+c^2)$ from the first label. It is one at $c=0$ and one half at $c=2g$. A common scalar offset on both labels has no effect. Finite size and positivity alone allow both values of the **relative** price. This is a counterexample to inferring zero price from those hypotheses. A separate dynamical law for which energies a change of geometry carries remains to be tested.

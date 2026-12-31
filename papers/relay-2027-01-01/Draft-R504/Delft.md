# What two measurement settings reveal about the third

**R504 · Retrospective analysis of published aggregate observations**

[Study guide](README.md) · [Source archive](https://data.4tu.nl/articles/_/13600589/3) · [Original experiment](https://doi.org/10.1126/science.abg1919) · [Exact intervals](cycle.txt) · [Uncertainty check](delft.txt)

If two observers keep the entire distribution of their replies, how much more can they infer than if they save only the correlation? We can answer this for a public experiment. The three axes were measured separately on repeated preparations. We compute an interval for the third axis using the other two settings, then compare it with the published third-axis estimate.

![The complete local tables constrain the direct links more tightly than the swapped links](Delft.svg)

## The finding

We use the two directly connected links AB and BC in the Delft three-node experiment and the outer AC pair delivered by entanglement swapping. Each direct link has two heralding outcomes. The four AC groups correspond to different outcomes at the intermediate node. The pooled AC result reuses their events.

- On the four direct groups, the full tables reduce the permitted interval width by **19.8%, 27.5%, 30.5% and 31.6%** relative to retaining just the two product means. The means already determine the sign in each group.
- For the four AC subgroups the reduction ranges from **0.61% to 1.69%**. The pooled estimate gives **0.40%**. The sign is unresolved for the pooled group and three of the four subgroups. The remaining subgroup barely excludes zero at the point estimates and loses that conclusion in the uncertainty check.
- Every measured third-axis point estimate lands inside its computed interval. These nine comparisons include an aggregate and its components. They are neither nine independent confirmations nor evidence that the framework is uniquely correct.

For AB with the first heralding outcome, the two means allow $[-0.849263,-0.561819]$. Using the full replies tightens this to $[-0.820801,-0.590281]$. The separate estimate is $-0.717004$. For pooled AC, the complete tables still allow $[-0.119894,0.975890]$, including both signs. The estimate is $0.325902$.

The bars measure **logical uncertainty at fixed input tables** under a two-qubit model. Sampling and apparatus uncertainty are additional. This was an exploratory reanalysis. The data and paper had been inspected before the comparison was designed. There was no preregistration or blinding.

## Why the test applies

Use the conventional Pauli matrices with calibrated local axes. Put $x=\langle XX\rangle$, $z=\langle ZZ\rangle$, $y=\langle YY\rangle$. Juxtaposition of axis labels here means the product of one local reading on each side. The joint signs $X\otimes X$ and $Z\otimes Z$ commute and their product is $W=(XZ)\otimes(XZ)=-Y\otimes Y$. Thus $t=\langle W\rangle=-y$. Nonnegative Bell populations give the exact interval from just the means
$$
-1+|x+z|\le t\le 1-|x-z|.
$$
The Bell-diagonal mixture with the indicated means attains every value. This is the earlier R503 sign calculation. It does not assume jointly assigned values for incompatible single-site readings.

The same test applies to ordinary complex two-qubit states. All the observables used to define these probabilities, including $Y\otimes Y$, have real matrix entries. Given a positive Hermitian density matrix, averaging it with its entrywise conjugate leaves every one of these expectations unchanged and gives a positive real symmetric density. Consequently restricting to real matrices costs nothing for **this** calculation. The data cannot resolve real versus complex foundations.

## Exact improvement from retaining the whole table

Each of the two four-outcome tables gives the two local means in addition to the product mean. Denote them $x_A,x_B$ and $z_A,z_B$, with labels referring to the two ends of the link being evaluated. Use the ordered Bell basis
$$
\Phi^+,\ \Psi^+,\ \Psi^-,\ \Phi^- ,
\qquad \Phi^\pm=(|00\rangle\pm|11\rangle)/\sqrt2,\quad
\Psi^\pm=(|01\rangle\pm|10\rangle)/\sqrt2 .
$$
For a proposed $t$, the diagonal entries $a,b,c,d$ are $(1+ix+jz+ijt)/4$ in that order with $(i,j)=(+,+),(+,-),(-,-),(-,+)$. Acting with the individual Pauli operators in this basis fixes four off-diagonal entries. The real symmetric matrix takes the form

```math
\begin{pmatrix}
 a&e&u&h\\
 e&b&f&v\\
 u&f&c&g\\
 h&v&g&d
\end{pmatrix},
\qquad
(e,f,g,h)=\tfrac14(x_A+x_B,\ z_A-z_B,\ x_B-x_A,\ z_A+z_B).
```

Only the two opposite entries $u,v$ remain. Conversely these specified entries reproduce both tables, since normalization and the three means determine each binary joint distribution.

**Criterion.** Require nonnegative diagonal terms. For each of $(q,L,R)=(b,e,f),(d,h,g)$ require $aq\ge L^2$ and $cq\ge R^2$. If $q>0$ form the interval
$$
I(q,L,R)=\left[\frac{LR-\sqrt{(aq-L^2)(cq-R^2)}}{q},
\frac{LR+\sqrt{(aq-L^2)(cq-R^2)}}{q}\right].
$$
If $q=0$ both adjacent entries must vanish and the interval is $[-\sqrt{ac},\sqrt{ac}]$. A candidate $t$ is possible **if and only if the two intervals intersect**.

**Proof.** Regard the matrix as inner products of four vectors. Project the first and third onto the second. Their residual squared lengths are $a-L^2/q$ and $c-R^2/q$. Cauchy–Schwarz on their residual inner product gives exactly the first interval for $u$. Every value in it makes this triple a Gram matrix, including zero residual lengths. Repeat through the fourth vector. Two such triples with the same $u$ share the entire Gram matrix of the first and third vectors. Identify their common span by the isometry matching these vectors and put their extra components in perpendicular directions. This works also for a singular common span. Their remaining inner product supplies $v$. The resulting matrix is positive of trace one. This is an elementary application of [positive matrix completion](https://www.sciencedirect.com/science/article/pii/002437959290304S).

**Why the endpoints are certified.** The feasible $t$ values form a compact interval when nonempty, since they are a linear projection of the compact convex set of compatible density matrices. [cycle.py](cycle.py) searches for an interior point, then brackets both boundaries by rational bisection using the squared interval test. No $Y$ row enters this search. Each bracket is narrower than $10^{-12}$ for the normalized input decimals. As a separate numerical check, eighteen reconstructed endpoint states reproduce both complete tables. A grid alone can miss singleton solutions and the code raises an error if it finds no seed.

[The second calculation](endpoints.py) removes the need for a seed. Put
$$
U=d^2(ab-e^2)(cb-f^2),\quad V=b^2(ad-h^2)(cd-g^2),\quad
L=(def-bhg)^2-U-V .
$$
Subject to the diagonal and edge conditions, overlap is equivalent to $L\le0$ or $L^2-4UV\le0$. If a connecting diagonal vanishes, the remaining valid interval already lies within the full range for $u$, so these inequalities are still sufficient. Isolate the real roots of the nonconstant boundary polynomials on $[-1,1]$ by rational Sturm subdivision. Evaluate every constraint's sign at an isolated root using its own root count and the sign at an interval endpoint. Feasible endpoints have to be among these roots or the two endpoints of the search domain. [Both methods agree](endpoints.txt). A regression covers two tables with the sole feasible value zero, missed by the first seed grid.

## A different question about an inaccessible memory

From just the three product means we can also bound how well a third system could guess the first laboratory's local $Z$ outcome. Let $p_{ij}=(1+ix+jz+ijt)/4$. The sharp maximum success, optimizing over states and outside systems compatible with these three means alone, is
$$
P_{\rm mem}^{\max}=\tfrac12+\sum_{j=\pm1}\sqrt{p_{+j}p_{-j}}.
$$
To prove it purify the state, expand on the four Bell vectors and denote the corresponding outside vectors by $e_{ij}$ of squared length $p_{ij}$. The first local $Z$ exchanges the two $i$ labels at fixed $j$. The difference of the two subnormalized states available to the outside system is therefore the sum of the cross terms $|e_{+j}\rangle\langle e_{-j}|$ and their transposes or adjoints. Its trace norm is at most twice the displayed sum. The optimal decision measures the sign of that difference, giving the claimed bound. Orthogonal outside vectors attain it. Keeping the full tables can only lower this ceiling. No external memory was measured. The final column of [delft.txt](delft.txt) is a model bound at the point estimates.

## Readout uncertainty and checks

We used the authors' published outcome probabilities and event totals, without rounding probabilities back into supposed raw counts. Their [paper, figures 2E and 5](https://arxiv.org/pdf/2102.04471#page=3) and notebooks give the readout calibration model. The original notebooks were read as documentation. No original notebook code was executed. Reconstructed Bell fidelities for the direct groups are 0.81971, 0.81149, 0.80831 and 0.81132. For the AC 00 subgroup and pooled AC we get 0.58677 and 0.55065. These match the article at its displayed precision.

[Our uncertainty calculation](delft.py) evaluates moments under the notebooks' resampling model. For each end take the readout matrix with columns $(F_0,1-F_0)$ and $(1-F_1,F_1)$. Vary the four fidelities independently as Gaussians clipped to $[0,1]$, with their published centers and deviations. Let $M$ be the product response matrix applied to the published four-probability vector, $N$ the number of events and $v^\mathsf T=(1,-1,-1,1)$ times the inverse nominal product response. Under multinomial sampling the corrected correlation's conditional mean and second moment are
$$
v^\mathsf T M,\qquad
\frac{\sum_i v_i^2 M_i}{N}+(1-1/N)(v^\mathsf T M)^2.
$$
These are at most quadratic in each calibration parameter separately. Compute the first two moments of each clipped Gaussian by integration. Evaluate the polynomials by averaging over all sixteen combinations of each parameter's new mean plus or minus its new standard deviation. This two-node moment rule integrates the required degrees exactly up to floating-point roundoff. Its nodes serve as an algebraic quadrature, not additional probability estimates. The fidelity standard deviations in the log combine axis errors in quadrature under an uncorrelated-axis convention.

For the two-mean sign test we subtract three modeled standard deviations from each absolute input mean before applying the threshold $|x|+|z|>1$. All four direct groups retain a margin greater than 0.48. No swapped group retains a positive margin. This is a sensitivity check under the study's noise model. It gives no simultaneous confidence level or adjustment for drift, postselection or choice of study. The exact arithmetic concerns the central tables only. We do not attribute the difference in interval widths to a single mechanism.

## Reproduction and licence

Data adapted from Matteo Pompili, Sophie Hermans, Simon Baier, Hans Beukers, Peter Humphreys, Raymond Schouten et al. (2021), *Data and software supporting “Realization of a multinode quantum network of remote solid-state qubits”*, [4TU.ResearchData, version 3](https://doi.org/10.4121/13600589.v3), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This attribution applies to [delft.csv](delft.csv), [settings.csv](settings.csv), the plot and derived numbers. Changes include extracting and relabelling rows, removing metadata, normalizing tiny decimal sum errors and computing new intervals and uncertainty summaries. Authors of the dataset have not endorsed this analysis.

The [extractor](extract.py) compares both supplied extracts directly with the source ZIP using its pinned SHA-256. Run it with the path to the original version 3 ZIP from [the repository](https://data.4tu.nl/articles/_/13600589/3). The included extracts suffice for offline reproduction. AB0 and BC0 denote the plus preparations. AB1 and BC1 denote the minus preparations. AC suffixes are the intermediate measurement results. All 27 rows and six settings were compared with the archive in this run.

**Scope.** The experiment measured correlations in a physical quantum network. It did not implement R504's reversible copier audit, timed preservation protocol, optimal decision strategy or memory test. The compatibility region follows from standard quantum theory. Its use here quantifies the information lost in compressing the observers' records.

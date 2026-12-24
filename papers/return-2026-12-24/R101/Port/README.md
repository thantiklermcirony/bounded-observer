# How much can cross one boundary?

[R101](../README.md) · [Two boundaries](../Choice/README.md) · [Lean](Port.lean) · [Log](Lean-log.txt) · [Calculations](check.py) · [Results](results.txt)

## A test before drawing distances

Order a sequence of distinguishable records. For a division into an earlier and a later side let $T$ be the block of a Hermitian generator connecting them. Prepare a vector $u$ on one side and read an amplitude against $v$ on the other. The first-order response is proportional to $v^\dagger T u$. Its rank counts independent complex amplitudes transmitted at this order. An intensity-only detector might not resolve that rank. We assume coherent preparation and interference comparisons.

The [original law](../../R96/Origin/README.md) supplies a matrix representation for each admitted finite experiment. It does not impose this order, rank, homogeneous generator, or physical identification of the label below. The unbounded ordered ladder here is an ideal continuation of finite tests. A single finite return matrix cannot represent its entire infinite basis.

**One channel.** Suppose translation and reflection in a chosen counting coordinate leave the matrix entries unchanged. Use real coefficients, with the phase convention chosen so the nearest off-diagonal entry is negative. Write $t_i$ for the coupling at separation $i+1$. At a cut the matrix of crossings is $T_{ij}=t_{i+j}$ with $i,j\ge0$. If $t_0\ne0$, the condition that all finite crossing blocks have rank one is exactly

$$
t_0 t_{i+j}=t_i t_j,\qquad\text{hence}\qquad t_n=t_0 q^n,\quad q=t_1/t_0.
$$

Take $j=1$ and induct. Conversely the geometric sequence gives an outer product. Decay at large distance requires $|q|<1$. A strictly finite range $R$ with a nonzero last coupling has crossing rank $R$ on a sufficiently long ladder by reversing the first $R$ columns. Thus **one channel can transmit across arbitrarily many positions** when the tail is infinite.

The normalized input direction on the left is proportional to $(1,q,q^2,\ldots)$ counting back from the cut. Its overlap with the corresponding direction one cut earlier is $q$ by a geometric sum. The return of their two rank-one projectors is $q^2$. Alternatively a pair of normalized two-mode comparison states $(1,0)$ and $(q,\sqrt{1-q^2})$ realizes this same overlap in a finite test once the ratio is calibrated. Identifying the test with the cut requires that calibration. Zero overlap forces nearest-only coupling. For a finite truncated port the overlap has an end correction and is not generally $q$.

[Lean](Port.lean) imports the original project theorem on sharp questions, proves the recurrence, converse, and zero-overlap criterion under the explicit link, and checks the scalar dispersion identity. The infinite continuation and its interpretation are written arguments.

## A gravitational candidate, with the premises exposed

Introduce positive physical volume $V$ of a homogeneous cell, canonical momentum $p_V$, and the counting coordinate $X=F(V)$ with $F'>0$. The spacing in $X$ is $\Delta$. Assume a spatially flat isotropic three-dimensional reduction, a proper-time constraint $C=V[\rho-g(V,\theta)]$, $\theta=-\Delta p_V/F'(V)$, and $\rho$ independent of $p_V$. Take the even density symbol from these couplings with minimum zero at $\theta=0$. This last assumption excludes a separate offset. At fixed volume first write $q$ as a constant of the pattern. For $t_0=-\rho_c(1-q^2)/4$ the cosine series gives

$$
g=2\sum_{j\ge1}(-t_{j-1})(1-\cos j\theta)=\rho_c y,\quad
y=\frac{B u}{1+(B-1)u},\quad
u=\sin^2(\theta/2),\quad B=\left(\frac{1+q}{1-q}\right)^2,\quad c=1-1/B .
$$

The overall scale $\rho_c$ is positive. Hamilton's equation $`\dot V/V=\Delta\rho_c\,y'(\theta)/F'(V)`$ and the constraint $y=\rho/\rho_c$ imply

```math
H^2=\frac{\Delta^2 B \rho_c}{9F'(V)^2}\,\rho(1-y)(1-cy)^2,\qquad H=\frac{\dot V}{3V}.
```

**Why count volume?** Let the effective parameters depend on the cell. Require $H^2(\rho)$ independent of the fiducial cell on an open range of densities. The polynomials agree everywhere. The first positive zero is $\rho_c$ since $c<1$. The low-density coefficient fixes the prefactor. The remaining squared linear polynomial fixes $c$, hence $q$ and $B$. Thus $F'$ is constant. This selects an affine counting coordinate in volume. The reasoning uses the effective symbol pointwise. It does not identify the exact quantum theories of different cells.

Write $\delta=\Delta/F'$ for volume spacing. Match the low-density coefficient to Newton's constant to get $\delta^2 B\rho_c=24\pi G$ and

```math
H^2=\frac{8\pi G}3\,\rho(1-y)(1-c y)^2.
```

At $q=0$ this recovers the familiar effective flat loop quantum cosmology density correction. [Ashtekar, Corichi and Singh](https://arxiv.org/abs/0710.3565) analyze a soluble massless-scalar theory. [Corichi and Singh](https://arxiv.org/abs/0805.0136) study fiducial-cell independence and uniqueness. The route here uses an ordered record and a crossing test. Recovering a formula gives no new empirical confirmation of that theory.

At half the peak density the ratios to the low-density extrapolation are $25/8,1/2,25/128$ for $q=-1/3,0,1/3$. The nonzero rivals have identical adjacent-port return $1/9$. A sign-sensitive comparison or the expansion response can separate them. These comparisons fix peak density and weak-field normalization and let the step change.

A term $2(1-\cos R\theta)/R$ changes the complete symbol by at most $4/R$ while adding $2R$ to its curvature at zero. Small uniform error gives no uniform control of low-density calibration without derivative or tail bounds. Observing a finite geometric sequence cannot certify the rest. The [second test](../Choice/README.md) assumes the specified infinite family.

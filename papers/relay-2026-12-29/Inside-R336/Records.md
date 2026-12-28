# When every triangle agrees

**Daniel John Murray · Bounded Observer · R336 · Two record mechanisms and a sharp test**

[Guide](README.md) · [Reproduce](records.py) · [Results](records.txt) · [Try moving a cut](index.html)

Every individual triangle can report the same distribution of **raw differences**, while the networks disagree about what is being recorded. Asking a whole neighbourhood about one simultaneous event can expose the difference. This distinction is central to the programme. Accuracy on all available local tests depends on which records the observer can actually bring together.

## 1. A stationary record

In the real gauge of [Return](Return.md) let $Z$ be the two columns of stationary differences with $Z^tCZ=I$. A real stationary edge amplitude written in difference units is $j=Zg$, for two real numbers $g$. The amplitude itself is $C^{1/2}j$. It satisfies

$$
D^t j=0,\qquad B^t C j=0.
$$

Differences around each face add to zero and weighted outgoing differences at each vertex sum to zero. These hold for a single record. A common scalar value at each vertex of the quotient need not exist.

As a specific preparation let $g$ be a two-dimensional standard Gaussian. Equivalently draw independent centered Gaussian edge differences of variances $1/c_e$ and project by $ZZ^tC$. The covariance of the result is $ZZ^t$ by direct multiplication, checked in [Pulse.lean](Pulse.lean). This is an ideal real-valued probe, with its own assumptions of common phase, calibration and an available joint readout. A measurement of one output port on a single quantum copy does not supply an entire classical array of signed amplitudes.

## 2. What the order reveals

Any nondegenerate face integrates to three local numbers up to a common offset. For a uniformly oriented $g$ the probability that one of them is intermediate is the corresponding angle divided by $\pi$. Indeed two outgoing projections have opposite signs precisely on two arcs of that angle. This is exactly the angle computed from the three squared readings in Return, since all lengths rescale together.

There is a stronger individual prediction. With every edge difference nonzero, every vertex has both incoming and outgoing signs by balance, hence at least two changes around its cyclic list of neighbours. Each change marks a triangle in which that vertex is the middle. Each triangle has exactly one such mark. A triangular torus has twice as many triangles as vertices. Hence **every vertex is the middle exactly twice in each such record**. The argument requires no distribution for the direction. Ties are excluded and have probability zero in this probe.

## 3. One face determines all if balance is known

A simultaneous array with both displayed constraints must be $Zg$ since the nullity is two. Two distinct edges of any one face select a nonsingular two-by-two submatrix $Z_S$ by the no-fold result. Thus

$$
j=Z Z_S^{-1}j_S .
$$

The entire joint distribution then follows from the distribution of the two increments on that one face. Gaussianity is unnecessary for this implication. Knowing just the order probabilities would give far less. And having only one face at a time gives no evidence by itself for the crucial balance assumption.

## 4. A competing record

Suppose instead that each vertex carries a single real score $x_i$, jointly sampled by any mechanism, and the record is $j'=Bx$. Every closed sum vanishes. In the stationary probe a nontrivial period sum has positive variance. A weighted comparison also rules out agreement for any particular nonzero balanced $j$,

```math
\|j-Bx\|_C^2=\|j\|_C^2+\|Bx\|_C^2 .
```

The cross term vanishes by balance. Even matching the strict signs on the support of $j$ is impossible since that would give a positive inner product. See [Power.lean](Power.lean) and [Seam](Seam.md) for exact sign and order results.

Yet a score generator can match every face separately on many meshes, including the six calibrated examples carried forward from R335. [Gaussian](Gaussian.md) gives the construction. It applies when the developed edge lengths are proportional to sums of neighbouring radii under the stated bounds. It agrees on each individual distribution of signed differences. This is compatible with the earlier R335 obstruction, which concerned every triple, including triples that are not faces.

## 5. A sharp test using one neighbourhood at a time

Assume the score mechanism matches at least all edge second moments in stationary units. Write $L=B^tCB$ and let $\lambda_2>0$ be its smallest positive eigenvalue. In any single draw the vector of vertex imbalances is $d=B^t Cj'=Lx$. By diagonalizing $L$, one has $L^2\ge\lambda_2 L$ in quadratic forms. The stationary probe has expected energy $\mathrm{tr}(Z^tCZ)=2$. Thus

```math
\sum_i\mathbb E d_i^2\ \ge\ \lambda_2\,\mathbb E\|Bx\|_C^2=2\lambda_2 .
```

The stationary probe has $d_i=0$ at every vertex. For the alternative, even a vertex drawn uniformly **after** the record is fixed has mean square at least $2\lambda_2/|V|$. Each test needs the simultaneous signed edges around that vertex and the weights. A single selected location need not attain that lower bound.

On the unit $n\times n$ grid of [Bands](Bands.md), $n\ge3$, the exact minimum of the worst vertex mean square, even requiring the full individual Gaussian face laws, is

$$
\inf_{\text{score laws}}\ \max_i \mathbb E d_i^2
=\frac{16\sin^2(\pi/n)}{n^2}.
$$

**Proof.** Fourier modes $(p,q)$ have eigenvalues $4$ times the sum of squared sines of $\pi/n$ times $p,q,p+q$. For a nonconstant mode at least two terms are nonzero. The minimum $8\sin^2(\pi/n)$ is attained by $(1,0),(0,1),(1,-1)$. Translations and permutations of the three edge directions preserve the regular mesh, so stationary edge variance is $2/(3n^2)$ by the trace.

At vertex $(a,b)$ take the sines and cosines of $2\pi/n$ times $a,b,a-b$. Multiply these six functions by six independent standard normals shared by the whole grid, sum and divide by $`\sqrt{12}\,n\sin(\pi/n)`$. On any edge two pairs change. Each pair contributes squared difference $4\sin^2(\pi/n)$ before normalization. This gives the desired edge variances. By polarization the Gaussian difference law on each face is correct. The scores are supported on the lowest positive eigenspace, with identical variance at each site. Both inequalities are therefore attained. This construction budgets six shared real variables and fixed coordinates. It is an existence proof for a rival distribution.

For $n=5$ the optimum is about **0.221115**. The independent local score generator of Gaussian gives **0.56** in the same units. The true balanced model gives zero by construction. The sharp lower bound shrinks like $n^{-4}$ with this fixed total-energy normalization. Noise and the cost of collecting more than one edge are real obstacles.

## 6. What one could try

Preselect a grid, conductances, a record duration and a calibration for the signed units. Compare the individual face distributions. In fresh records randomly choose a vertex and collect all its simultaneous incident differences. Estimate the second moment of their weighted sum with a separately measured uncertainty budget. A confirmed value below the lower bound, with the edge-energy premise checked, would exclude a single simultaneous score list for those data. The inequality also works with measured total energy replacing two. Above the bound, exact balance fails but a score mechanism is still only one candidate. These are model predictions and simulations. A physical readout, noise model and sample plan remain to be supplied.

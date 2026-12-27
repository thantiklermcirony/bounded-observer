# A test at every boundary

[Setup and global test](Horizon.md) · [Competing devices](Memory.md) · [More measurement options](Experiments.md)

R283 could hide phase-averaged observations inside a predetermined block. Now demand the same statistics at **every** pair of consecutive contacts. We use a two-output passive test and find a nonzero lower bound at any finite charge width. No count calibration is needed for the lower bound.

## 1. Which measurement?

Call the two pairs of orbitals within an output the two pair bits. At each site use the triplet $T$ consisting of the empty state, the normalized sum of either pair, and the full state. On two sites compare equal-energy ports. In order of the A orbitals on site one followed by those on site two, use

```math
 U=\frac1{\sqrt6}\begin{pmatrix}
 \sqrt3&0&\sqrt3&0\\
 1&\sqrt2&-1&\sqrt2\\
 1&\sqrt2\omega&-1&\sqrt2\omega^2\\
 1&\sqrt2\omega^2&-1&\sqrt2\omega
 \end{pmatrix},\quad \omega=e^{2\pi i/3}.
```

Choose fairly between $U$ and $`U\,\mathrm{diag}(1,1,-1,-1)`$. Apply the conjugate to B orbitals in partner order. Flag a difference in occupied subsets. Denote the mean flag effect by $F$.

On $T\otimes T$, the match effect $I-F$ is exactly the projector onto the symmetric four-bit space. On its orthogonal complement $F\ge I/3$. A self-contained [matrix calculation](ports.py) uses the ordering A0, A1, B1, B0 within a site, so the full ket acquires a minus sign in these coordinates.

**Verification.** In a sector with $k$ A and $k$ B particles, the matched subspaces have bases given by pulling back the matched occupation vectors. Their overlap matrix consists of the squared absolute $k$-minors of $`U\,\mathrm{diag}(1,1,-1,-1)U^\dagger`$. For $k=1,3$ this is the off-diagonal matrix with entries $1/3$. For $k=2$ it is the all-ones matrix divided by nine plus the complement permutation divided by three. Indeed intersecting two-sets give squared minors $1/9$, leaving $4/9$ for the missing set. Each has one unit singular value and the others $1/3$. At $k=0,4$ there is one common ray. Averaging two projectors gives eigenvalues $(1\pm\sigma)/2$ on distinct principal directions of overlap $\sigma$, as seen by their sum and difference. Only the common rays can match with certainty. Unequal total occupations always flag.

For the triplet restriction group the subsets of size $k$ by the count $a$ from the first site. Each class sum gives the same matched amplitude on every output subset, its size divided by $\binom4k$. This follows from the squared norms $1/2$ on row halves and the squared two-row minors $1/6$ in each column half, with complementary minors for $k=3$. Thus only the common uniform ray survives on the triplet products. Compression to a projector forces the off-block entries to vanish for a positive contraction. The two settings average over site parity, removing ordering signs for nonadjacent comparisons too.

## 2. Exact spectral gap on a row of outputs

Take $N\ge4$ outputs. Choose edge $i,i+1$ with probability proportional to $w_i=i(N-i)$, $`1\le i<N`$. Write $W=N(N^2-1)/6$. Let $P_N$ project onto the common-phase span from [the setup](Horizon.md). Then

$$
 \sum_i w_i F_{i,i+1}\ \succeq\ I-P_N .
$$

The coefficient one is sharp. For uniform weights one the sharp triplet coefficient is $1-\cos(\pi/N)$. The proof uses a discrete conditional resampling argument. Related continuum interface results use a similar heat-bath method. [Caputo, Labbé and Lacoin](https://arxiv.org/abs/2007.10108)

**Triplets.** At a fixed total count write a configuration as letters $`a_j\in\{0,1,2\}`$ and cumulative heights $x_i=\sum_{j\le i}a_j$. Its weight is proportional to $\prod_j\binom{2}{a_j}$. Conjugation by the diagonal of square-root weights turns the two-site symmetric projector into conditional resampling of $x_i$ given its neighbors. Conditional on $l=x_{i-1},r=x_{i+1}$, choose $r-l$ of four positions uniformly. The new height is $l$ plus the number selected in the first two. Its mean is $(l+r)/2$.

Couple two ordered paths by the same edge and the same permutation of the four positions. Raising $r$ adds a possible success. Raising $l$ increases the base by one and can delete at most one success. Thus the update preserves order. The coordinatewise minimum of any two legal paths is legal, so estimates for comparable paths suffice by the triangle inequality.

Use the sum of absolute height differences as distance. For ordered paths with differences $d_i$, choose an edge with probability $w_i/W$. The expected decrease is

$$
 \frac1W\sum_i \left(w_i-\frac{w_{i-1}+w_{i+1}}2\right)d_i
 =\frac1W\sum_i d_i ,
$$

where the boundary weights are zero. Thus one random resampling contracts the Lipschitz seminorm by at least this fraction. Every nonconstant eigenfunction on the finite path space has positive seminorm, so its eigenvalue in absolute value is at most $1-1/W$. The expected sum of heights after subtracting the linear interpolation of the endpoints has exactly this eigenvalue whenever the sum varies. This proves the stated gap by undoing the similarity transform. For uniform rates replace the distance by the sine-weighted sum with weights $\sin(\pi i/N)$, whose second difference gives the claimed cosine formula.

**Other Fock states.** Each local flag dominates its triplet restriction plus one third of the projection outside the two triplets. The lower comparison preserves the pattern of triplet sites. Any pattern with a defect costs at least $(N-1)/3\ge1$ from an incident edge. This establishes the full inequality. [Sector calculations and finite ladder restrictions](gaps.py)

**Best adjacent weighting for the unrestricted spectral gap.** In the one-pair sector the flag on an edge is half the usual graph Laplacian contribution. For any normalized edge weights use the linear trial vector $i-(N+1)/2$ on the sites. Its Rayleigh quotient is $6/[N(N^2-1)]$. The parabolic weights attain it. The best weighting after a particular device model is imposed could differ.

## 3. A universal sixth-power floor

On a width-$`D`$ source the common weight is at most $M_D(N)$ by [the path projection](Horizon.md). Hence a weighted adjacent comparison has flag probability at least

$$
 f\ \ge\ \frac{6(1-M_D(N))}{N(N^2-1)} .
$$

For a stationary stream this applies to **each adjacent pair**, even if the apparatus never resets. For an arbitrary stream it constrains the randomized pair. We do not assume overlapping outcomes can all be read at once.

A simple explicit bound uses reflection. Start at $a$, end at $b$. Unrestricted histories hitting the site $-1$ are counted by the unrestricted binomial kernel at displacement $a+b+2$, by reflecting after the first hit and preserving the two zero letters. The top boundary similarly gives displacement $2D+2-a-b$. The smaller is at most $D+2$. Bound the denominator by the central coefficient. With $L=D+2$ and $N=2L^2$,

$$
 1-M_D(N)\ \ge\
 \frac{\binom{2N}{N+L}}{\binom{2N}N}
 =\prod_{j=0}^{L-1}\frac{N-j}{N+j+1}
 \ \ge\ 1-\frac{L^2}{N}=\frac12 .
$$

The last inequality sums the factor deficits. In particular

$$
 \boxed{ f\ge\frac{3}{8(D+2)^6}. }
$$

The actual bridge ratio and a better choice of $N$ often give much stronger constants. The [calculation](bound.txt) searches a finite menu. With $D=4$ and $N=12$ the lower bound is about $0.0003481$. This is a population claim. A finite record with no flags is inconclusive without a sampling plan.

The ideal source has zero flags, so every stationary width-$`D`$ stream differs in adjacent trace distance by at least this amount. The same lower order holds for any longer fixed window by ignoring all but two sites. The [calibrated stationary construction](Memory.md) achieves this inverse sixth-power order while matching all fixed-window occupation probabilities exactly.

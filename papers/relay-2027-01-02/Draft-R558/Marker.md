# One moving marker can carry the contact reading

**R558 · Numerical test of a time-independent detector**

[Marker program](marker.py) · [Folded ring](pair.py) · [Main run](marker.txt) · [Larger cap](marker-extended.txt) · [Coupling interval](marker_range.py) · [Interval run](marker_range.txt)

Use a single marker on an open path of 136 sites. Its hopping strength is 4 everywhere, in units where the particle hop is 1. Prepare a specified coherent wave on the first 24 sites. The central link can flip a memory if the two particles are neighbours. The same Hamiltonian runs from launch to inspection.

At time 20, with ring make strength $m=0.5$, the joint probability of finding the marker on the right **and** the memory flagged is **0.191573** for start 35 and **0.305349** for start 36. The model therefore clears the R556 decision threshold of a quarter by more than 0.05 on each side. The test counts every launch. The flag alone would give 0.202308 for start 35 and miss the requested margin.

| Ring make strength | Start 35 at 20 | Start 36 at 20 | Estimated upper for 35, times 15 to 25 | Estimated lower for 36, times 15 to 25 |
|---:|---:|---:|---:|---:|
| 0.45 | 0.187490 | 0.306020 | 0.189958 | 0.303159 |
| 0.50 | 0.191573 | 0.305349 | 0.193998 | 0.302548 |
| 0.55 | 0.195546 | 0.304251 | 0.197924 | 0.301516 |

These are floating-point results for a finite model. The window estimates use an integral of the probability at the gate. The last two columns go beyond comparing three snapshots. The optional interpolation below tests intermediate make strengths.

## What the apparatus requires

The R556 two-particle Hamiltonian $H$ uses the unmarked smooth-time ring in the join-scout draft *Does pull hold it?* The basis consists of unordered positive gap pairs with sum at most 60. The 900 states include the equal-gap multiplicities and the hop loops. The initial gaps are $(1,34)$ or $(1,35)$. Hop strength is 1, potential and price are zero, and $\hbar=1$. The projector $P$ asks only whether the smaller gap is one.

At every path site apply $H$ to the pair. Between consecutive sites put a matrix element $J$ times the identity in both directions. On the link $67\leftrightarrow68$ replace the identity by the R557 gate

$$
C=(I-P)\otimes I + P\otimes X,
$$

where $X$ exchanges the blank and flagged memory states. The link strength remains $J=4$ because $C$ is unitary. The memory begins blank. Ready means marker site at least 68. The memory can flip again on a return crossing. Each time in the transcript describes a separate fresh preparation.

**Launch.** At sites $j=0,\ldots,23$ set the amplitude to $(-i)^j w_j / \sqrt{\sum_k w_k^2}$ using the following real integers. Set every other amplitude to zero.

~~~
-311   39    4   -4  318 -179  380 -386  278 -413  240 -234
 249  -88  148  -95   12  -84   14    7   50   16   -5  -32
~~~

This packet was chosen using the model. To design it, aim a right-moving Gaussian envelope of width $\sigma=1.5$ in position probability at the gate centre 67.5 at time 9.965. Propagate the target $(-i)^j\exp(-(j-67.5)^2/(4\sigma^2))$ backwards on the **free open path**, including end reflections, after unit normalization. Remove the carrier, keep the first 24 entries, multiply by 1000 and round. The sine transform in the code reproduces the integers. Only the listed initial vector is needed in the experiment. No pulse is delivered at 9.965. The same vector is used for both starts and all three couplings.

**Cost and failure.** A scaled attempt with $J=3$, 102 sites, $\sigma=1.125$, and the same design time and truncation gives 0.180610 and 0.280026 at time 20. It misses the upper-side margin. This comparison changes the length and launch as well as the speed. It establishes no optimal path or minimum hopping strength. With positive hopping the free dispersion is $2J\cos k$, so the largest group speed is $2J$. The 136-site design has free clock norm below 8. The 511-flip R557 example uses 512 symmetric clock positions, largest link $256\pi/40\simeq20.1$ and a simple endpoint launch. The present savings in path length and link strength require a coherent 24-site preparation. Preparing that vector, implementing the conditional gate, synchronizing the start and arranging a later inspection are additional physical tasks.

## Why a whole interval can be checked

Let $p(t)$ denote the joint probability and $q(t)$ the total probability at the two sites straddling the gate. Only the middle link contributes to the commutator with the joint projector. The commutator is supported on those sites and has norm at most $J$. Thus $|p'(t)|\le Jq(t)$. For $a\le t\le b$,

```math
\left|p(t)-\frac{p(a)+p(b)}2\right|
\le\frac{J}{2}\int_a^b q(s)\,ds .
```

This follows by comparing with each endpoint and adding the two bounds. The program applies it to $[15,20]$ and $[20,25]$. The reported central activity is $J\int q$ for each interval.

**Numerical method.** In the two eigenstates of $X$, one branch is free and the other carries sign $Z=I-2P$ at the link. Changing the latter branch by $Z$ on the right makes that link ordinary and changes its right-hand system term to $ZHZ$. Undo the change before adding or subtracting the branches to recover blank and flagged amplitudes. The free path is diagonalized by a sine transform. The largest interacting sector at cap 60 has 122,400 coordinates. A separate dense Hamiltonian with the physical memory at cap 8 and 10 path sites checks ten complete state vectors to within $10^{-10}$.

The Chebyshev expansion uses spectral width $W=4+2m+2J$, from directed move counts and the free path norm bound. The Bessel tail target is $2\times10^{-15}$ in exact arithmetic. Keeping the recurrence at the two central sites allows 128-point Gauss–Legendre integration on each interval without retaining all the full states. The rule is exact through degree 255. Since $|q^{(k)}|\le(2W)^k$, a Taylor expansion about the interval centre bounds the ideal error in the activity by $10J(5W)^{256}/256!$. The code checks this is below $10^{-14}$. This estimate does not include roundoff.

## Optional check across the make interval

Set $m=0.5+0.05x$ with $|x|\le1$. Interpolate each of the four endpoint-average bounds separately at 15 Chebyshev roots. The norm of the generator derivative in $x$ is at most $0.1$. The make matrix has norm at most 2. Repeated differentiation of the evolution using time-ordered integrals bounds its order-$`n`$ derivative by $(0.1t)^n$. For a probability, subtract half the identity from the projector and apply the product rule to get $5^n/2$ for $n\ge1$ and $t\le25$. Each interpolated function therefore has derivative bound $(2+5J)5^n/4$ in order $n$. At $J=4$ the ideal interpolation error is at most $11(2.5)^{15}/15!$ by the monic Chebyshev product formula.

The interval program encloses the polynomial using the constant coefficient plus or minus the sum of the absolute higher coefficients. It allows an additional $29\times10^{-6}$ for **assumed** node errors at most $10^{-6}$ each, by the discrete cosine coefficient formula. The resulting estimates across $0.45\le m\le0.55$ and $15\le t\le25$ are an upper value of **0.198029** at 35 and a lower value of **0.301478** at 36, rounded outwards. This is a numerical check. The floating-point node values have no rigorous error enclosure.

**What precision does this leave?** Conditional on those estimates, an initial state error of norm $\delta$ and a uniform clock hopping error $\Delta J$ preserve the two 0.05 margins if $\delta+50|\Delta J|\le0.0014$. Indeed the path term including its gate has norm at most $2J$. Integrating the generator difference up to time 25 bounds the state distance by $\delta+50|\Delta J|$. The difference of any projection probabilities is at most this distance for normalized states, by centring the projection at half the identity. This is a conservative sufficient condition for the specified perturbations. It does not account for other apparatus errors.

## Replay

Place the Python files together with NumPy and SciPy installed. Run **python marker.py** for the table, **python marker.py --extended** for the additional cap-72 nominal comparison, or **python marker_range.py** for the coupling interval. The larger cap agrees to the eight displayed decimals at the sampled times. The scripts request one BLAS thread. These calculations do not establish an uncapped result, a permanent memory or a laboratory measurement.

# An inverse Laplacian without a responding density

**Daniel John Murray · Bounded Observer · R382 · local mathematical draft**

[Finite checks](constraint.py) · [Recorded results](constraint.txt)

Suppose a charge is defined by the net flux leaving a site. An observer collecting the flux records can reconstruct a potential with an exact inverse-Laplacian factor. The charge can remain completely unresponsive to a drive throughout the experiment. Even measuring the correct mean field on **every link** leaves open what it costs to separate the sources.

The example below has finitely many states on every link. It distinguishes a constraint on recorded data, a measurable mean field and a force inferred from energy. The distinction matters for interpreting the static long-wave signal in R381.

## 1. What the records determine

Orient the links of a finite connected graph. The incidence matrix $B$ has $+1$ at the tail and $-1$ at the head. Each link carries a finite-dimensional quantum system with diagonal flux operator $E_e$. In a sector of prescribed charges $q$ impose
$$
 BE=qI,\qquad \sum_xq_x=0.
$$
This is an exact real equality, with no modular wrap. It is a premise. It can be enforced as the common kernel of the local squares $`((BE)_x-q_x I)^2`$ when that kernel is nonempty. For example, any unit path from $a$ to $b$ realizes $q=\delta_a-\delta_b$ on links allowing $0,\pm1$.

With unit link weights define $\mathcal L=BB^\top$ and $\mathcal L^+$ its inverse on the zero-sum space, zero on constants. For **every** state in this sector,
$$
 \mathcal L^+BE=\phi I,\qquad B^\top\mathcal L^+BE=J I,\qquad
 \phi=\mathcal L^+q,\quad J=B^\top\phi .
$$
The second operator projects the flux onto the gradient subspace. A local operator can still fluctuate in the complementary subspace. On the cubic torus of side $L$ the first record has $\widehat\phi(k)=\widehat q(k)/\lambda(k)$ with $\lambda(k)=4\sum_i\sin^2(k_i/2)$ at nonzero $k$. For even $L$ put the positive charge at zero and the negative charge at $(L/2,0,0)$. The lowest axial mode has $\widehat q=2$, so the reconstructed potential coefficient grows as $L^2$. No Euclidean distance is needed for the graph projection. Cubic periodicity enters the scaling example.

A Hamiltonian preserving this sector can be perturbed by $`-\sum_x h_x(t)(BE)_x`$. Its restriction changes only by a multiple of the identity. **All within-sector outcome probabilities are unchanged.** This holds also in the presence of local loop moves that preserve divergence. A charge-density susceptibility to this drive is zero. Moving charges, comparing different prepared sectors or coupling directly to link variables changes the question. In particular this example cannot evade a response bound for a genuinely dynamical observable.

## 2. The exact cost of reproducing the field locally

Ask for the stronger property $\langle E_e\rangle=J_e$ on every link and take the bare energy $H_E=\tfrac12\sum_e E_e^2$. The real-valued minimum at fixed divergence is $`H_*=\tfrac12\sum_e J_e^2`$, by orthogonality of the gradient and divergence-free subspaces.

First use the zero-containing ladder $`E_e\in\{-M,\ldots,M\}/M`$, $M\ge1$ an integer. For the unit pair $|J_e|\le1$, since a cut between the potentials of the two ends carries at most one unit downhill in total. Then

```math
 \boxed{\displaystyle
 \min_{\substack{BE=qI\\\langle E\rangle=J}}\langle H_E\rangle
 =H_*+\frac{1}{2M^2}\sum_e\alpha_e(1-\alpha_e),\qquad
 \alpha_e=MJ_e-\lfloor MJ_e\rfloor .}
```

The minimum is over preparations in the indicated sector. This is an expectation of the energy, not a claim that the preparation is a ground state.

**Proof.** With a prescribed mean, an integer variable minimizes its variance on the two adjacent integers. This follows by averaging $(X-n)(X-n-1)\ge0$ with $n=\lfloor\langle X\rangle\rfloor$. To attain the minima together, start at the flow $MJ$. Its divergence is integral. The undirected subgraph of fractional links has no degree-one vertex, so if nonempty it has a cycle. Add and subtract a signed circulation along that cycle up to the first integer hit in each direction. Express the starting point as the convex combination of the two endpoints. Repeat on each branch. Integral links never move again. Every final configuration has the right divergence and adjacent values. A mixture or a superposition with amplitudes equal to the square roots of the combined probabilities attains the bound, since all quantities being tested are diagonal. Relative phases need not be controlled for these records.

### How many levels keep the energy bounded?

For the antipodal pair on the three-dimensional torus put $S=\sum_e|J_e|$. Then

```math
 L/2\le S\le3L/2,\qquad H_*=O(1),\qquad
 \max(H_*,S/(2M))\le\min\langle H_E\rangle\le H_*+S/(2M).
```

Consequently a bounded expected bare energy with the specified local means requires and admits $M=\Omega(L)$, at fixed charge, range and energy units. For $M=1$ the minimum is exactly $S/2$. Even dropping the mean requirement, the three-level model has minimum energy $L/4$ for this pair. A shortest path attains it.

**Bounds.** Pair any feasible flow with graph distance from the sink to get total absolute flow at least $L/2$. For the upper bound use $`\mathcal L^+q=\int_0^\infty e^{-t\mathcal L}q\,dt`$. The heat kernel from a point is a product of three cycle kernels $p_t$. In one coordinate its total absolute difference is $2[p_t(0)-p_t(L/2)]$. Indeed $p_t$ is reflection symmetric and decreasing on the half cycle. The successive differences there start nonnegative and evolve under a tridiagonal matrix with nonnegative off-diagonal entries, preserving that sign. The integral of this total difference is the effective resistance between the ends of two parallel paths of length $L/2$, namely $L/4$. Sum over the two sources and three coordinates. Parseval gives $`H_*\le 2 L^{-3}\sum_{k\ne0}1/\lambda(k)=O(1)`$ by shell counting in three dimensions. Finally $E_e^2\ge |E_e|/M$ on this ladder and $\alpha_e(1-\alpha_e)\le M|J_e|$.

More precisely the excess equals $S/(2M)+O(M^{-1/2})$ uniformly in $L$. To check this, put $\delta=1/M$. Each difference $\delta|J_e|-\delta^2\alpha_e(1-\alpha_e)$ lies between zero and $\min(J_e^2,\delta|J_e|)$ by checking the first interval and then $|J_e|\ge\delta$. Split the heat integral for $J$ at time $T=M$ into $X+Y$. The early part satisfies $`\|X\|_1=O(\sqrt T)`$ since the cycle kernel difference above is bounded by $C/\sqrt t$ using $L^{-1}\sum_{j=1}^{L-1}2e^{-4t\sin^2(\pi j/L)}$. The late part has squared norm at most $4L^{-3}\sum_{k\ne0}e^{-2T\lambda(k)}/\lambda(k)=O(T^{-1/2})$. In both sums use $\sin(\pi j/L)\ge2j/L$ up to $L/2$ and bound the resulting Gaussian sum by its integral. On links with $|J_e|\le2|X_e|$ use $2\delta|X_e|$, and elsewhere use $4|Y_e|^2$. Thus approaching the real-valued minimum with vanishing absolute error requires and admits $M/L\to\infty$.

## 3. A two-level counterexample and an unavoidable winding cost

Change the ladder to $E_e=\pm1/2$ on the same cubic torus, orienting links along the positive axes. Now $H_E$ is the constant $3L^3/8$. The energy difference between the neutral vacuum sector and the separated pair sector is **zero** for this Hamiltonian. This result includes an extensive common baseline. It makes no statement about the energy of matter, preparation work or added interactions.

The same exact local means $J$ remain attainable. For any bond $e$ with incidence column $b_e$, the maximum principle bounds the oscillation of $\mathcal L^+ b_e$ by its endpoint difference $b_e^\top\mathcal L^+b_e$. By edge symmetry and the trace of the projection $B^\top\mathcal L^+B$ this difference equals $(L^3-1)/(3L^3)<1/3$. Reciprocity therefore bounds $|J_e|$ by the same number. Apply the preceding cycle construction to $J+\mathbf1/2$ in $[0,1]$, whose divergence is still $q$. Subtract $\mathbf1/2$ afterward. The same argument works for the zero field and zero charges. Thus the two-level and three-level models can have identical mean fluxes link by link, with zero and linearly growing separation costs respectively.

**The hidden requirement.** Let $F_x$ sum the positive axial fluxes across the plane after coordinate $x$ and put $W=F_{L-1}$. Summing Gauss's law over each slice gives $`F_x=W+\mathbf1_{x<L/2}`$. Because the gradient $J$ telescopes round the torus, any state with these local means must have $\langle W\rangle=-1/2$. For the two-level and three-level models $W$ has integer spectrum at even $L$. Hence

```math
 \mathrm{Var}\, W\ge1/4 .
```

For the $1/M$ ladder the corresponding lower bound is $1/(4M^2)$ for odd $M$. Contractible loop moves preserve $W$. More generally, any Gauss-preserving gate supported away from even one entire axial cross section commutes with its flux and hence with $W$ within the sector. Starting in a sharp winding sector, such gates cannot prepare the claimed local means in the two-level or three-level examples. The existence argument allows preparations over different windings. It does not furnish those preparations locally.

## 4. Which reading would settle which question?

- A single complete joint flux record fixes the projected potential exactly. The same potential could be computed from the charges alone. Counting both as independent evidence would double count.
- Repeated preparations estimate local means and second moments. The latter distinguish the two ladders and fix the bare energy. A noncontractible cross section tests the required winding variance.
- To measure a retarded change, specify an actual source operation. If two range-$`r`$ unitary circuits differ only by a local insertion at time zero, their output statistics beyond graph distance $nr$ agree after $n$ layers for identical initial states. Pull the observable back through the circuit to see this. Comparing prearranged sectors cannot establish instantaneous propagation.

These tests give conditions for an interpretation of a signal as physical response. They neither derive the Gauss constraint from the founding return law nor identify electric energy with gravity. The charge pair, graph, flux spectra and energy function are supplied.

**Context and reproduction.** Finite quantum links have established precedents in [Chandrasekharan and Wiese](https://arxiv.org/abs/hep-lat/9609042). See [Bender and Zohar, sections II–III](https://arxiv.org/pdf/2008.01349#page=3) for the longitudinal decomposition and [the spin-half quantum link ladder, page 2](https://arxiv.org/pdf/2208.01964#page=2) for the constant electric square. The flow argument uses standard integral network rounding, also illustrated in [this application, page 9](https://arxiv.org/pdf/2006.14403#page=9). No priority claim is made.

Run **python -B constraint.py** with NumPy. Rational arithmetic constructs weighted lists of exact configurations at sides 2 and 4, checking the divergence, all local means, energy and winding. Side 2 counts parallel links. Fourier calculations through side 64 evaluate the cost formula. At side 64 the continuous energy is 0.249321, while the three-level mean-field requirement costs 37.587468. These are mathematical examples. There are no laboratory observations.

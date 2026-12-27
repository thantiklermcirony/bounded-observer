# The time needed to know which wave arrived

**Daniel John Murray · The Bounded Observer · R237 · Main analytical result for independent review**

[Guide](README.md) · [Projection and overlap](Dual.md) · [Detector access costs](Cone.md) · [Calculation](deadline.py) · [Figure](index.html)

## 1 · A question with a deadline

An observer must announce a bit at one event. Two preparations give identical total excitation energy. They put that energy in different fields. Can the answer be gathered from a large region quickly enough? How much does knowing the sign of the preparation help?

The following comparison gives an exact limiting success curve and its inverse in a free relativistic model. It holds for one incident preparation. It is a new test within this programme. Its ingredients include standard free fields and binary quantum decision theory. We have not established priority for the result.

### Premises

* Use a flat product spacetime with unit propagation speed. One spatial direction $z$ has period $2\pi$. The transverse directions $\xi$ form a flat square torus of side $L_N$ with $L_N/\sqrt N\to\infty$. Distances below are physical distances in this stipulated metric. The transverse disk area is an input from this geometry. There is no inference from boundedness to a flat metric.
* There are two distinguishable **free** real Klein–Gordon doublets of the same fixed positive mass $m$. Write $\Omega=\sqrt{m^2-\Delta}$, $\omega_N=\sqrt{m^2+N^2}$ and $e_N(z)=(\cos Nz,\sin Nz)$ for positive integer $N$. At the initial slice both field means vanish. In one doublet the momentum mean is $s A e_N(z)$ and in the other it is zero. The unknown bit says which doublet is excited, with equal priors. Here $A>0$ and $\hbar>0$ are fixed. The states at each sign $s$ are coherent displacements of the same vacuum. The excitation energy per spatial volume is $A^2/2$.
* Compare a known positive sign with a sign chosen uniformly from $+1,-1$, independent of the bit and inaccessible except through this instance of the wave. The spatial phase pattern, frequency and two species are known in both cases. The sign test removes exactly one piece of preparation information. It does not remove all phase references.
* The apparatus has no earlier access or correlated side record. Any reported bit at time $T$ at the origin is a measurement on the algebra of initial field data in its causal past, possibly with input-independent ancillas. This is a locality requirement on the implementation. The upper bound allows every such measurement. For the lower bound grant ideal extraction of two specified canonical modes in each fixed-size cell at time zero, one per species, joint processing including the two-qubit compression channel in bounded time, independent ancillas, and parallel error-free qubit transport at speed one. Local gates and short moves cost bounded time. The setting and precision may depend on $N$. No bound on control energy, coherence, resolution, apparatus density within a cell or total apparatus energy is inferred.

Mode access at one time is an idealization of simultaneous sampling followed by processing confined to a bounded cell. It does not authorize signalling across the cell instantaneously. An equivalent receiver assumption is local swaps of the time-zero canonical data into stationary memories followed by cell operations in bounded time. No construction of those swaps by regular bounded-energy interactions is assumed proved. A speed below one would change the timing constant.

## 2 · Answer

Let $P_N(T)$ be the supremum over an operation class satisfying those upper and lower conditions. If $T_N/\sqrt N\to\tau$ for $0\le\tau<\infty$, define

$$
 b=\frac{2\pi^2 A^2\tau^2}{\hbar}.
$$

Then the respective limiting probabilities of a correct answer are

$$
 F_+(b)=\frac{1+\sqrt{1-e^{-b}}}{2},\qquad
 F_{?}(b)=1-\frac12 e^{-b}.
$$

For a target $p$ strictly between one half and one, the earliest admissible time divided by $\sqrt N$ tends to

```math
 \sqrt{\frac{\hbar}{2\pi^2 A^2}}\,
 \begin{cases}
 \sqrt{-\log(4p(1-p))},&s\ \text{known},\\
 \sqrt{-\log(2(1-p))},&s\ \text{hidden}.
 \end{cases}
```

This follows by bracketing the strictly increasing continuous curves on either side of the target and allowing the finished bit to wait. Use an infimum if an earliest time is not attained. At 75% the hidden sign multiplies the asymptotic deadline by $\sqrt{\log 2/\log(4/3)}$, about 1.55. At a fixed deadline the possible advantage tends to zero, even with arbitrary local derivative access under the upper assumptions. If $T_N/\sqrt N\to\infty$, waiting beyond any fixed multiple suffices for success tending to one. Additional access before time zero would be a different experiment.

## 3 · The two decisions on a pure pair of channels

For a single species let the positive and negative signals have coherent amplitudes $\alpha,-\alpha$ with $`\|\alpha\|^2=\mu`$. Orthogonal species make the hypotheses $|\alpha,0\rangle$ and $|0,\alpha\rangle$. Their squared overlap is $e^{-2\mu}$. For equal priors the optimal probability is one half plus half the trace distance, where trace distance means half the trace norm of the difference. Indeed the positive spectral projection maximizes the expectation difference. Diagonalizing the two-dimensional pure-state difference gives trace distance $\sqrt{1-e^{-2\mu}}$.

With a hidden sign, the density operator of the active mode splits into its even and odd parts. The weights are $p_e=(1+e^{-2\mu})/2$ and $p_o=(1-e^{-2\mu})/2$ from the overlap of opposite coherent states. The odd vectors for the two species are orthogonal. The even vectors, before dividing by their norms, have mutual overlap $e^{-\mu}$ entirely through their common vacuum. Their weighted trace-distance contribution is therefore $\sqrt{p_e^2-e^{-2\mu}}=p_o$. Adding the odd contribution gives $1-e^{-2\mu}$. At zero amplitude the states agree. Both cases yield the stated functions at argument $2\mu$.

## 4 · An upper bound without a spatial tensor product

For pure momentum displacement $f$, the vacuum coherent amplitude is $i\Omega^{-1/2}f/\sqrt{2\hbar}$, using the convention of [Dual.md](Dual.md). The two real components have the usual orthogonal sum. Restrict the transverse support of the momentum to the disk $|\xi|\le T$ and keep the full $z$ circle. For the times of interest the disk does not wrap. This cylinder includes the true initial causal footprint. The replacement has exactly the same means for every initial test in that footprint and the same covariance. Equality on Weyl generators and their products yields identical local outcome laws. The indicator is in $L^2$ and defines finite-energy momentum data. It can also be obtained as a limit of cutoffs with a shrinking external collar.

Every surviving axial mode has wave number of magnitude $N$. Hence $\Omega^{-1}\le1/\omega_N$ on these data, regardless of transverse localization. The replacement amplitude obeys

```math
 2\mu\le b_{\rm out}=\frac{2\pi A^2\,\pi T^2}{\hbar\omega_N}.
```

Make this replacement for all four pure inputs. For the hidden experiment, first average the signs within each species. Apply section 3 to the resulting two density operators. Averaging known-sign success bounds would give a weaker result. Monotonicity gives the upper probabilities $F_+(b_{\rm out})$ and $F_{?}(b_{\rm out})$. In the known-sign case this also follows from the least-completion bound in [Dual.md](Dual.md). There is no factorization assumption about the vacuum on spatial cells.

## 5 · Gathering nearly all of the distinguishability

Take whole unit squares on a transverse lattice in a disk of radius $T-o(T)$, allowing the processing margin of section 6. Write $M$ for their number. For $\tau>0$, $M/(\pi T^2)\to1$ by the boundary strip estimate. Each square includes the fixed axial circle.

Choose a nonnegative real test $w$ supported in a unit square with $\int w^2=1$, integral $a$ and $D=\int|\nabla w|^2<\infty$. Use translates $w_j$. In each species take canonical coordinate and momentum smeared with the same normalized test

```math
 g_j(z,\xi)=e_N(z)\, w_j(\xi)/\sqrt{2\pi}.
```

The tests are orthonormal. The finite canonical systems commute across distinct cells and species. Their annihilation operators use reference frequency $\omega_N$, thus $`c_j=(\sqrt{\omega_N}\,\phi(g_j)+i\pi(g_j)/\sqrt{\omega_N})/\sqrt{2\hbar}`$. This specifies the receivers' ideal oscillator access. The finite-mode reduced states are well-defined in the regular Fock representation. Equivalently restrict the characteristic function to these finitely many canonical pairs. No independence of their vacuum restrictions is assumed.

For either species the vacuum mean occupation of one selected oscillator equals

$$
 \frac14\langle g_j,(\Omega/\omega_N+\omega_N/\Omega-2)g_j\rangle
 \ \le\ \frac{D}{8\omega_N^2}.
$$

Indeed the coordinate and momentum vacuum covariances are $\hbar\Omega^{-1}/2$ and $\hbar\Omega/2$. On the axial subspace, at transverse wave vector $k$, the multiplier before division by four is $r+1/r-2\le r-1\le |k|^2/(2\omega_N^2)$ with $r=\sqrt{1+|k|^2/\omega_N^2}$. Parseval gives the bound.

The total mean excitation of the $2M$ selected vacuum modes is at most $\eta=MD/(4\omega_N^2)$. Every state orthogonal to their joint oscillator vacuum costs at least one occupation unit. Its missing vacuum probability is therefore at most $\eta$. The trace distance to that vacuum is at most $\sqrt\eta$ by purifying with a vector of overlap equal to the square root of the vacuum probability and tracing out the purifier. After displacement the same bound holds relative to the *product* coherent states with the correct means. It holds for a sign mixture by convexity. This estimate includes all intercell correlations.

An excited mode has momentum mean $`s A\sqrt{2\pi}\,a`$. The product states across the selected modes have

$$
 b_{\rm in}=2\mu_{\rm in}=\frac{2\pi A^2 M a^2}{\hbar\omega_N}.
$$

The optimal measurement for those product states loses at most $\sqrt\eta$ in average probability when applied to the actual modes. For any fixed $w$ the loss vanishes as $M=O(N)$ and the achieved lower limit is at least $F(b a^2)$. Tests approaching a constant in the square give $a^2\to1$. One can take this last limit **after** the large-$`N`$ limit. Alternatively choose a separable tent with a flat middle, using a linear ramp of width $\delta$ on each side. Normalization gives

$$
 a^2=\frac{(1-\delta)^4}{(1-4\delta/3)^2},
 \qquad D=\frac4{\delta(1-4\delta/3)}.
$$

The choice $\delta=N^{-1/2}$ for $N>4$ gives $\eta=O(N^{-1/2})$. These continuous piecewise linear tests are admitted by energy-norm closure, or approximated by smooth tests. This proves the lower limit once delivery is justified.

## 6 · A decision at one event

The product comparison has only four pure possibilities, including both signs. In one cell their span has dimension at most four. An isometry on the span packs them into two qubits with a common unused output. It can be completed to a channel on all states. At a merger of two packets the corresponding four product vectors again span at most four dimensions. Preserve their Gram matrix in the next packet and discard the common output. Induction gives the exact product-state decision at the last station, including the classical mixture. This is an application of coherent data gathering as in [Blume-Kohout, Croke and Zwolak](https://arxiv.org/abs/1201.6625). Contractivity ensures that processing the actual approximate input does not amplify the trace-distance loss. No sign or species label is supplied to a merger.

A serial sweep of all the cells would miss the deadline. For a concrete parallel arrangement take a power of two $k$ of order $\sqrt T$. Use whole square blocks of $k$ by $k$ cells inside radius $T-C(k+T/k+1)$ for a sufficiently large fixed $C$. In each block combine packets at successive square centres by a quadtree. At scale $j$ the links have length at most a constant times $2^j$. The geometric sum including bounded gate times is $O(k)$. Send the remaining packets from the block centres $\xi$ to the grid of points $\xi/k$ by simultaneous straight paths. All paths finish in at most the original block radius, meaning here the maximum distance of a participating block centre from the origin. Interpolating with the same fraction of the trip for all centres keeps them separated by at least one grid unit. Compress the resulting grid by a second tree in $O(T/k+1)$ time, with missing cells treated as empty. The fixed axial gathering distance and cell operations fit inside the reserved margin.

Thus the lost area fraction is $O(T^{-1/2})$, and one station holds a decision by $T$. The timing proof assumes arbitrary parallel channels and the ideal local receiver specified at the outset. It bounds propagation and the number of qubits retained per merger. It gives no bound on how to resolve an arbitrarily oscillatory mode with finite control resources.

## 7 · A limit that survives and a limit that moves

With only the outer locality assumption, the fixed-deadline obstruction holds even if the lower receiver cannot be built. Exact recovery of the asymptotic coefficient additionally uses that receiver. If the input were observable in advance, the spatial variation changed with a larger number of growing directions, the dispersion saturated, or the active sign came with a flag, different costs could result. The sign change here is a binary unknown. A continuous random phase is a different ensemble.

This example uses two material species. It is deliberately separate from R236's gravitational and material pair. [A different interaction bound](Cone.md) applies to a specified amplitude-only coupling, [the geometry calculation](Geometry.md) addresses a classical curved background, and [the rate test](Rate.md) addresses another observable. The flat-space coefficient above cannot be inserted into those models without a new proof.

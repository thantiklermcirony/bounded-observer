# What a propagation clock costs in the constrained model

## 1. An exact encoding and its limit

Consider a clock with $L\ge1$ links and a finite register. Set $V_0=I$, $V_{j+1}=U_jV_j$ for unitary gates $U_j$. The isometry $W=\sum_j|j\rangle\langle j|\otimes V_j$ transforms a scalar chain tensored with register identity into the gate-labelled chain. This is the [earlier clock identity](../Earlier/Collective-Clock.md). The scalar hopping amplitudes $\sqrt{(j+1)(L-j)}/2$ are those of $\sum_{\ell=1}^L X_\ell/2$ on symmetric bit strings ordered by weight. Call that matrix $J_x$. Its eigenvalues are $j-L/2$ for $0\le j\le L$. The end-site spectral weights are $\binom Lj/2^L$ with relative signs alternating between the two ends, by expanding the all-zero and all-one strings in the $X$ basis.

In the [relative rotor model](Geometry.md) use $s=b+1$ with $b\ge1$. The first pair is a source with momentum $k$. Assign each register word a distinct sign word of length $b$, requiring dimension at most $2^b$. At level $j$, put the remaining momenta at absolute value $n_j=n_0+h j$ with the chosen signs, where $n_0,h$ are positive integers. With $k=0$ the energies are exactly
$$E_j=\Omega\sqrt b(n_0+h j),\qquad \Delta=\Omega h\sqrt b.$$
Identify the scalar chain eigenbasis with these levels. Conjugating by $W$ gives
$$
\mathcal E_{\rm code}=E_c I+
\frac{\Delta}{2}\sum_{j=0}^{L-1}\sqrt{(j+1)(L-j)}
\big[|j+1\rangle\langle j|\otimes U_j+\text{adjoint}\big],
\quad E_c=\Omega\sqrt b(n_0+hL/2).
$$

For a site-zero start the mean expansion momentum is $E_c$ and its variance is $\Delta^2 L/4$. The mean material density is $(E_c^2+\Delta^2L/4)/(24KV^2)$ at volume $V$. Increasing $n_0$ shifts expansion and density while leaving transfer probabilities at a fixed volume ratio unchanged. The positive energy offset has gravitational consequences.

There is an important qualification. With physical rotor observables held fixed, different gate lists enter through the code map, which includes the products $V_j$. A final decoded register measurement can itself contain the answer. Unitary equivalence realizes the abstract chain and its gravitational load. It supplies no fabrication of the algorithm using only free, momentum-diagonal motion. In particular it cannot evade [the phase obstruction](Geometry.md). General hopping weights require their shifted spectrum to fit the available rotor levels with enough degeneracy. An equally spaced spectrum was used explicitly here.

## 2. A change in the physical source spoils perfect arrival

Keep the same encoding and set $k\ne0$. The scalar eigenvectors and weights persist but the energies become $E_j(k)=\Omega\sqrt{k^2+b(n_0+hj)^2}$. At a volume change $u=\Delta\alpha$ the arrival probability is
$$
P_k(u)=\left|2^{-L}\sum_{j=0}^L(-1)^j\binom Lj e^{-iuE_j(k)}\right|^2 .
$$
At $k=0$ this is $\sin^{2L}(\Delta u/2)$ and reaches one at $`u_*=\pi/\Delta`$. For $k\ne0$ every adjacent gap is strictly positive and strictly smaller than $\Delta$ by differentiation. Perfect transfer requires alignment of every phasor, hence an odd multiple of $\pi$ for every adjacent phase difference. This is impossible for $`0\le u\le u_*`$. No assertion about arbitrarily late recurrence is needed. The modified Hamiltonian generally contains longer-range terms in the encoded site basis. It is not a constant rescaling of the original chain for $L\ge2$.

## 3. Expansion readout and loss of coherence

Return to $k=0$. Assume a **nonselective** Gaussian measurement of $\mathcal E$ with Kraus density
$$M_y=(2\pi\sigma^2)^{-1/4}\exp[-(y-\mathcal E)^2/(4\sigma^2)].$$
This is an additional instrument, with no model here for the cost of implementing it. At fixed $V$ the corresponding expansion resolution is $\sigma/(12KV)$. Integrating over the unread result multiplies coherence $j,l$ by $\exp[-\Delta^2(j-l)^2/(8\sigma^2)]$ by completing the square. Since the measurement commutes with the free generator, its location before the final test is irrelevant. At $`u_*`$ all contributing phases align. Summing over the level difference and using the binomial convolution gives
$$
P_{\rm end}(\sigma)=4^{-L}\sum_{r=-L}^L
\binom{2L}{L+r}\exp[-\Delta^2r^2/(8\sigma^2)].
$$
It is the maximum over all readout slices by the triangle inequality. An exact unread measurement leaves only $r=0$, giving $\binom{2L}{L}/4^L$, for example $0.16118$ at $L=12$. The measurement changes no energy populations. It suppresses the interference responsible for the clock transfer. The same precise measurement removes the pointer phase of [the separate physical experiment](Geometry.md) because its two frequencies at fixed signal are distinct. Reading and using the energy outcome is a different decision problem.

## 4. The ladder also exists without a block restriction

For comparison, retain **all** homogeneous $U(3)$ directions and use the normalized trace kinetic metric. In $(\mathbb C^3)^{\otimes n}$ for $n\ge2$, restrict to tensors symmetric in the first $n-1$ factors and orthogonal to the fully symmetric part. Both conditions are preserved by $U^{\otimes n}$. Matrix coefficients on this subspace have Laplace eigenvalue $3n^2$.

To check it, take a Hermitian basis orthonormal under $\mathrm{Tr}(AB)/3$. Completeness gives $`\sum_a T_a\otimes T_a=3\,\mathrm{Swap}`$ by contracting entries, and $\sum_aT_a^2=9I$. Thus the positive Laplacian applies $`9nI+6\sum_{i<j}\mathrm{Swap}_{ij}`$ to the input tensor. Swaps within the first $n-1$ act identically. The sum of swaps with the last slot is $-I$ on the chosen subspace since averaging these swaps together with identity gives the full symmetrization there. The result is $9n+6[(n-1)(n-2)/2-1]=3n^2$.

For each occupation vector $(a,b,c)$ of sum $n$ with $a,b\ge1$, take a tensor symmetric in the first $n-1$ factors with last factor basis vector 2 and the given total occupations. Subtract its fully symmetric projection. The remainder is nonzero because an exchange with a factor of type 1 changes the original vector. The diagonal matrix coefficient of its normalized remainder has a distinct weight under right multiplication by diagonal unitaries. Haar invariance gives mutually orthogonal coefficients, each nonzero by its value at identity. There are at least $n(n-1)/2$ such modes at that level.

The expanding branch therefore has equally spaced levels $`6\sqrt{K/\kappa}\,n`$ with sufficient degeneracy for any fixed finite register at large $n_0$. This is an alternative spectral embedding. It does not by itself give the product pointer observables of the block model or remove the cost of decoding.

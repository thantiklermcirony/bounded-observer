# One register, a whole time window

**Daniel John Murray · R249 · Finite numerical certificate**

[Apparatus](Apparatus.md) · [Clock proof](Clock.md) · [Integer calculation](certificate.py) · [Output](certificate.txt) · [Verification](Checks.md)

## 1 · The claim

Choose 256 flight layers, 160 preparation layers, 160 collection layers and one write. Use the normalized sine profile on 321 sites at both ends with shared static phases. The clock has positions 0 through 2308, a write at 577, entrance strengths $4/25,2/5$ and every later strength one. The message begins at one site. The full time-independent Hamiltonian has the form specified in [Apparatus](Apparatus.md), with hopping units and $\hbar=1$.

**For any one inspection time in the entire interval $[336,577]$ the probability of an intact qubit in the stationary register is at least 0.992657353.** This includes the correlations of a message entangled with an external reference. The alternate outcome is a blank. The guarantee is conditional on the exact model, including its intended couplings and initially empty channels. Physical performance in a laboratory remains unknown.

| Check | Conservative bound |
|---|---:|
| Clock at or past the write | at least 0.998741802 |
| Signal accepted given a completed write layer | at least 0.993907885 |
| Intact output, calculated before rounding the factors | at least 0.992657353 |

The headline uses the unrounded enclosures. The [formal arithmetic](Record.lean) uses the two displayed lower bounds and concludes the slightly weaker 0.99265. The full layout contains [232,337,573 possible carrier positions](resources.txt). The proof reduces the calculation to the invariant path, avoiding a simulation on that whole layout.

## 2 · Reproducing the continuous-time enclosure

Remove the scalar energy shift and rephase the path basis so the generator $B$ in the evolution equation is real skew-symmetric with positive subdiagonal $g_j$ and negative superdiagonal $-g_j$. These changes preserve the measurement. All numerical bounds in this section apply to this rephased vector. Its norm is one and $`\|B\|\le2`$.

The [certificate](certificate.py) advances the vector in increments $h=1/2$ via the degree-17 exponential polynomial. Represent entries by integers divided by $S=2^{47}$. Within each step add successive terms obtained from the previous term by applying $B/(2k)$ and rounding down on the integer grid, $k=1,\ldots,17$. The coefficients of $25B$ are integral. The signed integer operations in the update are exact before floor division. The script checks operand bounds before each use. In particular, input absolute values below $5S$ bound the numerator by $250S<2^{63}$. Sums of squares use arbitrary-length integers.

Every rounding contributes less than $\sqrt{2309}/S$ in vector norm. Its further propagation in the polynomial costs a sum of factors bounded by $e<3$, because the successive norms are bounded by $1/k$. Starting a step at norm at most two, the truncation error is at most $6/18!$. Exact evolution has norm one as an operator, so after all 1,154 advances the accumulated norm error is bounded by

$$
 E=1154\left(3\cdot17\sqrt{2309}/S+6/18!\right)<2.1\times10^{-8}.
$$

This also proves inductively that the norm at the start of each step stays below two. The small rational upper approximations for square roots in the script preserve the displayed bound.

For the exact rephased vector the norm of its second derivative is constant, equal to $`\|B^2|0\rangle\|=a\sqrt{a^2+b^2}`$ with $a=4/25,b=2/5$. Between adjacent grid times, linear interpolation of the true endpoint vectors differs from the actual vector by at most $h^2 a\sqrt{a^2+b^2}/8$ in norm. This follows by integrating the second derivative against the zero-endpoint Green kernel on that interval. Its absolute kernel integral at offset $s$ is $s(h-s)/2$. Orthogonal projection onto the late positions $0,\ldots,576$ is contractive. The norm of the interpolated projection is at most the larger endpoint norm.

Let $z$ be the largest sum of squared integer entries at those positions over all grid times from 336 to 577. The probability of being late at **any** chosen time in the interval is at most

$$
 \left(\sqrt z/S+E+h^2 a\sqrt{a^2+b^2}/8\right)^2 .
$$

The sine port probability is at least $1-256(355/113)^2/(4\cdot322^2)$ by the earlier estimate and $\pi<355/113$. Multiplying it by one minus the late-probability bound yields the certificate. This finite design uses different entrance strengths from the large-distance proof.

## 3 · Attempts to expose an error in the reduction

[Direct evolution](direct.py) builds the individual position edges, including the stationary memory on the unique write link, for smaller instances. It checks coordinate uniqueness and edge length, verifies each layer is isometric, evolves both components of a Bell pair and compares the intact output weight and the reference overlap with the factorized formula. It also tries a mismatch of the preparation phases. All [300 comparisons](direct.txt) passed. These floating-point checks cover small sizes only.

The second [matrix calculation](clock.py) checks the moment identities on finite paths, including the end terms. At four times it computes the finite certificate's clock probabilities by a different evolution method. It also compares the tuned clock with a uniform chain and a fixed entrance as the length grows. The [table](clock.txt) illustrates the difference between the first inspection time and a much later one.

A check using a single physical receiver could compare the first visible record as a function of width, travel distance and a controlled drift of the transverse phases. The prediction is for the fully specified circuit. Imperfect components or environmental coupling can also change the readout. This test alone cannot establish a universal geometry.
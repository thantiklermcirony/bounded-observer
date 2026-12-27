# What can a finite recording settle?

**R257 · A lower limit on information and a positive test**

[Guide](README.md) · [The two graphs](Pair.md) · [Energy filter](listen.py) · [Numerical results](listen.txt)

## 1 · No universal number of early derivatives

Place $2m$ additional two-channel sites in a line in front of $U$ in both graphs, with zero onsite terms and unit hoppings $I$. Move the observer to the end of the line. At a regular twist, attaching one site sends the port Green matrix $G(0)$ to $-G(0)^{-1}$ by block elimination. A pair restores it exactly. The static sign projectors therefore still agree. At a corner the two zero-energy eigenvectors of the pole case extend by alternating zero and signed copies along the added line. The gapped example still has no zero eigenvalue. This follows directly from the end recurrence, which for even length leaves the old hub equations unchanged. A uniform gap over all lengths is not asserted.

For the new port isometry $B$ the moments are $B^\dagger h^k B$. Every term is a walk of length $k$ from the port back to the port, counting onsite factors as steps. The first differing walk must travel $2m$ links to the old port, use a differing onsite entry and travel $2m$ links back. Thus all moments through $4m$ agree exactly, for all twists. At order $4m+1$ the difference is $I$ by the unique shortest path. This proves a size-dependent obstruction even when the observer can choose the loop settings.

For both models $`\|h\|<13`$ uniformly in $m$. The block joining the outer sites to the hub has norm $\sqrt{90/16}$. Before joining, the outer sites have norm at most 9 and the remaining line and hub have block row and column sums at most 3. Taylor expansion with the integral remainder for the unitary time evolution gives, for $|t|\le L$,

```math
\|B^\dagger(e^{-ith_1}-e^{-ith_0})B\|
\le \min\left(2,\frac{2(13L)^{4m+1}}{(4m+1)!}\right).
```

At $L=1$ and 32 added links the upper bound is less than $6.2\times10^{-19}$. This is an analytical error bound. It is below ordinary double precision. For every fixed observation time and positive error tolerance there is a pair of graphs within that tolerance for the entire return signal. The extra sites are part of the system. Fixed graph size, a known gap or a known residue can change the answer. An exact analytic signal over a time interval would contain all derivatives.

## 2 · A dimension-independent test for low energy

For one normalized channel let $\mu$ be its positive spectral measure of total mass one. In the free case this is the return amplitude measure. For the interacting case use the expectation of the fermion anticommutator with the creation operator at time zero. Its Fourier frequencies include both signs. Set

```math
a_\eta=-\eta\,\mathrm{Im}\, G(i\eta)
=\int\frac{\eta^2}{\eta^2+E^2}\,d\mu(E)
=\eta\int_0^\infty e^{-\eta t}\mathrm{Re}\,\int e^{-iEt}d\mu(E)\,dt .
```

This is a low-energy spectral test. A static cancellation between particle addition and removal cannot cancel these nonnegative terms. For $\delta>0$ let $r=\eta^2/(\eta^2+\delta^2)$. Writing $w_\delta=\mu(|E|<\delta)$ gives

$$
a_\eta\le r+(1-r)w_\delta .
$$

The [finite sum inequality](Record.lean) follows by bounding the integrand by 1 inside the interval and by $r$ outside. If the finite recording to time $L$ gives $b$, with additional total error $\epsilon$ after filtering, then

$$
w_\delta\ge\max\left(0,\frac{b-e^{-\eta L}-\epsilon-r}{1-r}\right).
$$

A strictly positive bound certifies spectral weight in the interval. No single choice proves a pole precisely at zero. The same formulas hold for a matrix when tested on a fixed unit vector. They concern the probed subspace only.

## 3 · A setting that separates the two undelayed graphs

At a corner take $\eta=0.1$, $\delta=1/3$, $L=40$. For the zero example $a_\eta\le9/109$. For the pole example $a_\eta$ is at least the zero-mode weight $0.447155\ldots$ for either port orbital. Truncation contributes at most $e^{-4}<0.02$. Allow another 0.05 in the normalized filtered result. A threshold of **0.25** separates the two cases even with both errors.

| System | Calculated finite reading | What the noiseless reading certifies |
|---|---:|---|
| Pole | 0.44123631 | At least 0.37098 of the weight lies strictly below $1/3$ in absolute energy |
| Zero | 0.01132195 | No positive lower bound at this cutoff |

The second reading on its own does not establish a gap. The gap bound is a property of the specified rival Hamiltonian. The [test](listen.txt) uses exact integrals of the calculated finite spectra with numerical eigenvalues. All times and tolerances are in the chosen model units. Experimental systematics would have to be bounded separately.

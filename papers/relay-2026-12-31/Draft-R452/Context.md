# What does a Poisson record establish?

**Bounded Observer R452 · Literature and scope**

**Two sources give the same drift.** For a laboratory observable $A$, a sign flip $Z=Z^\dagger$ with $Z^2=I$ and rate $\lambda$ gives

$$
\mathcal L(A)=i[C,A]+\lambda(ZAZ-A)
             =i[C,A]-\tfrac12[[A,\sqrt\lambda Z],\sqrt\lambda Z].
$$

The second expression is also the drift in [Gough's Wiener noise example, §5.1.1](https://arxiv.org/pdf/math-ph/0511046#page=13). This identity holds even when $C$ and $Z$ fail to commute. Agreement with the Poisson model on laboratory records alone cannot identify a unique microscopic source. Claiming a readable list of individual kicks would require specifying and testing a source readout.

**Free noise and several readings.** [Mancino, §4](https://www.numdam.org/item/RSMUP_1994__91__199_0/) constructs unitary dilations of uniformly continuous quantum dynamical semigroups using free noise on full Fock space. This is the relevant precedent for the ordered stack. In a different, bosonic reservoir, [Dereziński and De Roeck, Theorems 5.4 and 5.7](https://arxiv.org/pdf/math-ph/0610054#page=17) obtain a weak coupling limit including products with a fixed finite list of observable insertions. For R452 the comparison must cover the joint distribution of recorded outcomes, including disturbance. Convergence for each fixed list leaves open uniformity as the number of readings grows.

**What finite means.** [Trivedi, Malz and Cirac, Theorems 1–3](https://arxiv.org/pdf/2107.07196#page=4) bound finite-time errors for frequency cutoff and discrete bosonic bath approximations under regularity assumptions. Even one oscillator permits unlimited occupation. Here $m$ frequency labels and maximum stack depth $k$ give dimension $\sum_{j=0}^k m^j$. With negative frequencies the empty stack can be stationary under the free reservoir Hamiltonian while lying above its ground energy.

**Why a limit is necessary.** From the plus eigenstate of $X$, survival loss under the target law is $\lambda t+O(t^2)$. Every bounded autonomous Hamiltonian with a product launch gives $O(t^2)$. See [vom Ende, Theorem 1](https://arxiv.org/pdf/2211.08351#page=4). [Nakabayashi's 2026 preprint](https://arxiv.org/abs/2606.19510) obtains $o(t)$ even for lower-bounded total Hamiltonians with finite mean energy for every pure laboratory launch and the fixed environment. Bandwidth, coupling strength and energy above the spectral floor therefore matter when comparing successive approximations.

# Which errors in a clock matter to a detector?

**Daniel John Murray · Bounded Observer R416 · 30 December 2026 · Mathematical context for review**

[Guide](README.md)

A clock can pass every threshold test to within one percentage point while predicting the wrong outcome with certainty for a spinning qubit. The distinction comes from the choice of test. Here are two exact examples and their relation to earlier work.

## The two distributions in a reading

Let $p$ be a probability law on delays of $0,\ldots,d$ ticks, $d\ge1$, chosen independently of the prepared system. Its frequency response is
$$
 G_p(\theta)=\sum_{j=0}^d p_j e^{ij\theta}.
$$
At integer ticks, phases differing by $2\pi$ give identical sequences. Opposite frequencies also have the same real response. [Boixo, Knill and Somma, §2.2](https://www.rintonpress.com/xxqic9/qic-9-910/0833-0855.pdf#page=5) use the characteristic function of a random evolution time to bound residual coherence. Their integer-time analysis uses one frequency period. Here the **signed real part** matters. Two responses of modulus one can have opposite signs.

The second distribution belongs to the physical signal. For stationary $\rho$, binary Hermitian $A$ with $A^2=I$ and time-independent Hamiltonian $H$, the real autocorrelation at tick $j$ is a cosine mixture. In a common eigenbasis of $\rho,H$, give phase $(E_a-E_b)\tau$ weight $\rho_a|A_{ab}|^2$ for tick duration $\tau$ and $\hbar=1$. The weights sum to one. [Alhambra, Riddell and García-Pintos](https://arxiv.org/pdf/1906.11280#page=3) use these gap weights in studying equilibration. Two sharp Lüders readings have this product mean since their signed first update is $(A\rho+\rho A)/2$. Averaging over delays integrates $`\mathrm{Re}\,G_p`$ against the gap weights. A maximally mixed qubit with $A=Z$ and $H=\theta X/(2\tau)$ gives flip probability $`(1-\mathrm{Re}\,G_p(\theta))/2`$.

## Two ways calibration can miss a reversal

**Thresholds.** For laws $p,q$ put $T_k=\sum_{j=k}^d(p_j-q_j)$. Summation by parts gives
$$
 \mathbb E_p f-\mathbb E_q f=\sum_{k=1}^d T_k(f_k-f_{k-1}).
$$
Hence the largest absolute discrepancy over monotone $[0,1]$ tests is $\max_k|T_k|$, attained by a step. This is the discrete one-dimensional variation bound. See [Aistleitner and Dick](https://arxiv.org/abs/1406.0230) for general discrepancy and variation inequalities.

Choose $T_k=(-1)^{k+1}/d$ for $1\le k\le d$, with $T_0=T_{d+1}=0$. The differences $T_j-T_{j+1}$ have positive mass one on odd indices and negative mass of magnitude one on even indices. Take these two parts as $p,q$. The flip test at $\theta=\pi$ is the odd-index indicator. Its discrepancy is one, attaining the bound $d\max|T_k|$ over arbitrary $[0,1]$ tests. Take $d=100$ for the opening example.

**Moments.** Separately condition a fair $\mathrm{Binomial}(d,1/2)$ on even and odd outcomes. The difference of their generating polynomials is $2^{1-d}(1-z)^d$. Applying $`(z\,d/dz)^k`$ at one proves equality of moments for $`k<d`$. This finite-difference cancellation is exactly the one in [Michael et al., Eq. 8 and Appendix B](https://arxiv.org/pdf/1602.00008#page=15) for bosonic code populations after rescaling photon number. Here the weights describe delays. At $z=-1$ the difference is two, again giving opposite certain outcomes. At $\theta=\pi+\epsilon$ the absolute flip discrepancy is $|\cos(d\epsilon/2)\cos^d(\epsilon/2)|$. A phase error of $\pi/d$ already erases this contrast.

These are finite model comparisons. Transferring a calibration to a physical instrument requires checking which frequencies its observable actually samples.

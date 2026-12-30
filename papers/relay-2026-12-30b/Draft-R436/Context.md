# What a second Bell test can inherit from the first

**Daniel John Murray · Bounded Observer R436 · Context and checks for review**

[Guide](README.md) · [Numerical check](refresh.py) · [Transcript](refresh.txt)

## Established comparisons

With an initially maximally mixed hidden register, the probability $q$ of the expected Bell outcome is [Schumacher's entanglement fidelity, Section 4](https://arxiv.org/pdf/quant-ph/9604023#page=13) for the maximally mixed active input after correcting the target unitary. [Liu, Shang, Yu and Zhang, Section III](https://arxiv.org/pdf/1910.13730#page=2) use the corresponding Choi state for process verification. In [R427](../Draft-R427/Echo.md) the complementary probability measured the squared distance from the spectator-only subspace. A persistent hidden register changes the probability of a whole sequence.

The classical formula has a direct precedent. [Ta-Shma and Zadicario, Theorem 1, equation (1)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol317-approx-random2024/LIPIcs.APPROX-RANDOM.2024.31/LIPIcs.APPROX-RANDOM.2024.31.pdf#page=1) bound confinement of a stationary expander walk to specified sets. Equal densities $q$ give exactly $q[\lambda+(1-\lambda)q]^{N-1}$. A diagonal hidden flag with a pass projection realizes the same question.

[Ben-Aroya, Schwartz and Ta-Shma, Definition 1.2](https://arxiv.org/pdf/0709.0911#page=1) use contraction orthogonal to identity for quantum expanders, with an additional regularity condition on the channel. [Laneve, Tacchino and Tavernelli](https://arxiv.org/abs/2210.10188) study monitored quantum hitting times. [Girotti, Garrahan and Guţă](https://arxiv.org/abs/2206.14223) bound fluctuations of measurement statistics in quantum Markov processes. Here the quantity is the finite probability of passing every test under a specified intervening channel.

## Why the same formula survives a matrix filter

For a predetermined sequence, let the unnormalized hidden pass map at step $i$ be $X\mapsto M_i X M_i^\dagger$. Write $M_i=V_i|M_i|$ with a unitary extension of the polar factor. Set $J_i X=|M_i|^{1/2}X|M_i|^{1/2}$ and $`q_i=\|J_i I\|_2^2`$. The $J_i$ are self-adjoint contractions in normalized Hilbert–Schmidt norm since $`\|M_i\|_{\rm op}\le1`$.

For $T_i=\Phi_i\circ\mathrm{Ad}(V_i)$ and $\Pi X=\tau(X)I$, split $T_i=(1-\lambda_i)\Pi+\lambda_i S_i$. For $\lambda_i>0$, $S_i$ fixes identity and equals $T_i/\lambda_i$ on the invariant traceless subspace. It is a Hilbert-space contraction. No positivity of $S_i$ is needed. At zero contraction $T_i=\Pi$. The rank-one term $J_{i+1}\Pi J_i$ has norm $\sqrt{q_i q_{i+1}}$. Splitting each pass into its two $J_i$ factors and bounding the two end vectors gives
$$
 \Pr(\text{all pass})\le
 \sqrt{q_1q_N}\prod_{i=1}^{N-1}
 \left[\lambda_i+(1-\lambda_i)\sqrt{q_iq_{i+1}}\right].
$$
This reproduces the classical unequal-density expression for common $\lambda$. The proof needs the stated refresh map on the surviving hidden state after each pass.

**A diagnostic distinction.** Dephase two hidden bits, send $(a,b)$ to $(b,c)$ with $c$ fresh and fair, and pass only on $00$. Twice applying this unital channel gives complete mixing, so every traceless eigenvalue is zero. Yet two passes have probability $1/8$ from uniform launch, twice the independent value $1/16$. One traceless direction is transferred without shrinkage. A singular-value bound is essential to this argument.

[Memory-assisted discrimination](https://arxiv.org/abs/0803.3237) permits a richer protocol than repeated Bell tests. The converse here uses a particular alternative whose entirely clean histories have exactly the matched accessible dynamics. It requires no hidden access or additional refresh opportunities. The sharp error is the joint normalized Hilbert–Schmidt evolution error. An active-only scalar response can be smaller. No priority claim is made.

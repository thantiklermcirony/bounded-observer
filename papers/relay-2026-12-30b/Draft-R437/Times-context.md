# What two clock settings can identify

**Daniel John Murray · Bounded Observer R437 · Antecedents and scope for review**

[Guide](README.md) · [Clock experiment](Clock.md) · [Checks](times.py) · [Output](times.txt)

## Established ingredients

The probability of passing a single corrected Bell comparison, for a fixed hidden launch, is [Schumacher's entanglement fidelity, §4](https://arxiv.org/pdf/quant-ph/9604023#page=13) on maximally mixed active input. [Liu, Shang, Yu and Zhang, equation (6)](https://arxiv.org/pdf/1910.13730#page=2) express gate verification through the corresponding Choi-state overlap. R437 keeps the same hidden register across visits. Passing once can move it to a state that fails next time.

The target Hamiltonian block has an established interpretation. [Ticozzi and Viola, Corollary 3, equation (22)](https://arxiv.org/pdf/0705.1372#page=7) give conditions for a noiseless subsystem. With dissipators absent, their protected block has additive Hamiltonian and zero coupling to its complement. Here the active tensor factor and its candidate generator $K$ are specified in advance. The question is how much of the hidden space supports that particular motion. A scalar shift of $K$ can always be absorbed in the hidden generator.

## Why the clock matters

[Holzäpfel, Baumgratz, Cramer and Plenio, pp. 6–7](https://arxiv.org/pdf/1411.6379#page=6) combine two reconstructed unitaries to obtain evolution over a short difference of times. [Wu, Wang and Huang, Proposition E.1](https://arxiv.org/pdf/2607.27520v2#page=33) give the precise irrational-ratio argument for known real matrix exponentials in a classical model. Integer combinations of the lags are dense. That step concerns exact transition operators. In R437 the extra work is to infer a common invariant space from the repeated Bell experiment. The corrected unitaries themselves need not form a one-parameter group when $H$ and $K\otimes I$ do not commute.

[Thiel et al., equation (2)](https://arxiv.org/pdf/1906.08112#page=2) identify exceptional sampling periods in a monitored quantum walk where distinct energies give the same phase. In the Bell comparison the relevant frequencies are differences between an eigenvalue of $H$ and one of $K$. For each fixed finite pair of generators a single absolutely continuous draw of the wait, reused thereafter, separates those distinct frequencies almost surely. The excluded values form a countable union of resonance sets. Two prescribed waits of irrational ratio separate them jointly for **every** finite pair, even one chosen after the waits are announced.

## What can be measured

The kernel at depth $h$ is an exact statement about an operator. Its normalized dimension is the limiting survival probability from a maximally mixed hidden launch. One finite survival frequency does not identify the projector. Estimating this limit requires repeated preparations or other justified sampling assumptions. The [near-resonance example](times.txt) illustrates why exact identifiability alone gives no uniform finite precision guarantee for unbounded generators.

# How much memory does the examiner need?

**Daniel John Murray · Bounded Observer R439 · Related work and scope for review**

[Guide](README.md) · [Two-path checks](pairs.py) · [Output](pairs.txt)

## A direct precedent for one coherent qubit

[Roy, Srivastava, Giarmatzi and Gilchrist, Theorem 2](https://arxiv.org/pdf/2604.01482#page=4) establish informationally complete probes for arbitrarily many intermediate interventions using one persistent qubit and a final measurement. Their equations (7)–(11) isolate interference terms using phases and independent generalized Pauli operators. [Pedernales et al.](https://arxiv.org/pdf/1401.2430#page=2) earlier used a single qubit and two readout axes to measure multitime correlations.

For a port of dimension $a$, ordinary unitary conjugations span only $1+(a^2-1)^2$ dimensions. See [Milz, Pollock and Modi, §III B 1](https://arxiv.org/pdf/1610.02152#page=5). In R439 a conserved path label selects two independently specified sequences. The off-diagonal block contains maps $X\mapsto V X W^\dagger$, whose unitary basis pairs span all $a^4$ dimensions. These terms are recovered from correlations. Individually they need not be physical operations.

With the requisite preparations and final measurements, exact agreement across this family determines the process under arbitrary interventions. This transfers the [R438 stationary device bound](../Draft-R438/Process.md) to a smaller examiner. The underlying rank argument is related to [Bisio et al., Theorem 2](https://arxiv.org/pdf/1006.1780#page=2). Their [later memory-cost analysis](https://arxiv.org/pdf/1112.3853#page=5) allows classical assistance. Exact spanning alone guarantees neither few settings nor accuracy from finite samples.

## Related closed devices

[Seth Douglas](https://arxiv.org/abs/2609.18267) gives a closely related dimension and initial entropy region for a closed device serving arbitrary adaptive users at vanishing error, including a dephasing example. The unrestricted vanishing-error case has direct precedent. R439 asks what changes when a finite laboratory must keep its own records, or when a two-path examiner can demand finer precision.

## What the entropy counts

[Rybár and Ziman](https://arxiv.org/pdf/0808.3851#page=3) show that random-unitary channels can repeat their single-use behavior while retaining correlations between outputs. [Pirandola, Laurenza and Banchi, §VI](https://arxiv.org/pdf/1807.00784#page=8) represent correlated channel choices by a control register over entire histories.

For orthogonal Pauli choices with probabilities $P$, a Bell input gives orthogonal output labels. See [Sacchi, §III](https://arxiv.org/pdf/quant-ph/0506072#page=4) and the entropy-exchange equality in [Buscemi, Chiribella and D’Ariano, equation (13)](https://arxiv.org/pdf/quant-ph/0611070#page=6). With independent uses the joint label entropy is $nH(P)$. [Shannon, Theorems 3–4](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=13) give the corresponding logarithmic list size for any fixed probability mass strictly between zero and one.

R439 also asks how much of that distribution a **closed examiner of dimension $d$** can resolve at fixed positive error. The comparison with $\log_2 d$ concerns worst-case requirements over a preset family, counting all the examiner's retained records and program. This is a different resource question from the Shannon entropy of the noise or the cost of specifying the intervention gates. [Zambon and Soares-Pinto, equation (24)](https://arxiv.org/pdf/2609.17870#page=6) distinguish restricted probes from optimization over all probing networks.

Unbounded classical records would change the test. Fresh $|+\rangle$ preparations and an $X$ measurement each tick reveal a sequence of $I$ or $Z$ choices. A known list of $m$ histories passes a list-membership test with certainty. Independent fair choices pass it with probability at most $m/2^n$.

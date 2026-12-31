# How much room does a shared past take?

**Bounded Observer R528 · From the [one-bit theorem](Record.md) to a stored history**

A reusable one-bit display can answer a long succession of questions about the present. How large must a system be if, after all the writing has finished, several people can still ask about any part of the past? The difference lies in what has to remain available at the same instant.

## The experiment that would justify the count

A source draws $n$ independent fair bits $X$. There are $k\ge2$ separated memories $M_j$ in an arbitrary finite joint quantum state conditional on the history. After writing ends, select an index and a pair of readers independently of the history and stores. Give the two readers the index, their roles and the fresh pure signal prescribed by that bit. Ask the six-edge questions of [Record](Record.md). A different run may ask about another index. The memory state before selection is common to these counterfactual choices. The source may consult its original history to prepare the signal. No other history-dependent message, lookup, old signal, or accessible copy is allowed outside the counted stores. Any such resource has to be included.

For each index and each reader use one tested pair containing it. Require the branch-zero local hidden state assumption in the required direction, after averaging over all the other bits. Separable memories conditioned on the complete history suffice. The question may consume the store. This is random access to a freshly sampled archive, with one question per copy.

For reader $j$ and index $i$ let $E_{ij}\le1/2$ be a valid upper bound on that memory's optimal bit error. For example take the smaller of $1/2$ and $7.012969\sqrt{\Delta_{ij}}$ under the pure signals. Here $\Delta_{ij}$ is the population deficit of the chosen pair at that index. The [independence bound](Pure.md) needs independence **after conditioning on just the queried bit**. Common previous history can violate that assumption. The asymptotic coefficient in [Sharp](Sharp.md) cannot be inserted as a finite certificate.

## Two counts

Let $h$ be binary entropy in bits, with $h(0)=0$. Write $c_j=\sum_i h(E_{ij})$. The following bounds hold together.

$$
\boxed{\displaystyle
\log_2\dim M_j\ge n-c_j,\qquad
\mathcal C=\sum_j S(M_j)-S(M_1\cdots M_k)
\ge (k-1)n-\sum_j c_j .}
$$

Here $S$ is von Neumann entropy in bits. Total correlation $\mathcal C$ is always nonnegative. No simultaneous decoding of different bits is assumed.

**Proof.** This is the [quantum random access argument of Nayak](https://arxiv.org/abs/quant-ph/9904093) applied to the new error witness. Data processing for the local guess and the binary error indicator give $H(X_i|M_j)\le h(E_{ij})$. By the chain rule and strong subadditivity, $H(X|M_j)\le c_j$. The entropy of the fair history is $n$. Thus $I(X:M_j)\ge n-c_j$, and this classical to quantum information is at most $S(M_j)\le\log_2\dim M_j$.

Expand the entropies to obtain

$$
\mathcal C=\mathcal C(M_1,\ldots,M_k|X)
+\sum_j I(X:M_j)-I(X:M_1\cdots M_k).
$$

The conditional term is an average of nonnegative total correlations, and the last term is at most $H(X)=n$. This proves the second bound. If only the uniform mean deficit $D$ is available across all selected reader-index entries, concavity gives $`\sum_j c_j\le kn\,h(\min\{1/2,7.012969\sqrt D\})`$. A uniform average here counts reader-index entries, which can weight some tested pairs twice.

**Both minima at perfect performance are exact.** Each store needs dimension at least $2^n$. Each bit has a pair of orthogonal local supports, and histories differing at any bit therefore occupy orthogonal supports. Each reader could decode the whole word by one measurement, even if the original question procedures differ. Giving each a copy of the same orthogonal word attains both minima and all the ideal scores. The full memory dimension is then $2^{kn}$, with only $2^n$ populated words across the joint archive. At $n=16,k=3$ the minima are 65,536 dimensions per store and 32 bits of total correlation.

## The physical accounting

Assume noninteracting memory Hamiltonians at the time of comparison and a common temperature $T>0$ as reference. Write $\tau_j$ for each local Gibbs state. The excess free energy relative to their product is

```math
\frac{F(\rho)-F(\bigotimes_j\tau_j)}{k_{\rm B}T\ln 2}
=D_2(\rho\|\bigotimes_j\tau_j)
=\mathcal C+\sum_j D_2(\rho_j\|\tau_j)\ge\mathcal C .
```

$D_2$ here denotes ordinary relative entropy with base-two logarithms. The identity follows by expanding the tensor-product logarithm. See [Huber et al.](https://arxiv.org/abs/1404.2169) and [Bruschi et al.](https://arxiv.org/abs/1409.4647) for the thermodynamic setting. With completely degenerate memory levels and the minimal exact archive, the local states are uniform. The free-energy inequality is then an equality. This is a state comparison against specified equilibrium references. It supplies no inevitable heat bill per observation, no implementation of a cycle and no source of an initial temperature difference. Pre-existing blank registers, external correlated resources, interactions and source bookkeeping all matter for process costs.

**Where the inference stops.** If the index is disclosed before writing, each reader can keep just that bit. If earlier bits become inaccessible, a rolling display can work again. If the other signals stay in storage as entangled pairs, they can violate the source condition on a later product trial. All three ways of changing the experiment break the inference from separate good performances to a common physical archive. None of these counts selects a material observer, spacetime dimension, arrow of time, life or experience.

[Calculations](trial.py) · [Examples](trial.txt) · [Formal coverage](Kernels.md)

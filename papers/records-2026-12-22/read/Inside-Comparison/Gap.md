[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Gap.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From two answers to a chain of births and deaths

[Guide](README.md) · [Block test](Witness.md) · [Partial access](Fragment.md) · [Local Lean proof](../../collection/Inside-Comparison/Repair.lean) · [Calculation](../../collection/Inside-Comparison/gap.py) · [Transcript](../../collection/Inside-Comparison/gap.txt)

Could two neighbouring answers have come from one fixed comparison? The strongest test that never rejects either ideal answer gives a projector. Sum that projector over a line. A change of coordinates turns the sum with a minus sign into the generator of a reversible process in which pairs of boundaries appear, disappear or move. Its entire relaxation spectrum follows from one interference probability **once the line and clock convention are specified**.

## 1. What the test selects

In the sum and difference basis put $p=(a,b)$, $q=(a,-b)$ with $a^2=(1+v)/2$, $b^2=(1-v)/2$, positive $a,b$ and $`0<v<1`$. Here $v=\langle p,q\rangle=1-2D$ for difference-port probability $D$. The [two-site test](Witness.md) has rejection operator

$$
h=|u\rangle\langle u|+|w\rangle\langle w|,\qquad
u=(|01\rangle-|10\rangle)/\sqrt{2},\qquad
w=\frac{b^2|00\rangle-a^2|11\rangle}{\sqrt{a^4+b^4}}.
$$

If a two-site rejection effect $0\le F\le I$ never rejects either $pp$ or $qq$, its positive square root kills both. Thus $F=hFh\le h$. This bound is attained by $h$ itself, pointwise for every input density matrix. It requires no prior on errors. The principle chooses the largest rejection probability, leaving open the way a measurement changes the state.

Use a line of $k\ge2$ sites, open ends, equal unit weights, $H=\sum_{i=1}^{k-1}h_{i,i+1}$. The kernel is exactly the span of $p^{\otimes k},q^{\otimes k}$ by the invertible basis argument in [Witness](Witness.md). This $H$ tests a block **after** comparison. The [Hamiltonian that makes the comparison](Carrier.md) acts on different variables.

## 2. Read it as a classical update

Let $S$ be the diagonal matrix of the strictly positive amplitudes of $p^{\otimes k}$ in this basis. Set $Q=-S^{-1}HS$. The rows sum to zero because $H$ kills $p^{\otimes k}$. A local multiplication gives these off-diagonal rates with $\gamma=2v/(1+v^2)$.

| Change | Rate per edge |
|---|---:|
| $00\to11$ | $(1-v)^2/[2(1+v^2)]=(1-\gamma)/2$ |
| $11\to00$ | $(1+v)^2/[2(1+v^2)]=(1+\gamma)/2$ |
| $01\leftrightarrow10$ | $1/2$ each way |

[Repair.lean](../../collection/Inside-Comparison/Repair.lean) checks the projector, local intertwining, rates and adjacent-size identities. Use $d=\sqrt{1-v^2}$ so its local diagonal is twice the diagonal of $S$ for two sites. The formal matrix called loss is the negative of the backward generator.

Each edge rings at rate one and redraws the pair from independent bits of probability $b^2$ conditioned on its current parity. The redraw can return the same pair. This is the unique update at that rate if a ring must keep pair parity, forget the previous pair within it and preserve the product law. The product law $\pi(x)=S_{xx}^2$ satisfies detailed balance. Total parity is conserved. The two sectors have probabilities $(1\pm v^k)/2$ under $\pi$. The total count alone is insufficient. Configurations 110 and 101 have the same count and different instantaneous probabilities of pair death.

Define $\sigma_0=1$ and $\sigma_i=(-1)^{x_1+\cdots+x_i}$. A bit of one is a boundary between opposite signs. Total parity fixes $\sigma_k$. The interior spins are unconstrained. The conditional equilibrium weight is proportional to

```math
\exp\!\left(K\sum_{i=1}^k\sigma_{i-1}\sigma_i\right),\qquad K=\mathrm{atanh}\, v.
```

The rate-one pair redraw resamples exactly one interior spin. Its new mean is $f_i=\tanh[K(\sigma_{i-1}+\sigma_{i+1})]=\gamma(\sigma_{i-1}+\sigma_{i+1})/2$. All single-spin choices have positive probability, so each sector is irreducible. At a specified redraw the conditional mean change is $f_i-\sigma_i$ and its variance is $1-f_i^2$. For a Poisson clock the instantaneous variance **rate** is $2(1-\sigma_i f_i)$ because most small intervals have no redraw. This distinction matters for the [October equations](../Collective/Sources.md). Their local hyperbolic functions occur with input the neighbour average and coupling $2K$. Record precision $A$ in the [evidence potential](Potential.md) is a different quantity.

## 3. All decay rates, including the exact gap

On functions of the interior spins use the basis $\chi_T=\prod_{i\in T}\sigma_i$. The backward equation gives

```math
Q\chi_T=-|T|\chi_T+
\frac{\gamma}{2}\sum_{i\in T}\sum_{j=i\pm1}\sigma_j\chi_{T\setminus\{i\}}.
```

Hitting a fixed end lowers degree by one. Hitting an occupied site lowers degree by two because $\sigma_j^2=1$. Every term of unchanged degree moves one index to a vacant neighbour. Thus the matrix is triangular by degree. On degree $r$ the diagonal block is the sum of the single-index tridiagonal operator acting on each factor of an exterior product of $r$ vectors. A collision gives a zero wedge and a vacant move preserves the order of the indices, hence has positive sign. The single-index operator has diagonal $-1$ and nearest off-diagonal entries $\gamma/2$.

Its sine eigenvectors have entries $\sin(ij\pi/k)$ for $`1\le i,j<k`$. Wedges of distinct sine vectors diagonalize each degree block. Triangularity gives every eigenvalue with multiplicity. In **each** parity sector the spectrum of $-Q$, equivalently of $H$ in that sector, is

```math
\left\{\sum_{j\in T}[1-\gamma\cos(j\pi/k)]\ \middle|\ T\subseteq\{1,\ldots,k-1\}\right\}.
```

In particular, for $\Pi$ the projection onto the two-dimensional kernel,

$$
\boxed{\Delta_k=1-\gamma\cos(\pi/k),\qquad H\ge\Delta_k(I-\Pi).}
$$

This proves the bound used for [certification with imperfect data](Witness.md). The full spectrum proof here is analytic. The [independent matrix check](../../collection/Inside-Comparison/gap.txt) covers both sectors, seven overlaps and lengths 2 through 9.

## 4. One measured parameter, several scales

Put $\lambda=-\log v$. Then $`\gamma=\mathrm{sech}\,\lambda`$ and the unconditioned spin correlation at distance $j$ is $e^{-j\lambda}$. The [fragment reader](Fragment.md) recovers a parity contrast $\sinh(j\lambda)/\sinh(k\lambda)$ for equally likely sectors. The overlap between the two *orientation* products is $e^{-k\lambda}$. The two products have identical probabilities for all bit strings in the wall basis. Parity and orientation answer different questions.

For adjacent sizes $m=n+1$ write $N=n(n+1)$. At the first even central dip $k=N$,

$$
v=\frac{2N}{2N+1},\quad
1-\gamma=\frac{1}{8N^2+4N+1},\quad
N^2\Delta_N\longrightarrow\frac18+\frac{\pi^2}{2}.
$$

More generally $`v=\mathrm{sech}\,\ell`$, $\ell=\log(m/n)$, so $\lambda=\ell^2/2+O(\ell^4)$. As $k\to\infty$ with $k\ell^2\to A>0$, $k^2\Delta_k\to A^2/8+\pi^2/2$ by expanding the two factors. In that scaling the record accumulates using order $k$ fresh samples while this chain's longest relaxation time grows as $k^2$ in units of the mean time between redraws **at one edge**. These are distinct physical resources.

## 5. What would break this inference?

Replace the coefficients of $|w\rangle\langle w|$ and $|u\rangle\langle u|$ by independent numbers $\alpha,\beta$ in $(0,1]$. The two guaranteed answers, global null space and equilibrium weights survive. For $k=2$ the two sector gaps become $\alpha,\beta$. Arbitrarily slow relaxation is possible. Thus preserving the record alone cannot determine the clock or the generator. Maximal rejection and converting the test into a redraw rule do substantive work.

The similarity gives $e^{tQ}=S^{-1}e^{-tH}S$. Real-time quantum evolution uses $e^{-itH}$. Interpreting the former as the motion of an actual material requires a physical mechanism for the redraws.

## Prior work and scope

This is a version of [Glauber's kinetic Ising model](https://doi.org/10.1063/1.1703954). [Klobas, Fendley and Garrahan, Fig. 1 and Eqs. 1–4](https://arxiv.org/pdf/2205.09110) give the open reaction process, with their diffusion and pair-rate constants both $1/2$, their bias zero and their $\kappa$ equal to our $\gamma$. The free chain spectrum agrees after a factor of two and reversal of the mode index with [Katsura, Schuricht and Takahashi, Eqs. 39–42](https://arxiv.org/pdf/1507.04444#page=7). The useful link here is the route from an independently calibrated comparator through a maximal local record test to these parameters. No new particle dynamics or priority for this spectrum is claimed.

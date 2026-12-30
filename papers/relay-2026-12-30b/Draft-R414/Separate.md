# How much direction can separately prepared clocks supply?

**Daniel John Murray · Bounded Observer R414 · 30 December 2026 · Written argument for review**

[Study guide](README.md) · [Calculation](separate.py) · [Output](separate.txt)

Individually each two-level clock loses its phase when its energy is resolved. Yet four clocks with suitably chosen relative phases supply an exact orientation on seven runs out of eight. A real measurement identifies the successful runs. After success the reference can be reused in the ideal model.

## 1. The comparison

The path qubit has degenerate energy. Write its state as
$$
 \rho(z)=(I+\mathrm{Re}(z)X+\mathrm{Im}(z)Y)/2,\qquad |z|\le1,
$$
with $X,Y,Z$ the Pauli matrices. A bar denotes conjugation in the specified basis. The hypotheses are $\rho(z)$ and $\rho(\bar z)$ with equal priors. Both receive the same independently prepared reference $\sigma$. Its Hamiltonian $H$ is real. All **effective measurement effects** are real in this basis and commute with total energy.

Let $P_E$ project onto energy $E$, and write $\mathcal P_H(A)=\sum_E P_E A P_E$. Define

```math
 M(\sigma)=\tfrac12\|\mathcal P_H(\sigma-\bar\sigma)\|_1 .
```

Here the norm sums singular values. Pinching the reference and averaging the joint state with its conjugate preserve every allowed measurement probability. The resulting difference between the hypotheses is

```math
 \tfrac12\mathrm{Im}(z)\,Y\otimes\mathcal P_H(\sigma-\bar\sigma).
```

Its positive and negative eigenspaces have real energy-invariant projectors. Hence the accessible trace distance is $|\mathrm{Im}(z)|M(\sigma)$ and the optimal guessing probability is
$$
 P_{\rm guess}=\frac{1+|\mathrm{Im}(z)|M(\sigma)}2 .
$$
A simultaneous conjugation of path and reference leaves the entire distribution unchanged. The test compares the path with a supplied direction.

## 2. Exact optimum with a common excitation probability

Use $N\ge2$ labelled two-level clocks with the same nonzero gap $\Delta$, total energy $`H=\Delta\sum_j |1\rangle\langle1|_j`$, and independent preparations. The excited-state probability is the same $p$ on each clock, with $`0<p<1`$. Their phases can be set separately. The equatorial case is $p=1/2$.

**Theorem.** Over these product preparations, allowing mixed single-clock states,
$$
 \boxed{\max M=1-(1-p)^N-p^N.} \tag{1}
$$
The largest value over common $p$ is $1-2^{1-N}$ at the equator. To attain it at any fixed $p$, take

```math
 |\Psi\rangle=\bigotimes_{j=0}^{N-1}
 \left(\sqrt{1-p}\,|0\rangle+\sqrt p\, e^{i\theta_j}|1\rangle\right),
 \qquad \theta_j=\pi j/N .
```

All optimizers at that $p$ are pure products whose doubled phases form a regular $N$-gon. A common phase offset, a permutation and individual shifts by $\pi$ are allowed.

**Proof.** The endpoint sectors of zero and $N$ excitations are one-dimensional and real, contributing zero contrast. Their probabilities are $(1-p)^N$ and $p^N$. Every remaining sector contributes at most its probability since conjugation preserves that probability. This proves the upper bound. Convexity of $p^N+(1-p)^N$ gives the common-population optimum.

For a pure product with phases $\theta_j$, write $u_k$ for the normalized vector in sector $k$ and $p_k=\binom Nk p^k(1-p)^{N-k}$ for its weight. Its amplitudes on subsets $S$ of size $k$ are $\exp(i\sum_{j\in S}\theta_j)/\sqrt{\binom Nk}$. Hence
$$
 \langle\bar u_k,u_k\rangle
  =\frac{[x^k]\prod_j(1+e^{2i\theta_j}x)}{\binom Nk},
 \qquad
 M=\sum_{k=0}^N p_k\sqrt{1-|\langle\bar u_k,u_k\rangle|^2} . \tag{2}
$$
The second identity follows by diagonalizing the difference of two rank-one projectors on their span. With the displayed phase choice the polynomial is $1-(-x)^N$. Every interior coefficient vanishes. Conversely attaining (1) requires every interior coefficient to vanish. The resulting binomial $1+c x^N$, $|c|=1$, has equally spaced roots, proving the phase characterization.

A mixed local qubit has full support. If site $j$ is mixed, choose a vector with a nonzero ground amplitude in the support of every other site, and choose $|1\rangle$ at $j$. Projecting that product onto one excitation yields a nonzero multiple of the real basis vector excited only at $j$. This vector belongs to both projected supports, since the range of $P_E\sigma P_E$ is the projection of the support in finite dimension. The two sector states then cannot be perfectly distinguished. Thus a mixed factor prevents equality. $\square$

| Clocks at the equator | Probability of a usable reference | Guessing probability for $z=i$ versus $-i$ |
|---:|---:|---:|
| 2 | 1/2 | 3/4 |
| 3 | 3/4 | 7/8 |
| 4 | 7/8 | 15/16 |
| 8 | 127/128 | 255/256 |

## 3. A measurement that leaves the usable clock intact

For the optimal product define, over $`1\le k<N`$,
$$
 D=\sum_k (|u_k\rangle\langle u_k|-|\bar u_k\rangle\langle\bar u_k|),
 \qquad P=D^2 .
$$
The good vectors are orthogonal to their conjugates, so $D^3=D$. Also $\bar D=-D$, $P$ is real and both commute with energy. One can first measure $P$ on the clocks alone. The chance of success is $s=1-(1-p)^N-p^N$. The successful projection of the prepared state is supported on the $+1$ eigenspace of $D$. Resolving the exact excitation number as well gives a stationary pure reference on each successful sector.

Use the three joint effects
$$
 E_0=I\otimes(I-P),\qquad
 E_\pm=\tfrac12(I\otimes P\pm Y\otimes D).
$$
They are orthogonal real projectors summing to identity and commuting with total energy. On any vector of the $+1$ eigenspace the two good projectors act as $(I\pm Y)/2$ on the path and leave the reference factor untouched. On the conjugate eigenspace the signs reverse. The corresponding projective instrument therefore preserves the successful clock state conditional on either path result of nonzero probability. This remains true with a common free delay between readings. It does not restore the coherence lost when the endpoint sectors were removed.

A direct implementation in the allowed gate model uses a degenerate three-level pointer initially at 0. Let $S_\pm$ swap 0 with the corresponding sign. The unitary
$$
 E_0\otimes I+E_+\otimes S_++E_-\otimes S_-
$$
is real and conserves energy. Reading the pointer realizes the stated instrument. The two sign probabilities on the designated input are $s(1\pm\mathrm{Im}(z))/2$ and the failure probability is $1-s$. Guessing at random on failure gives the optimum in section 1 after assigning the signs according to the hypotheses. The failure event is counted. A successful reference can serve later path inputs, given fresh pointers and the specified control.

## 4. Sensitivity to timing and to the population assumption

A common delay sends all phases to $\theta_j-\Delta t$ in units $\hbar=1$. It changes each sector vector only by a global phase. Preparing the **differences** in the displayed phases requires a calibrated resource. If independent unknown phases are uniformly randomized before a single trial, the averaged reference is diagonal and $M=0$. Labels, gap equality and access to the collective meter matter. If the actual sum Hamiltonian has no degenerate energy at all, pinching in its real eigenbasis also gives zero contrast.

**A fixed-meter tolerance.** Keep $D$ calibrated to the ideal phases. Let the actual pure product phases have errors $\delta_j$ in radians, and let $\bar\delta$ be their arithmetic mean. For the actual reference $\sigma'$,
$$
 M(\sigma')\ \ge\ \mathrm{Tr}(D\sigma')
 \ \ge\ s-2p(1-p)\sum_j(\delta_j-\bar\delta)^2 . \tag{3}
$$
The first inequality uses $\bar D=-D$ and $`\|D\|=1`$. For the second, the new vector in sector $k$ has squared overlap $f_k$ with $u_k$. Its squared overlap with $\bar u_k$ is at most $1-f_k$ on an interior sector. The loss is at most $2(1-f_k)$. For a uniformly drawn $k$-subset let $A=\sum_{j\in S}\delta_j$. Then $f_k=|\mathbb E e^{iA}|^2$. Taking an independent copy $A'$ gives
$$
 1-f_k=\mathbb E(1-\cos(A-A'))\le\mathrm{Var}(A)
 =\frac{k(N-k)}{N(N-1)}\sum_j(\delta_j-\bar\delta)^2 .
$$
The last equality follows from the one- and two-site inclusion probabilities $k/N$ and $k(k-1)/(N(N-1))$. Averaging under the binomial weights proves (3). This bounds the first reading. Perfect reuse needs the appropriate eigenspace support.

**A control that beats the equatorial value.** Permit different populations. For six clocks use the same phases $\pi j/6$ and alternating excitation probabilities $3/5,2/5$. For a product with unequal probabilities the coefficients of
$$
 \prod_j(1-p_j+p_j e^{2i\theta_j}x)
$$
are the overlaps of the **unnormalized** sector vectors with their conjugates, up to conjugation convention. Here the polynomial is $(8+27x^3)(27-8x^3)/15625$. Both endpoint masses are $216/15625$. Only sector three has an interior overlap, of magnitude $665/15625$ at mass $5005/15625$. Thus
$$
 M=1-\frac{432+5005-\sqrt{5005^2-665^2}}{15625}
   \simeq0.969512>\frac{31}{32}.
$$
The common population premise in (1) cannot be dropped. The unrestricted product optimum is left open here.

## 5. Where the clock could be hidden in the experiment

A real Hamiltonian alone does not enforce a real effective measurement. For example, on the degenerate path a real drive $X$ applied for a directed time $\pi/4$ gives $U=(I-iX)/\sqrt2$ and $U^\dagger ZU=Y$. A real terminal $Z$ measurement then reads the imaginary component directly. Reversing the duration reverses the sign. A protocol with such control must account for its time orientation and stopping rule before applying the bound. The gate model above assumes the specified real effective effects and an available pointer. Building an autonomous timing and preparation apparatus is an additional problem.

The [numerical checks](separate.py) evaluate the energy blocks directly, including distinct phase errors, the real pointer, conditional preservation, the unequal-population control and the directed drive. These are synthetic calculations without hardware data.

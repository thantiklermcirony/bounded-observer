# How short can a reliable comparison be?

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Research note for review**

[Study guide](README.md) · [Exact comparison in R412](../Draft-R412/Depth.md)

A short list of journeys may span the entire model and still be almost useless for prediction with noisy data. There are two different costs. How long must the journeys be to span the model? How strongly do they probe the least visible direction?

## What earlier results supply

* **Exact reconstruction.** [Mourrain and Schmüdgen, Theorem 3.1](https://arxiv.org/pdf/1406.4975) give a unique flat extension under their algebra and subspace hypotheses, preserving positivity. Here flatness means that adding longer words gives no new independent vectors. [Navascués, Pironio and Acín, Theorem 10](https://arxiv.org/pdf/0803.4290) extract finite quantum realizations from rank loops in Bell certificates. A Bell experiment can leave many entries in the certificate unknown.
* **Noisy moments.** The closest comparison is [Klep, Povh and Volčič](https://igorklep.github.io/files/cont_gns_rev1_24may18.pdf). Corollaries 3.5–3.6 bound polynomial changes for two compressed Gelfand–Naimark–Segal constructions sharing a base moment matrix. Theorems 4.1 and 4.6 estimate constraint violations near flatness. R413 asks how far the actual longer returns of **every compatible contractive realization**, of unrestricted hidden dimension, can depart from the fitted model. The base table itself can carry error.
* **Quantum prediction.** [Pironio, Navascués and Acín](https://arxiv.org/abs/0903.4368) optimize over bounded operators of unspecified dimension. [Bamps and Pironio](https://arxiv.org/abs/1504.06960) use sums of squares to turn a Bell score deficit into bounds on state-dependent residuals. [Fanizza and colleagues](https://arxiv.org/abs/2312.07516) estimate long blocks of finitely correlated chains from short marginals, with conditioning and realization size entering their guarantees. These problems differ in the available observations and the norm of the target error.
* **Within this programme.** [R277](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-28/Inside-R277/Precision.md) bounds outside readers by propagating a one-use vector residual. [R348](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-29/Inside-R348/Returns.md) treats exact comparisons at equal durations. R413 uses both ends of a scalar comparison. Amplitudes of order $\sqrt{\varepsilon}$ leaving and returning to a tested subspace can contribute at order $\varepsilon$. Extending this estimate to arbitrary readouts requires separate control.

## A shorter exact depth for R412

Let $\ell$ be the least length through which matrix words, including the identity, span the generated complex algebra. In R412 the candidate needs one additional letter, so the depth in each Gram slot is $\ell+1$. [Shitov, Theorem 3](https://arxiv.org/pdf/1807.09310) already gives $\ell\le 2N\log_2 N+4N-4$ for any set of $N$ by $N$ matrices. A [24 December preprint by Vorotnikov, Glebskii, Shipova and Afanasev, Theorem 1.1](https://arxiv.org/pdf/2612.41381) gives $\ell\le 3N/\sqrt{2}-2$ for generators of the full matrix algebra.

The same upper bound suffices here for a reducible candidate. Use [Markova, Theorem 2 and Corollary 3](https://doi.org/10.1070/RM2005v060n05ABEH003745). In two upper triangular blocks with diagonal lengths $p,q$, split a word after $p+1$ letters, leaving $q+1$. Subtract shorter combinations matching the first piece on the upper diagonal block and the second on the lower. The two differences multiply to zero in this order, reducing the word. Thus $\ell+1\le (p+1)+(q+1)$. Iterating over $b$ irreducible diagonal blocks of total size $N$, each generating its full complex matrix algebra, gives

$$
 \ell+1\le 3N/\sqrt{2}-b .
$$

This imports an external length theorem. The bound counts depth with shorter words available. Products of **exactly** one length without idle lead to the separate [quantum Wielandt question](https://quantum-journal.org/papers/q-2024-05-02-1331/). Neither bound controls measurement precision.

## A two-level obstruction and a sufficient condition

Use $\langle A,B\rangle=\mathrm{Tr}(A^\dagger B)/N$. For a probability distribution on unitary words write $`F=\mathbb E\,|w\rangle\langle w|`$ for their frame operator in this inner product. Its smallest eigenvalue measures the weakest mean squared overlap with a unit direction.

**Slow controls.** Take Pauli matrices $X,Y,Z$ and letters $U=e^{i\theta X}$, $V=e^{i\theta Z}$, with adjoints allowed. For $0<\theta<\pi$, the words $I,U,V,UV$ span all two-by-two matrices. Yet every distribution on words of length at most $d$ satisfies

$$
 \lambda_{\min}(F)\le\langle Y,FY\rangle\le d^4\theta^4/4 .
$$

Indeed $f(\theta)=\langle Y,w(\theta)\rangle$ has $f(0)=f'(0)=0$. The second derivative has at most $d^2$ product terms of operator norm at most one. Integrating twice gives the bound. At $\theta=\pi/(2m)$ for positive integer $m$, equal weights on $I,U^m,V^m,U^mV^m$ give $F=I_4/4$. Along this family, keeping the weakest overlap bounded below by a positive constant costs depth of order $1/\theta$ however many short words are repeated at fixed total weight.

**Mixing controls.** Suppose the average channel $\Phi(A)=\mathbb E_U U A U^\dagger$ contracts traceless matrices in Hilbert–Schmidt norm by a factor $\lambda<1$. This is a singular-value assumption, as studied for random unitary channels by [Timhadjelt](https://arxiv.org/abs/2406.10029). Draw $t$ letters independently. Then

```math
 \|F-I_{N^2}/N^2\|_{\rm op}\le \sqrt{N^2-1}\,\lambda^t/N.
```

In ordinary vector coordinates the frame uses columns $\mathrm{vec}(w)/\sqrt N$. Thus the difference is the matrix of $\Phi^t$ minus the completely depolarizing channel, with entries rearranged and divided by $N$. Rearrangement preserves Frobenius norm. The channel difference vanishes on identity and has norm at most $\lambda^t$ on the other $N^2-1$ directions. This proves the estimate.

If $\lambda^t\le 1/(2N^2)$ then $\lambda_{\min}(F)\ge 1/(2N^2)$. Each sampled projector has norm one. By [Tropp, Remark 5.3](https://arxiv.org/pdf/1004.4389#page=21), the equal-weight frame of $M$ independent words has minimum eigenvalue at least $1/(4N^2)$ except with probability at most $N^2\exp[-M/(16N^2)]$. This probability concerns the choice of words. Estimating their complex overlaps and checking that the same controls recur on later visits remain physical requirements. These deductions are written mathematics. No hardware test or priority claim is made.

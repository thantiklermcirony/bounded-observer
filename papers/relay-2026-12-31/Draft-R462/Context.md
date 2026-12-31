# Sources and boundaries

[Review guide](README.md) · [Clock theorem](Rule.md) · [Dynamics test](Bell.md) · [Sharp reference bounds](Sharp.md)

This study builds on [R375 on accessible dynamics](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R375/Observer.md), [R388 on motion inferred from exchanges](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R388/Motion.md), [R389 on unknown waiting laws](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R389/Noise.md), [R390 on aliases](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R390/Alias.md) and [R461 on shared preparations](../Draft-R461/README.md).

R461 supplies conditions for matrix realizations of the exchange data in a finite supply. It does not assert that the reconstructed system evolves autonomously, that a fresh sample is available, or that its state commutes with its time generator. Those assumptions are explicit here. R389 accounts for unknown waiting distributions using richer families of joint data. R462 asks how far a chosen simple score can go with one interval per sample.

## Random time and identification

* [Duffie and Glynn, equations 2.7–2.9 and Proposition 4](https://web.stanford.edu/~glynn/papers/2004/DuffieG04.pdf#page=6) give a direct precedent for the resolvent estimating equation at Poisson observation times in a Markov process. [Pastori et al., equations 26–29](https://arxiv.org/pdf/2203.15846#page=11) fit integrated quantum equations of motion. Here we evaluate a squared residual with a possible dissipation term by a single-wait correlation, fit pair weights on the observable algebra, and control a finite interval through its spectral average.
* [Puri and Rubin](https://doi.org/10.1214/aoms/1177696709) characterize laws using an absolute difference of independent copies. [Meintanis and Iliopoulos](https://www.kybernetika.cz/content/2003/3/295/paper.pdf#page=2) study exponentiality via sine and cosine transforms. In Rule the three-dimensional function space follows from the design of the comparison. The tick argument in Ticks uses only the Fourier recurrence and summability. Neither theorem states that boundedness alone implies a memoryless process.
* The open-system argument uses standard results on unital completely positive maps, their isometric representation and positive definite functions. See the [Kraus to Stinespring construction](https://arxiv.org/abs/2301.05488) and [Bochner's theorem, Theorem B.3](https://arxiv.org/pdf/1606.08831#page=19). Bell proves the kernel positivity needed before applying the latter to the real line or the integers.

## Exchange and its invisible directions

* [Zubida et al., equations 5–7](https://arxiv.org/pdf/2108.08824#page=2) use short-time measurements and a pseudoinverse for local Hamiltonian learning. [Burgarth and Maruyama](https://arxiv.org/abs/0903.0612) study identification through restricted access. Our fitted variables are indexed by pairs of interchangeable tracks. Identifiability depends on the occupied representations.
* [Vershik and Okounkov](https://arxiv.org/pdf/math/0503040) give the symmetric group representation background. [Klep, Štrekelj and Volčič](https://arxiv.org/pdf/2503.20942#page=31) discuss complete-graph and star spectra for swaps. The observation that a star acts by a scalar on a rectangle follows from the content rule. First derives the full matrix of the inverse problem and its null spaces. [Caputo, Liggett and Richthammer](https://arxiv.org/abs/0906.1238) prove the general interchange spectral gap theorem. Only the complete graph is needed here.

## Verification

* [LaBorde and Wilde, equation 8](https://arxiv.org/pdf/2203.10017#page=3) use a finite-group Hamiltonian symmetry test. [Khatri et al., equations 20–21](https://arxiv.org/pdf/1807.00800#page=8) compare propagators using a conjugate copy. Wait uses a weighted purification or coherent comparisons to test relative action on the exchange algebra.
* [Bluhm et al., Lemmas 10–11](https://arxiv.org/pdf/2603.29809#page=14) use uniform waits and cosine estimates in local Hamiltonian certification. Sharp treats two possibly noncommuting propagators, with the discrepancy defined by an observable algebra and a stationary state. Reuse studies the changes brought by conditioning on a sequence of successful trials.

These are relevant precedents and sources of standard ingredients. Priority of the particular combined statements has not been established. All data in the study are constructed examples. No experimental confirmation or external peer review is claimed.

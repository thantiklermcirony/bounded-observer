# Producing independent biased readings with limited contact

**Bounded Observer R458 · Prior work and scope**

## The same 75–25 test in classical sampling

[Horacsek, Lee, Shinkar, Viola and Zhou, Theorem 1](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2026.109) give a particularly close comparison. For every fixed $\epsilon>0$ they can sample $N$ independent Bernoulli$`(1/4)`$ bits to exponentially small statistical error using $(h_2(1/4)+\epsilon)N$ fair bits. Each output reads a bounded number of input bits. The bound can depend on $\epsilon$. Their word-probe model also permits a whole growing word per probe.

The R458 example starts with **all $N$ fair inputs**. At the entropy limit its private register has capacity $\log_2 m=N(1-h_2(1/4))+o(N)$ bits, where $h_2$ is binary entropy in bits. A unitary must preserve the distinguishability of orthogonal inputs across the entire device. A classical sampler may be many-to-one and reuse a random bit in many outputs. Its probe count leaves the cost of a reversible implementation unspecified. The distinction matters even for $1/4$, exactly representable with two fair bits.

[Vatedka, Chandar and Tchamkerten, Theorem IV.1](https://arxiv.org/pdf/2001.08679#page=7) prove that the product of worst-case decoding and update costs grows at least logarithmically for their nonadaptive fixed-length compression model under assumptions A1–A3, at rate below one and vanishing error. Their task recovers and updates stored data. Here the test compares distributions of whole output words.

## Circuit depth and entropy

[Horodecki, Horodecki and Oppenheim](https://arxiv.org/abs/quant-ph/0212019) establish the asymptotic information resource for reversible conversion with uniform noise. [Munson and coauthors, Section V.E and Appendix K](https://arxiv.org/pdf/2403.04828) study compression by a unitary of restricted complexity, with the released qubits required to be nearly pure. R458 asks how many layers of disjoint pair gates are necessary when only the measured port law is specified. Private sites may begin entangled with one another.

[De Palma, Marvian, Rouzé and Stilck França, Section III](https://arxiv.org/pdf/2204.03455) use circuit light cones to control output concentration. Here a forward cone bounds the support of the full algebra of an input port. A backward cone limits how many such supports include an output site. Both bounds use the number of pair layers and allow arbitrary wiring.

## Established tools in the argument

* [Müller-Hermes, Stilck França and Wolf, Lemma 6.1](https://arxiv.org/pdf/1508.07021#page=15) prove quantum Shearer's inequality for an exact cover. For supports of multiplicity at most $L$, add singleton sets to reach exactly $L$ at every site. Against a product reference the log-reference terms then sum exactly. Removing the added nonnegative relative entropies gives $\sum_S D(\rho_S\Vert\tau_S)\le L D(\rho\Vert\tau)$.
* [Holbrook, Kribs and Laflamme](https://arxiv.org/pdf/quant-ph/0402056#page=3) describe the matrix-algebra decomposition behind noiseless subsystems. In the single-factor case, commuting with every operator on a $d$-level factor forces an identity on that factor. This explains the eigenvalue multiplicity used here.
* Averaging a unitary orbit increases entropy by the Holevo quantity of that ensemble. [Fannes and coauthors, equation 3](https://arxiv.org/pdf/1104.2271#page=3) give the corresponding upper bound by the entropy of a weighted Gram matrix of purifications.

The comparison is selective. It establishes no priority for the combined depth and memory bound.

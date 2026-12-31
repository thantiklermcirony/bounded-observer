# What is established and what to check first

**Bounded Observer R529 · Research context and independent checks**

The closest precedents cover several individual steps. The proposed test combining them, its assumptions and the quantitative constants need independent review. This targeted search establishes no priority claim.

## From separated partners to a record

* [Terhal, Doherty and Schwab, Theorem 2](https://arxiv.org/pdf/quant-ph/0210053#page=3) relate symmetric extensions to local models with finitely many settings. [Masanes, Acín and Gisin, Result 1](https://arxiv.org/pdf/quant-ph/0508016#page=4) assign the different questions to different partners of a shareable distribution. R529 averages over physically distinct partners. The important extra step is retaining a positive conditional state on the actual site of interest for each remote answer list. A local answer table alone cannot substitute for that ensemble.
* [Šupić et al., Theorem 3](https://arxiv.org/pdf/1511.09220#page=9) provide the local extraction of a maximally entangled pair at saturation of the chained Bell inequality. This is the input to the correlation cost of each active word. The test does not certify an independent pair per bit when only one bit is queried per copy.
* [Riedel](https://arxiv.org/abs/1608.05377) obtains compatibility of redundantly recorded observables given constraints on overlap. His Bell-pair example already demonstrates the danger of having just two locations. [Ollivier, Theorem 2](https://bpfoundations.org/qw2/2022_Ollivier_Emergence_of_Objectivity.pdf#page=9) studies approximate joint measurability under a stronger condition on the availability of disjoint fragments. R529 asks whether scores force the records and whether separate readers can each recover an entire word. Agreement can coexist with global coherence or residual entanglement. [Horodecki, Korbicz and Horodecki, Theorem 1](https://arxiv.org/pdf/1312.6588#page=2) specify additional assumptions for the product form of spectrum broadcasting.

## The parity questions have a direct precedent

[Vidick’s notes on joint work with Ito, Theorem 4 and pages 9–11](https://people.csail.mit.edu/vidick/linearity_test.pdf#page=8) already give the three-prover consistency and linearity game, the squared Fourier coefficient measurement and a state-dependent squared-distance guarantee of $8\sqrt\epsilon$ for symmetric strategies. [Cui and Zhang, section 4](https://math.mit.edu/research/highschool/primes/materials/2024/Cui-Zhang.pdf#page=13) treat the affine variant. Without equal-question checks, two readers can reverse all signs and still pass every additive triple. The slope may agree while individual parity answers disagree.

**A comparison in the same distance.** Here is a short derivation for review. Let $p$ be the failure probability on uniform $(s,t,s+t)$ and $q$ the probability of any disagreement on uniform $(s,s,s)$, using the same sign reflections in both trials. All masks are in $\mathbb F_2^n$. For fixed frequency $u$ denote the three normalized Fourier coefficients by $a,b,c$. They are commuting Hermitian contractions at that frequency because they act at separate locations. Put $H=(a-b)^2+(b-c)^2+(c-a)^2$. By Parseval and character orthogonality,

$$
\sum_u\langle H\rangle=8q,\qquad \sum_u\langle abc\rangle=1-2p,\qquad\sum_u a^2=I .
$$

Each disagreement contributes two unequal pairs. The identity $a^3+b^3+c^3=3abc+(a+b+c)H/2$ and $a+b+c\ge-3I$ yield

$$
\sum_u\langle a^2(1-a)+b^2(1-b)+c^2(1-c)\rangle\le6p+12q.
$$

For Alice the squared distance from the original binary effects to the parity coarse-graining of the effects $a^2$ is $\frac12\sum_u\langle(a-a^2)^2\rangle$ by Parseval. This is bounded by $\sum_u\langle a^2(1-a)\rangle$. The mean squared distance over the three sites is thus at most $2p+4q\le8\epsilon$ for $\epsilon=(p+q)/2$. For symmetric strategies this applies individually. This compares one particular estimate, with no claim of an optimal constant or of full-word uniformity.

**A nontrivial equality case for the local Fourier decoder.** Take four-bit masks and deterministic answers. Split the frequency into two binary pairs $u=(x,y)$. Choose the three normalized Fourier coefficients to be $(-1)^{x\cdot My}/4$ for $M=I,L,I+L$, respectively, where $L(y_1,y_2)=(y_2,y_1+y_2)$. All three maps are invertible. Each inverse transform is a genuine sign because summing over $x$ leaves exactly one $y$ with a nonzero inner sum of four. The three phases multiply to one at every frequency. The mean sign product on the additive test is $16/4^3=1/4$. Each squared-coefficient decoder samples an independent uniform word, giving three-way agreement $16/16^3=(1/4)^4$. This attains the fourth-power bound for these particular decoders, away from perfect performance. It gives no optimality statement for other readouts.

## What finite sampling can miss

[Naor and Naor](https://doi.org/10.1137/0222053) construct distributions with small support whose parities all look nearly fair. [Acharya, Canonne and Tyagi, Theorem V.3](https://arxiv.org/pdf/1812.11476#page=37) give a public-coin lower bound for uniformity testing with bounded messages from independent samples.

A direct obstruction for parity-only experiments is especially transparent. Compare independent uniform words with independent words uniform on a single hidden hyperplane $h\cdot x=0$, $h\ne0$. The latter loses one bit of entropy and is at total variation distance one half from uniform. Each preparation answers the tested parities exactly. A triple of masks $(s,t,s+t)$ has identical answer law under the two hypotheses unless $h$ lies in their span, which contains at most three nonzero vectors. On a uniform-source run of $N$ trials the expected number of distinct nonzero vectors covered is at most $3N$. Some fixed $h$ is therefore covered with probability at most $3N/(2^n-1)$. Couple both runs identically up to first coverage. The same bound applies to transcript total variation even when later mask choices depend on earlier trials. This concerns fresh independent words and only the stated parity access. More general measurement access needs a separate analysis.

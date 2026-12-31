# The observer doing the checking can be smaller than the record

**Daniel John Murray · Bounded Observer R530 · Mathematical draft for review**  
[Reader experiment](Delay.md) · [All lengths and sign error bound](Noise.md) · [Numerical checks](verifier.py) · [Proof inventory](README.md)

A bounded observer need not remember a whole event to test whether someone else could recover it. There is a precise cost for doing this. It depends on who chooses the question and when.

## 1. The fourth participant

A fresh uniform word $U$ has $n$ bits and $N=2^n$ possible values. A verifier sees the word during writing, prepares a register of dimension $D$ and retains **only that register** across a delay. All storage crossing the delay counts, including a random seed, an old clock reading or a correlated part of a larger system. Fresh independent randomness and blank workspace after the delay are free. The final operation has no other access to the word or to the writing stage.

The operation must output a mask $V$ and sign $Y$. For **each** word $u$ it must have

$$
\Pr(V=v\mid U=u)=1/N,\qquad Y=\chi_U(V)=(-1)^{U\cdot V}.
$$

The verifier produces the question and its answer together. Asking it to answer a mask chosen by someone else afterwards is a different task.

**Theorem for even length.** If $n=2k$ with $k\ge1$, the smallest classical memory is **$2k$ bits**. The smallest quantum memory measured in whole qubits is **$k+1$ qubits**. The quantum dimension is strictly larger than $2^k$ and at most $2^{k+1}-1$. We do not claim the minimum dimension within that interval is known in general.

| Length of fresh word | Exact classical bits | Exact quantum qubits | Dimension of the construction |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 3 |
| 4 | 4 | 3 | 7 |
| 8 | 8 | 5 | 31 |
| 16 | 16 | 9 | 511 |
| 32 | 32 | 17 | 131,071 |

The cost counts storage carried over the delay, excluding preparation and readout hardware. No speed, reliability or energy advantage for a physical implementation follows from comparing bits with qubits.

## 2. How to build the compressed verifier

Write $U=(i,j)$ in two halves and $m=2^k$, so $N=m^2$. Take orthonormal basis vectors $L_a,R_b$ with $a,b$ ranging over the $m$ half-word labels. Store the unit state

$$
|\psi_{ij}\rangle=\frac{1}{\sqrt{2m}}\left(
\sum_a\chi_i(a)|L_a\rangle+\sum_b\chi_j(b)|R_b\rangle\right).
$$

The two amplitudes at zero are identical. Thus the state lies in a fixed subspace of dimension $2m-1$, orthogonal to $L_0-R_0$. After the delay use the rank-one effects

$$
E_{ab,\pm}=\frac{(|L_a\rangle\pm|R_b\rangle)
(\langle L_a|\pm\langle R_b|)}{2m}.
$$

The two signs cancel the cross terms. Each basis vector then occurs $m$ times in the sum, so all effects together give identity. Compress them to the same occupied subspace. Zero effects are permitted. The probability of each outcome is

$$
\frac{(\chi_i(a)\pm\chi_j(b))^2}{4m^2}.
$$

It equals $1/N$ for the correct sign $\chi_i(a)\chi_j(b)$ and zero for the other. The output mask is $(a,b)$. This gives exactly the required joint law for every word. The mask has been sampled by the measurement.

## 3. Why one fewer qubit cannot suffice

Let $H_{uv}=\chi_u(v)$ and let $C_{uv}$ be the probability of $(v,+)$ minus that of $(v,-)$ on input $u$. Perfect operation requires $C=H/N$. Since $HH^\top=NI$, it has rank $N$.

For $D$ classical alternatives the conditional storage distributions and the final response table factor $C$ through $\mathbb R^D$. Hence $D\ge N$. Storing the word attains this bound. For $D$ quantum dimensions the entries are $\mathrm{Tr}[\rho_u(E_{v,+}-E_{v,-})]$. The real vector space of Hermitian matrices has dimension $D^2$, so $D^2\ge N$.

**Why equality fails when $N>1$.** If $D^2=N$, the $N$ density matrices must span that entire space. Uniformity implies

$$
\mathrm{Tr}\left[\rho_u(E_{v,+}+E_{v,-}-I/N)\right]=0
\quad\text{for every }u .
$$

Spanning forces $E_{v,+}+E_{v,-}=I/N$ separately for each mask. Then $NE_{v,+},NE_{v,-}$ are a valid two-outcome measurement for any externally chosen $v$. They recover that parity perfectly. Any two distinct words differ at some position, so a single-position measurement distinguishes their states with certainty. Their supports must be orthogonal. This would force $D\ge N$, impossible at $D^2=N>1$. Thus $D>2^k$. Together with the construction this settles the whole-qubit count.

The same orthogonality proof directly gives $D\ge N$ when someone **else** selects a question after storage and requires a perfect answer for every mask. The smaller register cannot support that use.

## 4. What happens to the rank test under errors?

Let $r=\mathrm{rank}(C)$, $p_{uv}=\Pr(V=v\mid U=u)$, $\kappa=\sum_{u,v}p_{uv}^2$ without averaging over inputs, and $b=\mathbb E[Y\chi_U(V)]$. These quantities refer to the verifier alone. Then

$$
r\kappa\ge N b^2.
$$

Project $H$ onto the column space of $C$ by left multiplication with the orthogonal projector $P$. Then $\langle PH,C\rangle=Nb$ in the Frobenius inner product, $`\|PH\|_F^2=Nr`$ by orthogonality, and $`\|C\|_F^2\le\kappa`$. Apply Cauchy–Schwarz. Exact uniformity gives $\kappa=1$. A verifier that always selects mask zero can score perfectly with $\kappa=N$ and one state. For exactly uniform masks, the [stronger error bound](Noise.md) handles imperfect signs and settles the whole-qubit count at odd lengths.

## 5. Put the verifier back into the experiment

The preparation must be product between verifier and readers **conditional on the fresh word**, or otherwise guarantee the same independence. The reader state itself can contain arbitrary correlations. No communication from verifier to readers is permitted apart from the prescribed questions. After the verifier obtains $V,Y$, choose fresh independent uniform $s,t$ and send $s,t,r=V+s+t$ respectively. Reveal neither $V$ nor $Y$. For every word and reader preparation, each triple has probability $N^{-3}$. The required product is exactly $Y$. Thus the [delayed reader theorem](Delay.md) applies unchanged.

In the 16-bit case this gives a construction with 511 storage dimensions at the verifier. Perfect scores still require at least 65,536 distinguishable alternatives at each complete reader stage. The verifier itself cannot be a perfect reader. Its probability of guessing the whole uniform word is at most $511/65{,}536$, less than 0.78%.

There are two distinct ways to fool a careless test.

* A memory of a privately preselected mask reused at the end is itself storage across the delay. Giving it away for free changes the task. The writer could answer that mask in advance and keep just one answer bit.
* Uniform masks in the public log are insufficient. If readers were handed the verified sign during writing, the first could repeat it and the other two could say plus. A preselected mask correlated with the reader preparation can therefore give perfect results with tiny memories. Conditional independence has to be physically justified.

The rank calculation and reader bounds have separate hypotheses. A noisy verifier does not automatically supply valid challenge questions. An implementation would need independent calibration of its output law and isolation. The [statistical test](Delay-test.md) assumes exact valid challenges.

## Research context

This argument uses established ideas. For quantum state generation and positive semidefinite rank, see [Jain, Shi, Wei and Zhang](https://arxiv.org/abs/1203.1153). For phase encoding and extracting a parity by measurement, compare [Hidden Matching](https://www.ee.technion.ac.il/people/zivby/papers/qcc/qcc.journal.pdf) and [Sampling Matching](https://arxiv.org/abs/1811.09154). For the different task of answering externally specified functions of stored data, see [Doriguello and Montanaro](https://quantum-journal.org/papers/q-2021-03-07-402/). The exact conditional distribution here, the strict rank step and the use of the verifier in the three-reader comparison are stated for review. This discussion establishes no priority or empirical claim.

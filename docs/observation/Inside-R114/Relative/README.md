[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Relative/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Let the first clock read the fifth

[R114](../README.md) · [Certified pair](../Alias/README.md) · [Hamiltonian](../History/README.md) · [Integer bounds](../../../../papers/observation-2026-12-24/Inside-R114/Relative/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R114/Relative/check.txt)

**Can an internal reader see the difference if it cannot use an absolute phase?** Impose an additional rule. All preparations and read operations commute with total number. A fifth clock by itself at fixed nondegenerate number has no measurable phase. The first clock appears useless because its answer is identical for the two candidate laws. Prepare the two **jointly** and that first clock supplies the comparison. The result uses no externally maintained phase-coherent state. It still requires a very precisely calibrated interaction inside a degenerate charge sector.

## 1. A two-state decision in a single sector

Use the [two histories](../Alias/README.md) and the same split rates. Let $D=2^{126}$, $K=D-1$. Choose integers $`0\le l<h\le K`$ with $h+l=K$ and $n=h-l$. Prepare clocks one and five as

$$
 |\psi\rangle=(|h,l\rangle+|l,h\rangle)/\sqrt2.
$$

Each clock separately is a stationary diagonal mixture with mean number $K/2$. The joint state has exactly total number $K$. This preparation is a rotation from $|h,l\rangle$ inside one eigenspace. The number-dependent Hamiltonian leaves the two probabilities unchanged. Thus the mean energy **and pressure** equal those of the original two ladders at every density. The remaining clocks can be independent symmetric diagonal mixtures. The full preparation commutes with total number.

Write $Q_i$ for the recorded durations in cycles. Up to common phase the final joint amplitudes are proportional to

$$
 (1,\exp[-2\pi i n(Q_5-Q_1)]).
$$

Common phase shifts of the durations cancel. Either marginal alone has exactly the same density matrix in both histories. The relative state varies even though the first duration is identical. A projector on this two-dimensional space onto the same vector with $Q_5-Q_1$ replaced by a fixed number $`q_*`$ commutes with total charge. After stopping, the two levels are also degenerate in the clock energy. A controlled flip of a neutral blank bit can write its result.

## 2. Exact integer choices

Let $a=Q_{5,A}-Q_{1,A}$ and $\Delta=Q_{5,B}-Q_{5,A}>0$. At the [certified root](../../../../papers/observation-2026-12-24/Inside-R114/Alias/results.txt), $Q_{1,B}=Q_{1,A}$. Choose $n$ as the nearest odd integer to the reciprocal of twice the **midpoint** of the certified gap. Choose $`q_*`$ as the midpoint of the interval for $a$ rounded to 53 decimal places. These are prespecified settings for this binary comparison. The [transcript](../../../../papers/observation-2026-12-24/Inside-R114/Relative/check.txt) gives all the integers, including

$$
 n=78298557341791577548056235673077558145 .
$$

Assign a match to A. By $|\sin x|\le|x|$, the two error probabilities obey

```math
 \Pr(B|A)\le\pi^2 n^2 |a-q_*|^2<10^{-26},
 \qquad
 \Pr(A|B)\le\pi^2 |n(a+\Delta-q_*)-1/2|^2<5\cdot10^{-26}.
```

The calculation uses rational intervals and $\pi<22/7$. Only the two early clocks enter. The other answers are discarded. At most $2^{125}$ consecutive levels on the fifth ladder cannot achieve both errors below $10^{-8}$, even with any fixed joint input on the five ladders. The [overlap bound](../Alias/README.md) applies because the two evolution operators differ only on the fifth. Thus the smallest **power of two for the available consecutive span** remains $2^{126}$ even under the additional conservation rule. Few occupied states suffice because the two occupied numbers are extremely far apart. This result concerns one use of the specified phase operation. Repetition, other spacings, or access to the discarded late durations change the problem.

## 3. A general construction for several simultaneous readings

For $r$ registers with occupations $`m_i\in\{0,\ldots,D-1\}`$, add a passive register with charges $0,\ldots,K_r$, $K_r=r(D-1)$. Give its charge no density-dependent energy. Within a fixed total sector encode the abstract clock coordinates by

$$
 J|m_1,\ldots,m_r\rangle=|m_1,\ldots,m_r\rangle|K_r-\sum_i m_i\rangle .
$$

This is an isometry. Every clock phase operation $U$ is diagonal, so $(U\otimes I)J=JU$. For any desired read effect $E$ the corresponding operator $JEJ^\dagger$ on the code commutes with total charge. Complete the measurement arbitrarily on the unused complement. The encoded preparation is made inside the sector. Every joint number probability on the clock registers is retained, hence so are their diagonal stress expectations. This assumes a passive degeneracy and suitable preparations and projectors. There is no derivation of a free supply of such states.

Within **one fixed total sector**, preserving all original occupation tuples in this way requires a complementary charge span at least $K_r$. Compare the all-zero and all-maximum tuples. Each intermediate sum can also occur. The construction attains that span. This is a lower bound for faithfully retaining all tuples under this encoding requirement. The first-and-fifth comparison only needs two tuples and adds no passive ladder.

An already written, uncorrelated, unknown clock cannot be converted into this relational preparation by the same argument. Tracing out the passive register erases cross-sector coherences. The isometry is a choice of how the writer starts. It is no procedure for creating charge coherence from a later charge-invariant readout. The material realization of the charge, spectral gaps, phase calibration, neutral pointer and stability under fluctuations all remain physical questions.

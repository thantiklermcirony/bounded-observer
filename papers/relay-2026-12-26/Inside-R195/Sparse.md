# Putting the spectrum and the energy minimum together

**Daniel John Murray · R195 · A shared geometry from sparse observations under an asymptotic assumption**

[Guide](README.md) · [Combined Lean theorem](Sparse.lean) · [Proof report](Sparse-log.txt) · [Local spectrum](Spectrum.md) · [Composition](Floor.md)

**The individual particles need never be exact energy minimizers.** Nor must they approach the minimum at the same momenta. We can give up both conditions and still recover the same quadratic form. The price is a requirement about arbitrarily large momentum along finitely many directions.

## 1 · A limit from neutral packets

Assume the composition inequality and finite charge offsets in [the energy minimum argument](Floor.md), and nonnegative $F_0$. For any fixed momentum $v$ the sequence $F_0(nv)$ is subadditive. Thus the formula for the slope is

$$
 H(v)=\lim_{n\to\infty}\frac{F_a(nv)}n
     =\inf_{k\ge1}\frac{F_0(kv)}k
$$

for **every** charge $a$. For the neutral case divide $n$ into groups of size $k$ and a remainder. At fixed $k$ the cost of the remainder is bounded. This bounds the upper limit by each ratio on the right. The lower limit is at least their infimum. Adding the stationary charge offsets changes the quotient by at most a constant divided by $n$. [Sparse.allSectors](Sparse.lean) uses the subadditive limit theorem in Mathlib and checks the transfer between charge sectors.

The set of readings bounded below therefore satisfies $u(v)\le H(v)$ at every $v$, equivalently $u(v)\le F_0(v)$ everywhere. One direction follows by dividing the neutral bounds at multiples by $n$. For the other take $k=1$.

## 2 · The link with local waves

Take one direction $v$ from the basis and pair-sum list. In each sector use the [two-magnitude test](Spectrum.md) in its own coherent record. The ranks, mass lists, slopes of the test lines, and drift corrections may all differ. The sectors need common additive labels for energy and momentum when applying composition.

For each sector $a$, suppose that at momenta $n_i v$ for some integers $n_i\to\infty$ there exist actual positive-branch packets of energy $E_i$ such that

$$
 0\le E_i-F_a(n_i v)=o(n_i),\qquad
 y_i=E_i/n_i-\gamma_a(v)\ge0,\qquad y_i^2\longrightarrow q_a(v).
$$

Here $q_a(v)$ is the spectral coefficient from the two tests. The last limit follows, for example, when the tested finite pencil continues to give the large-momentum energies within sublinear error. Indeed, in that pencil $y_i^2=q_a(v)+m_i^2/n_i^2$ with bounded $m_i$. A fit at small momentum alone gives no such guarantee. Use the analogous condition separately along $-v$, even on a different sequence. A gapless branch with a known directional limit can supply these conditions directly, although it cannot use the inverse-frequency test at zero mass.

Section 1 now gives

$$
 \gamma_a(v)=\frac{H(v)-H(-v)}{2},\qquad
 q_a(v)=\left(\frac{H(v)+H(-v)}{2}\right)^2.
$$

The odd part is the drift and the square of the even part is the spatial form. The right sides have no sector index. Agreement of the basis and pair-sum values fixes the entire quadratic form by polarization. There is no need here for a comparison of moving clocks. There is a strong need for genuine packet composition and control of every lower-energy competitor.

The theorem **Sparse.sharedSquares** imports both [TwoRadii](TwoRadii.lean) and [Floor](Floor.lean). It proves the equality of drifts and of every squared current eigenvalue along a tested direction for two finite records of arbitrary, possibly different, rank. **Sparse.common** covers the directional comparison even without the spectral test. Its input **Visits** encodes the limit conditions as nonnegative normalized readings with converging squares and vanishing discrepancy from the energy infimum per unit momentum. The physical packet interpretation is supplied here.

## 3 · A finite way to falsify the proposed limit

A single neutral packet of energy $E_0$ and momentum $kv$ implies $H(v)\le E_0/k$. If a candidate branch predicts $s(v)=\gamma(v)+\sqrt{q(v)}>E_0/k$, the branch cannot satisfy the sparse minimum premise. This requires a real neutral preparation and a common calibration. There is no appeal to the likelihood of a reaction.

Even if the material can be combined only $N$ times, the corresponding trial mixture of a stationary charge and $N$ neutral packets gives

$$
 E_a(Nkv)-F_a(Nkv)\ \ge\ E_a(Nkv)-F_a(0)-N E_0 .
$$

Here the stationary cost is the sector infimum, with arbitrarily good approximations allowed. If the measured packet follows the positive quadratic dispersion, the right side is at least $N(ks(v)-E_0)-F_a(0)$. Known assembly costs must be subtracted too. A positive margin puts the particle above an available competing preparation. It does not determine the lifetime.

The [faster-particle example](Floor.md) violates exactly the sparse minimum premise. The isolated charged branch has asymptotic slope 2 while the true minimum has slope 1. The relative excess stays finite and nonzero at every sufficiently large momentum. Observability and perfect persistence of that isolated state would still be insufficient.

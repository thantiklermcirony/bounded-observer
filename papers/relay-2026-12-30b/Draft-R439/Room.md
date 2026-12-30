# When the returns identify a laboratory

**Daniel John Murray · Bounded Observer R439 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Memory theorem](Main.md) · [Founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L254-L263)

For one experiment, how can we tell which part of a finite room belongs to the examiner? Two specified controls can identify a full matrix algebra and leave its multiplicity available for private memory.

## 1 · A test using returns

Assume the full one law for a complex return function $W$ on a monoid of words with reversal. By `one_law_iff_quantum`, there is a matrix representation $Q$ preserving products, identity and adjoints with $`W(w)=\mathrm{Tr}\,Q(w)`$. The ordinary trace gives the room dimension $N=W(1)$. Take $N>0$. For a formal sum $f=\sum_i c_i w_i$ extend $Q$ linearly and compute

```math
 D(f)=\sum_{i,j}\overline{c_i}c_j W(w_i^*w_j)
     =\mathrm{Tr}(Q(f)^\dagger Q(f)).
```

Thus $D(f)=0$ exactly when $Q(f)=0$. The sum is a calculation on returns. It need not be an available command.

Fix an integer $d\ge2$ and $\omega=e^{2\pi i/d}$. Suppose two words $u,z$ give zero $D$ for each of

```math
 u^*u-1,\quad z^*z-1,\quad u^d-1,\quad z^d-1,\quad zu-\omega uz .
```

Then $U=Q(u)$ and $Z=Q(z)$ form a unitary Weyl pair. The eigenspaces $E_j=\ker(Z-\omega^j I)$ exhaust the room since $Z^d=I$. By $ZU=\omega UZ$, the operator $U$ carries $E_j$ unitarily onto $E_{j+1}$, indices modulo $d$. All have the same dimension $m>0$. Consequently **$N=dm$**. The unitary identification
$$
 \mathbb C^d\otimes E_0\longrightarrow\mathbb C^N,\qquad
 |j\rangle\otimes x\longmapsto U^j x
$$
makes $U$ the cyclic shift and $Z$ the diagonal phase on the first factor, both acting trivially on the second. In particular
$$
 U^j\left(\frac1d\sum_{b=0}^{d-1}Z^b\right)U^{-k}
 = |j\rangle\langle k|\otimes I_m .
$$
These matrix units prove that the generated algebra is exactly $M_d(\mathbb C)\otimes I_m$. Commuting with every diagonal unit forces block diagonality and commuting with the others forces identical blocks. Hence its commutant is $I_d\otimes M_m(\mathbb C)$.

## 2 · What the memory theorem adds

Identify this first algebra with the examiner's operations. A proposed laboratory gate can be checked against its matrix-unit expansion by the same residual test. Specify a qubit port within the laboratory, so $d=2h$ with $h$ the remaining workspace dimension. A unitary tick acts only on port and private memory precisely when it commutes with all workspace matrix units, again testable by $D$ on the commutators. The port counts **once**. Private clocks count in $m=N/d$. Across different laboratory designs the same port interaction and private launch are required by the [experiment](Main.md).

Conversely, for each finite simulator and laboratory in R439, take words in their joint gates, the laboratory shift and phase, and their adjoints. Evaluate words by matrix multiplication and take ordinary traces. `QuantumWeb.law` gives the one law, and the five tests above hold. For a run with total evolution $V$, laboratory input $\rho$, independent private launch $\sigma$ and terminal effect $F$, the event probability is

```math
 \mathrm{Tr}\!\left[(F\otimes I_m)V(\rho\otimes\sigma)V^\dagger\right].
```

Preparation and readout are extra specifications. The idle return alone determines neither the initial entropy nor which controls an observer can implement. The proof uses exact returns. Establishing the subsystem with finite precision, supplying the apparatus and explaining why nature selects a particular tick or noise distribution remain separate questions.

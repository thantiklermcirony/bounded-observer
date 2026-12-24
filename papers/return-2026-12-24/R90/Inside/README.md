# A finite observer that prepares the signal and keeps two copies of its answer

[Overview](../README.md) · [R89 two-setting test](../../R89/Witness/README.md) · [Replay](check.py) · [Results](results.txt)

There is a simple way to remove an external phase reference from the two-setting test. **Put the two clocks in the same total-energy sector.** Their individual readings then carry no setting information at all. Their relation carries the entire signal. One static Hamiltonian prepares it, reads it and writes a second record without giving the detector access to the setting bit.

The same apparatus also works for a time-averaged product of the clock and a uniform 17-level reference. The two preparations cost different resources.

| Input after preparation | Acceptance when the two records are ready | Acceptance at unknown cycle phase, blank counted as failure |
|---|---:|---:|
| Joint time average of a product | 0.240793610 | 0.207082504 |
| Fixed total energy, relational encoding | 0.303537496 | 0.261042246 |

Both rows give the **exact** requested conditional histograms at both settings. The last column uses the infinite-time average of the launched finite apparatus, specified below. The values exceed 0.172902, the R89 ceiling for a detector receiving only the ideal raw layer even with conditional tolerance 0.001. The fixed-energy row also implements the ideal raw layer measurement on the very same encoding. The product row is a comparison to that benchmark, with no claim that a finite reference can implement the ideal raw measurement for every input.

## 1. Registers and launch

Take two 17-level systems with the same energy spacing $\hbar\omega$, a selector $i=0,1$, a 24-site progress register and two 19-state record registers. Each record has a distinct blank, 17 count values and a failure value. The last four registers have zero bare energy. Write $H_0|j,m\rangle=\hbar\omega(j+m)|j,m\rangle$. The full dimension is $17^2\cdot2\cdot24\cdot19^2=5,007,792$.

Let $n=j+m$, $`J_n=\{j:0\le j\le16,\ 0\le n-j\le16\}`$ and $f_n=|\min J_n,n-\min J_n\rangle$. Define

$$
b_j=2^{-16}\binom{16}{j},\quad B_n=\sum_{j\in J_n}b_j,\quad
z=e^{-2\mathrm{i}\arctan(1/8)}=(63-16\mathrm{i})/65 .
$$

With $i$ denoting the setting bit, the two signals in sector $n$ are

```math
x_{ni}=\sum_{j\in J_n}\sqrt{b_j/B_n}\,z^{ij}|j,n-j\rangle.
```

Launch with the selector loaded, progress at site 0, both records blank and the two clocks in $f_n$. Two ways of loading the energy are useful.

* **Product time average.** Supply the classical mixture of $f_n$ with probabilities $w_n=B_n/17$, independently of the selector. The resulting mixture of $x_{ni}$ is exactly the joint time average under $H_0$ of the phase-encoded clock and a uniform coherent reference. Indeed the average deletes only cross terms between different $n$. The launch mixture is a specified initial resource. A reversible pure implementation can keep a separate 33-state inaccessible register holding $n$, multiplying the dimension by 33. Simply replacing this launch mixture by two independent energy-diagonal clocks would change the sector ranks.
* **One energy.** Supply the pure energy eigenstate $f_{16}=|0,16\rangle$. This gives all 17 coefficients with no truncation. Both reduced clock states after preparation are diagonal with the same populations at both settings. The signal lives in correlations. This is a different, deliberately correlated preparation. It is not the unconditional product time average, and no successful selection of a rare energy sector is being assumed.

The selector and localized launch are supplied. A random setting can be chosen classically. Neither its value nor any purification of its distribution is given to the detector.

## 2. A fixed source and detector

The source link is controlled by the selector. Within sector $n$, reflect $f_n$ onto $x_{n0}$ using the real Householder reflection perpendicular to $f_n-x_{n0}$, or use the identity for coincident vectors. Follow by the diagonal $z^{ij}$. This is a fixed unitary preserving $H_0$. It programs the phase as an interaction parameter. It never waits for a setting-dependent duration.

Write $c_n=\langle x_{n0},x_{n1}\rangle$, $F_n=|c_n|$. The desired laws are $P_0$ concentrated at count 0 and $P_1=\mathrm{Binomial}(16,1/17)$. Their square-root overlap is $G=(16/17)^8$. Set

$$
q_n=\frac{1-F_n}{1-G},\qquad
y_{ni}=\left(\frac{c_n}{F_n}\right)^i
\left(\sqrt{q_n}\sum_{k=0}^{16}\sqrt{P_i(k)}|k\rangle+
\sqrt{1-q_n}|\mathrm{fail}\rangle\right).
$$

The replay bounds all 33 overlaps by rational arithmetic, giving $F_n>0.88>G$. Thus $0\le q_n\le1$. In a one-dimensional sector $q_n=0$. Since $\langle y_{n0},y_{n1}\rangle=c_n$, a **single** detector link maps

$$
x_{ni}|\mathrm{blank}\rangle_A\ \longmapsto\ f_n y_{ni}
$$

for both possible inputs. The detector acts as the identity on the selector. It uses only the two clocks and A. This is a block choice by total energy, whose distribution is independent of the setting. To specify a full unitary, orthonormalize the input span and apply the same linear combinations to the outputs. The resulting column matrices $Q,W$ have orthogonal ranges because outputs never use the blank. Then $I-(Q-W)(Q-W)^\dagger$ exchanges the two frames and fixes their joint complement. At rank one use only the first column.

A third link adds A into record B modulo 19 with blank coded as zero. On blank B this makes identical readings in A and B. It copies an orthogonal label, including failure. The joint record can be a superposition. There is no discarded environment or intermediate projection.

For fixed $n=16$, $F_{16}=|(1+z)/2|^{16}=(64/65)^8$. The raw measurement is the 16-fold Hadamard restricted to the symmetric subspace, identifying energy index $j$ with the normalized weight-$`j`$ state. This basis change acts entirely at energy 16. Its weight law is binomial with parameter $|1-z^i|^2/4$, namely 0 or $1/65$. It can replace the detector link in a control run by mapping the resulting basis labels to record values. Thus the ideal counted comparison of R89 has a relational realization too.

## 3. One Hamiltonian does the ordering

Let $U_0,U_1,U_2$ be the three entire links above, tensored with identities on unused registers. All later links are identity. Use the time-independent Hamiltonian

$$
H=H_0+\hbar\kappa\sum_{d=0}^{D-2}
\left(|d+1\rangle\langle d|\otimes U_d+
      |d\rangle\langle d+1|\otimes U_d^\dagger\right),\qquad D=24.
$$

Both $H$ and $H_0$ are conserved. The interaction norm is below $2\hbar\kappa$. All link matrices are supplied interactions, potentially involving many degrees of freedom. This construction does not derive them from two-body forces.

Let $V_0=I$, $V_{d+1}=U_d V_d$. Conjugating by the block diagonal with blocks $V_d$ reduces $H$ to $H_0+\hbar\kappa A_D$, with $A_D$ the ordinary path adjacency. Starting in sector $n$ with launch data $\psi$, the exact state at any time is

```math
e^{-\mathrm{i} n\omega t}\sum_{d=0}^{D-1}
\langle d|e^{-\mathrm{i}\kappa A_Dt}|0\rangle\,|d\rangle V_d\psi .
```

The progress amplitudes are identical at both settings and all energies. Reverse hops undo their links. Every site $d\ge3$ has both records, every earlier site has B blank. No spin or timing cue in the progress probability distinguishes the two settings. Even the coherent history restricted to $d\ge1$ is obtained from the prepared signal by a fixed subsequent isometry after normalization, with the selector left untouched. The detector is given no coupling to launch-site coherences. These restrictions on accessible registers matter.

The observer's second record B is written internally. There is no scheduled external readout needed to create it. At every time with nonzero completion probability the conditional laws are the same. If every blank is charged as failure, the acceptance at that time is the ready probability times $q_{16}$ or $\sum_n w_nq_n$. At the instant of launch that probability is zero.

### Unknown phase of the whole apparatus

For an unsynchronized snapshot use the long-time average of the launched state under **the full Hamiltonian**. This state commutes with $H$. The average is a specified sampling model, not a claim that every launch time gives the same yield. The normalized path eigenfunctions are $\sqrt{2/(D+1)}\sin[\pi r(d+1)/(D+1)]$ for $r=1,\ldots,D$ with distinct eigenvalues $2\cos[\pi r/(D+1)]$. Squaring both the site amplitude and launch overlap and summing over $r$ yields average weights $3/[2(D+1)]$ at each endpoint and $1/(D+1)$ at each interior site. Thus

$$
\Pr(B\ne\mathrm{blank})=1-\frac7{2(D+1)}=0.86 .
$$

No missing record is excluded in the last column of the table. For a finite uniform sampling window of duration $T$ starting anywhere, the ready probability differs from this average by at most $2D/(\kappa T g)$ where $g$ is the smallest dimensionless path eigenvalue gap. Integrate each off-diagonal term, bound the projector entries by one and use $\big(\sum_r|\langle r|0\rangle|\big)^2\le D$ in the eigenbasis. Here $g=2(\cos(\pi/25)-\cos(2\pi/25))>0.047$. At $\kappa T=100000$ the product yield exceeds 0.204. Sampling uniformity is an additional statistical assumption, not a timing input to the links.

## 4. What can be reused, and what cannot

The detector restores $f_n$ on both settings. In a longer path one can repeat the three links with fresh settings and blank record pairs. In the single-energy row, for a specified setting string the completed records factor exactly. One fixed-energy resource suffices for the whole finite string. For $m$ trials and $K$ additional idle sites, use $D=3m+1+K$ and dimension $`17^2\,2^m\,19^{2m}D`$. The average chance that all are ready is $1-(3m+1/2)/(D+1)$ for $K\ge0$. No indefinite tape is supplied.

There is a detectable cost in the product row. If the same hidden $n$ is retained across completed trials, their acceptance flags have covariance

$$
\sum_n w_nq_n^2-\left(\sum_n w_nq_n\right)^2
=0.005909844451\ldots
$$

even though the unconditional energy distribution is restored. Conditioning on a successful reading changes the distribution of $n$. Independent product trials require fresh independent energy sampling or another demonstrated decorrelation method. Averaging over the same incomplete progress register introduces a separate common readiness effect.

**A strict boundary.** The bare signal measurement and all links respect $H_0$. The changing local record observable cannot commute with the full $H$. Any observable commuting with $H$ has constant expectation and cannot change from blank to written. More generally a finite isolated unitary system returns arbitrarily close to launch by simultaneous recurrence of its finitely many spectral phases. It cannot guarantee a permanently written, initially blank record for every sufficiently late time. Here the readable correlations are relational and reversible. An invariant late-time memory with no initial information, or an observer free to examine the selector or source link, would be a different problem.

Run **python -B check.py** with NumPy. Rational enclosures cover all overlaps. The numerical tests construct every source and detector block, the full copy permutation, the central raw transformation and the path spectral average. A small noncommuting example checks the history conjugation directly. The full register calculation uses the exact block reduction above. These are model calculations, with no measurements on a physical apparatus.

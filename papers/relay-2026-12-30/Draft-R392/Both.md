# The exact large-system price of a rate and a reading together

**Daniel John Murray · R392 · Written theorem for review**

[Rate minimum](Network.md) · [Finite tick minimum](Ticks.md) · [Rare-sector construction](Scale.md) · [Checks](both.py) · [Outputs](both.txt)

A sharp requirement on the initial rate can be met cheaply by a sector almost no observer will see. A sharp requirement on a later reading can be met cheaply by winding many phases onto one grid. Can one exploit both tricks at once and pay only the larger of the two bills?

**Their limiting costs add.** This result uses the calibration and independent sign-pair conditions of [Network](Network.md). The number of pairs tends to infinity through finite systems. The initial calibration need not be stationary under free evolution.

## 1. The result

Fix $g>0$, $\beta>0$, $G=\beta g$, and $t=\pi/(4g)$. At every site require both
$$
 A_i'(0)=2g,\qquad A_i(t)=1.
$$

The second requirement gives both exact signed correlations of [Ticks](Ticks.md), since each lies in $[-1,1]$. Let $B_n$ be the infimum of initial dimensionless free energy $C=D(\rho\Vert\tau)$ subject to these constraints, with unrestricted finite dimension and spectral width. Then

$$
\boxed{\displaystyle \lim_{n\to\infty} B_n
= G+\log\cosh G+\log\cosh(2G).}
$$

The first term is the limiting cost of the slopes alone. The other two are the limiting cost of the readings alone. The construction still requires exponential spectral width, as must any bounded-price family retaining the slopes by [Scale, section 4](Scale.md). Thus the sum is an accounting result, not a demonstration that real finite-band clocks achieve this asymptotic price.

## 2. First separate the derivative

Write $U=e^{-itH}$. The perfect readings give $U^\dagger Z_i U=X_i$ and $U^\dagger X_i U=-Z_i$ as operator identities by faithfulness. They imply $U^\dagger Y_i U=Y_i$ with $Y_i=\mathrm i[X_i,Z_i]/2$. Average $\rho$ under integer powers of $U$, dephasing between distinct phases. This cannot raise $C$ since energy is unchanged and entropy cannot decrease. The averaged state still commutes with all signs because conjugation permutes them up to signs. It remains faithful, and preserves $`-\mathrm{Tr}\,\rho Y_i H=g`$ since both operators commute with $U$. For the lower bound we may use this new state, again called $\rho$. We need only these algebraic properties. We do not assert that the original hidden update preserves the averaged state. Ordinary projective updates would suffice for these data.

Set $M=I+n^{-1}\sum_iY_i$ and $\omega=\rho M$. This is a density matrix, possibly with zero eigenvalues. Both states commute with $U$. Direct expansion, using $0\log0=0$ and the sign flips as in [Network](Network.md), gives

```math
C=G+D(\omega\Vert\tau)-\mathrm{Tr}\,\rho M\log M.
```

Since $`\mathrm{Tr}\,\rho Y_iY_j=0`$ for distinct indices and $Y_i^2\le I$,

```math
\mathrm{Tr}\,\rho M\log M\le\mathrm{Tr}\,\rho(M-I)^2\le 1/n,\qquad
\|\omega-\rho\|_1\le1/\sqrt n .
```

The two states become close. It would be incorrect simply to replace one by the other inside relative entropy to a Gibbs state with unbounded spectral width. The next step is needed for precisely that reason.

## 3. A uniform phase bound even for an unbounded choice of energy levels

Within each eigenspace of $U$ arrange the eigenvalues $P_j$ of $\rho$, $`P'_j`$ of $\omega$ and $T_j$ of $\tau$ separately in decreasing order. They are three probability lists on the same labelled slots. Then

```math
D(\omega\Vert\tau)\ge D(P'\Vert T),\qquad
\|P'-P\|_1\le1/\sqrt n .
```

The first inequality follows by the rearrangement inequality applied to the doubly stochastic squared overlaps of the two eigenbases in each phase block. The second is particularly simple here. The states $\rho,\omega$ commute, so their eigenvalues can first be compared in a common basis. Sorting within a block can only reduce the sum of absolute differences, by uncrossing two entries.

Group the slots by equal population $P_j$ and quarter-spaced phases as in [Ticks, section 2](Ticks.md). The proof there uses only commutation of $\rho$ with $U$ and the signs. The conditional fractions of the four phases in each group are either the binomial residue weights of that paper, up to a cyclic shift, or uniform. The slots may contain different lifts of the same phase. For $z_j=\log(P_j/T_j)$, the four possible residues within a group differ by steps $b=2G$ modulo $4b$. This holds even though the three eigenvalue lists came from different bases.

Choose $L\ge 1+4b$ and put $f_j=\mathrm{clip}(z_j,-L,L)$. The classical variational bound, obtained by taking relative entropy to the normalized tilt $T_j e^{f_j}$, gives
$$
D(P'\Vert T)\ge \mathbb E_P f-L/\sqrt n-\log(1+e^{-L}).
$$
Indeed $\sum T_j e^{f_j}\le1+e^{-L}$, since only the lower clipping can increase the sum. We claim $\mathbb E_P f\ge C_n$ where $C_n$ is the exact single-grid minimum in [Ticks](Ticks.md).

To see it, use $\mathbb E_P e^{-z}=1$ and average $e^{-z_j}+f_j-1$. At $z_j\le L$ this is at least the minimum of $e^{-x}+x-1$ over all lifts of its residue. At $z_j>L$ it is at least $L-1\ge4b$, which also suffices since each residue has a representative in $[0,4b)$ costing at most $4b$. Within a group the average of the minimum lift costs is at least the best such average over every common offset. This is exactly the cut minimization of [Ticks, section 3](Ticks.md). Uniform groups cost at least as much. This proves the claim, including when energy differences are exponentially large.

Consequently
$$
B_n\ge G+C_n-1/n-L/\sqrt n-\log(1+e^{-L}).
$$
One may take $L=\max(1+4b,(\log n)/2)$. As $n$ increases $C_n$ tends to $\log\cosh G+\log\cosh(2G)$, proving the lower half.

The same reasoning for the tick requirement alone omits the tilt and compares $P$ directly to $T$ by rearrangement. This removes free-wait stationarity from that minimum too. Strict inequality of the uniform quartet cost then still forces Pauli pairs at the single-grid optimum.

## 4. Attainment in the limit

Use the explicit lift in [Scale, section 5](Scale.md). For $k$ positive third-axis signs set the dimensionless energy to $-2G(k\bmod4)$ and add to the $k=0$ level

```math
8G\sum_{\substack{0\le j<n\\j\equiv3\pmod4}}\binom{n-1}{j}.
```

The increment is an integer multiple of the phase period in thermal units, so the full tick is unchanged. It precisely replaces the local derivative lost at the wraps. Its contribution to the uniform mean energy tends to $G$ and its effect on the partition average vanishes because it raises a single level of weight $2^{-n}$. The other four phases approach equal fractions. This attains the lower limit.

The result does not equate a successful tick with useful dynamics at every delay. In the explicit realization, the one high energy can still carry a macroscopic fraction of the derivative. Comparable readings at a growing collection of times and control of the energy range remain substantive additional requirements.

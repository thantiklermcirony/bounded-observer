# Can the clock carry the contact reading?

**R557 · Finite calculation for a time-independent detector**

[Clock program](clocknum.py) · [Ring program](pair.py) · [Short run](clocknum.txt) · [Extended run](clocknum-extended.txt)

In the R556 ring, a precisely timed check at $t=10$ finds neighbours with probabilities 0.172951 and 0.323362 for starts at 35 and 36 when $m=0.5$. Give the apparatus its own clock and let it flip a memory when the particles touch at the crossing. Does the memory still distinguish the two starts?

**A small clock can be ready and wrong.** With one flip the clock is on the ready side over 95% of the time at $t=20$, but the joint signal is tiny and its ordering is reversed. With 511 flips the two joint probabilities are 0.195712 and 0.302228. A quarter separates them by more than 0.05 on either side. This is a numerical test of the specified apparatus.

| Clock flips $N$ | Ready, start 35 | Ready, start 36 | Ready and flagged, start 35 | Ready and flagged, start 36 |
|---:|---:|---:|---:|---:|
| 1 | 0.955166 | 0.956065 | 0.000910 | 0.000872 |
| 7 | 0.949662 | 0.947955 | 0.008713 | 0.008407 |
| 31 | 0.900167 | 0.896842 | 0.106277 | 0.111291 |
| 63 | 0.955915 | 0.955230 | 0.174384 | 0.196898 |
| 127 | 0.992889 | 0.992446 | 0.209220 | 0.258993 |
| 255 | 0.998324 | 0.998158 | 0.206720 | 0.286320 |
| 511 | 0.999587 | 0.999539 | 0.195712 | 0.302228 |

Every row uses $m=0.5$, $t=20$. At $N=511$ the two joint probabilities at $m=0.45$ are 0.192026 and 0.302498. At $m=0.55$ they are 0.199286 and 0.301549. All three pairs agree to eight displayed decimals between $t=14$ and $t=20$. The calculation samples three couplings. It gives no uniform guarantee between them and no minimal clock size.

## What evolves

The unmarked two-particle ring comes from the join-scout draft *Does pull hold it?* via the R556 two-gap implementation. The circumference cap is 60. The Hamiltonian $H$ has hop strength 1, make strength $m$, zero price and no potential. The 900 unordered gap pairs include the equal-gap multiplicities and diagonal loops. $P$ projects onto shorter gap one, at any circumference. The initial state has adjacent particles, a blank memory and clock position zero.

Take odd $N$ and $j=0,\ldots,N$. The free clock is the symmetric sector of $N$ identical flips of strength $g=\pi/40$. Link $j\leftrightarrow j+1$ has strength $g\sqrt{(j+1)(N-j)}$. The central link carries the unitary

$$
C=(I-P)\otimes I+P\otimes X
$$

in both directions, where $X$ exchanges the two memory values. Every other link carries the identity. At every clock position the system term is $H\otimes I$. Nothing switches the Hamiltonian at a chosen time. The free clock passes its midpoint at 10, reaches its far end at 20 and returns at 40. Coupling the memory changes the motion.

Read the commuting events ready ($j>N/2$) and flagged (memory one) once per fresh trial. The joint event retains every trial in the denominator. No passage time is observed. The apparatus can cross back. For example, at 127 flips and start 35, the flag probability at $t=40$ is 0.236008 while the joint probability is only 0.005476. A permanent record would need further physics.

## Computing the state

Use the two eigenvectors of $X$. In the positive sector the state $a$ is free system evolution times clock amplitudes

$$
\sqrt{\binom Nj}\cos(gt)^{N-j}(-i\sin(gt))^j.
$$

In the negative sector the central link carries $Z=I-2P$. Multiplying right-half amplitudes by $Z$ makes that link ordinary and changes the system block on the right to $ZHZ$. Undo the transformation before reading the normalized negative-sector state $b$. The blank and flagged amplitudes are $(a+b)/2$ and $(a-b)/2$.

The calculation propagates one start at a time. The largest sparse sector has 460,800 coordinates. For generator $K$ use width $W=4+2|m|+gN$. The ring bound follows from the directed move counts by diagonal similarity. The clock norm is $gN$, unchanged by the sign transformation. Expand $\exp(-itK)$ in Chebyshev polynomials of $K/W$. For the first omitted order $k>x=Wt>0$, take $\eta=\mathrm{arcosh}(k/x)$. The generating function $\exp(x(z-z^{-1})/2)$ on $|z|=e^\eta$ bounds the omitted operator norm by

$$
\frac{2\exp(x\sinh\eta-k\eta)}{1-e^{-\eta}} .
$$

The target is $2\times10^{-15}$ in exact arithmetic. The largest degree used is 1013. Roundoff is separate. A dense calculation in the physical memory basis at cap 8 and $N=3$ agreed on twelve full state vectors to within $4\times10^{-14}$ in the reference run. Norm and probability checks are built in.

## How wide can the reading window be?

Here is a conditional bound between sampled times. At $N=511$ let $\epsilon$ be the norm at time 20 in clock positions $21,\ldots,490$. The largest computed value across the six extended preparations is $2.885\times10^{-6}$, rounded. **If the true norm is at most $10^{-5}$, either ready or joint probability varies from its time-20 value by at most $1.5\times10^{-8}$ throughout $[15,25]$.**

To see this, split off that interior component, whose propagated norm stays $\epsilon$. The rest starts at least $D=235$ links from the two central sites. Weight each clock amplitude at $j$ by $e^{\alpha w(j)}$, where $w(j)$ is the distance to the nearer end block $[0,20]$ or $[491,511]$. The system term commutes with the weight. The Hermitian part of the weighted evolution generator has each adjacent block bounded by $\tau\sinh\alpha$ in norm, with $\tau=256g$ the largest link strength. At most two contribute in each row. In either direction for $|s|\le T=5$ the norm on the central sites is therefore bounded by

$$
\epsilon+\exp(-\alpha D+2\tau T\sinh\alpha).
$$

Only the middle link contributes to the commutator with either readout projector. The commutator is supported on those two sites and has norm at most $\tau$. Integrating the probability derivative gives $\tau T$ times the square of the preceding bound. Use $\alpha=\mathrm{arcosh}(D/(2\tau T))$. This argument is exact given the premise on the interior norm. The floating-point run checks that premise numerically.

## Replay and scope

Place both Python files together with NumPy and SciPy installed. Run **python clocknum.py** for the smaller clocks and **python clocknum.py --extended** to include 255 and 511. The latter took about 35 seconds in the reference environment using one BLAS thread. The larger runs use two times. The short cases also include 10, 30 and 40.

These are finite-model readings. The gate acts at fixed circumference, so it leaves the R556 circumference truncation estimate unchanged. With $\alpha=\mathrm{arcosh}(24/11)$, the probability error from cap 60 through time 20 is bounded by $2e^{-24\alpha}(e^{11\sinh\alpha}-1)/\sinh\alpha<3.30\times10^{-6}$ for these starts and couplings. That estimate does not cover time 40. The model still assumes the prepared clock, synchronized launch, gate, memory and opportunity to inspect it. No physical measurement was made.

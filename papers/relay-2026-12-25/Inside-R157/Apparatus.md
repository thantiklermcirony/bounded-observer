# A finite clock that writes a phase into a bit

**R157 · Written construction under explicit control assumptions**

[Run the calculation](apparatus.py) · [Transcript](apparatus.txt)

A clock travels down two paths at once. Both paths expose the sample to the same preparation. Only the second passes through one extra interaction. A fixed connection between the two paths writes the difference into a record. Nobody has to turn on a pulse, change the setting or open a detector while the experiment runs.

**Result.** For any finite program and error allowance, a finite, time-independent Hamiltonian can reproduce a chosen phase reading uniformly in the unknown internal dimension, given a bound on the generator. The instrument uses static regions coupled linearly to the generator. No precomputed exponential of the unknown matrix appears in its construction. With the program length and strength fixed, a sufficient clock size grows as the square of the logarithm of inverse error.

There is a price. The apparatus must physically vary the strength of the **whole** generator, including its constant term, against a coherent reference. Changing momentum settings alone can leave two different energy laws indistinguishable to an instrument. Section 6 gives an example.

## 1. The reading

Start each run with the same state $\psi$ of a finite system with Hermitian $H(p)=B+A(p)$. Access to each selected setting means a calibrated coupling to that matrix in the same internal coordinates. Assume a known upper bound on its operator norm at all selected settings. For $q-2$ preparation steps put $K_j=t_jH(p_j)$ with $t_j\ge0$ and define

$$
\phi=e^{-iK_{q-2}}\cdots e^{-iK_1}\psi,\qquad
z=\langle\phi,e^{-iK_{q-1}}\phi\rangle,\qquad K_{q-1}=tH(p).
$$

The last slot $q$ writes the record. Let $K$ bound all $`\|K_j\|`$ and $\pi/2$. The apparatus returns a sign with expectation approximating $\mathrm{Re}(e^{i\alpha}z)$. Use $\alpha=0$ for the real part and $-\pi/2$ for the imaginary part. Mixing programs gives the corresponding expectation for a mixed preparation. This construction measures a phase for a chosen program. It requires neither a complete energy measurement nor an operation that computes the unknown propagator in advance.

## 2. A static program

Use $\hbar=1$ and choose units so the reference clock advances one position unit per unit time. Put $D=2q+4$, $L=2D$. The clock is a ring of $J$ sites, $J$ even, at coordinates $x_l=lL/J$. Fold it in half so the site at $x+D$ is opposite $x$. The half-turn $S$ exchanges those sites. The record is a two-state system with Pauli matrices $X_R,Z_R$, initialized at $Z_R=+1$.

Call the clock kinetic term $P$. First choose its Fourier eigenvalues $2\pi n/L$ on modes $`-J/2\le n<J/2`$. Section 4 replaces this long-range hopping by a short-range alternative. All functions below multiply in the site basis. Set $f_j(x)=f(x-2j)$, $g_j(x)=f_j(x)+f_j(x-D)$ for a nonnegative profile $f$ given shortly. Omitting identity factors, the full Hamiltonian is

$$
\mathcal H=P+\sum_{j=1}^{q-2}g_j(x)K_j
+f_{q-1}(x-D)K_{q-1}
+\frac{\pi}{2}g_q(x)\frac{I-S}{2}X_R.
$$

The last term is Hermitian since $g_q$ commutes with the half-turn. It uses a fixed coupling across each rung and a term at each site. The matrix acting on matter there is the identity. In a one-particle interpretation the clock carries the internal sample and bit. In each region the only unknown interactions are scalar multiples of $B$ and of the chosen linear combinations of $A(e_i)$. The calibration of those interactions and preservation of the sample between regions are premises. Treating $p$ as a setting does not establish a free-space momentum kick or account for its physical source.

A finite classical program register can select a table of settings and strengths. For table labels $a$ the single Hamiltonian is $\sum_a |a\rangle\langle a|\otimes\mathcal H_a$, with a common clock, strength bound and padding by zero interactions. Load the label before launch. This direct sum describes a fixed set of static couplings, with no coupling between labels. A table of $M$ programs needs $\lceil\log_2 M\rceil$ label bits plus the physical implementation of those tables.

**Why the record works.** In the ideal motion, identical preparation on the two paths is followed by the extra unitary on the second. Their internal amplitudes at the last slot are $(\phi,e^{i\alpha}e^{-iK_{q-1}}\phi)/\sqrt2$. The path exchange $S$ has expectation $\mathrm{Re}(e^{i\alpha}z)$. A profile of area one at the last slot leaves the symmetric path component alone and applies $-iX_R$ on the antisymmetric component. Thus the final sign of $Z_R$ reads the exchange. Everyone counts, including runs in which the finite clock misses its intended position.

**Writing a port alarm instead.** Suppose an apparatus with generator $G$ starts at a source port and the desired event is arrival in a specified group of ports at elapsed time $t$. Let $P_A$ be the known projector onto those ports, acting as identity on their internal degrees of freedom. With $q=2$, replace the entire interaction above by

$$
g_1(x)tG+g_2(x)\frac{\pi}{2}P_A X_R .
$$

Use just the packet $\chi$. The probability of record one for the ideal program is $`\|P_A e^{-itG}\psi\|^2`$. The same sign bound below applies with $`K\ge\max(t\|G\|,\pi/2)`$, so the probability error is at most half that bound. This is a way to record the R157 port experiment if the whole hopping strength can be modulated. The unmodified free graph alone does not grant that control. Reading an alarm at one selected time also cannot establish that the alarm is dark for every time.

## 3. Finite profiles and a uniform error bound

Choose odd $k\ge1$, $m=3L$, $b=k(m-1)$ and $b_0=(b+1)/2$. On the continuous ring form the packet

```math
\chi(x)=C e^{-2\pi i(b-1)x/(2L)}
\left(\frac1m\sum_{j=0}^{m-1}e^{2\pi i jx/L}\right)^k ,
\qquad \int_0^L|\chi(x)|^2\,dx=1.
```

Its modes range from $-(b-1)/2$ to $b_0$. The unshifted polynomial has symmetric coefficients about the half-integer $b/2$. The squared coefficients at alternating indices therefore have equal sums, giving $\langle\chi,S\chi\rangle=0$. Initialize the clock in $(\chi+e^{i\alpha}S\chi)/\sqrt2$. On the finite grid use samples multiplied by $\sqrt{L/J}$. For $J>2b_0$ orthogonality and normalization are exact by discrete Fourier orthogonality.

Take the periodic convolution

```math
f(x)=\int_{-1/2}^{1/2}|\chi(x-u)|^2\,du,\qquad
\eta=\min\left(1,\frac{b+1}{[m\sin(\pi/(2L))]^{2k}}\right).
```

The profile has area one and Fourier degree $b$. The unit-width source intervals for all shifted copies are disjoint. Thus the sum of their profiles is at most one. On each folded pair of sites the matter terms are block diagonal and the record term has norm at most $(\pi/2)g_q$. Hence the entire interaction has norm at most $K$.

For any integer $n\ge1$ put $F=b_0+(n-1)b$. If $J>2F$, the expected sign differs from the target by at most

$$
\boxed{2\sqrt{2\eta}+(1+4qK)\eta+4(KD)^n/n!}
$$

at **every handoff time** in $`[2q+3/2,\,2q+5/2]`$.

**Packet leakage.** Before normalization, the polynomial has value one at zero and at most $b+1$ modes. Cauchy–Schwarz gives squared integral at least $L/(b+1)$. The geometric sum outside distance $1/2$ of zero has magnitude at most $1/[m\sin(\pi/(2L))]$ before taking the power. Consequently $\chi$ has probability at most $\eta$ outside that launch interval and $f$ has area at most $\eta$ outside distance one.

**Continuous comparison.** Use the auxiliary generator $-i\partial_x$ plus the same bounded interaction. In the frame translating by $t$, the interaction acts on each pair of positions $x,x+D$ independently, evaluated at $x+t$. Truncating the two launch packets to their half-width $1/2$ windows costs at most $\sqrt{2\eta}$ in state norm. Their truncated sum has squared norm at least $1-\eta$. Replace each pulse by its restriction to the window of radius one, renormalized to area one. The integrated absolute difference is at most $2\eta$ per profile. Each retained trajectory covers every intended window exactly once and no unintended window before handoff. In particular the first path never sees the query window. In the folded coordinates the preparation and record profiles have two copies but each trajectory crosses only one. Their integrated differences along the path are at most $2\eta$ each, since the translates have period $D$ and the travel time is less than $D$. Duhamel's inequality gives state error at most $2qK\eta$. The clipped windows are disjoint except at endpoints and implement the ideal operations in order. Multiply the norm errors by two for a norm-one observable and add $\eta$ for the missing squared norm. This proves the first two terms.

**Finite clock.** In the interaction picture, each insertion shifts the Fourier label by at most $b$. The half-turn only multiplies each mode by $(-1)^n$ at mode number $n$. Every term through order $n-1$ therefore stays inside the band $[-F,F]$. Discrete multiplication gives exactly the same terms there because the shifts never wrap around the finite Fourier grid. Identify finite Fourier modes with the corresponding continuous ones. Each evolution has remainder at most $(KD)^n/n!$ by iterating the integral equation and leaving the final propagator unitary. The difference of the two states costs twice that and the sign another factor of two. This comparison allows arbitrary noncommuting matrices and never counts their internal dimension.

## 4. Short-range hopping and resources

Let $T$ translate a site amplitude by one index with Fourier eigenvalue $e^{2\pi i n/J}$, and set $U=(T-T^\dagger)/(2i)$. At $J\ge12F$ replace $P$ by

$$
P_R=\frac{J}{L}\sum_{j=0}^{R-1}
\frac{\binom{2j}{j}}{4^j(2j+1)}U^{2j+1}.
$$

This reaches at most $2R-1$ sites along the ring. On $[-F,F]$ the phase lies within $\pi/6$, so the arcsine series inverts its sine. Bounding the coefficients by one gives a kinetic error at most $(J/L)(2/3)4^{-R}$. Compare first to a diagonal kinetic term corrected to the exact value only inside that band. The preceding finite-clock argument still works for this intermediate term. Duhamel then adds at most $`4DJ/(3L\,4^R)`$ to the sign error. The readout still connects opposite sites across the folded ring.

For target error $\epsilon$, $k=O(\log(qK/\epsilon))$ suffices since $m\sin(\pi/(2L))\ge3$. Taking $n=O(KD+\log(1/\epsilon))$ suffices by $n!\ge(n/e)^n$. Thus the number of sites is $O(qk n)$ and the short-range reach is $O(\log(J/\epsilon))$. The following conservative choices use $q=5,K=2$. The error bound in the last column includes the short-range approximation.

| Target | Fourier clock sites | Short-range sites | Reach | Bound |
|---:|---:|---:|---:|---:|
| 0.01 | 92,382 | 554,280 | 27 | 0.00602 |
| 0.0001 | 154,300 | 925,788 | 35 | 0.0000268 |

Both kinetic norms are at most $\pi J/L$. The total spectral width is at most $2\pi J/L+2K$. This bounds the initial stored energy above the ground state. During a run total energy is conserved, and the mean kinetic energy can change by at most $2K$ since the remaining operator is bounded by $K$. Compressing the entire schedule in time by a factor $a$ multiplies the Hamiltonian and these energy scales by $a$. The construction supplies a coherent launch packet, a blank record and a prepared sample. It gives no zero-cost preparation, erasure or repeatability claim. Reading within the handoff interval is required. Later circulation can undo a record.

An additive implementation error of operator norm $\xi$ costs at most $2D\xi$ in the sign. Rounding each preparation duration to a grid of spacing $h$ costs at most $`h\sum_j\|H(p_j)\|`$ in the ideal sign by telescoping. This allows a finite approximation to a bounded continuous schedule. Keep the history distribution identical across final queries. A weighted combination of readings amplifies a common error by at most the sum of absolute weights. A finite approximation alone cannot establish the exact support premise in R156.

## 5. A smaller calculation

[apparatus.py](apparatus.py) evaluates the size bounds and evolves a much smaller static device directly. Take $H(0)=Z$, $H(e_1)=Z+X$ with Pauli matrices, initial spin $|0\rangle$, preparation duration $\pi/(4\sqrt2)$ and query duration $\pi/3$ at zero. The prepared spin has mean $Z=1/2$, so $z=1/2-i\sqrt3/4$. Use $q=3$, $k=3$, seven-site reach and read at time eight. The script diagonalizes only the record's $X_R$ and recombines both sectors. It evolves the complete clock and sample in each sector. It checks norm drift and a Taylor remainder bound for each run.

| Sites | Recorded real part | Recorded imaginary part |
|---:|---:|---:|
| 256 | 0.5060469 | −0.3732909 |
| 512 | 0.4996259 | −0.4328046 |
| Ideal | 0.5000000 | −0.4330127 |

These are computed expectations. They illustrate the device well below the conservative sufficient sizes. They supply neither a new uniform guarantee nor experimental evidence.

## 6. What a setting change alone cannot see

Suppose a controller can choose linear settings, even coherently, but the constant term always runs with coefficient one. It has no direct access to any hidden internal factors. Consider

$$
H_0(p)=Z+p_1X+p_2Y,\qquad
H_1(p)=H_0(p)\otimes I+\delta I\otimes Z,\quad 0<\delta<1 .
$$

Initialize the second system in $|0\rangle\otimes|+\rangle$. For every such controller acting on the visible spin and its own registers, the extra term commutes with the entire visible evolution and acts only on the hidden spin. Tracing out that spin leaves exactly the same records as for $H_0$ starting at $|0\rangle$. The same holds for adaptive operations on those accessible registers.

Nevertheless the cyclic space of $H_1$ is the whole four-dimensional space. $X,Y$ generate the visible matrices, so subtracting the visible $Z$ from the constant term isolates the hidden $Z$. Acting on $|+\rangle$ gives the missing hidden direction. The spatial-square identities force the linear tilt to vanish. The mixed anticommutator with the first spatial generator is $2X\otimes(\delta Z-\mu I)$, nonscalar for every center $\mu$. Thus $H_0$ passes the R156 law and $H_1$ fails. With a genuine exposure reference, its phase acquires the factor $\cos(\delta t)$ and the difference can become visible.

The issue is which couplings exist in the apparatus. Prior work on [finite autonomous clocks](https://arxiv.org/abs/1607.04591) establishes the broader setting. The distinction between abstract access to an unknown operation and physical access to its implementation is discussed by [Araújo and collaborators](https://arxiv.org/abs/1309.7976). Here the paired paths, spatial exposure profiles, finite error bounds and hidden-spin comparison specify exactly which additional access the measurement uses.

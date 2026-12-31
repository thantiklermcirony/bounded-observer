# Which list survives the repair?

**Daniel John Murray · Bounded Observer R542 · Finite repair theorem**

[Independent checks](modes.py) · [Transcript](modes.txt)

A three-list counter can retain the original list with probability about 65 percent during correction. Does that advantage survive a large counter? On the two R541 rings it improves the chance by almost a factor of two, yet even the better chance is below three in a thousand.

| Lists $M$ | Matched orientations | Opposite orientations |
|---|---|---|
| 3 | 0.647603014 | 0.333333333 |
| 715 | 0.002796867 | 0.001398601 |
| 1,287 | 0.001553898 | 0.000777001 |

These are sharp probabilities of returning to the **same named list**, minimized over definite starting lists and wrong offsets. The count is repaired with certainty in each case. No experimental frequencies enter the table.

## 1. The allowed operation

Fix the evidence and decode the count into its offset. Keep the same list labels across correction. The apparatus has a good sector and $B$ wrong sectors. A finite work register starts in one pure ground state $|0\rangle$ of energy zero. We may design its nonnegative spectrum and degeneracies. A unitary $U$ commutes with the sum $H$ of the bare apparatus and work Hamiltonians. It fixes every ready good input and maps every ready wrong input into the good sector. Here ready means that the work register starts in $|0\rangle$.

This optimization allows arbitrary couplings and a single use. The work register, the preparation of a sharp list and the delivery of the unitary are resources. There is no extra input containing the starting list. The score tests one read of the list after the operation.

For one wrong sector write $E_m$ for the wrong energies and $G_n$ for the good energies, in Fourier order modulo $M$. Use columns

$$
 v_m^\theta(j)=M^{-1/2}\exp[-ij(2\pi m+\theta)/M]
$$

with angles $a$ for wrong and $g$ for good. This gives the R541 closing matrix entry $H_{0,M-1}=w e^{ig}$ in the good ring. The first result permits arbitrary real energies in these bases, including degeneracies.

## 2. What can interfere?

For a shift $k$ and a work deposit $d\ge0$, group the input modes into sets

```math
 S_c=\{m\mid E_m-G_{m+k}=d\},\qquad c=(k,d).
```

Use only nonempty sets. If the ready ground must be unique, drop $d=0$ throughout. Otherwise fresh orthogonal zero-energy tags are allowed. An uncovered mode makes deterministic correction impossible. With every mode covered the optimal worst-site retention is

```math
 \boxed{P_*=\frac1{M^2}
 \left(\max_{p_c\ge0,\ \sum_c p_c=1}
 \sum_m \sqrt{\sum_{c\ni m}p_c}\right)^2.}
```

Here $c\ni m$ means $m\in S_c$. The full worst-offset optimum is the minimum of these optima over wrong sectors. The work register can use disjoint tags for different offsets.

**Proof.** Expand the output of wrong mode $m$ as $\sum_k |v^g_{m+k}\rangle\otimes z_{mk}$ in the good sector. The work vector $z_{mk}$ has energy $E_m-G_{m+k}$ when nonzero, and $`\sum_k\|z_{mk}\|^2=1`$. The same-site amplitude in work space is

$$
 \frac{e^{-ij(g-a)/M}}{M}
 \sum_k e^{-2\pi ijk/M}\sum_m z_{mk}.
$$

Averaging the squared norm over $j$ removes unequal shifts. Work orthogonality removes unequal deposits. Write $z_{mc}=z_{mk}$ for the corresponding group. With $`t_{mc}=\|z_{mc}\|`$, the worst site obeys

```math
 M^2P\le M^2\bar P=
 \sum_c\left\|\sum_{m\in S_c}z_{mc}\right\|^2
 \le\sum_c\left(\sum_{m\in S_c}t_{mc}\right)^2 .
```

Every nonnegative array with unit squared row sums attains its right side at **every** site. Give each group one orthogonal work tag of energy $d$ and put $z_{mc}=t_{mc}|c\rangle$. Within a tag, different inputs have distinct final mode indices $m+k$. The outputs are therefore orthonormal and perpendicular to all ready inputs. Swap each ready wrong mode with its output and act as the identity on the complement. Each swap stays in one energy space.

To maximize the square root of the last expression, take the scalar product of the column sums with a nonnegative unit vector $`(\sqrt{p_c})_c`$ and maximize over both arrays. For fixed $p$, Cauchy–Schwarz on each row gives exactly $\sqrt{\sum_{c\ni m}p_c}$, attainable by a parallel row or any unit row if the restricted vector vanishes. This proves the formula.

**How close to a translation?** Put $r=\max_c |S_c|$. Taking one largest group and tagging each leftover input separately gives the lower bound below. Cauchy–Schwarz in each group gives the upper bound.

```math
 \frac{r^2+M-r}{M^2}\le P_*\le\frac rM .
```

Perfect retention holds exactly when $E_m=G_{m+k}+d$ for all $m$ at one allowed shift and deposit. A score at least $1-\epsilon$ forces a common translation on at least $(1-\epsilon)M$ entries. The floor $1/M$ is sharp exactly when all groups are singletons. Ordering the energies by size before matching would discard the phase information responsible for this test.

## 3. Odd rings

Take $M=2h+1\ge3$, $w>0$ and

```math
 E_m=2w\cos((2\pi m+a)/M),\qquad
 G_n=2w\cos((2\pi n+g)/M),\qquad 0<a<\pi/2.
```

R541 uses $a=M\arctan(\tan(\pi/(2M))/3)$. The result holds throughout this angle interval. Simultaneously reversing both phases just conjugates the construction.

```math
 \boxed{\begin{aligned}
 g=\pi-a&\quad\Longrightarrow\quad
 P_*=(2M-3+2\sqrt2)/M^2,\\
 g=-(\pi-a)&\quad\Longrightarrow\quad P_*=1/M.
 \end{aligned}}
```

At fixed $k$ the deposit equals

$$
 4w\sin\left(\frac{2\pi k+g-a}{2M}\right)
 \sin\left(\frac{2\pi(2m+k)+a+g}{2M}\right).
$$

The first factor after $4w$ is nonzero. Two distinct inputs $m,m'$ give the same deposit precisely when

$$
 2\pi(m+m'+k)+a+g\equiv M\pi\pmod{2M\pi}.
$$

For opposite orientations this is impossible, so each offset has site average exactly $1/M$ under every allowed repair. For matched orientations the partner is $m'=h-k-m$ modulo $M$, and $G_{m+k}=-E_{m'}$. Thus a pair occurs precisely at a positive sum $E_m+E_{m'}$, and $m=m'$ gives a singleton if allowed. There are no zero sums since the two ring spectra are disjoint.

**Two forced branches.** Rank wrong modes $1,\ldots,M$ in descending energy, writing $m_i$ for the Fourier index at rank $i$. Their energies are $2w\cos(q_i/M)$ with

$$
 m_{2t+1}=t,\quad q_{2t+1}=2\pi t+a,\qquad
 m_{2t}=-t,\quad q_{2t}=2\pi t-a.
$$

A sum is positive exactly when $`q_i+q_j<M\pi`$. Since $`q_1+q_M<M\pi`$ and $q_2+q_{M-1}>M\pi$, each of the two lowest inputs can only use rank 1 as partner. Write $u,v$ for their unit work vectors, and $x,y$ for the corresponding rank 1 branches. Set $`s=\|x\|^2+\|y\|^2\le1`$.

The averaged score has the following exact deficit, with $C=2M-3+2\sqrt2$.

```math
 \begin{aligned}
 C-M^2\bar P
 ={}&\sqrt2\left(\|x-u/\sqrt2\|^2+\|y-v/\sqrt2\|^2\right)
       +(\sqrt2-1)(1-s)\\
 &+\sum_{\text{other pairs }c}\|z_{mc}-z_{m'c}\|^2
 +\sum_{\text{singletons }c}\|z_{mc}\|^2 .
 \end{aligned}
```

Indeed each pair contributes twice the sum of its squared norms less the squared difference, and all squared row norms sum to $M$. Completing squares on the two forced pairs gives the first line. This also quantifies stability. If the worst score is within $\epsilon$ of $C/M^2$, each nonnegative term is at most $M^2\epsilon$. The constraint fixes the relative phases as well as the weights of the two branches at equality.

**Attainment.** Pair rank 1 with $M$ and $M-1$, giving rank 1 amplitude $1/\sqrt2$ on each and the two low inputs amplitude 1. Pair every remaining rank $i=2,\ldots,h$ with $M-i$ using unit amplitudes. Each such angle sum is $(M-1)\pi$. For a pair with Fourier indices $m,m'$ send $m$ to good mode $h-m'$ and $m'$ to $h-m$, using one shared work tag at deposit $E_m+E_{m'}$. Distinct pairs and offsets receive separate tags. Every deficit vanishes and every starting site has the same score. The work dimension is $1+B(h+1)$.

## 4. Reverse the good phase with the same work register

Reflect each final Fourier index $n$ to $-n$. This preserves energies. For each pair the two shifts now differ by $2(m-m')$ modulo $M$. The pairs just constructed all have $m-m'=\pm h$ modulo $M$, so the difference is $\pm1$. Hence the only site-dependent term in $M^2P_j$ is a first harmonic

$$
 2\mathrm{Re}\left(e^{2\pi ij/M}\sum_c b_c e^{i\phi_c}\right).
$$

Here $b_c$ is the product of the two branch magnitudes on the pair. Either sign of the shift difference can be absorbed in the freely chosen relative phase $\phi_c$. The first two weights are $1/\sqrt2$ and the other $h-1$ are 1. Cancel the unit weights in pairs. If none is left, give the first two opposite signs. If one is left, give it sign $-1$ and take the first two phases $\pi/4$ and $-\pi/4$. This attains $1/M$ at every site and keeps the offsets in disjoint work subspaces.

For three lists and two wrong offsets, both orientations therefore need just five work dimensions. This is minimal. In units $w\sqrt{3/7}$ at the R541 angle the two lower inputs at $-2,-1$ can only land at $-3$, demanding two orthogonal offset tags at each deposit 1 and 2, in addition to the ready state.

## 5. Exact resonance and finite tolerance

Detune the matched good angle by any sufficiently small nonzero $\delta$. The two spectra remain disjoint and the lowest good energy stays below all wrong energies. The sine test now excludes every pair. Under **exact** conservation the sharp value drops immediately to $1/M$. This is a consequence of the exact constraint, even for a very small change in the generator.

To state a separate finite tolerance result, allow $`\|[H,U]\|_{\rm op}\le\xi`$ while retaining deterministic correction. For $\eta>0$ set

```math
 r(\eta)=\max_{k,\ d\ge0}
 \#\{m\mid |E_m-G_{m+k}-d|\le\eta\}.
```

Then

$$
 \boxed{\sqrt P\le \sqrt{r(\eta)/M}+\xi/\eta.}
$$

Resolve each $z_{mk}$ into work energies $d$ before averaging sites. On each input mode the sum of squared component norms weighted by $(E_m-G_{m+k}-d)^2$ is at most $\xi^2$, by applying the commutator to that input. The total squared norm outside the tolerance is therefore at most $M\xi^2/\eta^2$. In the direct sum over $(k,d)$, the near contributions after summing over $m$ have norm at most $\sqrt{r(\eta)M}$ by Cauchy–Schwarz. The far contributions have norm at most $M\xi/\eta$. Add these norms and divide by $M$.

Conversely, if all other modes can be repaired exactly, one group of $r(\eta)$ near matches with a fresh tag and separate exact tags on the remaining inputs gives $P\ge(r(\eta)^2+M-r(\eta))/M^2$ with commutator norm at most $\eta$. The two-dimensional swaps have disjoint support and each mismatches its two energies by at most $\eta$.

For the detuned ring, use the new good modes and keep the matched deposits. The angle change gives a common phase at each site, so the matched probabilities survive. Each good energy moves by at most $2w|\delta|/M$. For a unitary with commutator norm at most this amount, supply **one extra tag per wrong offset** at deposit $E_0-\min_n G_n$ using the detuned good energies. The new tag with the good ground mode gives a spare state at the energy of the top input $m=0$. Swap their two-dimensional span with the span of its two intended output coordinates. Use the equal sum for the top input and the equal difference for the spare. Between these spaces the commutator norm is just the largest energy mismatch, because the source energy is scalar. All other input swaps are one-to-one with disjoint supports.

These bounds concern the bare commutator. They do not equate a conservation error to elapsed time, or supply a physical device for realizing it.

## 6. Replay

Run `python modes.py` with assertions enabled. The integer controls use exact arithmetic. For the score $13/25$ the script checks weights $q_m$ summing to 13 with $\sum_{m\in S_c}1/q_m\le1$ in every group. Weighted Cauchy–Schwarz then bounds $25P$ by 13, attained by two disjoint groups. The $3/5$ control uses five overlapping triples with equal amplitudes on the three appearances of each input.

The ring checks use floating point, grouping deposits within $10^{-11}$. They enumerate every shift for both orientations on the tested rings and check cancellation of all nonconstant harmonics in the constructions. The direct read uses every site through 23 lists and five selected sites on each large ring. The detuning control checks loss of exact pairs on the small rings and the modified construction on all tested sizes. The analytic equalities above are independent of numerical grouping tolerances.

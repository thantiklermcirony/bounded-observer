# When can earlier records settle several new questions?

**Daniel John Murray · Bounded Observer R543 · Many-message comparison**

[Smallest single-answer bank](Certainty.md) · [Arithmetic checks](savings.py) · [Transcript](savings.txt) · [A sequential device](Machine.md)

The choice of physical levels makes a measurable difference in the model. Three readers receive $m$ new triples. They want all $m$ answers relative to the same earlier reference. They may decline to answer. A declaration must settle **every** digit correctly. How many earlier triples $n$ are needed for any positive chance of success?

On the cyclic support it always takes $2m$. Allow both orders of the energy modes and the R542 levels $(-3,1,2)$ reduce the asymptotic price to three earlier triples for every two new ones. A finite discrepancy repeats every eight questions. Detuning the gaps to an irrational ratio restores $2m$ under exact conservation. This arithmetic distinction is about a specified measurement rule. No finite-precision experiment can certify irrationality.

## 1. A necessary and sufficient support condition

Use the separate local energy restriction of [Certainty](Certainty.md), with a common centered spectrum $g$ of three distinct energies. Let $d_i$ be its three cyclic shifts. These sum to zero, have equal nonzero norms and pairwise inner product minus half their squared norm. Thus $Dk=\sum_i k_i d_i$ identifies a count vector $k$ at given length. The $m$ targets have independent uniform labels $r_j$ conditional on the bank label $q$. Each has state

$$
 3^{-1/2}\sum_{i=0}^2 \omega^{r_j i}|i,i+1,i+2\rangle,\qquad \omega=e^{2\pi i/3}.
$$

The desired word has entries $r_j-q$ modulo three. Use $V$ for the allowed bank charges, vectors of three local total energies. A declaration is possible exactly when there exists a $t$ satisfying

$$
 \boxed{t-Dk\in V\quad\text{for every } k\ge0,\quad\sum_i k_i=m,}
$$

where all counts are integers. The statement is for a bank whose preparation we may optimize. No copy of a label is made accessible to the reader.

**Proof.** Give the decoder $q$ for an upper bound. In sector $t$ the $3^m$ signal columns are a diagonal matrix of square roots of bank masses $p_{t-Dk}$ times the unitary Fourier matrix of the group of ternary words. The row for a word uses its counts $k$. The argument of [Certainty](Certainty.md) with all word translations bounds the average no-error contribution by the least row mass. This is the symmetric-state discrimination mechanism of [Chefles and Barnett](https://arxiv.org/abs/quant-ph/9807023) applied to each energy sector. It applies also to mixed banks by purification. A missing branch forces zero.

Conversely, for one complete sector assign equal amplitude magnitudes to one bank product string per charge $t-Dk$, with phase $\omega^{-q\sum_i i k_i}$. The phase on every target word $x$ in this sector becomes $\omega^{\sum_j (r_j-q)x_j}$. Each lab distinguishes its branch vectors by the target word. Two labs measure in the Fourier basis within their local sector and relay their outcomes. After correcting the corresponding phases the third lab can read the entire word in a Fourier basis. All other sectors are declined. The probability of this sector is $1/K_m$, where

$$
 K_m=\binom{m+2}{2}
$$

counts the distinct charges. In particular an exponential number of possible label words does not require that many different bank charges. The targets themselves still occupy an exponentially growing space.

## 2. The cyclic price and the cost of returning a reference

On the cyclic support write $t=Dl$ with $|l|=n+m$. A complete sector requires $l_i\ge m$ for each $i$, by taking the constant target words. This is sufficient too. Thus $n\ge2m$. At equality the unique sector has $l=(m,m,m)$ and $t=0$. The smallest of $K_m$ distinct bank masses is at most $1/K_m$, so the construction is optimal. With independent copies the optimum at this size is instead

```math
 \frac{(2m)!}{(m!)^2\,3^{2m}} .
```

Indeed the bank counts are $(m,m,m)-k$ and the least multinomial mass occurs at a permutation of $(0,m,m)$ by moving counts towards the extremes. Within a sector the first two labs can Fourier-erase the whole histories and the third can collect and attenuate the word branches, since a local cyclic string identifies the common history.

**An exact return is impossible on a conclusive branch** under conserving implementations with only fixed-charge blank ancillas and invariant flags. For a pure bank let $V_0$ be its actual finite charge support. The observed successful output, including every spent register, must occupy only totals belonging to $\bigcap_k(V_0+Dk)$, up to a fixed blank shift. This holds because each incomplete sector has zero conclusive norm. A pure bank returned intact would be uncorrelated with everything else. A single occupied charge of the rest then requires some translate of all of $V_0$ in this intersection. All translated sets have equal finite size, while two distinct translates cannot coincide. Equivalently a coordinate width of the intersection is smaller by at least the range of the corresponding signal totals. This argument concerns a specified no-error task. It complements the general literature on [finite references and asymmetry](https://arxiv.org/abs/1812.08214).

## 3. Exact thresholds for the balanced spectrum

Allow every permutation of $(-3,1,2)$ in each earlier triple, still with a coherent choice of initial bank. Write $N=\lceil3m/2\rceil$ for $m\ge1$. The minimum is

```math
 n_{\rm perm}(m)=
 \begin{cases}
 N & m\bmod8\in\{0,1,3\}\ \text{and }m\ne3,\\
 N+1 &\text{otherwise}.
 \end{cases}
```

If only total energy zero is required of the whole bank, individual triples need not be permutations. The minimum becomes $N+1$ at $m=2,3,4$ and $N$ everywhere else.

| New questions | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cyclic only | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 |
| Each triple a permutation | 2 | 4 | 6 | 7 | 9 | 10 | 12 | 12 | 14 | 16 | 17 | 19 |
| Total zero only | 2 | 4 | 6 | 7 | 8 | 9 | 11 | 12 | 14 | 15 | 17 | 18 |

**Proof of the finite correction.** Each local bank total is at most $2n$. A constant target word can place energy $-3m$ in any lab, so $t_j\le h=2n-3m$. The sum of the $t_j$ is zero, hence $n\ge N$. Set $u_j=h-t_j$. The $u_j$ are nonnegative integers summing to $3h$. Relative to all-high bank letters, the deficit required in each lab is

```math
 x_j=2n-t_j+(Dk)_j=u_j+4a_j+5b_j ,
```

where $a_j,b_j$ count target entries at local energies 1 and 2. The three $(a_j,b_j)$ are cyclically adjacent count pairs. A bank letter contributes deficit 0, 1 or 5. With $l_j$ lowest letters, feasibility requires

$$
 L_j=\max(0,\lceil(x_j-n)/4\rceil)\le l_j\le U_j=\lfloor x_j/5\rfloor .
$$

Independent row feasibility is enough for total zero. For permutations we also require $\sum_j L_j\le n\le\sum_j U_j$. This lets us choose integers summing to $n$. Since $\sum x_j=6n$, the middle and highest letter counts across the three labs also equal $n$ each. The resulting integer table with all margins $n$ decomposes into $n$ permutations. At each step the positive entries support a perfect matching by the row and column sums, and subtracting it reduces every margin by one.

For total zero at $m=2,3,4$, the lower size fails. At $m=2,4$ use $u=0$ and one required deficit $4,19$ respectively. At $m=3$ some $u_j\le1$ and a deficit 14 is then required by choosing the other two counts suitably. These violate the row bounds. For $m\ge5$ take $n=N,t=0$. Then $x_j\le5m+1$, and $\lfloor x_j/5\rfloor+(x_j\bmod5)\le m+3\le n$. The remaining small constructions follow from the permutation case.

For the permutation lower bound it suffices to check $m=2,4,5,6,7$ at $n=N$ using only the three rotations of $(0,4m,5m)$ added to $u$. At least one rotation violates $\sum L_j\le n$ for every possible $u$. These finite integer checks are in [savings.py](savings.py). Adding eight target letters and twelve bank triples leaves $h$ and $u$ unchanged. In these three rotations the zero component still contributes no lower bound and the other two lower bounds increase by 5 and 7. Every obstruction therefore repeats. The $m=3$ failure is separate.

For the upper bound the same script tests all $k$ at $t=0$ for $m=1,2,3,4,5,6,7,8,11$ with the table's sizes. These are finite certificates for all sizes. Any target counts of length $m+8$ can be split into counts of lengths $m$ and 8. Add the two bank assignments, costing 12 extra triples. This covers every residue, including the better start at 11 for residue three. The support test establishes existence of a nonzero conclusive rate, with no optimal probability claimed at the wider threshold.

## 4. An inverse observation about the gaps

Let the lowest and highest centered energies be $-A,B$ with $A,B>0$. At fixed spectrum, using the permutation bank or the total-zero bank, the minimum size $`n_*(m)`$ satisfies

```math
 \lim_{m\to\infty}\frac{n_*(m)}m=
 \begin{cases}
 \max(A/B,B/A)&\text{if the ratio of adjacent gaps is rational},\\
 2&\text{if it is irrational}.
 \end{cases}
```

For either rule the extreme target words force $mA\le nB$ and $mB\le nA$ by summing the three coordinate bounds. For irrational gap ratio, at fixed word length each local energy identifies the counts uniquely. **Total energy zero** then fixes each symbol's combined bank count across laboratories to exactly $n$, by comparing with $n$ copies of the three distinct symbols. A complete sector requires at least $m$ of each symbol in each lab's combined counts, forcing $n\ge2m$. The cyclic protocol attains that size.

For rational gaps shift and rescale to levels $0,a,b$ with coprime integers $`0<a<b`$ when computing counts. In centered units put $\gamma=\max(A/B,B/A)$. Choose $n$ between $\lceil\gamma m\rceil+3b$ and that integer plus two so $n+m$ is divisible by three. For each target charge $Dk$, the vector $-Dk$ lies inside the convex hull of the permutations of $(n-3b)g$ in centered units. Indeed the zero-sum plane cut by the coordinate bounds $[-(n-3b)A,(n-3b)B]$ has precisely these permutations as vertices. The extreme inequalities ensure inclusion.

Thus a real bank count matrix with margins $n-3b$ realizes the desired charge. Add $b$ to every entry. The resulting matrix has margins $n$, entries at least $b$ and unchanged centered energy. An integer matrix with the same margins and energies, but possibly negative, is the constant matrix $(n+m)/3$ minus the target count matrix. Each row difference between the real and integer matrices is a multiple of $(b-a,-b,a)$ and the three multipliers sum to zero. Round the multipliers to integers with sum zero by rounding up just enough of the nonintegral values after flooring. This alters every matrix entry by at most $b$ and preserves margins and energies. The result is nonnegative and decomposes into actual permutations. This proves the upper asymptotic bound. The additive cost depends on the denominator scale $b$.

**Interpretation.** In the exact rational model a sub-two asymptotic rate identifies the outer energy ratio up to reversal. The onset can be delayed without bound by increasing the rational denominator. A finite run showing no saving cannot exclude a later resonance. Allow even small conservation error and the sharp arithmetic jumps need reanalysis. A universal carrier required to work under an open interval of detunings must include irrational ratios, so it needs at least $2m$. The [sequential construction](Machine.md) attains this size with the same local operations throughout the interval.

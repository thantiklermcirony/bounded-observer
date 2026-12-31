# When can the readers rule out every wrong answer?

**Daniel John Murray · Bounded Observer R543 · Finite comparison theorem**

[Integer certificates](certainty.py) · [Transcript](certainty.txt)

Suppose the separated readers can say “undecided”. Require that every digit they do report is right on the stated ideal inputs. One earlier reference triple improves their guesses but can never justify a conclusive digit. Two are enough to reach a conclusive rate of $1/3$. No finite supply removes the need to abstain.

Changing this one scoring rule changes where the simplest design fails. Its first loss to a wider arrangement occurs at **eight** earlier triples. With compulsory guesses in R542 it was nine.

## The resources

Use the R542 comparison setting. Three labs each receive one part of the target

$$
 |A_r\rangle=\frac1{\sqrt3}\sum_{i=0}^2\omega^{ri}|i,i+1,i+2\rangle,
 \qquad \omega=e^{2\pi i/3}.
$$

Mode indices wrap modulo three. The local energies in these mode labels are $g=(-3,1,2)$, so $g_i\equiv i\bmod3$. Put $d_i=(g_i,g_{i+1},g_{i+2})$. The readers also receive a bank of $n$ earlier triples prepared with a label $q$. Conditional on $q$, the target label $r$ is uniform and independent of the bank. They want $r-q$ modulo three. They know the preparation rule. All measurement effects commute with the three separate local energy totals. The labs can control each degenerate local sector coherently and exchange classical messages without sending a timing reference.

A bank charge $v$ is the vector of its three energy totals. Write $V$ for the available charges. The **cyclic** support permits sums of $n$ vectors chosen from $d_0,d_1,d_2$. **All permutations** allows all six orders of $g$ on each triple. **Total zero** requires only that the whole bank have energy zero. The latter permits each coordinate from $`\{-3n+4a+5b:a,b\ge0,\ a+b\le n,\ a,b\text{ integers}\}`$, subject to zero sum. The three labs can arrange their symbols independently in this last case. Optimized banks may use coherent superpositions, and need not consist of individually readable copies.

## Exact solution for any finite support

For every total vector $t$ let $`H_t=\{t-d_0,t-d_1,t-d_2\}`$. A complete sector has $H_t\subseteq V$. Count every undecided trial in the denominator. The largest conclusive probability is

```math
 C(V)=\max_{p_v\ge0,\ \sum_v p_v=1}\sum_t\min_i p_{t-d_i}
 =\max_{\varnothing\ne U\subseteq V}\frac{\#\{t:H_t\subseteq U\}}{|U|}.
```

Extend $p$ by zero off $V$. Here $p_v$ is the squared norm in charge $v$. The optimization includes the preparation.

**Why the least weight controls the answer.** For an upper bound supply $q$ and purify a mixed bank into an auxiliary space of zero energy accessible to a joint sector decoder. Zero probability of a wrong digit forces zero in every sector separately. At total $t$ the three unnormalized signal columns, up to an isometry and known phases, form $B=\mathrm{diag}(\sqrt{p_{t-d_i}})F$ with $F$ the normalized three-point Fourier matrix. Their branch vectors are orthogonal by the target indices. For a conclusive effect $M_j$, positivity and zero error force $B^\dagger M_j B$ to have only entry $jj$ possibly nonzero. Summing gives a diagonal matrix bounded above by $B^\dagger B$. Cyclically average over the three label permutations. The Gram matrix is unchanged, and the diagonal becomes the sector's mean conclusive contribution times identity. Thus this contribution is bounded by the smallest eigenvalue $\min_i p_{t-d_i}$.

**Local attainment.** Choose one product string for each bank charge $v$, with amplitude $\sqrt{p_v}\omega^{qv_1}$ using the first lab's energy $v_1$. At total $t$ the phase is $\omega^{qt_1+(r-q)i}$. The labs measure and share their totals. Incomplete sectors give “undecided”. Within a complete sector each of the first two labs Fourier-measures its three local branches and sends the result. Each lab's branches are distinguishable in its energy basis by the target symbol, so these measurements stay inside its sector. The third lab cancels the two Fourier phases and attenuates each surviving amplitude to the smallest one by a diagonal filter, recording failed filters as undecided. The surviving equal-amplitude Fourier columns are orthogonal, giving the desired digit without knowledge of $q$. Success in this sector is exactly the least weight, including the probability of entering that sector. For product copies, each lab's full local string identifies the common history of cyclic symbols. The first two can erase all such histories within the sector by Fourier measurements, with the third undoing the phases and grouping the remaining amplitudes by target symbol before the same filter.

**Why uniform weights on a subset suffice.** Set $`U_s=\{v:p_v\ge s\}`$ for $s>0$. Integrating the number of triples contained in $U_s$ gives the sum of the minima. Integrating $|U_s|$ gives one. Thus some nonempty level set has at least the claimed rate, and uniform mass on an optimal subset attains its ratio.

## A closed formula for the cyclic bank

Let $T(j)=j(j+1)/2$. For $n=0,1$ the rate is zero. For $n\ge2$ put $a=n-1$, $u=\lfloor a/3\rfloor$, and $`v_*=T(a)-3T(u)`$. Then

```math
 \boxed{C_{\rm cyc}(n)=\frac{v_*}{v_*+2a-3u}.}
```

**Construction.** A cyclic charge is uniquely specified by the counts of the three symbols because $d_i$ are affinely independent and the count sum is fixed. A complete sector has counts $k_i\ge1$ with sum $n+1$ and needs the three bank counts $k-e_i$, with $e_i$ the unit coordinate vectors. Choose all such sectors with each $k_i\le a-u$. There are $T(a)$ positive triples before this cap and three disjoint excluded corners of $T(u)$ triples each. Use all nonnegative bank counts of sum $n$ with the same cap. Their number is $`T(a+2)-3T(u+1)=v_*+2a-3u`$, and all required charges are present.

**Upper bound.** Take any nonempty family of complete sectors, and count the distinct bank charges needed. Dropping unused charges can only help. Draw the sectors in count coordinates $x=k_0-1,\ y=k_1-1$. They satisfy $x,y\ge0$ and $x+y\le a-1$. In the first two bank counts, after subtracting $(1,1)$, the required points are

$$
 S\ \cup\ (S-(1,0))\ \cup\ (S-(0,1)).
$$

This union is the shadow of the sector set $S$. Separate blocks of consecutive occupied rows have disjoint shadows, so it suffices to bound one block. Translate it down to start at row zero, preserving the shadow size. Let the row lengths be $\ell_0,\ldots,\ell_{m-1}>0$, put $\ell_m=0$, and write $h$ for the shadow size minus $|S|$. The extra row below contributes $\ell_0$. Each occupied row in the shadow contains its original entries and a one-step shift, giving at least one new point. It also contains the entire row above. Hence

```math
 h\ge\ell_0+\sum_{y=0}^{m-1}\max(1,\ell_{y+1}-\ell_y)
 \ge m+b,\qquad b=\max_{0\le y<m}(\ell_y-y).
```

For the second inequality telescope the differences up to a maximizing row and use one per later row. Thus

$$
 |S|\le V(m,b)=\sum_{y=0}^{m-1}\min(b+y,a-y).
$$

Let $`D=v_* /(2a-3u)`$. Substituting $a=3u+r$, $r=0,1,2$, gives $D=a/3+r(3-r)/(6(2a-3u))$, so $`u\le D<u+1`$.

If $`2m<a-b`$, then $V(m,b)\le mb+m(m-1)/2\le (b+2m)(m+b)/3\le D(m+b)$. Otherwise set $j_1=a-m,\ j_2=\lfloor(a-b)/2\rfloor,\ j_3=\lceil(a-b)/2\rceil$. Summing the clipped rows gives

$$
 V(m,b)=T(a)-\sum_{i=1}^3T(j_i),\qquad \sum_i j_i=2a-m-b.
$$

The three losses count the omitted upper rows and the excess $a-b-2y$ where positive, split into two triangular numbers. Integer convexity gives $T(j)\ge T(u)+D(j-u)$ since the successive increments on either side are $u,u+1$. Substitution yields $V(m,b)\le D(m+b)$. In either case $|S|\le Dh$, giving the claimed upper bound. No spatial geometry was invoked. The drawing uses only the counts.

## Where the simpler design breaks

The cyclic rule is optimal even for total zero through seven earlier triples. **Every $n\ge8$ admits a strict improvement within all permutations.** Exact examples follow.

| $n$ | Independent copies | Optimized cyclic | All permutations | Total zero |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 2 | $2/9$ | $1/3$ | $1/3$ | $1/3$ |
| 5 | $35/81$ | $7/12$ | $7/12$ | $7/12$ |
| 7 | $364/729$ | $2/3$ | $2/3$ | $2/3$ |
| 8 | $3482/6561$ | $19/27$ | $18/25$ | $18/25$ |
| 9 | $1217/2187$ | $27/37$ | $28/37$ | $25/33$ |
| 10 | $11242/19683$ | $3/4$ | $40/51$ | $37/47$ |

**Finite certificates.** The [script](certainty.py) proves the comparisons through 12 with integer arithmetic. A proposed upper ratio $P/Q$ is certified by assigning each complete sector exactly $Q$ integer units across its three bank charges, with each charge receiving at most $P$ units total. Every covered sector must place its units within the selected subset, proving the bound by counting. The lower certificate is a subset attaining the ratio.

To find these certificates use a network with capacity $Q$ from the source to each sector, $Q+1$ from each sector to each of its charges, and $P$ per charge to the sink. If the source edges are saturated the assignment is checked directly. Otherwise a residual search from the source after exhausting augmenting paths gives a strictly better subset of reachable charges. Indeed reachable sectors have all their charges reachable. Summing flow across the cut gives strictly less than $Q$ times the total number of sectors, hence $P$ times the reachable charge count is less than $Q$ times the reachable sector count. Repeating from a known lower bound terminates since there are only finitely many subset ratios. This solves arbitrary finite supports with no claim of an elementary expression for the two wider families.

**All larger sizes.** For $n=12$ the extra charge with formal cyclic counts $(5,-1,8)$ is $(0,-21,21)$, realizable as $3(-3,2,1)+9(1,-3,2)$. For $n\ge12$ add $n-12$ cyclic symbols to the first and third counts to obtain $(i,-1,j)$ with $i+j=n+1$, $5\le i\le a-u$ and $8\le j\le a-u$. These inequalities fit since $a-u\ge8$ and $2(a-u)\ge n+1$. This charge lies outside the cyclic bank, and its addition completes the previously absent sector $(i,0,j)$ since the other two bank counts already satisfy the cap. One additional sector for one additional charge strictly increases the cyclic ratio.

## How fast can indecision disappear?

No finite bank here has perfect conclusive coverage. In any subset, every complete sector requires a directed pair of charges differing by $d_2-d_0$ up to the choice of direction. Fix the direction once. Each such pair determines a unique sector, and the pairs form disjoint chains including isolated vertices. The first coordinate changes by five at each step and lies in $[-3n,2n]$, giving at most $n+1$ vertices per chain. Thus $C(V)\le n/(n+1)$. The cyclic formula gives $1-C_{\rm cyc}\sim3/n$, so the abstention rate in either wider optimum is also of order $1/n$.

For independent copies, let $K$ count the three symbols in $N=n+1$ independent uniform draws. Conditional on $K$, the target symbol probabilities are $K_i/N$. Equalizing to the smallest branch gives

```math
 C_{\rm copy}(n)=\frac3N\,\mathbb E\min_i K_i,\qquad
 1-C_{\rm copy}(n)\sim\frac{3\sqrt3}{2\sqrt{\pi N}}.
```

Indeed the normalized centered counts $(K_i-N/3)/\sqrt{N/3}$ converge by the multivariate central limit theorem to $Z_i-\bar Z$ for three independent standard normal variables. Bounded second moments give convergence of the expected minimum. Its negative limit equals the expected maximum of the three $Z_i$, which is $3/(2\sqrt\pi)$ by integrating $3x\Phi(x)^2\phi(x)$ by parts, with $\Phi,\phi$ the standard normal distribution and density.

The distinction is physical within the model. At fixed resources, asking for an occasional error-free declaration can select a different bank than asking for the best average guess. The results assume exact preparation and calibrated operations. A common full-rank contamination on the measured support makes every nonzero conclusive effect wrong on some inputs. Observable records carry no automatic certificate that the ideal assumptions hold.

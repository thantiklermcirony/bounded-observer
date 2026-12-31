# When a sixth level changes the better repair

[Standard library checks](reference.py) · [Numerical certificates](reference.txt)

Give an energy-conserving repair a coherent supply of **six levels**, including the ground level. The opposite orientation of the good triangle now keeps the reader on the original list more often than the matching orientation. With five or seven levels the matching orientation wins. Both orientations approach perfect retention as the supply grows. No finite supply reaches it.

## What is supplied

Fix the evidence and the decoded pointer offset. In units of $w\sqrt{3/7}$ the bad energies for either wrong offset, then the good energies for the two choices of orientation, are

$$
 e=(3,-2,-1),\qquad g_+=(2,-3,1),\qquad g_-=(2,1,-3).
$$

These triples use Fourier mode order $m=0,1,2$. At site $j$ mode $m$ has amplitude $\exp[-ij(2\pi m+\theta)/3]/\sqrt3$. The bad angle is $\alpha=3\arctan(1/(3\sqrt3))$ and the good angle is $\pm(\pi-\alpha)$.

Supply an independent pure work state $\sum_{r=0}^L a_r|r,\mathrm{ready}\rangle$ with calibrated phases. Width $L$ counts steps. We optimize the amplitudes and the repair together. Spent work can occupy any nonnegative energy with any finite degeneracy. The repair is unitary, commutes with the sum of the bare energies, fixes good inputs with the supplied work and takes every wrong input into the good subspace with certainty. We charge only for initial energy width. This allows spending the reference, adding blank tags and choosing an unrestricted interaction.

Let $P_L$ be the largest achievable minimum probability of reading the **same site** over all three initial sites and both definite wrong offsets. The following entries are rounded to six decimal places. The linked transcript encloses each optimum by rational bounds.

| Width $L$ | Available levels | Matching | Opposite |
|---|---|---|---|
| 0 | 1 | 0.647603 | 0.333333 |
| 1 | 2 | 0.647603 | 0.555556 |
| 2 | 3 | 0.647603 | 0.601579 |
| 3 | 4 | 0.807581 | 0.622008 |
| 4 | 5 | 0.807581 | 0.661545 |
| 5 | 6 | 0.807581 | **0.816339** |
| 6 | 7 | **0.943837** | 0.871673 |
| 12 | 13 | 0.977252 | 0.953850 |

## Exact optimization at every width

A shift $s$ takes mode $m$ to $m+s$ modulo three. Its energy deposit is $d_{sm}=e_m-g_{m+s}$. The rows for shifts zero, one and two are

```math
 d_+=\begin{pmatrix}1&1&-2\\6&-3&-3\\2&-4&2\end{pmatrix},
 \qquad
 d_-=\begin{pmatrix}1&-3&2\\2&1&-3\\6&-4&-2\end{pmatrix}.
```

Take any probability distribution $q_{st}$ over shifts and spent energies $0\le t\le L+6$, extended by zero elsewhere. This is an auxiliary variable. Set

$$
 F_m(r)=\sqrt{\sum_s q_{s,r+d_{sm}}},\qquad
 \boxed{P_L=\max_q J(q),\qquad J(q)=\frac19\sum_{r=0}^L
                  \left(\sum_m F_m(r)\right)^2.}
$$

**Proof.** Fix one wrong offset. For an occupied work level $r$ and input mode $m$, let $x_{smr}$ be the norm of the output component in good mode $m+s$. Its work energy has to be $t=r+d_{sm}$, so only integer spent levels enter. Different $r$ for fixed $m$ have distinct total energies. Exact repair therefore holds separately on each occupied component, so $\sum_s x_{smr}^2=1$ and negative spent energies are forbidden.

The initial and final site overlaps contribute a common phase times $e^{-2\pi i js/3}/3$. Averaging the probability over sites removes interference between different shifts. Within each shift and spent energy the triangle inequality bounds the remaining amplitude. Thus the worst score is at most

```math
 \frac19\sum_{s,t} z_{st}^2,\qquad
 z_{st}=\sum_{\substack{m,r\\r+d_{sm}=t}} |a_r|x_{smr}.
```

Take real nonnegative amplitudes and give each shift and offset its own orthogonal spent tag at energy $t$. Use the **same** tag for all contributing modes at fixed shift, offset and spent energy. This attains the bound at every site. Distinct input columns have disjoint image supports since the output mode, shift and spent energy recover $m,r$. Swapping each wrong launch with its image within that total energy extends the construction to a unitary. Ready and spent tags are distinct, so good launches stay fixed.

Now $`\|z\|_2=\max_q\sum_{s,t}\sqrt{q_{st}}\,z_{st}`$. For fixed $q$ maximize first over each unit vector $x_{\cdot mr}$ by taking it proportional to $`(\sqrt{q_{s,r+d_{sm}}})_s`$. Then take $a_r$ proportional to $\sum_m F_m(r)$. Zero vectors allow any feasible direction. These two applications of Cauchy–Schwarz give the formula. Its objective is concave, since the cross terms are geometric means of nonnegative linear forms.

**How to check a number.** Every trial $q$ gives a lower bound. For positive $u_m(r)$ summing to one over $m$ at each $r$, weighted Cauchy–Schwarz gives

```math
 P_L\le \max_{s,t}\ \sum_{\substack{m\\0\le t-d_{sm}\le L}}
             \frac1{9u_m(t-d_{sm})}.
```

Indeed bound each squared sum by $\sum_m F_m(r)^2/u_m(r)$ and collect coefficients of $q_{st}$. The script searches in floating point, rounds to integer weights, then checks both bounds with rational arithmetic and downward integer square roots. It also evaluates all six site tests from the constructed amplitudes. The proof needs no convergence assumption on the search.

## Why the matching score has plateaus

For matching orientations, all entries of each row of $d_+$ agree modulo three. Contributions to a single $z_{st}$ can only come from one residue class of $r$. Thus the total score is a weighted average of scores obtained on the individual classes. A class $r=3i+c$ can be translated down to $3i$, reducing all its spent energies by $c$. If this would make a spent energy negative, that branch had no partners. Indeed a negative translated energy can only be $-2$ or $-1$. In the first row only mode two can give such a value, in the second row none can and in the third only mode one can. Send each affected branch to any allowed positive deposit with its own tag, retaining its diagonal contribution. The translated input fits in width $3\lfloor L/3\rfloor$. Increasing width never hurts, proving

```math
 P^+_{3k}=P^+_{3k+1}=P^+_{3k+2}.
```

**Why perfect repair fails.** The formula implies $J(q)\le \sum_{m,r}F_m(r)^2/3\le1$. Equality requires no lost mass outside the launch range for any mode, and identical $F_m$ for every $m$. Draw $(s,t)$ from $q$. The variables $t-d_{sm}$ must then have the same distribution for all $m$. Their means imply that all three mean deposits coincide. Every row sums to zero, but its first entry is positive. Compactness rules out even a supremum of one at fixed width.

## A separate test for a coherent memory

Keeping each site readable can leave information about the site in the spent work. Test a specific coherent transfer instead. On either definite wrong offset the ideal isometry sends each input Fourier mode $m$ to the good mode with the same index. In site coordinates this preserves each list up to a known phase. Prepare the three modes maximally entangled with an untouched register, apply the actual repair, discard the work and measure the probability of the ideal joint state. Call the optimal worst-offset probability $C_L$.

Define the nonnegative matrix $D$ on $0\le t\le L+6,\ 0\le r\le L$ by

```math
 D_{tr}=\#\{m\mid t=r+d_{0m}\}.
 \qquad \boxed{C_L=\|D\|_{2\to2}^2/9.}
```

Only zero-shift branches contribute to the ideal overlap. At each $t$ the norm of the projected work amplitude is at most $`(D|a|)_t/3`$. Take a nonnegative maximizing unit vector, possible since $|Da|\le D|a|$ entrywise. Use the zero shift with its common tag whenever its spent energy is allowed. Otherwise use a different allowed shift with its own tag. The disjoint-support argument still applies and all contributing amplitudes align. This proves the formula. Equivalently, maximize $J$ with $q$ supported on shift zero, by applying $D^\top$ to the unit vector $\sqrt{q_{0t}}$.

For this fixed transfer the entire output approaches the ideal with work independent of the input site. In fact, for each offset project the maximally entangled output onto the ideal joint state and normalize the remaining work vector. The squared distance to the corresponding product is $2(1-\sqrt{C_L})$. This distance squared is the average over three input modes of the squared vector errors. Consequently the operator norm error of the isometry is at most $\sqrt{6(1-\sqrt{C_L})}$ by the sum of squared column norms. The same bound holds with any untouched register. The spent work can still identify the wrong offset.

## Sharp cost at large width

The two criteria have different leading losses.

| Limit | Matching | Opposite |
|---|---|---|
| $\lim L^2(1-P_L)$ | $6\pi^2/7$ | $7\pi^2/6$ |
| $\lim L^2(1-C_L)$ | $2\pi^2$ | $14\pi^2/3$ |

Here is a common proof. Use all shifts for $P_L$ and only zero for $C_L$. Let $h=\sum_s w_s d_s$ be the point of smallest Euclidean norm in the convex hull of the allowed rows. Write $`H=\|h\|^2`$. For all shifts the matching weights are $(5,0,2)/7$, giving $h=(9,-3,-6)/7$. The opposite weights are $(1,1,0)/2$, giving $h=(3,-2,-1)/2$. In both cases direct multiplication gives $h\cdot d_s\ge H$ for every row, certifying the minimum. With one row simply use $h=d_0$. In each case the claimed limit is $\pi^2H/3$.

**Upper bound on success.** Put $B=L^{4/5}$, $k=\pi/(L+2B)$ and

$$
 \phi(x)=-k\cot(k(x+B)),\qquad u_m(x)=(1-h_m\phi(x))/3 .
$$

On $[-6,L+10]$ we have uniformly $\phi=O(B^{-1})$, $\phi'=k^2+\phi^2=O(B^{-2})$ and $\phi''=O(B^{-3})$. These estimates follow from the distance to the nearest pole. Thus for large $L$ the weights are positive and sum to one because $\sum_m h_m=0$. In the upper certificate include even the missing terms, which are positive. Taylor expansion for the bounded shifts gives, uniformly in $s,t$,

```math
 \begin{aligned}
 \sum_m \frac1{9u_m(t-d_{sm})}
 &=1+\frac{H\phi(t)^2-(h\cdot d_s)\phi'(t)}3+O(B^{-3})\\
 &\le 1-\frac{Hk^2}3+O(B^{-3}).
 \end{aligned}
```

Here the linear terms $h_m\phi(t)$ cancel. Since $B^{-3}=o(L^{-2})$ this proves one side of the limit.

**Attaining the limit.** For $L\ge10$ let $N=L-8$ and let $f(x)$ equal $\sqrt2\sin(\pi x)$ on $[0,1]$ and zero outside. Use

```math
 q_{st}=\frac{w_s}{N} f\!\left(\frac{t-5}{N}\right)^2 .
```

The sine squares sum to $N$ with this choice of $f$. Spent energy lies between 6 and $L-4$, so all translated levels fit. Expanding squares gives

```math
 1-J(q)=\frac19\sum_{r=0}^L\sum_{m<n}(F_m(r)-F_n(r))^2 .
```

Set $x=(r-5)/N$. On compact subintervals of $(0,1)$, Taylor expansion of the weighted Euclidean norm gives

$$
 \sqrt N F_m(r)=f(x)+\frac{h_m}{N}f'(x)+O(N^{-2}).
$$

Even at the ends, $N^{3/2}|F_m-F_n|$ is uniformly bounded by the reverse triangle inequality and the Lipschitz bound on $f$. Thus the Riemann sums converge by first omitting small endpoint intervals and then shrinking them to zero. Since $L/N\to1$,

```math
 L^2(1-J(q))\ \longrightarrow
 \frac19\sum_{m<n}(h_m-h_n)^2\int_0^1 f'(x)^2\,dx
 =\frac{\pi^2 H}{3}.
```

This closes both bounds. The weights here specify a trial distribution in the optimization. The initial amplitudes come from the two Cauchy–Schwarz steps, or the transposed matrix for the coherent target.

Run **python -B reference.py** for the finite checks and trial values. The limit is a paper result. The analysis assumes calibrated input coherence relative to the site preparation and readout. It prices neither that calibration nor the blank states, duration, preparation or reuse of the work supply.

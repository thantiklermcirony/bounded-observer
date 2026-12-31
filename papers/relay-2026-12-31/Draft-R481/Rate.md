# How often can the 26-age inverse work?

**Daniel John Murray · R481**

[Clock ranks](clock.txt) · [Baseline](../Draft-R480/Cut.md) · [Exact certificate](rate.py) · [Transcript](rate.txt)

Use the [R480 apparatus](../Draft-R480/Turn.md) with source turn $(3I-4iY)/5$. At age $t$ append the independently prepared clock $(|0\rangle+z^t|1\rangle)/\sqrt2$ with $z=(5+12i)/13$. Give a joint reader the entire output before any measurement. For ages uniform on $0,\ldots,25$, the optimal probability of recovering an arbitrary qubit exactly with a success flag lies in these intervals.

| Known launch spin | No clock, 13 ages (rounded) | Clock, 26 ages, lower | Clock, 26 ages, upper |
|---|---:|---:|---:|
| $e_0$ | 0.099360008 | 0.002780263847 | 0.002780264075 |
| $e_1$ | 0.004962932 | 0.001932612315 | 0.001932613321 |
| $(e_0-i\sqrt5 e_1)/\sqrt6$ | 0.007111645 | 0.001488303488 | 0.001488304039 |

The clock doubles the longest consecutive window with positive exact success for these launches. At that new limit even the best of the three succeeds about once per 360 trials. The two columns compare different window lengths. At fixed length the reader can always ignore the clock.

## A four-dimensional certificate

Write $A_t$ for the normalized joint launch, clock index first, and $H_c=I_2\otimes H$ for the coordinate metric from [R480](../Draft-R480/best.py). Each successful Kraus matrix must send every $A_t$ to a scalar times $I_2$, since the exact success channel has a rank-one Choi matrix. These 78 independent complex constraints on 80 entries leave two basis matrices $L_1,L_2$. In row-major order, counting from zero, set the two free entries to $(1,0)$ and $(0,1)$ respectively. The free positions in table order are $(15,14)$, $(15,54)$ and $(14,15)$.

Stack the matrices vertically into $L$, write $L_j A_t=g_{jt} I_2$ and collect the amplitudes in $g$. Use the following rescaling to keep the certificate entries small.

$$
G=10 L H_c^{-1} L^\dagger,\qquad
B=\frac{10^4}{26}g g^\dagger,\qquad A=G^{-1}.
$$

The script verifies $G>0$. Every success operation is a stack of the form $\sqrt{10}(C\otimes I_2)L$. Put $X=C^\dagger C$. Its mean probability is $\mathrm{Tr}(XB)/1000$. Contractivity requires $X\otimes I_2\le A$, since $\sqrt{10}G^{-1/2} L H_c^{-1/2}$ has orthonormal rows. Conversely take $C=\sqrt X$ for any feasible positive semidefinite $X$. This gives two explicit Kraus operators, one per two-row block. A failure outcome can complete the operation.

For any $Y\ge0$ on the four rows with $`\mathrm{Tr}_{\rm qubit}Y\ge B`$, positivity gives

$$
\mathrm{Tr}(XB)\le\mathrm{Tr}((X\otimes I_2)Y)
\le\mathrm{Tr}(AY).
$$

Thus a feasible pair gives both bounds without an assumption about convergence of an optimizer. The integer lists in [rate.py](rate.py) specify the pair. Decode the first four entries and the remaining sixteen as Hermitian matrices $P,Q$ respectively, taking diagonals, then real and imaginary upper triangles in row order. With $q=10^{10}$ use

$$
X=((q-100)P+3qI_2)/q^2,\qquad Y=(Q+100I_4)/q.
$$

The replay checks an inverse modulo $100000007$ to certify independence of the constraints. It lifts two solutions and verifies the resulting rational basis in the original integer equations. The time denominator is $(120\cdot13)^t$ and the squared launch normalization is $16(s^2+5u^2)$ for transcript spin $(s,u)$. The real block representation of a complex matrix doubles real traces of Hermitian products. Rounding each entry of the resulting eight-dimensional real $G$ to the nearest $10^{-18}$ gives operator error at most $4\cdot10^{-18}$ by row sums. Adding and subtracting this radius times identity, then inverting in reverse order, brackets $A$. The replay uses the lower bracket for feasibility and the upper for the objective. Integer elimination checks all positive pivots. The gap is below $2\cdot10^{-9}$ in each case.

## What a flag means with an imperfect clock

Keep exactly the same operation. In the first test, flip the initial clock's relative sign with probability $1/1000$ without revealing the flip. In the second, multiply $z$ at each tick by $(3999999+4000i)/4000001$, an extra phase of about $0.001$ radians per tick. Test these errors separately on half a normalized Bell pair.

| Launch | Flip mixture, flag probability | Conditional Bell fidelity | Phase drift, flag probability | Conditional Bell fidelity |
|---|---:|---:|---:|---:|
| $e_0$ | 0.00279333 | 0.995473 | 0.00277664 | 0.999755 |
| $e_1$ | 0.00193274 | 0.999253 | 0.00193186 | 0.999962 |
| Third spin | 0.00149022 | 0.998049 | 0.00148831 | 0.999888 |

The entries are rounded. For successful logical matrices $D_a$ at the perturbed launch, average $\sum_a\mathrm{Tr}(D_a^\dagger D_a)/2$ for the flag probability and $`\sum_a|\mathrm{Tr}\,D_a|^2/4`$ for the unnormalized Bell overlap. Divide the averaged overlap by the averaged probability. The [transcript](rate.txt) bounds each result by rational arithmetic. These are conditional Bell tests for the specified errors and fixed reader. The flip mixture has full support at every age, so its **exact** 26-age success optimum is zero even though the flag can leave a high-fidelity Bell pair.

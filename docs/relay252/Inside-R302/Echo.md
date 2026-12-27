[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/Echo.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# What a single reversal can reveal

Daniel John Murray · Bounded Observer · R302 · 27 December 2026 UTC

[Guide](README.md) · [Sharpness proof](Sharp.md) · [Amplified test](Clock.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R302/Record.lean) · [Calculation](../../../papers/relay-2026-12-28/Inside-R302/echo.py) · [Output](../../../papers/relay-2026-12-28/Inside-R302/echo.txt)

Consider a finite reversible emitter. A forward observer sees just which kind of signal came out. A second observer can preserve the remaining state, make the very same record, and undo the underlying interaction. Do the sizes of the input and output spaces alone require a discrepancy from uniform return?

**Yes, for the dimensions of the parallel falling-body example.** This result needs neither initial probabilities for the different output patterns nor a premise that the edge forgets. The split into sectors and the preparation of the incoming body remain inputs.

## 1. An observable

Use the eight sectors of *Who forgets must shine* and R301. Ten binary places initially carry five units. Light labels $a,b,c$ take one, one and two units when occupied. The remaining basis count after a pattern of weight $w$ is $\binom{10}{5-w}$. In this order the sectors are

| Label | None | a | b | ab | c | ac | bc | abc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dimension $r_j$ | 252 | 210 | 210 | 120 | 120 | 45 | 45 | 10 |
| Slots $m_j$ used below | 64 | 64 | 64 | 32 | 32 | 0 | 0 | 0 |

The no-incoming-light subspace has dimension $D=252$ and projector $P$. The total dimension is $S=1012$. Let $Q_j$ be the output projections. Use any unitary $U$ on this space. Prepare $P/D$, for example by sampling one basis state uniformly and ignoring its name. Apply $U$, record the sector $j$ by its projective measurement without resolving its internal labels, apply $U^\dagger$, and check membership of the initial subspace. Keep **every** outcome, including silence. The external record is retained throughout the undoing. Without the intervening measurement the reversal succeeds with certainty.

Write $V_j=Q_jUP$ between the indicated spaces, $E_j=V_j^\dagger V_j$ on the input and $X_j=V_jV_j^\dagger$ on the output. Put $\alpha=D/S=63/253$. By the Born rule the probability of $j$ and the probability of $j$ followed by return are respectively $`\mathrm{Tr}\,X_j/D`$ and $`\mathrm{Tr}\,X_j^2/D`$. Here and below $`\mathrm{Tr}\,X^2`$ is the trace of the square. Thus the total return probability is

```math
 R=\frac1D\sum_j\mathrm{Tr}\,X_j^2
  =\alpha+\frac1D\sum_j\|X_j-\alpha I_{r_j}\|_F^2 .
```

The reference $\alpha$ would result if every output mode carried exactly the same incoming weight. This is a comparison value. The dimensions rule out that ideal response in the present model. The experiment requires control of both sides of the interaction. In particular observing radiation at a distance does not grant this access.

## 2. A forced excess, before any assumption about averages

Take the common kernel of the last three $E_j$. Its dimension is at least $252-45-45-10=152$. Inside it pick 32 directions killed by the $ab$ effect and likewise 32 killed by the $c$ effect, using rank at most 120 for each. Their span has dimension at most 64. Extend the span to a 64-dimensional space $W$ **within that common kernel**. The two 32-dimensional spaces may overlap.

The ranks of the compressions to $W$ are bounded by the $m_j$ in the table. Their traces sum to 64, because $\sum E_j=I_D$. Each trace is at most the sum of the largest $m_j$ eigenvalues of $X_j$. Indeed a rank-$`m_j`$ subspace can collect at most the largest $m_j$ eigenvalues of $E_j$, by writing its projection in the eigenbasis. For the compression use only its nonzero directions. The two matrices have the same nonzero eigenvalues.

In all, $M=256$ specified slots among the $S$ eigenvalues carry total weight $u\ge64$. All $S$ slots sum to $252$. Therefore

$$
 R \ge \frac1{252}\left(\frac{u^2}{256}+
                       \frac{(252-u)^2}{756}\right)
   \ge \frac{2965}{11907}
   =\frac{63}{253}+\frac4{3012471}.
$$

The unconstrained vertex in $u$ is $256\alpha<64$. The constrained minimum has all the selected slots at $1/4$ and all others at $47/189$. [Sharpness](Sharp.md) proves simultaneous realization. This is a strict excess of about 1.328 parts per million in probability.

There is a second consequence independent of minimizing anything. At least 32 eigenvalues of the combined list are at least $1/4$. Otherwise take a nonzero vector in the common kernel of the four outcomes containing $c$, of dimension at least 32, also orthogonal to the high eigenspaces of the other four effects on the input. Their sum in that vector would be strictly below one. This counting argument drives the [clock test](Clock.md).

## 3. The price can move between quantities

How much of the discrepancy can be moved into the mean probabilities? Let $`\mu_j=\mathrm{Tr}\, X_j/r_j`$. Split the squared discrepancy into

```math
 A=\sum_j r_j(\mu_j-\alpha)^2,\qquad
 B_g=\sum_{j\in g}\|X_j-\mu_jI\|_F^2 .
```

Use groups $g=0$ for silence, $1$ for $a,b$, $2$ for $ab,c$, $3$ for the last three outcomes. We have $D(R-\alpha)=A+\sum_g B_g$. Also $A$ divided by $D\alpha$ equals the chi-square divergence of the actual forward pattern probabilities from $r_j/S$. The $B_g$ measure variation within output blocks. At fixed positive trace their individual terms are precisely the costs above the separate rank floors of R301, in squared trace units.

Define $f_j=m_j/r_j$, $b=M/S$, and

$$
 d=64-M\alpha=64/253,\qquad
 G=\sum_jr_j(f_j-b)^2=603392/79695,\qquad
 K_g=\sum_{j\in g} m_j(1-f_j).
$$

Then $(K_0,K_1,K_2,K_3)=(3008/63,9344/105,704/15,0)$. Every device satisfies

$$
 \boxed{\sqrt{GA}+\sqrt{K_0 B_0}+\sqrt{K_1 B_1}+
                      \sqrt{K_2 B_2}\ge d .}
$$

To see this, subtract the baseline weight $M\alpha$ from the selected slots. The contribution of shifts in sector means is $\sum_j r_j(f_j-b)(\mu_j-\alpha)$ because the total shift is zero. For a within-sector contribution the selected slots have indicator vector $s_j$. Its scalar product with the centered eigenvalues is unchanged if $f_j$ is subtracted from every indicator. The squared length becomes $m_j(1-f_j)$. Apply Cauchy–Schwarz separately. The proof is insensitive to eigenvalue ties.

**All nonnegative points on this boundary with $B_3=0$ are attained**, including the corners. Thus this is the exact lower tradeoff for the four displayed costs when the last group need incur no excess. It does not specify each joint probability distribution on successive ticks.

| Constraint | Sharp minimum of $R-\alpha$ |
|---|---:|
| No sector means prescribed | $4/3012471$ |
| All output means fixed to room proportions | $10/7233017$ |
| Same, with constant silence probability | $80/42822021$ |
| Same room means, all seven light outcomes at their rank floors | $16/3008423$ |
| Every output block scalar, its mean adjustable | $20/596321$ |

For each row, let the allowed coefficients among $G,K_0,K_1,K_2$ sum to $H$. Cauchy–Schwarz gives the minimum $d^2/(DH)$ by allocating the four square-root contributions in proportion to those coefficients. For the fixed-mean rows the [completion argument](Sharp.md) also lets every other incoming sector have the same room-proportional output means. Agreement on all forward sector means still cannot give the benchmark conditional return $\alpha$ on every occupied vacuum branch.

The penultimate row recovers R301's optimum as one end of a larger result. If the mean probabilities are allowed to move, one can even keep every block scalar. The price then appears entirely in a changed emission distribution.

# What makes a return weight a chance?

[Research map](../README.md) · [Original law](../../R96/Origin/README.md) · [Earlier interface](../../R98/Foundation/README.md) · [Original chance theorem](InsideKernel/Skeleton.lean) · [Lean](Chance.lean) · [Checks](check.py) · [Output](results.txt)

A squared amplitude is a number. A detector click is an event. Here we identify a physical condition connecting them.

## From the library to three ports

The original law on complex returns $W$ supplies a finite matrix representation under an all-crowds positivity postulate. Fix a sharp preparation $e$ with $W(e)=1$ and a sharp output test $f$, meaning $`e^*e=e`$ and $`f^*f=f`$. These are represented by projections, the first of rank one. The library theorem **chance_is_a_share** gives $0\le W(ef)\le1$. Write $`x=\mathrm{Re}\,W(ef)`$. A reversible path can be included in $f$ by conjugation.

The library also proves **only_one_chance_rule** under normalization, certainty at $e$, positivity of a complex functional on every finite square and blindness to every mixture invisible to loops. Its conclusion is $p(g)=W(eg)$. Here we ask a narrower question about real chances on a list of sharp tests.

Assume disjoint detector outcomes have additive normalized chances. Allow blank ports, label exchange and reversible amplitude rotations. A tagged event keeps its chance under rotations separately within the tag and within its complement. Assume equivalent implementations, coarse readings and padding by empty modes preserve these comparisons. These are **physical restrictions on contextual dependence**. A device retaining other path labels or lacking the rotations may fail the conditions.

For a pure vector the two components can be rotated separately to canonical rays. Each occurrence of weight $x$ can thus be identified with one $p(x)$. For a complete table the whole pure preparation includes purifying systems and the measuring apparatus. A final tag specifies the transcript. Control of the larger system is an extra requirement.

Prepare three ports with amplitudes $\sqrt a,\sqrt b,\sqrt{1-a-b}$. The first pair has chance $p(a)+p(b)$. Rotate just that pair so its entire component exits a single port. The last port has unchanged chance. Normalization gives $p(a+b)=p(a)+p(b)$.

## A stopping rule

For $x_i\le1/2$ duplicate $x_i$. Otherwise duplicate its complement. Put $b_i=0$ in the first case and $1$ otherwise. The next weight is $x_{Ji}=2x_i-b_i$ with $2p_i=p_{Ji}+b_i$. Thus $1/5,2/5,4/5,3/5$ form a closed orbit. Rational weights stay on a finite grid.

If each chance comparison has residual at most $\epsilon$ then $d_i=p_i-x_i$ obeys $2|d_i|\le|d_{Ji}|+\epsilon$. On a finite closed network the largest discrepancy is at most $\epsilon$. On a path of $n$ steps work back from $|d_n|\le1$ to obtain

$$
|d_0|\le 2^{-n}+(1-2^{-n})\epsilon.
$$

If geometric residuals reach $\delta$, use $\epsilon+\delta$. These are deterministic bounds. Finite counts need their own simultaneous intervals. Arbitrarily long exact comparisons force equality even for irrational inputs without assuming continuity.

[Lean](Lean-log.txt) imports the original Skeleton module, proves the range, combines it with the closed-network result and verifies the path estimate and generic linear-certificate inequality. The law supplies the range. Contraction uses only the equations. The physical reduction above is a written argument.

## A finite certificate for three meters

[Delay](../Delay/README.md) uses three calibration tables, a rational delayed table and the attaining early table. [Exact arithmetic](check.py) gives 44 joint event weights from the geometry with the sign kept orthogonal. There are 16 distinct weights. Doubling gives 1,232 distinct nodes.

A shorter arrangement uses **76 three-port additions**. [splits.csv](splits.csv) lists them. With common denominator 22,500 split each needed numerator including the denominator itself into the largest power of two strictly below it and the rest. Recurse, reusing children. Write $P_j=p(j/22500)$ and $P_{22500}=1$. Each row gives a residual $r_i=P_i-P_a-P_b$. Substitute to get $P_j=jP_1+\sum_i c_{ji}r_i$. Subtract $j/22500$ times the expansion of the final row. This eliminates $P_1$. The replay verifies every resulting coefficient against the input equations. For every requested cell

$$
|P_j-j/22500|\le(7483/500)\max_i|r_i|.
$$

Splitting into similar halves instead took 183 identities with much worse amplification. The 76 count abstract identities, excluding tag transfers, repetitions and calibration. No minimality claim. Fixing five tables leaves the bound over **all possible** early devices dependent on the full quantum readout model or a sufficiently extended comparison principle.

A rival rule proportional to the square of each weight preserves normalization and equal-port symmetries. A tag of weight $1/5$ gets chance $1/17$ alongside $4/5$, and $1/11$ alongside $1/5,3/5$. Isolation fails. This is where the extra premise matters. Standard quantum mechanics predicts isolation. The condition does not explain any one experienced outcome.

For earlier symmetry and splitting arguments see [Zurek on envariance](https://arxiv.org/abs/quant-ph/0405161). No priority claim is made.

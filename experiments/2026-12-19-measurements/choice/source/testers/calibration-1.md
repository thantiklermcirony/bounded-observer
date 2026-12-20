**Use the reference test.** It guarantees 70% accuracy. The two sensors guarantee only 60%, although their best rule with known source laws could achieve anywhere from **60% to 90%**.

Let \(a=P_A(11)\) and \(b=P_B(11)\). The marginals force these joint probabilities:

| Source | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| A | \(a\) | \(0.6-a\) | \(0.6-a\) | \(a-0.2\) |
| B | \(b\) | \(0.4-b\) | \(0.4-b\) | \(b+0.2\) |

Nonnegativity permits \(0.2\le a\le0.6\) and \(0\le b\le0.4\).

For the next calibration, measure both sensors on the same specimens and retain just **one signed difference**, \(d=a-b\). The probability differences A minus B, in table order, are

\[
d,\quad 0.2-d,\quad 0.2-d,\quad d-0.4.
\]

Guess A for positive differences and B for negative ones, breaking ties arbitrarily. With equal priors, this gives optimal accuracy

\[
\frac12+\frac{|d|+2|0.2-d|+|d-0.4|}{4}.
\]

Over the feasible interval \([-0.2,0.6]\), this continuous expression has minimum 60% at \(d=0.2\), for example \(a=0.4,b=0.2\), and maximum 90% at either endpoint, for example \(a=0.6,b=0\).

The minimum example rules out any higher guarantee. Following either sensor alone achieves 60% regardless of dependence.

After calibration, choose both sensors if \(d<0\) or \(d>0.4\). Otherwise choose the reference test, with either measurement equally good at the boundaries.

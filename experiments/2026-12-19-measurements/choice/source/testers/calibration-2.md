Choose the **reference test**. It guarantees 70% accuracy. The two sensors together guarantee only 60%, although their optimal accuracy with known joint laws ranges from **60% to 90%**.

Let \(x=P_A(11)\) and \(y=P_B(11)\). The calibration records imply the following joint probabilities.

| Outcome | Source A | Source B |
|---|---:|---:|
| 11 | \(x\) | \(y\) |
| 10 | \(0.6-x\) | \(0.4-y\) |
| 01 | \(0.6-x\) | \(0.4-y\) |
| 00 | \(x-0.2\) | \(y+0.2\) |

Nonnegativity requires \(0.2\le x\le0.6\) and \(0\le y\le0.4\).

With equal priors, the optimal rule selects the source assigning greater probability to each outcome. Writing \(d=x-y\), its accuracy is

\[
\frac12+\frac14\bigl(|d|+2|0.2-d|+|d-0.4|\bigr).
\]

Over \(d\in[-0.2,0.6]\), this continuous function reaches 60% at \(x=0.4,y=0.2\) and 90% at \(x=0.6,y=0\). Both are feasible, so the range is sharp. Following either sensor alone guarantees 60%, and the first example proves no rule can guarantee more.

For future calibration, collect paired readings and retain just **one signed difference**, \(d=P_A(11)-P_B(11)\). No additional summary is needed.

- Choose the sensors if \(d<0\) or \(d>0.4\).
- Choose the reference if \(0<d<0.4\). At either boundary, both choices tie.
- When using the sensors, guess A for 11 if \(d>0\), for either mixed outcome if \(d<0.2\), and for 00 if \(d>0.4\). Otherwise guess B, breaking equalities arbitrarily.

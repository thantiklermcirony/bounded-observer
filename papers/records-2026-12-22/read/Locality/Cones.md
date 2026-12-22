[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Cones.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How quickly could the old population law act?

[Guide](README.md) · [Code](../../collection/Locality/cones.py) · [Sweep](../../collection/Locality/cones.txt) · [Finite identities](../../collection/Locality/Reach.lean) · [Thermal realization](Thermal.md)

Suppose every output sign should have mean $\tanh(Ax)$, with $x$ the mean of all input signs, and all outputs should be conditionally independent. This is the old synchronous rule. A local device can generate a good approximation by performing many comparisons. Is one short physical step enough?

The answer depends on what has to match. An average, two moments and the joint distribution impose different requirements. We can test this without assigning a flat distance to the universe.

## 1. Change a block the far outputs cannot yet see

Take a finite graph of sites. The input signs are freshly set. A local round lets information advance at most one edge. Shared randomness or previously distributed resources are allowed only if their initial state carries no information about the fresh choice. At depth $d$, no choice made in input block $B$ can change a joint outcome on output block $C$ at distance greater than $d$. For a local circuit this follows by tracing the output operations back through the rounds. For a quantum circuit on a tensor product, the support of every output observable on $C$ pulls back by at most one layer per round. Conditioning on a later success flag from outside that region could defeat the assertion. Evaluate all trials.

Put $b$ signs in $B$, all plus or all minus. Keep the other inputs balanced, so the target output means are $\pm m$ with $m=\tanh(Ab/N)$. Write $c=|C|/N$ for the blind fraction. More generally allow the actual joint laws on $C$ to differ by at most $\ell$ in total variation between the two choices. Zero is the strict circuit case. Continuous propagation can have tails. Applying this test to such a system needs an independent bound on $\ell$.

### Only the mean

Let the actual aggregate output means on the two preparations be $M_+$ and $M_-$, each within $\epsilon$ of target. Put $`v=(m-\epsilon)_+`$. Write each $M$ as the mixture of its mean on $C$ and the remaining sites. The two blind means can differ by at most $2\ell$. The other means can differ by at most two. Thus

$$
v\le c\ell+1-c .
$$

The error tolerance matters. At shallow depth many outputs can share the burden of changing the mean. [An exact polynomial argument](Thermal.md#2-an-exact-lower-bound-on-access-to-fresh-information) gives a different obstruction for zero tolerance over every configuration.

### Mean and variance, allowing correlations

For one preparation let the output spins be $T_i$, $Y=N^{-1}\sum_i T_i$, $m_i=E T_i$ and $M=E Y$. Define

```math
\Delta=1-M^2-N\,\mathrm{Var}(Y),\qquad
\Gamma=N^{-1}\sum_{i\ne j}\mathrm{Cov}(T_i,T_j).
```

Expanding the variance gives $\Delta+\Gamma=N^{-1}\sum_i(m_i-M)^2$. In particular $\Gamma=0$ for independent outputs. A common source of noise can conceal the variance discrepancy if we look only at the average.

Let $u_+,u_-$ be the blind means. Since $u_+-u_-\le2\ell$, at least one preparation has $`|M-u|\ge(v-\ell)_+`$. For $`0<c<1`$ the between-group part of the variance of the $m_i$ is $c(M-u)^2/(1-c)$. The two within-group contributions are nonnegative. Therefore

```math
\boxed{\max_{\pm}(\Delta+\Gamma)\ \ge\ \frac{c}{1-c}(m-\epsilon-\ell)_+^2 .}
```

The bound is sharp for these two aggregate constraints with a strictly blind group, provided $v\le1-c$. Give the blind outputs mean zero and the others means $\pm v/(1-c)$, with independent draws. This achieves equality. It does not construct a graph circuit for all inputs. The [Lean proof](../../collection/Locality/Reach.lean) checks the centering and the two-input inequalities. The hypothesis concerns conditional statistics for prepared inputs. Pooling over many input means introduces extra variance.

### The whole output law

Let $r=|C|$ and $p=(1+m)/2$. If the target were correct, the number of plus signs in $C$ would be binomial with parameters $(r,p)$ or $(r,1-p)$. A majority vote with a fair tie gives accuracy

$$
W=\Pr(\mathrm{Bin}(r,p)>r/2)+\tfrac12\Pr(\mathrm{Bin}(r,p)=r/2).
$$

The two target laws have total variation $2W-1$, since the likelihood ratio crosses one at half. By restriction to the blind block and the triangle inequality, a common upper tolerance $\tau$ on the full laws must satisfy

$$
\boxed{\tau\ge W-\tfrac12-\ell/2.}
$$

This test does not assume independence of the actual outputs. It uses independence in the target and permits the actual mechanism any correlations consistent with the access bound.

## 2. A finite example

Place 450 input and output positions on a line, with $A=1.05$. Use the first $b$ inputs and the last $450-b-d$ outputs. They are separated by more than $d$ links. Search over even $b$ so the remaining inputs can balance exactly. Set $\ell=0$.

| Depth | Lower bound on $\max(\Delta+\Gamma)$ at mean error 0.01 | Lower bound on full-law total variation |
|---:|---:|---:|
| 20 | 0.18928 | above 0.49999 |
| 100 | 0.09115 | above 0.49999 |
| 225 | 0.02176 | 0.49870 |
| 300 | 0.00603 | 0.44891 |
| 400 | 0.000176 | 0.12258 |
| 440 | 0.000000335 | 0.01050 |

At depth 440 take $b=6$ and $r=4$. The advantage $W-1/2=(3m-m^3)/4$ with $m=\tanh(0.014)$ exceeds 0.01. Indeed $\tanh u\ge u-u^3/3$ for positive $u$, by integrating $1-\tanh^2 u\ge1-u^2$. **At least 441 layers are necessary for 1% joint accuracy** on this path. This is a lower bound. With no error tolerance even flipping a single far input matters, requiring the full 449 links. The conclusion changes with graph, prior information or tolerance.

## 3. A bounded local way to get close

Freeze the input while each candidate sign uses the [local comparisons](Rates.md#1-recover-the-old-law-from-identical-local-comparisons). A fair proposed sign crosses all $N$ source signs. Equal signs pass, unequal signs pass with probability $\exp(-2A/N)$. The proposal passes the row with probability $e^{-A}\cosh(Ax)\ge e^{-A}$. At the first pass keep the candidate. Give each output independent proposals and independent pass flags. Cap attempts at $K$ per output and use a fresh fair fallback on total failure. All trials end. Predetermine the schedule and use idle passages once a result is available if the duration itself must stay independent of the sign.

Couple to the ideal uncapped sampler using the same random draws. Any discrepancy requires some output to exhaust its attempts. Thus

$$
\mathrm{TV}(\text{actual},\text{target})\le N(1-e^{-A})^K .
$$

At 450 signs and $A=1.05$, 25 passes per output suffice for total variation below 0.01, or at most 5,062,500 individual comparisons in a serial schedule. With 47 passes the bound is below one part per million. These are work counts, not time estimates. For example a classical controller can carry a sign and a pass flag along the input row, return to the output bank and move on. A reversible implementation must also store the discarded information or undo the workspace operations. Returning the carrier, writing, resetting and supplying independent randomness are additional operations.

Hence a local explanation is possible with explicit memory and delay. The two moments alone do not explain why a collective update would finish within one microscopic unit of time. The arrival of a success flag from a distant site is itself a physical signal.

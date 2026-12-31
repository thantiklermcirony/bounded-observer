# When the next measurement is a choice

[Guide](README.md) · [Fixed allocation](Reference.md) · [Exact arithmetic](adaptive.py) · [Checks](adaptive.txt)

**At a cost of ten pairs, the best fixed allocation in our equal-strength example gives 89.09% success. Allow the observers to decide what to buy next using the record so far and the exact optimum becomes 91.44%.** A claim of optimality without a rule for choosing the next observation would be incomplete.

Keep the target and reference sources of [the finite decision problem](Reference.md). Each purchase supplies one independent pair of the requested type conditional on the same hidden target label $H$. Both laboratories know which source was chosen. They can decide together using the outcomes so far. A decision may use any finite local real protocol, classical communication and quantum memory within each laboratory. The total number of pairs is bounded by $N$. The apparatus cannot reject a purchase for free, send a quantum system across the split or use a further shared reference. Every case ends in a guess scored against the original equal prior.

## An explicit counterexample to a fixed allocation

At strength $s=t=0.6$ buy two of each kind. For each kind test whether its two latent signs agree by measuring their relative sign locally and comparing answers. If exactly one kind disagrees, buy five more of that kind and one of the other. Otherwise buy three more of each. Use the product of the two majority signs to guess $H$. This product is unchanged by a global sign flip. The relative-sign measurements used to generate it commute with the early tests. Exact enumeration gives 0.900778496, already better than any fixed allocation.

## The complete information available at each step

Write $X_i$ for the latent sign of pair $i$, using the mixture decomposition into definite-sign sectors. For every prefix the laboratories can recover the whole sign string up to simultaneous reversal by measuring relative signs against the first pair. These commuting observables include one extra comparison each time a pair arrives. Storing the first pair and the classical record is allowed.

To see why no adaptive local method gets more, fix a transcript prefix, including its purchases. The effect for that transcript on the corresponding product input is a sum of real product effects. Local partial transposition leaves it unchanged. The likelihood for a latent sign prefix is thus identical under reversing all its entries. This holds at every node, including when local quantum systems are retained for later use. Conditional transcript probabilities are ratios of successive prefix probabilities on branches of positive probability. Old probabilities are unaffected by unused fresh inputs. Thus a classical simulator given the successive relative signs can sample each next transcript branch using that ratio, and then implement the same purchasing rule. No future signs are needed. The simulation relies on the independent fresh supply and the absence of a second nonlocal resource.

Choose an independent fair sign $G$ and express the observations as $Y_i=G X_i$. This is just the relative record with a random choice of orientation for its first sign. One can set the first displayed sign by a fair coin and obtain every later one from the corresponding relative product. The effective unknowns $U=GH$ and $V=G$ are independent fair signs with $UV=H$. Conditional on them a target draw has mean $sU$ and a reference draw has mean $tV$. There is now an exact classical description of the adaptive information problem.

## Solving backwards

Let $i,j$ be the absolute values of the sums of the displayed target and reference signs. Define
$$
b_a(d)=\frac{(1+a)^d-(1-a)^d}{(1+a)^d+(1-a)^d},\qquad b_a(0)=0.
$$
Use the explicit zero convention even at $a=1$. Given any transcript of displayed signs, the likelihood factors into one part for $U$ and another for $V$. Adaptive selection probabilities depend on the observed history and give no additional factor depending on the unknowns. Thus the posterior signs remain independent. Their absolute posterior means are $b_s(i),b_t(j)$. The sign of a nonzero posterior mean agrees with the sign of the corresponding sum.

With $r$ draws left write $F_r(i,j)$ for optimal success. At the end the best guess uses the product of the two majority signs with a fair tie break, giving
$$
F_0(i,j)=\frac{1+b_s(i)b_t(j)}2.
$$
A target draw agrees with its present majority with probability $u=(1+s b_s(i))/2$. Define $v=(1+t b_t(j))/2$ for the reference. At a tie both possible updates have absolute margin one. The two possible choices give

```math
\begin{aligned}
T &= u F_{r-1}(i+1,j)+(1-u)F_{r-1}(|i-1|,j),\\
B &= v F_{r-1}(i,j+1)+(1-v)F_{r-1}(i,|j-1|),\\
F_r(i,j)&=\max(T,B).
\end{aligned}
```

No mixed choice improves a maximum, and extra draws can always be ignored. Induction therefore gives the exact answer $F_N(0,0)$. The observer needs the signed sums for the eventual guess, and the absolute margins and remaining budget to select the next source. The recurrence has at most order $N^3$ entries.

| Strategy with ten pairs at strength 0.6 | Exact probability | Success |
|---|---:|---:|
| Best fixed allocation | $8699897/9765625$ | 89.087% |
| One interim decision | $1759333/1953125$ | 90.078% |
| Fully adaptive | $8929721/9765625$ | 91.440% |

The calculation uses rational arithmetic. The tested policies were also evaluated by enumerating all latent orientations and displayed observation strings for each checked budget, separately from the posterior recursion. The enumeration checks attainability. The upper bound follows from the transcript argument and optimization by induction. This is a written mathematical result within an idealized model. It supplies no evidence that people or physical laboratories attain these values.

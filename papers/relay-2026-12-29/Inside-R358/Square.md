# Four links that cannot fit in one qubit network

**R358 · Exact probability distance and a prospective decision rule**

[Volume theorem and definitions](Loop.md) · [Kernel certificate](Corner.lean) · [Lean output](Corner-log.txt) · [Integer checks and counts](loop.py) · [Output](loop.txt) · [Try a reversal](index.html)

Two senders and two readers give four links. Each sender has the four buttons labelled by the columns of $S$ from [Loop](Loop.md). Each reader has three binary questions. On the first three links ask for $E=S/\sqrt3$. On the fourth ask for $E=OS/\sqrt3$ where $O=\mathrm{diag}(-1,1,1)$. Here $E$ is the expectation of a sign. All 48 target probabilities of matching the specified sign are $`p_*=(1+1/\sqrt3)/2`$.

Every link separately, and indeed any three, can attain the targets. The fourth closes a circuit. **In any shared model satisfying the qubit assumptions of Loop the largest absolute error among the 48 probabilities must be at least**

$$
\boxed{\frac1{3\sqrt3}=0.1924500897\ldots}
$$

This lower bound is attainable. It allows uncalibrated states and measurements, arbitrary completely positive qubit links and different success probabilities for each preparation under the restrictions in Loop. The same distance holds for any finite network of signed-permutation targets containing a cycle of negative determinant signs. This is a separation between models. A larger message can evade it.

## 1. More than a volume test

Use the factorization $M=BTA$ of Loop with $A$ computed after filtering. For a matrix $G$ let $s_i(G)$ be its singular values in decreasing order and write $Q(G)=\sum_i\sqrt{s_i(G)}$. Then

```math
Q(M)^2 \le \|B\|_F \left(\sum_i s_i(T)\right)\|A\|_F
\le 3\sum_i s_i(T).
```

For each $k$ the product of the $k$ largest singular values is the operator norm of the $`k`$th exterior power by singular value decomposition. Submultiplicativity bounds this product for $M$ by the product for the list $s_i(B)s_i(T)s_i(A)$. Take logs. Their prefix sums obey the same inequality. Subtracting a constant $u$ from each log and summing the positive parts preserves the inequality, since that sum is the maximum of the shifted prefix sums, including the empty sum. Integrate with weight $e^{u/2}/4$ over the line. Each finite log $x$ contributes $e^{x/2}$ and zero singular values contribute zero. This gives $Q(M)\le\sum_i\sqrt{s_i(B)s_i(T)s_i(A)}$. Apply ordinary Hölder with exponents $4,2,4$ and square.

If $Q(M)>\sqrt3$, the link cannot have a trace-preserving part with nonpositive determinant. A zero singular value still permits the all-negative diagonal form in the Bell argument, since the zero axis can absorb a reflection. The criterion also rules out measurement followed by state preparation on the transmitted qubit. For a relative sign one needs $\det M\ne0$ as well.

## 2. Sharp error of a signed table

Permute and sign the answer rows on one link by $O^T$, so its ideal normalized matrix is identity. Denote the transformed matrix by $M'$ and the relative entry error in sign expectations by $\epsilon$. Thus each absolute error in a probability is at most $\epsilon/(2\sqrt3)$. For some real $3\times4$ matrix $R$ with entries in $[-1,1]$,

$$
M'=I+\frac{\epsilon}{4} R S^T .
$$

We prove for $0\le\epsilon<2/3$ that $\det M'>0$ and $Q(M')\ge3\sqrt{1-\epsilon}>\sqrt3$. These bounds even allow perturbations inconsistent with the probability range.

At the endpoint $\epsilon=2/3$, put $N=RS^T/2$. Write $\mathrm{sym}(G)=(G+G^T)/2$. Then $H=6\mathrm{sym}(M')=6I+N+N^T$. At all $2^{12}=4096$ corners $H$ is integral. Write $t,e,d$ for its trace, sum of principal two-minors and determinant. The [Lean kernel calculation](Corner.lean) and a [separate integer calculation](loop.py) verify at every corner that $t,e,d\ge0$ and at least one of the following holds, with $b=(18-t)^2-4e$.

| First passing condition | Corners |
|---|---:|
| $t>18$ | 1,586 |
| $b\le0$ | 2,497 |
| $b^2\le1152d$ | 13 |

Nonnegative $t,e,d$ imply positive semidefiniteness, since $x^3+tx^2+ex+d$ has no strictly positive root and $H$ is symmetric. If $t>18$ then $`\mathrm{tr}\,\sqrt H\ge\sqrt t>\sqrt{18}`$. Otherwise consider

```math
f(x)=(x^2-t)^2-4e-8\sqrt d\,x.
```

For eigenvalues $\lambda_i$ of $H$, its four roots counted with multiplicity are the sums $\sum_i \sigma_i\sqrt{\lambda_i}$ with $\prod_i\sigma_i=1$, by direct multiplication. Its largest root is $`\mathrm{tr}\,\sqrt H`$. Either remaining condition implies $f(\sqrt{18})\le0$, so that root is at least $\sqrt{18}$. The kernel computes the integer conditions. The argument from them to the trace bound is on paper.

Convex combinations preserve positive semidefiniteness, and $`G\mapsto\mathrm{tr}\,\sqrt G`$ is concave there. Indeed it equals the infimum of $\mathrm{tr}(Y+G Y^{-1})/2$ over positive definite $Y$. The lower bound follows from the squared Frobenius norm of $Y^{1/2}-Y^{-1/2}\sqrt G$. Approximate $Y=\sqrt G$ by adding a small positive scalar identity. Thus every endpoint matrix in the box has $`\mathrm{tr}\,\sqrt{\mathrm{sym}(M')}\ge\sqrt3`$.

For smaller $\epsilon$ and the same $R$, divide the symmetric part by $1-\epsilon$. The result is a convex combination of $I$ and three times the symmetric part at the endpoint, with weight $\epsilon/[2(1-\epsilon)]$ on the latter. It is positive definite and has square-root trace at least three. A matrix with positive definite symmetric part has positive determinant by interpolation from identity without a singularity. Its $`k`$th singular value dominates the $`k`$th eigenvalue of its symmetric part by applying the min-max principle to the first $k$ eigenvectors and using $`\|M'x\|\ge x^TM'x`$ on unit vectors. This proves the claimed lower bound for $Q$.

Every link with errors strictly below the threshold therefore requires the sign of its target permutation to agree with the endpoint signs. A negative circuit contradicts this. At equality replace every target $O$ by $O/3$. Each is a valid qubit channel by [Loop, section 6](Loop.md). Use identical tetrahedral preparations and identical measurement axes throughout. All probability errors are $1/(3\sqrt3)$. Thus the bound cannot be improved.

The distinction from volume alone matters. At relative error $52/81$ the perturbation $M'=I-(26/81)\mathbf1\mathbf1^T$ already gives determinant $1/27$. The associated perturbation in the expectation box is given by taking each row of $R$ equal to $(-1,1,1,1)$. The [integer check](loop.py) verifies the minimum there by evaluating the separately affine determinant on the corners. The stronger proof uses the three singular values together.

## 3. A finite design

Fix the signs before collection. Use three identity links and one single-axis flip. In each of the 48 cells record 300 trials. Reject the shared-qubit model only if **every** count matching its specified sign is between 208 and 264 inclusive. A count outside this interval is inconclusive. Use one predeclared analysis.

For a direct design require all trials to succeed without omissions. A loss makes that run inconclusive. For heralded sampling first fix the source and preparation. After each success flag choose the question independently of the apparatus. Collect the required counts by a predeclared scheme, for example by privately permuting a balanced 900-question list per link and preparation, consuming the next question only after a success. The entire future schedule must be inaccessible to the apparatus. The choice mechanism, timing and losses must respect the common model. A completion limit can turn a run inconclusive. The power bound assumes completion. Do not condition the false exclusion guarantee on having completed a selected subset of runs.

For each recorded event, conditional on every prior history and the chosen cell, its probability must lie within 0.005 of the entry of one fixed model, or of the target when computing power. The link cannot know the question before heralding. If a stopping limit is imposed, fill any unfinished cells hypothetically with nominal draws to bound the chance of passing before that limit. The comparisons use the same uniform coupling as [Quarter](Quarter.md).

Put $B(n,k,p)=\Pr(\mathrm{Bin}(n,p)\ge k)$. Since $`0.7886<p_*<0.7887`$ and the separation exceeds 0.1924, one cell in any fixed small model has conditional match chances at most 0.6013 or at least 0.9760 after drift. Thus its chance of passing is at most the larger of $B(300,208,.6013)$ and $B(300,36,.0240)$. The obstructing cell is determined by the model before sampling. At the ideal target use the union bound $48[B(300,93,.2164)+B(300,265,.7937)]$.

* **14,400 recorded trials.** False exclusion below 0.059%. Ideal target failure below 0.641% with completed sampling. [Exact arithmetic](loop.txt) uses rational binomial tails.
* A larger message can generate the incompatible data. Send one of four labels plus a reversal flag. The reader computes the requested sign from the label, flips the first answer when flagged, and reports the intended sign with chance $`p_*`$. This illustrates a failure of the one-qubit interface.
* Nature is not predicted to produce the incompatible target. A pass challenges the common model of the instruments and links. A failure cannot certify it. No laboratory trials have run.

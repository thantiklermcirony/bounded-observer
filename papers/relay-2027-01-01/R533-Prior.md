# How much of the next question was known in advance?

**Bounded Observer R533 · Supplement for review · 1 January 2027**  
[The table and selection experiment](Draft-R533/Seed.md) · [Rational certificate](R533-prior.py) · [Transcript](R533-prior.txt) · [Overview](Where-we-stand-R533.md)

A test has two vulnerable assumptions. The writer might choose which records survive. The writer and reader might also share a little information about the input before the message arrives. We can price both for one specified table.

**With every trial kept, 0.073679 bits of average prior information suffice to reproduce all 16 ideal probabilities with a one-bit message. Less than the exact minimum cannot.** This measures a correlation between the input and shared information. It is neither the size of the shared memory nor the length of a transmitted signal. It is not estimated from the ion data.

## 1. Three standards of agreement

Draw an input $X$ uniformly from labels 3, 13, 7, 8. This order groups opposite targets, and differs from the order of [Seed](Draft-R533/Seed.md). Let $S$ be the common information available to writer and reader in advance. Permit any joint law of $(X,S)$ with this input marginal. The writer can send one bit or decline before learning the probe. The reader may use only the bit, the seed and the probe. The probe is independently chosen after the commitment. Require the same positive retention probability $r$ for every input.

Use the first two scored probes 7 and 8 with equal probability. Targets in this order are 11, 00, 10, 01. There are three tasks. Match the mean retained accuracy $29/36$ alone, match all eight conditional probabilities for these probes, or match the whole ideal table including probes 3 and 13. Minimize the mutual information $I(X;S)$ in bits **before selection**.

| Fraction retained per input | Score only | Two probes | All four probes |
|---:|---:|---:|---:|
| At most 9/11 | 0 | 0 | 0 |
| 9/10 | 0.007226 | 0.009669 | 0.01199031 |
| 1 | 0.035921 | 0.053427 | 0.073679 |

Entries are rounded. The four-probe value at 9/10 lies strictly between 0.0119903055 and 0.0119903097. The full-retention optimum is exact below. An earlier shortcut using only two probes underestimated the information needed to get the other two right.

## 2. The score and the two-probe table

Write $`D(p\|b)`$ for the binary relative entropy in bits. Refine the seed by random coins independent of the input given the seed to make the decoder deterministic. This leaves the mutual information unchanged. Each seed offers at most two possible answer pairs. Fill a missing pair arbitrarily to obtain a two-element list. An input off the list scores at most half over an independent question. A decline earns half. To attain the score alone, the chance the input is on the list must therefore be at least $2r(29/36-1/2)=11r/18$.

Under an independent seed with the same marginal this chance is half. Coarsening the joint and product distributions to membership of the list cannot increase relative entropy, by the log-sum inequality. For $r\ge9/11$ the lower bound is $`D(11r/18\|1/2)`$. To attain it, let the seed specify the diagonal pair containing the true target with probability $11r/18$ and the other diagonal otherwise. The two diagonals are {11,00} and {10,01}. Accept every match, and thin unmatched trials to make retention $r$. Accepted mismatches can always get exactly one digit right. This achieves the required score.

For the eight cells the first two rows need membership probability at least $u=r/3$ each, the last two at least $v=8r/9$ each. Let $b_i$ be the list probabilities under the seed marginal. They sum to two. Applying the same coarsening at each row bounds information below by the average of four divergences. Joint convexity allows the two rows of each kind to be averaged for this bound. Thus minimize

```math
\frac12[D(p\|b)+D(q\|1-b)],\qquad p\ge u,\quad q\ge v.
```

For fixed $p,q$ the minimizing $b=(1+p-q)/2$ follows by differentiation. When $p+q\ge1$ we have $b\le p$ and $1-b\le q$. Differentiating the minimized expression, or comparing the two binary odds, shows it is nondecreasing in each argument. Its minimum occurs at $p=u,q=v$. This gives the exact two-probe value with $b=1/2-5r/18$.

Use the same two diagonals with on-list probabilities $u,v$ respectively. The first diagonal has marginal $b$. Accept every match and thin unmatched trials to the common rate. On accepted mismatches send a fair choice of 10 or 01 for the first two rows, and 11 for the last two. That gives the required individual probabilities. For $r\le9/11$ the independent construction in Seed already suffices for all three tasks.

## 3. The full-retention answer

Use these deterministic strategies. Each code gives the three responses to 3, 7 and 8. The response to 13 is the complement of the first bit. Each strategy uses just two distinct codes. A single message bit chooses between them.

| Shared strategy | Input 3 | Input 13 | Input 7 | Input 8 | Marginal |
|---|---|---|---|---|---:|
| A | 111 | 000 | 111 | 111 | 2/9 |
| B | 110 | 001 | 110 | 001 | 7/18 |
| C | 101 | 010 | 010 | 101 | 7/18 |

Conditional probabilities of A,B,C are $(3,3,3)/9$ on each of 3 and 13, $(1,5,3)/9$ on 7 and $(1,3,5)/9$ on 8. These specify a joint distribution. The shared seed can equivalently be drawn first and the input drawn from its posterior. Multiplication gives every entry of the ideal table. Its information in bits is

$$
\frac{1}{18}\log_2(1/2)+\frac12\log_2(6/7)
+\frac5{18}\log_2(10/7)+\frac16\log_2(3/2)
=0.0736789763491\ldots .
$$

**Why no smaller value works.** For response word $(a,b,c)$ define

$$
f_3=a(6/49)(7/4)^{b+c},\quad
f_{13}=(1-a)(3/8)(4/7)^{b+c},
$$
$$
f_7=b(3/14)(5/3)^a(7/20)^c,\quad
f_8=c(3/14)(5/3)^a(7/20)^b.
$$

For any two words let $m_i$ be the larger of their two $f_i$ values. Then $\sum_i m_i\le1$. There are only 36 unordered pairs with repetition. [The certificate](R533-prior.py) verifies every inequality over rational numbers. For example 111 and 000 give $(3/8,3/8,1/8,1/8)$.

Given a seed, its posterior distribution $p_i$ on the four inputs has divergence from uniform at least $\sum_i p_i\log_2(4m_i)$ by the log-sum inequality. This in turn dominates the expected $\log_2(4f_X)$ for the code actually used. The ideal zero and one entries force all indicator factors to equal one on used codes. The remaining logarithm is affine in the response digits. Its expectation is fixed by the table, regardless of correlations between hypothetical responses. Ignoring the fourth probe is valid for the lower bound. The construction also matches that probe.

For each of A, B and C, the posterior is exactly the vector of maxima, and the word used by each input attains its maximum. Both inequalities are equalities. This proves optimality. The extra information over the two-probe answer is $(4/9)[1-h_2(5/8)]$ bits where $h_2$ is binary entropy. The additional probes see something the score hid.

## 4. Ninety percent retention

Use the same bounds with an additional option for the writer, decline, whose weight is constant per input. There are still only two available answer words on any given seed. Include decline when maximizing each row's weight. Divide all weights by the largest sum over the 36 pairs. Accepted log weights remain affine on their allowed support. Decline frequencies are fixed separately. The same argument gives a lower bound.

The script supplies rational weights and an explicit feasible joint law for an upper bound. It starts with twelve strategies, rescales the mass within each input and response word, and verifies the input marginal, retention, message count and 16 conditional frequencies exactly. This rescaling matters. An early numerical attempt constrained only the sum of two decline frequencies and failed the separate input marginals. It is excluded. For certified numerical bounds, expand each natural logarithm as twice the odd-power series in $(x-1)/(x+1)$ and bound the omitted tail geometrically. The printed bounds use fractions throughout. No numerical optimizer is needed for verification.

## 5. Interpretation

This is a price for violating a specific assumption about the shared past. It does not tell us the price in energy, how to enforce independence in nature, or what information the experimental instruments actually held. The result assumes classical communication, an independently chosen late probe, a uniform initial input and the exact target table. Permitting correlation with the probe would change the problem. No comparable conclusion about unknown physical dynamics follows from these numbers alone.

This supplement is a mathematical proof with an exact finite check. It is separate from the 43 Lean statements. See the [research guide](Draft-R533/README.md) for their scope and references.

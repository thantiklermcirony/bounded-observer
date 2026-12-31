# Three preparations and two recorded signs

**R517 · Prospective tests and written proofs**

The most economical design here uses the same three preparations on every trial. Compare the first two, keep the returned record, and compare it with the third. Record both signs, in order. No setting is selected after a sign appears. A particularly informative outcome is a negative second sign. In one ideal qubit example the first sign is then negative five times in six. An associative comparison model permits at most half.

These are calculated probabilities. No apparatus ran these trials. The [calculation](trials.py) and its [output](trials.txt) use exact integer or rational arithmetic for all cutoffs, probabilities and finite enumerations. The displayed logarithms and decimals are rounded.

## 1. Choose one test before collecting data

Each input slot is used once per trial. A fresh trial starts with new inputs. A win is defined separately for each design below.

| Design | Fixed rule for rejection | Null rejection bound | Ideal miss probability | Maximum comparisons |
|---|---|---:|---:|---:|
| Three equally spaced directions | At least 372 opposite-sign pairs in 699 trials | 4.800% | 4.935% | 1,398 |
| Three tilted directions | At least 16 first negatives in the first 23 second negatives, reached by trial 397 | 4.657% | 4.950% | 794 |
| Five directions | At least 257 wins in 477 trials, using section 5 | 4.959% | 4.962% | 1,908 |

For the tilted design, fewer than 23 second negatives by the cap means **no rejection**. Log all trials, including every second positive. The rule can stop at the 23rd second negative. These three designs are alternatives. Trying several and reporting whichever rejects requires a separate error budget.

The null bound holds if the relevant inequality holds conditionally on the entire previous history at each trial. The ideal miss probabilities additionally assume independent repetitions of the specified qubit experiment. They should be recalculated for a real device.

## 2. Precisely which rivals obey the inequalities?

Assume the finite comparison laws of R514 in each context. The forgotten return and signed return are

$$
N(x,y)=\tfrac12[t(y)x+t(x)y],\qquad J(x,y)=xy.
$$

The record weighted by the probability of sign $`a\in\{+1,-1\}`$ is $(N+aJ)/2$. Inputs have weight one. Write $a$ for the first sign and $b$ for the second. Summing both branches gives

$$
A=E[a]=t(xy),\qquad B=E[b]=t((x+y)z)/2,\qquad C=E[ab]=t((xy)z).
$$

In an **associative** R514 model, multiplication is coordinatewise with $t(v)=\sum_i\mu_i v_i$ and $\mu_i>0$. This follows by simultaneously diagonalizing the commuting self-adjoint multiplication operators, or by the finite commutative algebra decomposition. The coordinates of each normalized physical record lie in $[0,1]$. Indeed physical records are in the canonical square cone, and $z-z^2$ is physical by the minus branch. Thus

```math
C=\sum_i\mu_i x_i y_i z_i\ge0,\qquad
E[a\,\mathbf 1_{\{b=-1\}}]=\frac{A-C}{2}
=\frac12\sum_i\mu_i x_i y_i(1-z_i)\ge0.
```

Both inequalities survive arbitrary mixtures of contexts fixed through the trial. They include a classical device with arbitrary assignments of orthogonal labels to the inputs, equal labels always giving plus, unequal labels giving a fair sign, and a uniform choice of which label survives independently of that sign. The assignments may themselves be correlated. Condition first on the entire assignment. The script enumerates the five partitions of three labels and the 52 partitions of five labels. The general proof above also covers nonintegral weights.

These assumptions constrain the instrument. A classical controller permitted to read source identities, retain extra history and choose a different return rule can reproduce the two-sign law by sampling the first sign and then sampling the second conditionally. Observing a violation alone would leave such a controller possible.

## 3. Why equally spaced directions work

In the ideal qubit instrument, $t$ is the trace and $xy$ denotes the Jordan product $(XY+YX)/2$ of the two matrices. This is the signed single-record return from measuring swap and discarding one of the two outputs. Write a weighted qubit record as $(t,v)$ for $(tI+v\cdot\sigma)/2$. Pure inputs have $t=1$ and unit Bloch vector. For a pair symmetric about a unit vector $u$ with average Bloch vector $ru$, and a third input pointing along $u$, direct multiplication gives

$$
A=r^2,\qquad B=(1+r)/2,\qquad C=(r^2+r)/2.
$$

For example take first vectors $`ru\pm\sqrt{1-r^2}\,v`$ with $v$ a unit vector orthogonal to $u$. At $r=-1/2$ all three directions are separated by $120^\circ$. Then $C=-1/8$. The probabilities in the order $(++,+-,-+,--)$ are $(11,9,9,3)/32$, so opposite signs occur with probability $9/16$. The null permits at most $1/2$.

For a win probability $p$ let

$$
T(n,k,p)=\sum_{j=k}^n {n\choose j}p^j(1-p)^{n-j}.
$$

If conditional win probabilities never exceed $1/2$, the chance of at least $k$ wins is bounded by $T(n,k,1/2)$. One proof couples each trial to a fresh uniform draw, declaring a win when that draw falls below the conditional win probability. The same draw below $1/2$ supplies a dominating fair coin. At each $n$ the script takes the smallest $k$ with $20T(n,k,1/2)\le1$. The first $n$ with $20[1-T(n,k,9/16)]\le1$ is 699, at $k=372$.

### The sharp three-input probability gap

Among independent qubit preparations and one score in $[0,1]$ on the two signs, the trine attains the largest possible excess over all mixtures of classical label assignments, $1/16$. The following proof concerns this instrument and this fixed tree.

In $(A,B,C)$ coordinates the classical assignment hull has vertices $(0,0,0),(1,0,0),(0,1/2,0),(1,1,1)$. Its four conditions are

$$
C\ge0,\qquad A\ge C,\qquad B\ge C,\qquad A+2B-2C\le1.
$$

For pure qubits $A\in[0,1]$, $B-C=(1-A)/2$ and $`C=(A+\sqrt A\,h)/2`$ with $|h|\le1$. Here $h$ is the cosine between the first pair's mean direction and the third, taken as zero when the mean vanishes. The joint probabilities are $(1+aA+bB+abC)/4$. If $C<0$, replacing $C$ by zero gives a point in the hull at total variation distance $-C/2\le1/16$. If $C>A$, put $k=C-A$ and use $(A+k,B-k,C)$. This lies in the hull since $k\le(\sqrt A-A)/2\le B-C$, and its distance is $k/2\le1/16$. All other cases already lie in the hull. Mixed inputs follow by convexity. Any score in $[0,1]$ changes in expectation by at most total variation distance, proving the claim.

## 4. Why the tilted design needs fewer comparisons

Set $r=2/3$. The ordered probabilities are $(51,1,15,5)/72$. More generally,

$$
P(b=-1)=(1-r)/4,\qquad P(a=-1\mid b=-1)=(1+r)/2 \quad (r<1).
$$

Call $b=-1$ a trigger. With the chosen tilt, a trigger occurs once in 12 trials on average, and a triggered first negative has probability $5/6$. Section 2 bounds the corresponding conditional probability by $1/2$ under the null whenever a trigger is possible. The large conditional gap comes with a low trigger rate.

The counting rule uses the first 23 triggers with a fixed cap. Even if future trigger rates depend on previous outcomes, each next trigger, when it arrives, has conditional win probability at most $1/2$. To see the finite-cap bound, sum the one-trial inequality over the disjoint possible times of the next trigger, restricting to histories with no intervening trigger. If the cap is reached, fill all unused trigger slots with losses. The resulting 23 indicators are dominated by 23 fair coins. This bounds rejection by $T(23,16,1/2)$. Conditioning afterwards on reaching the quota could instead bias the comparison.

Under independent ideal repetitions, trigger times are independent of the win indicators at those times. The exact probability of rejection is

```math
T(397,23,1/12)\,T(23,16,5/6)=0.95050158\ldots .
```

The script also checks that no smaller cap works among rules of this form with a deterministic trigger quota and win threshold, at the two 5% bounds. It makes no optimality claim over general sequential tests.

**An alternative for continuous monitoring.** Start at one and multiply after each trial by

```math
1-r a\,\mathbf 1_{\{b=-1\}}.
```

Under the conditional null this nonnegative product has conditional expected next value at most its present value. Its chance ever to reach 20 is at most $1/20$, by stopping at the first crossing up to any finite horizon and then increasing the horizon. This is an alternative to the count rule. The table's miss probability belongs only to the count rule.

With $g(x)=[(1+x)\log(1+x)+(1-x)\log(1-x)]/2$, the ideal expected log increase per tilted trial is $g(2/3)/12$. A trine trial using the parity multiplier $1-ab/8$ gives $g(1/8)$. The ratio is about 2.58. The sharp probability gap of section 3 and the rate of accumulation of evidence measure different things.

## 5. Five inputs can increase the unconditional gap

Keep the tilted triple. Compare the fourth and fifth records for sign $c$, then compare the two surviving records for sign $d$. The fourth and fifth Bloch vectors are unit vectors with mean $-su$, where $s=5/11$. All four comparisons are performed on every trial. After recording the transcript, score

```math
Z=\begin{cases}
a & b=-1,\\
cd & b=+1 .
\end{cases}
```

A win means $Z=-1$. The first term has nonnegative null expectation by section 2. For the second, the $b=+1$ branch, summed over $a$, is a physical weighted record. Its comparison with the signed product of the last pair has nonnegative mean in the associative model. This uses independence of the two subtrees conditional on the context. Consequently $E Z\ge0$.

For the qubit calculation the weighted $b=+1$ survivor summed over $a$ is $((3+r)/4,(1+r)u/2)$. The signed return from the last pair is $(s^2,-su)$. Hence

$$
E Z=\frac{r^2-r}{4}+\frac{(3+r)s^2}{8}-\frac{(1+r)s}{4}
=-\frac{119}{792}.
$$

The win probability is $911/1584$, about 57.51%. The same integer-tail calculation gives 257 wins in 477 trials. The larger probability gap costs more comparisons in this design.

## 6. A limit for any single product of signs

For independent qubit inputs and any finite fixed binary tree of the ideal comparisons, the expectation of a product of any subset of its signs is at least $-1/8$. Thus merely extending the parity calculation cannot improve the trine. The five-input score uses a different function of the transcript.

For completeness, propagating a signed product up a tree means using $J$ at selected joins and $N$ at all others. In Bloch coordinates the rules are

$$
J((t,x),(u,y))=\tfrac12(tu+x\cdot y,ty+ux),\qquad
N((t,x),(u,y))=(tu,(ty+ux)/2).
$$

Consider the convex body $K$ defined by $-1/8\le t\le1$ and

```math
|x|\le f(t),\qquad
f(t)=\begin{cases}
t+1/4 & -1/8\le t\le1/4,\\
\sqrt t & 1/4\le t\le1 .
\end{cases}
```

The profile is concave. The body is generated by the negative ball $(-1/8,x)$ with $|x|\le1/8$ and the points $(a^2,av)$ for unit $v$ and $0\le a\le1$. Indeed the straight segment of the profile joins the negative ball to the slice at $1/4$, and each upper slice is the convex hull of its sphere. Scaling by any factor in $[-1/8,1]$ preserves $K$. For nonnegative factors this follows from convexity and the origin. For negative factors the resulting radius is at most $1/8$, which every slice allows. The arithmetic rule therefore preserves $K$.

For two generators $(a^2,av),(b^2,bw)$ set $d=ab$ and $h=v\cdot w$. Their signed return $(t',x')$ satisfies

$$
t'=d(d+h)/2\in[-1/8,1],\qquad
|x'|^2=d^2(a^2+b^2+2dh)/4
\le d^2(1-d^2+4t')/4 .
$$

The inequality uses $(1-a^2)(1-b^2)\ge0$. Maximizing the final quadratic over $d^2\in[0,1]$ gives $(t'+1/4)^2$ below $t'=1/4$ and $t'$ above. This is precisely $f(t')^2$. Every negative-ball generator is $-1/8$ times a mixture of normalized pure inputs. Bilinearity and the scaling property cover one or two negative generators. Both maps thus preserve $K$. Every normalized qubit input belongs to it, and the root weight is the requested expected product.

## 7. What a laboratory result would mean

The tests use the physical record returned by the first comparison. A fresh preparation with the same name need not have the same later statistics. The model requires the specified branch update, conditional independence of fresh inputs, and a context held fixed throughout each tree. Repeatable source changes, signs lost selectively, feedback inside the apparatus, shared memory or drift between joins can invalidate the calculation. Preserve the complete chronological transcript and account for failed trials before interpreting a count. If experimental error only gives a bound above $1/2$ for the conditional null win probability, use that bound in the upper tail and redesign the cutoff.

A simple sensitivity calculation illustrates the issue. Suppose only the displayed second sign flips independently with probability $\epsilon$, leaving the physical return unchanged. For the tilted design the trigger score then has expectation $(A-(1-2\epsilon)C)/2$. Here $A=4/9$ and $C=5/9$, so the negative expectation vanishes at $\epsilon=1/10$. This single-error example does not cover disturbance of the survivor.

The primary claim available from a well-controlled rejection is incompatibility with the specified associative model and sampling assumptions taken together. The counts alone do not identify a unique algebra, certify the instrument, or establish a theory of nature.

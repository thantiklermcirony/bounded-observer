# What survives when every pair is lost?

**R521 · Removing the common event index from the shared-label test**  
[Guide](README.md) · [Original tests](Shared.md) · [Exact examples](shuffle.txt)

Each observer brings a sheet of tally marks. Neither has kept the order of events. Neither knows which of their readings went with which of the other person's. They can still identify which **run** two sheets came from and its length. How much did they lose?

**Once the stable model holds, the three worst-case lengths are unchanged.** This requires the population distribution of paired sheets at every run length up to the threshold. The underlying pairs are conditionally iid as in [Shared](Shared.md). The observers need not retain the matching inside a run. Stopping lengths must leave the setting weights and trial law unchanged. Random externally chosen lengths independent of the apparatus suffice. One cannot recover the shorter sheets by independently subsampling a single pair of longer sheets.

## Recovering local relationships

Write $C,D$ for the two count vectors. Give each local letter a real score, $u_x$ or $v_y$. From a pair of sheets of length $j$ compute the expectation

$$
F_j(t)=E\left[\prod_x (1+t u_x)^{C_x}\prod_y (1+t v_y)^{D_y}\right].
$$

Set $F_0=1$. Conditional on setting $i$, a single true pair contributes

$$
1+t a_i+t^2 b_i,\qquad
a_i=u\cdot x_i+v\cdot y_i,\qquad
b_i=\sum_{xy}u_x v_y q_i(x,y).
$$

There is no independence assumption within that pair. Products commute, so the pairing is unnecessary to compute the statistic. Conditional independence across trials gives $F_j(t)=\sum_i\pi_i (1+t a_i+t^2 b_i)^j$. Take a difference across **run lengths**,

$$
\sum_{j=0}^k(-1)^{k-j}\binom kj F_j(t)
=t^k\sum_i\pi_i(a_i+t b_i)^k .
$$

Read the coefficient of $t^k$. All the within-trial correlation terms have dropped out. What remains is $E[(u\cdot x+v\cdot y)^k]$. Varying the scores recovers every mixed moment of the two local laws of total degree $k$, by the multinomial expansion. An exact alternative is to use polynomial evaluations on a grid. No infinitesimal sensor or continuous knob is needed.

For binary outcomes write $U,V$ for the two counts of ones. In particular

```math
E[x^a y^b]=\frac{1}{\binom{k}{a}}
\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}
E_j\!\left[\binom Ua\binom Vb\right],\qquad k=a+b.
```

When $a=b=1$ this is half the two-trial product average minus the one-trial product average. The same-trial term cancels. Independently shuffling two individual sheets would generally leave this term in a naive estimate.

The stronger identity is useful for auditing what is kept. For fixed scores, equality of all the $F_j(t)$ as polynomials for $0\le j\le k$ is equivalent to equality of **all** mixed moments of the two scalar quantities $a,b$ up to total degree $k$. Take the coefficients of $t^{n+r}$ in the difference at order $n$ to get $\binom nr E[a^{n-r}b^r]$. Conversely expand each tested power. [Totals.lean](Totals.lean) checks the equivalence as a finite signed-weight identity.

An example shows why one length cannot always supply the shorter laws. Let $u,v$ be sign means in $`\{-1/3,1/3\}`$. For outcomes $s,t=\pm1$ take the conditional joint probability $(1+su+tv-stuv)/4$. In one world choose equal means uniformly. In another choose the means independently and uniformly. All nine cells of their two-trial count tables coincide, although the local graph has two components versus one. Already the one-trial tables differ. [Rational replay](shuffle.py) checks this claim. This illustrates a loss under fixed-length sampling. It does not prove every intermediate length is necessary at the worst-case threshold.

## All three thresholds survive

* For the count use the square Gram test unchanged. It needs only mixed marginal moments through $2m-2$.
* For existence replace the right features of the shorter rectangular test by powers of the concatenated point $(x_i,y_i)/2$, which is normalized. Merge duplicate points by summing weights. This leaves the support graph unchanged. The same interpolation proof applies to these distinct points, including its collinear exception. The entries now cost at most $2m-3$ for $m\ge3$. For $m=2$ use the square test.
* Even the full joint mixture is identifiable at $2m-1$. Suppose two candidates have equal sheet laws. Choose score vectors $u,v$ so all distinct joint tables in their union have distinct values $u^\top q_i v$. Such a choice exists. The product of the finitely many nonzero bilinear differences is a nonzero polynomial. Using $u,v$ as letter factors in the sheet products gives the first $2m-1$ moments of these scalar values, plus normalization. Vandermonde inversion at the at most $2m$ distinct points forces all signed weight differences to vanish. This is uniqueness of a finite population model. It never reconstructs which individual pair actually occurred in a given run.

Every lower example from [Shared](Shared.md) already agrees on the complete ordered laws at all shorter lengths. Forgetting information cannot improve those lower bounds.

## A hard limit even with every length

**The sheets cannot themselves certify the stable premise.** Consider signs and give both observers the same sign at each trial. Compare fair independent signs with a device emitting independent blocks of four with distribution

$$
P(s_1,s_2,s_3,s_4)=\frac{1+\theta s_1s_4(s_2-s_3)}{16},\qquad 0<\theta<1/2.
$$

Start at a uniformly random phase of a bi-infinite concatenation. The process is stationary and realizable with finite memory by storing a sampled block and current position. In every proper contiguous piece of one block at least one endpoint was summed out, leaving fair independent signs. For a whole block the perturbation cancels in each histogram under swapping positions 2 and 3. Thus at **every length**, conditional even on the phase, a window's count is a sum of independent fair binomial counts. Both observers' sheets are identical and have exactly the fair iid sheet law.

But the ordered four-sign statistic $E[S_1 S_4(S_2-S_3)]$ is $\theta/2$. A quarter of windows align, with conditional expectation $2\theta$. All others have zero expectation. Every iid mixture gives zero by permutation symmetry. [A finite enumeration](erase.py) checks this cancellation and [the ordered statistic](erase.txt). The full histogram evidence at all lengths admits an explanation that the original records refute.

This is a distinction between learning inside a model and testing whether it applies. The physical process still has trial structure. Run boundaries and a stable preparation distribution are still supplied. Discarding every event index can be harmless for the first question and fatal for the second.

## Finite resolution

The alternating sum amplifies error. For the binary formula, if each expectation of the product of binomial coefficients has absolute error at most $e_j$, the resulting moment error is at most $\sum_{j=0}^k\binom kj e_j/\binom ka$. The same population lengths can have very different sampling costs. Smaller $k$ may require much less data.

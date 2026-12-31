# Can the inspector use fewer lists?

**Daniel John Murray · Bounded Observer R541 · Local research edition**

[Reader’s guide](README.md) · [Exact replay](lists.py) · [Rational certificates](lists.txt)

An inspector chooses eight or nine of thirteen positions, independently of the pattern of hits. Can a short menu of lists preserve the guarantee of the R540 score?

**Keeping the exact inequality for every pattern forces every list to occur with equal probability.** Even with some loss, excluding one list of eight costs more than the entire reference margin of the ordinary eight-position test. With nine positions, two lists can be excluded and the reference still passes. These conclusions concern the specified scores. A different test or further information about the source could change them.

## 1. The inequality to be preserved

Write $T$ for the set of hits, $t$ for its size and $B$ for the set of $r=13-k$ positions **left out** of the inspection. The observed count is $J=t-|T\cap B|$. The law $\pi$ of $B$ is the same for every $T$. For a score $g$ and constants $a,b,c$, define the loss $\epsilon$ to be the least nonnegative number such that every pattern satisfies

```math
 \mathbb E_\pi g(J)\ \ge\
 a+bt+c\,\mathbf1_{\{t=0\}}-\epsilon\,\mathbf1_{\{t>0\}}.
```

The empty pattern always scores $g(0)=a+c$. The R540 scores below are indexed from zero. Divide every entry in the middle column by the indicated denominator.

| Test | Score numerators | Denominator | $(a,b,c)$ |
|---|---|---:|---|
| Eight | 161, 70, 135, 70, 161, 0, 315, 0, 273 | 315 | $(1/3,0,8/45)$ |
| Nine | 210, 0, 105, 30, 105, 12, 138, 0, 112, 210 | 210 | $(4/13,0,9/13)$ |
| Eight with known mean | 504, 299, 370, 211, 328, 0, 504, 0, 208 | 504 | $(94/117,-44/819,23/117)$ |

The last test uses an independently known $\mathbb E t=13p$, with $p=27/128$, when averaging the inequality. The other tests place no condition on this mean. Under uniform sampling the loss is zero. The rows with equality have sizes $0,1,2,3,4,6,7,12$ for both eight-position tests and $0,1,2,3,4,6,7,10$ for nine. These claims follow by averaging $g(t-i)$ with weights $\binom ti\binom{13-t}{r-i}/\binom{13}r$.

## 2. Exact sampling forces uniformity

For any fixed list law, averaging over all hit patterns of size $t$ gives the same score as uniform sampling. Each fixed omitted set encounters exactly the same frequencies of overlaps. Consequently, if the loss is zero, every individual pattern at a size with equality must also attain equality.

Put $M=\binom{13}r$, $x_B=\pi(B)-1/M$ and $d(A)=\sum_{B\supseteq A}x_B$. We have $d(\varnothing)=0$. For a fixed $T$ expand $h(i)=g(t-i)$ on the integers $0$ through $\min(t,r)$ as a sum of $\binom ij$ with coefficients $\Delta^j h(0)$, where $\Delta h(i)=h(i+1)-h(i)$. The expansion follows from binomial inversion. At a size with equality,

```math
 0=\sum_B x_B h(|T\cap B|)
  =\sum_{j=0}^{\min(t,r)} \Delta^j h(0)
     \sum_{\substack{A\subseteq T\\ |A|=j}} d(A).
```

For $t=1,2,3,4$ the coefficients at $j=t$ have numerators $(91,156,286,572)$ for eight, $(210,315,495,825)$ for nine and $(205,276,506,1012)$ for eight with known mean. The denominators are those of the scores. Since none vanish, induction gives $d(A)=0$ for every set of size at most four. This finishes the case of nine positions, where $r=4$.

For eight, $r=5$. At $t=6$ the fifth coefficient is $-1830/315$ or $-3225/504$. Hence every six-set $T$ satisfies $\sum_{B\subseteq T}x_B=0$. Sum these equations over the eight six-sets containing a fixed five-set $A$. The result is

$$
 0=8x_A+\sum_{|B\cap A|=4}x_B=(8-5)x_A.
$$

The last equality follows by summing $d(D)=0$ over the five four-sets $D$ inside $A$. This proves uniformity in all three cases.

The minimum support is therefore 1,287 for eight and 715 for nine. The list entropy is exactly $\log_2 M$, about 10.330 or 9.482 bits. If permutations supply the first $k$ positions, their support and entropy can only be larger or equal because the list is a function of the permutation. Equality is possible by ordering the chosen positions increasingly and then doing the same with the remaining positions. Entropy alone does not establish independence from the source.

## 3. What does excluding one list cost?

Let $`\epsilon_*`$ be the smallest loss among laws assigning zero probability to at least one list. The following values are sharp even when the other lists can have arbitrary weights.

| Test | Exact $`\epsilon_*`$ | Rounded | Loss if uniform on all but one |
|---|---:|---:|---:|
| Eight | $90353/189197868$ | 0.000477558 | $1/1929$ |
| Nine | $3/3094$ | 0.000969619 | $3/3094$ |
| Eight with known mean | $1104877480705/3026443622580378$ | 0.000365075 | $67/150462$ |

In fact every particular omitted set $A$ has the individual lower bound

```math
 \pi(A)\ge \frac{1-\epsilon/\epsilon_*}{M}.
```

**Proof.** Fix $A$ of size $r$. Group hit patterns by $t$ and $u=|T\cap A|$, and omitted sets by $j=|B\cap A|$. Let $R_{tu,j}$ be the mean score minus $`a+bt+c\,\mathbf1_{\{t=0\}}`$ for fixed $B$ and a uniform hit pattern in the indicated group. The same average holds for fixed $T$ and uniform $B$ within its group, by counting pairs in either order. To compute the score, take the expectation of $g(t-X-Y)$, where $X$ counts marked elements in a uniform draw of $j$ from $r$ with $u$ marked, and $Y$ counts them in an independent draw of $r-j$ from $k$ with $t-u$ marked.

The following small sets of rows suffice to check the bound.

| Test | Pairs $(t,u)$ |
|---|---|
| Eight | $(3,3),(6,0),(7,0),(7,1),(12,4)$ |
| Nine | $(1,1),(2,2),(3,3),(4,4)$ |
| Eight with known mean | $(3,3),(4,4),(6,0),(6,5),(7,1)$ |

For each test, form the square matrix $D$ from those $r$ rows of $R$ and columns $0,\ldots,r-1$. Solve

```math
 \begin{pmatrix}D&\mathbf1\\ \mathbf1^\top&0\end{pmatrix}
 \binom{v}{e}=\binom{\mathbf0}{1}
```

and solve the transposed system for $(\lambda,e')$. The [exact calculations](lists.txt) give positive probability vectors $v,\lambda$ and $`e=e'=\epsilon_*`$ as tabulated. For nine the two vectors are $(21,56,36,6)/119$ and $(6,36,56,21)/119$.

Weighting the selected rows by $\lambda$ gives $-e$ in each column before the last. Every selected row has uniform average zero. Since the last column consists of $B=A$ alone, its weighted value is $(M-1)e$. Averaging over any law $\pi$ therefore gives $e(M\pi(A)-1)$. All selected patterns are nonempty, so their weighted residual is at least $-\epsilon$. This proves the individual lower bound and forces loss at least $e$ if $\pi(A)=0$.

For attainment, draw $j$ with probabilities $v$ and choose $B$ uniformly among the $\binom rj\binom{k}{r-j}$ sets with that overlap. This excludes $A$. The [replay](lists.py) checks $`\sum_{j<r}R_{tu,j}v_j\ge -e`$ for every feasible pair $(t,u)$, including the rows omitted from the solve. There are only 54 types for eight and 50 for nine. This proves equality without assuming symmetry of an unknown law.

## 4. What remains of the accuracy guarantee?

With no wrong decisive answers and a fair guess on an empty pattern, the full reader succeeds with probability $1-q/2$, where $q=\Pr(t=0)$. Averaging the original inequality gives

$$
 \mathbb E g(J)\ \ge\ a+13pb-\epsilon+(c+\epsilon)q.
$$

Thus a mean score strictly below $a+13pb+c/20-19\epsilon/20$ certifies better than 97.5% accuracy. The factor $19/20$ accounts for the unchanged empty row. At the reference count law $\mathrm{Bin}(k,p)$ the available margins are as follows.

| Test | Before excluding any list | After the best exclusion of one list |
|---|---:|---:|
| Eight | 0.000399829 | −0.000053851 |
| Nine | 0.002292854 | 0.001371716 |
| Eight with known mean | 0.000429041 | 0.000082220 |

For ordinary eight, passing this corrected cutoff at the reference requires each list probability to exceed 0.0000922289. For nine, even a uniform choice among any 713 lists suffices. Removing two of the 715 lists reduces the mean on any nonempty pattern by at most $2(1-4/13)/713$ below its required bound, since each removed score is at most one. This cost already fits the reference margin.

The first exclusion is sharp. The example with 713 lists supplies a sufficient design and leaves open how far one can reduce support at that margin. A negative margin means that this score with this loss correction cannot certify the reference. It does not exhibit a source that defeats every possible test.

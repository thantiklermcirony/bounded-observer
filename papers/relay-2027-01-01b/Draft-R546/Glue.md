# Can both readers be describing the same device?

**Daniel John Murray · Bounded Observer R546 · Combining records**

[Calculation](glue.py) · [Replay](glue.txt)

Two readers compare their complete records through a thousand operations. Every entry agrees. Each then follows a different path for two more operations. Can the two reports contradict one another without either reader repeating the other's new experiment?

**Yes.** Four comparisons suffice. Even if any three are consistent with every other reported number, all four can exclude every common device, regardless of size. A second example lets any two of three readers reproduce both of their entire records together. Only the third reader's evidence exposes the conflict. We calculate how far each example is from consistency, allowing errors even in the shared record.

## 1. What has to agree

Assume a fixed prepared state, fixed unitary actions named by letters, calibrated coherent comparison of two histories and a common phase convention. Appending a letter means performing it last. The empty word is $e$. The real inner product of the two resulting unit vectors is $G(u,v)$, the expectation of a sign with negative probability $(1-G(u,v))/2$. A mixed preparation can be purified and the vectors viewed with the real part of their inner product. Comparisons between lengths require controlled waiting or padding. Any action during that wait has to be accounted for.

Each reader has a complete table on a finite set of words containing every prefix of every listed word. Entries agree on intersections. The question is whether **one** preparation and **one** realization of each letter can give all entries. The reader's identity cannot be passed in as an additional input. We place no upper bound on the finite dimension, require no commutation between letters and impose no additional relations between them.

There is an exact general test. Complete the unspecified entries on the union so that $G$ is real symmetric positive semidefinite, has unit diagonal and obeys
$$
 G(u,v)=G(ux,vx)
$$
whenever both displayed extensions by $x$ occur, even in separate records. Necessity follows from unitarity. Conversely, realize the completed matrix by real unit vectors. For each letter the indicated map from parent vectors to children preserves all inner products, hence is well defined on the span and extends to an orthogonal transformation of the full space. These transformations also act unitarily over the complex numbers. Starting at $e$ reproduces all words by induction. Entry intervals impose linear inequalities on this same completion.

Ordinary positive semidefinite completion alone always works for two agreeing tables. Identify the common span by matching the shared vectors, then place the two remaining orthogonal complements in mutually perpendicular spaces. This is related to classical [matrix completion on chordal graphs](https://doi.org/10.1016/0024-3795(84)90207-6). The common-action equations add a distinct requirement.

## 2. The smallest conflicting pair

Four different words suffice, counting the empty word. Give both readers $e,a$. One adds $x$, the other adds $ax$. For $0\le t\le1$ specify
$$
 G(e,a)=-t,\qquad
 G(e,x)=G(e,ax)=t,\qquad
 G(a,x)=G(a,ax)=-t.
$$
Each local Gram matrix is a mixture of the identity and a rank-one sign matrix with signs $(+,-,+)$ in the indicated order. Each reader applies each letter on only one input. At $t=1$, both say the first action $a$ reverses the sign of the initial vector. One says $x$ preserves that initial vector and the other says $x$ takes its negative to the same vector. A common linear action cannot do both.

In fact the exact dividing line is **$t=1/\sqrt5$**. In the only possible joint table the missing $G(x,ax)$ equals $G(e,a)$. In the normalized sum and difference coordinates for the two pairs $(e,a)$ and $(x,ax)$, the only coupled block is

```math
 \begin{pmatrix}1+t&2t\\ 2t&1-t\end{pmatrix}
```

on the difference of the first pair and sum of the second. The other two diagonals are $1-t$ and $1+t$. The determinant condition is $1-5t^2\ge0$.

The smallest possible maximum entry change is $\max(0,t-1/\sqrt5)$. Indeed, if the change is $`\delta<t`$ put $u=t-\delta$ and let $g$ be the revised $G(e,a)$. Then $g\le-u$ and
$$
 4u\le\langle e-a,x+ax\rangle\le 2\sqrt{1-g^2}\le 2\sqrt{1-u^2}.
$$
Reducing every reported off-diagonal magnitude to the threshold attains the bound for $t$ above it. At $t=1$ some comparison probability has to move by at least 27.63 percentage points. No pair of readers with fewer than four words in the union can conflict. Unless one table contains the other, three words allow only the empty word and two distinct first letters. Their actions can be chosen independently.

This small example depends on the two readers having tried $x$ on different inputs without jointly calibrating its action at the start. That limitation disappears next.

## 3. Two readers with arbitrarily long common calibration

Use three letters $x,y,z$. Fix any $L\ge1$. Both readers have the full tree of all words of lengths zero through $L$, with identity Gram matrix. Set
$$
 m=z^L,\qquad a=x^{L+1},\qquad b=y^{L+1}.
$$
The first reader adds $a,az$. The second adds $b,bz$. All new comparisons of distinct words in each table are zero except for the four shown here, with $0\le t\le1$.

| Reader | Comparison with the marker $m$ | Comparison with the starting point $e$ |
|---|---|---|
| First | $G(a,m)=t$ | $G(az,e)=t$ |
| Second | $G(b,m)=t$ | $G(bz,e)=-t$ |

Each table has two disjoint two-by-two blocks with eigenvalues $1\pm t$ and an identity remainder. The extra $x$ or $y$ child is orthogonal to all earlier children ending in its letter. Its only nonzero old comparison is with the length-$`L`$ marker, outside the observed parent set for the old $z$ steps. Its new $z$ child is orthogonal to every old $z$ child. Hence every local shift equation holds. There is no local degeneracy for $t<1$.

**Exact dividing line.** The tables fit one device if and only if $t\le1/\sqrt2$. Write words also for their unit vectors. Since the same $z$ acts on both branches,

```math
 \begin{aligned}
 W&=G(a,m)+G(b,m)+G(az,e)-G(bz,e)\\
  &\le \|a+b\|+\|az-bz\|=\|a+b\|+\|a-b\|\le2\sqrt2 .
 \end{aligned}
```

The last step uses the parallelogram identity. The reports demand $W=4t$. This is the familiar vector geometry of the [CHSH and Tsirelson bound](https://arxiv.org/abs/quant-ph/0404076). Here the constraint comes from repeating a named operation in one device. There is no assumption of spatial separation and no Bell experiment.

For sufficiency set every unreported cross comparison to zero. The two blocks on $(m,a,b)$ and $(e,az,bz)$ have eigenvalues $`1,1\pm\sqrt2\,t`$, and the common $z$ shift preserves the zero comparison of the two inputs. Thus the full test passes.

**Every sign matters.** Remove any one of the four entries and fill it with the opposite sign at the same magnitude. The product of the four assigned signs is now positive. The second reader's two signs are consequently the first reader's signs multiplied by the same $`\sigma\in\{-1,1\}`$. Set $b=\sigma a$ and $bz=\sigma az$. This preserves all remaining local entries and shift equations. In particular keeping every other measured zero still allows the repair.

**Sharp tolerance.** Measure error by the largest absolute change of any reported Gram entry. The distance to a common device is exactly
$$
 \max(0,t-1/\sqrt2).
$$
The inequality for $W$ gives the lower bound even if every shared entry moves. Lowering the four magnitudes to the boundary attains it. In probability units divide this distance by two. At $t=1$ it takes a change of at least 14.64 percentage points somewhere.

## 4. A test using only these signs

On each fresh trial choose one of the four comparisons uniformly and independently. Count success for a positive outcome on the first three terms of $W$ and a negative outcome on the fourth. A common device gives
$$
 \Pr(\text{success})=\tfrac12+W/8\le q=(2+\sqrt2)/4.
$$
With ideal control, all 19 successes would reject this common-device hypothesis at the five percent level, since $`q^{19}<0.05<q^{18}`$. With an independently established absolute error allowance of one percentage point on each trial probability, use at least 32 successes in 33. The upper tail at $q+0.01$ is below 0.0491. For the two separate devices at $t=1$ the lower success probability is 0.99 per trial and the probability of passing that threshold exceeds 0.9569.

The binomial calculations hold for independent trials with these bounds, or by sequential coupling if the same bounds hold conditionally after every past record. The random comparison must be hidden from the source until preparation is fixed. The design tests the four implications directly. It does not pay for calibrating a full tree. A rejection could indicate drift, a changed action or preparation, a leaked setting or bad control. No one cause is identified. No trials were conducted.

## 5. Every smaller meeting can agree

Use just two letters $x,y$ and the same identity table on a complete tree through $L$. Choose $k\ge2$ distinct length-$`L`$ words $d_1,\ldots,d_k$ with $2^L\ge k$. Reader $i$ adds only $p_i=d_i x$, with $G(p_i,e)=t$ and all other old comparisons zero. Each local table passes, because all old $x$ children are nonempty and their parents are shorter than $L$.

On joining a set of $j$ readers the new children have to be orthonormal. Their parents already are. The starting vector can have projection $t$ on each of them exactly when $jt^2\le1$. Necessity follows by summing squared projections. For sufficiency the block on $e$ and the children has eigenvalues $`1\pm\sqrt j\,t`$ and $j-1$ further ones. All other words remain orthogonal. Thus

```math
 1/\sqrt{k}<t\le 1/\sqrt{k-1}
```

permits **every proper subcollection** and forbids the whole. Three readers at $t=0.7$ are an example. This concerns the existence of one common law for named actions. No tensor product of readers or hidden message is assumed.

**Allowing the entire calibration to move.** With error at most $\delta$ on each reported entry, the exact feasibility condition is
$$
 k\max(0,t-\delta)^2\le 1+(k-1)\delta \qquad(0\le\delta\le1).
$$
Indeed

```math
 k(t-\delta)\le\left\langle e,\sum_i p_i\right\rangle
 \le\left\|\sum_i p_i\right\|\le\sqrt{k+k(k-1)\delta},
```

since all distinct parent comparisons are at most $\delta$. To attain the condition put comparison $\delta$ between every two distinct old words of the same length, and zero across lengths. Do the same within the set of new children, giving them comparison $\max(0,t-\delta)$ with $e$ and zero with all other old words. The common-letter shifts preserve the new entries. Each ordinary length block has diagonal one and constant off-diagonal $\delta$. On the final block the vector of all ones has eigenvalue $1+(k-1)\delta$, and the other eigenvalues are $1-\delta$. Coupling its normalized all-ones vector to $e$ costs exactly the squared overlap on the left of the criterion. This proves sufficiency.

For the three readers at 0.7, the smallest Gram error is about 0.078812, or 3.94 percentage points in probability. Keeping the calibration exact would instead require a Gram change of $0.7-1/\sqrt3$, about 0.122650. The distinction affects which errors an experiment has to exclude.

## 6. When agreement is enough

**A complete rule for a single additional letter.** Suppose each reader extends the common set $C$ only by children of parents in $C$, all with the same final letter $x$. Every unseen comparison of two new children is forced to equal that of their parents. Write $G_C$ for the common table, $H$ for the columns comparing children with $C$ and $B$ for the parent Gram matrix in child order. The common device exists exactly when

```math
 \begin{pmatrix}G_C&H\\ H^\mathsf T&B\end{pmatrix}\succeq0.
```

All other shift equations are local. Equivalently subtract the Gram matrix of the projections of the children onto the common span from $B$. The result must be positive semidefinite, so it can be realized by residual vectors perpendicular to that span. Local feasibility already guarantees that each projected vector exists uniquely even if the common table is singular.

**A sufficient rule for arbitrary new paths.** Suppose the readers share $C$ and their remaining word sets are pairwise disjoint. For each letter used on new edges by at least two readers, suppose the parents of the already shared edges of that letter span the whole common space. This can be checked by ranks in $G_C$. Then all agreeing feasible tables fit one device.

Indeed the common edges fix an orthogonal transformation of the common span for that letter. In any local realization, this subspace is invariant in both directions, so the projection of each new child onto it is the image of its parent's projection. Align the common spaces and put the remaining spaces of different readers mutually perpendicular. Across readers, inner products now come entirely from the common projections and are preserved by the shared transformation. A letter used on new edges by only one reader has every shift equation in that reader's own table. This constructs a completion satisfying all the required shifts.

The sufficiency condition is stronger than agreement on a long record. The examples work at any finite depth because a new action can still be unconstrained on some directions at the boundary. What matters is which directions the common evidence already covers.

Run **python -B glue.py** with Python 3.11, NumPy and assertions enabled. The checks construct reversible realizations, test the thresholds and verify the finite trial arithmetic. These are mathematical examples and prospective tests, with no priority claim or empirical validation.

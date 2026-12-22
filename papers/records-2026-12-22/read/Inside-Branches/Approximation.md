[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Approximation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much correlation must a reader keep for a useful forecast?

[Exact prediction rank](Rank.md) · [Local response](../../collection/Inside-Branches/Fork.lean) · [Degree-two chain](../Inside-Comparison/Gap.md) · [Exact arithmetic](../../collection/Inside-Branches/approximation.py) · [Results](../../collection/Inside-Branches/approximation.txt)

Losing exact closure can be cheap. At coupling $v=0.30$, knowing the initial moments through order five suffices to predict a later spin mean within 0.01 on **every finite graph of maximum degree three, for every scheduled sequence of updates**. At $v=24/25$ the answer depends strongly on timing and geometry. Five orders still suffice for 25 uniform random contacts on 100 sites. But on a 512-site tree, two initial laws agreeing on **all** four-site marginals can give final means more than 0.372 apart after one ordered sweep.

With stronger coupling a much larger obstruction emerges. On a family of trees at $v=24/25$, every fixed order eventually leaves a worst-case uncertainty radius at least 0.9759 on the scale from $-1$ to $1$. The same holds even when the order grows as a small power of the system size. Every site in this example is updated.

## 1. What the reader gets

Consider a finite simple graph of $N$ sites with degree at most three, zero field and uniform dimensionless ferromagnetic coupling $J>0$. Each contact redraws the selected sign from its conditional Ising law using fresh randomness. Fix the update schedule independently of the spins, or average over a specified independent scheduling law. We ask for one later **expectation**, without intermediate observations, for an arbitrary initial probability law. An order-$`r`$ reader is given every initial product moment of at most $r$ distinct sites, equivalently every marginal of that size or smaller. They are exact inputs. Learning them with finite data is a separate cost.

For initial string $x$, let $f(x)$ be the later mean of the chosen sign. The smallest worst-case absolute mean error, even allowing nonlinear use of the moments, is

```math
\mathcal E_r(f)=\inf_{\deg p\le r}\|f-p\|_\infty
=\frac12\max_{\mu,\nu\ \mathrm{matching\ through}\ r}
|\mathbb E_\mu f-\mathbb E_\nu f|.
```

Indeed a degree-$`r`$ polynomial can be averaged from the data. Two matching laws force at least half their separation as error. For the reverse equality, the finite linear program for uniform approximation has dual maximizing $\sum_x c_x f(x)$ subject to $\sum |c_x|\le1$ and zero sum against every retained monomial. Constants are retained, so the positive and negative parts each have mass at most $1/2$. Double them and add identical missing mass to obtain matching probability laws. This is the [dual polynomial principle](https://arxiv.org/abs/1906.00326). An error bound for the probability of a plus is half the corresponding mean bound.

Write $v=\tanh J$. At degree three the [redraw mean](../../collection/Inside-Branches/Fork.lean) is

$$
\alpha(x+y+z)-Bxyz,\qquad
\alpha=\frac{v(1+v^2)}{1+3v^2},\quad B=-\beta=\frac{2v^3}{1+3v^2}.
$$

At degrees two, one and zero the means are $v(x+y)/(1+v^2), vx,0$. Write $A=3\alpha$, an upper bound on the total linear coefficient at any site. The degree-two case follows from $3(1+v^2)^2-2(1+3v^2)=1+3v^4$.

## 2. An all-time bound and a sharp first failure

Let $d=\lfloor(r+1)/2\rfloor$ with $r\ge1$. For a sequence of $T$ contacts,

```math
\boxed{\displaystyle \mathcal E_r(f)\le
\min\left\{1,\ B^d\sum_{i=0}^{T-d}\binom{d+i-1}{i}A^i\right\}.}
```

An empty sum is zero. To see the bound, propagate the final sign backwards as a sum of monomials. A contact outside the current product does nothing. Otherwise replace the touched sign by its conditional mean and cancel repeated factors using $x_i^2=1$. Linear terms never raise order. A cubic term raises order by at most two. Discard a branch when it takes its $`d`$th cubic term. What remains has degree at most $2d-1\le r$. Every discarded product has conditional mean bounded by one under all earlier contacts. Paths reaching their $`d`$th cubic with $i$ effective linear steps have total absolute coefficient at most $\binom{d+i-1}{i}B^d A^i$. Irrelevant contacts need no step in this count. The zero forecast always costs at most one.

At $T=d$ the bound $B^d$ is sharp on the line of $d$ trivalent centres with enough leaves to fill the vacant edges. Update the centres in order and read the last one. The all-cubic backward path leaves a product on $2d+1$ distinct sites with coefficient $(-B)^d$. Only that path can reach this degree. The two uniform initial laws conditional on opposite values of this product agree through order $2d$ and give a separation $2B^d$. For $v=24/25,d=8$ the exact worst error at eight contacts is about 0.0023813. At nine contacts the same upper calculation gives 0.030386.

Whenever $A+B<1$, summing to infinity gives

$$
\boxed{\displaystyle \sup_T\mathcal E_r(f)\le
\left(\frac{B}{1-A}\right)^d .}
$$

This sufficient regime ends at $v\simeq0.3864882096$. For $v=0.25,0.30,0.35$ the first odd orders giving a certificate at 0.01 are 3, 5 and 11 respectively. The same construction helps with noisy inputs. When $A+B\le1$ the total absolute weight of retained branches is at most one, so simultaneous errors bounded by $\eta$ in each supplied moment add at most $\eta$ to the certificate.

## 3. Uniform random contacts

Choose a fresh site uniformly at each tick, with replacement. We predict the mean averaged over the choices. A fixed short schedule and its average are different prediction problems. For $A+B\ge1$ and $2d\le N$, set $u_d(t)=1$, $u_j(0)=0$ for $`0\le j<d`$, and iterate

$$
u_j(t+1)=\min\left(1,\ u_j(t)+\frac{2j+1}{N}
\big[(A-1)u_j(t)+B u_{j+1}(t)\big]\right).
$$

Then $\mathcal E_r(f)\le u_0(T)$. If all odd orders through $N$ are retained the prediction is exact by sign reversal symmetry.

**Proof.** The array is nondecreasing in $j$. Each update is increasing in its two inputs since $2j+1\le N$. At ordered inputs the bracket is nonnegative by $A+B\ge1$, so increasing the factor $(2j+1)/N$ cannot decrease the update. This proves monotonicity by induction. Now consider any product on $2j+1$ sites. With probability $1-(2j+1)/N$ it is untouched. On a hit its linear descendants have odd order at most $2j+1$, its cubic descendant at most $2j+3$. Combine the approximations for the remaining $t$ steps by linearity, take absolute errors and allow replacing any estimate by the zero predictor at cost one. Induction gives the recurrence. ∎

For $N=100,v=24/25$ the following are sufficient orders. The bounds are uniform over graphs in the class.

| Random ticks | Order | Absolute mean error at most |
|---:|---:|---:|
| 10 | 3 | 0.00314 |
| 25 | 5 | 0.00454 |
| 50 | 9 | 0.00894 |
| 100 | 33 | 0.00881 |

The dependence on which updates touch the backwards support is related to [information percolation](https://arxiv.org/abs/1401.6065). Here the estimates control polynomial prediction from initial moments. They do not estimate total variation mixing time. Even a sufficient order of 33 may require impractically many coefficients.

### All times under uniform random updates

There is also a size-independent existence theorem. **At every fixed $v<1$ on the line of centres with pendant leaves, any desired positive accuracy is attainable at every time with a finite order independent of line length**, for the averaged uniform random schedule. The statement extends to arbitrary graphs of maximum degree three when $v<1/2$. The following explicit existence bound can be enormous at strong coupling. Use the preceding recurrence for short practical windows.

First write $\tau=T/N$. Realize each redraw using an independent uniform random number. Given these numbers and the update sequence, trace the output sign backwards. A hit on the set of required inputs replaces one site by at most three neighbours. The conditional expected size at the next backwards step is at most the current size times $1+2/N$. The expected final number of required initial sites is at most $e^{2\tau}$. Keep the resulting function when it uses at most $r$ inputs, replace it by zero otherwise, then average over schedules and random numbers. This gives a degree-$`r`$ polynomial with mean error at most $e^{2\tau}/(r+1)$.

For late times, enclose the chosen site in a finite box. Fix all exterior neighbours to plus signs and start the box at all plus. The coupling that uses the same update choices and uniforms dominates the true process from every initial state, by monotonicity of the redraw probabilities. All minus gives the reflected lower comparison. These artificial boundaries are solely for the inequality.

On the line include the chosen centre (or the parent of the chosen leaf), all centres up to $M-1$ spine edges away, and all their leaves. After summing over pendant leaves, the equilibrium weights on the centres are those of an ordinary Ising path because each free leaf contributes the same factor $2\cosh J$. With two fixed ends at spine distance $M$, the central mean is $2v^M/(1+v^{2M})$ by multiplying the two boundary likelihoods. A missing boundary only reduces it. A leaf mean is $v$ times its parent's. Thus the upper equilibrium bias is at most $2v^M$.

For a general graph take the ball of radius $M-1$ and identify all fixed exterior neighbours with one extra vertex. The upper equilibrium mean is its zero-field correlation with the chosen site, by spin reversal. Expand each bond weight as $\cosh J(1+v x_i x_j)$. The correlation numerator sums edge sets odd only at the two endpoints, the denominator sums even edge sets. Remove a simple connecting path from each numerator set. What remains is even, so the ratio is bounded above by the sum of path weights. All paths have length at least $M$, with at most $3\cdot2^{l-1}$ choices at length $l$. The upper bias is at most $3v(2v)^{M-1}/(1-2v)$ for $v<1/2$.

Choose $M$ so the applicable equilibrium bias is below $\epsilon/2$. For a box of $n$ sites let $p=(1-\tanh(3J))/2$ and $\eta=n!(p/n)^n$. In $n$ consecutive **box hits** there is probability at least $\eta$ of hitting every site once with each uniform low enough to assign plus independently of all neighbours. On this event the upper process and a stationary copy coalesce. The number $U$ of box hits in $T$ ticks has binomial law with parameters $T,n/N$. The residual mean error is at most

$$
2\mathbb E(1-\eta)^{\lfloor U/n\rfloor}
\le \frac{2}{1-\eta}\left(1-\frac nN[1-(1-\eta)^{1/n}]\right)^T
\le \frac{2}{1-\eta}e^{-\eta\tau}.
$$

For fixed $M$ the box size is bounded independently of $N$. Take the smallest $\eta$ over possible box sizes. Choose a finite $`\tau_*`$ making the last error below $\epsilon/2$. At $`\tau\ge\tau_*`$ predict zero. At earlier times use $`r+1\ge e^{2\tau_*}/\epsilon`$ in the first bound. This proves the claim. It provides no small numerical order for the cold line.

## 4. A tree that amplifies a hidden difference

Take a full binary tree of depth $D$, with the leaves at level zero, and attach one extra leaf above the root. There are $N=2^{D+1}$ sites. Set the initial signs at levels $i=1,\ldots,D+1$ to $(-1)^i$. The bottom leaves are conditionally independent signs of common mean $x$ given a latent number $x\in[-1,1]$. The number is only a way to specify a mixture of initial laws. No outside signal drives a contact.

Update levels 1 through $D$ in ascending order, one site at a time. Then update the bottom leaves and the extra leaf, leaving the root value unchanged. Every spin is redrawn once. When a node at level $i+1$ is updated its two children are independent conditional on $x$, with physical mean $(-1)^i m_i$. Their subtrees used disjoint random draws and their common parent still had its initial sign. The third neighbour, at level $i+2$, still has sign $(-1)^i$. Thus

$$
m_0=x,\qquad m_{i+1}=F(m_i),\qquad
F(m)=B m^2-2\alpha m-\alpha.
$$

The physical root mean is $(-1)^D F^{\circ D}(x)$. This resembles [noisy binary gate trees](https://www.cs.ubc.ca/tr/1995/tr-95-20). Here the gate is the original ferromagnetic redraw with a neighbour still awaiting its turn. There is no programmed field or permanently fixed site.

If two laws of $x$ share their first $r$ moments, all the initial spin marginals through order $r$ also agree. A product containing $j$ bottom leaves has conditional mean $\pm x^j$. The table gives explicit witnesses at $v=24/25$, with lower bounds rounded down.

| Depth | Sites | Matching order | Separation of later means | Worst error at least |
|---:|---:|---:|---:|---:|
| 4 | 32 | 2 | 0.43680 | 0.21840 |
| 8 | 512 | 4 | 0.37280 | 0.18640 |
| 12 | 8,192 | 8 | 0.33284 | 0.16642 |
| 16 | 131,072 | 16 | 0.37467 | 0.18733 |
| 24 | 33,554,432 | 8 | 1.41035 | 0.70517 |

For the 512-site row the six values of $x$ are $-1,-0.765,-0.37,0,0.54,1$. For any listed set of $r+2$ distinct nodes take weights $c_i=1/\prod_{j\ne i}(x_i-x_j)$. The degree-$`(r+1)`$ coefficient in Lagrange interpolation shows $\sum_i c_i x_i^h=0$ for $0\le h\le r$. Normalize the positive and negative parts separately. The [script](../../collection/Inside-Branches/approximation.py) checks these identities in rational arithmetic and encloses the iterates by outward rounding. The supports were selected by a grid search using linear programming. Their verification requires no optimizer. Large rows use the exact tree recursion, without constructing all sites.

## 5. Why the obstruction survives growing order

Put $R=1+4\alpha(1+v)=(1+2\alpha)^2+4B\alpha$. The map $F$ decreases strictly on $[-1,1]$ since $\alpha>B$, mapping the interval into its interior. Its unique fixed point there is $\theta=(1+2\alpha-\sqrt R)/(2B)$ with derivative $1-\sqrt R$. If $R>4$, equivalently $v>0.7355783077\ldots$, that point is unstable. The increasing map $F^{\circ2}$ has two more fixed points in the interval. Indeed its derivative at $\theta$ exceeds one and its endpoints move strictly inward. The fourth root of $F^{\circ2}(x)-x$ is the other fixed point of $F$, outside the interval. Thus the two outer points attract iterates starting on their respective sides of $\theta$, by monotonicity. They are exchanged by $F$. Factoring the quartic leaves the quadratic

$$
B^2 x^2+B(1-2\alpha)x+1-2\alpha-B\alpha=0,
$$

whose two roots differ by $L=\sqrt{R-4}/B$.

**Claim.** For every $0\le c<\log_2(\sqrt R-1)$, any sequence of moment orders $r_D=O(N^c)$ on these trees satisfies

$$
\liminf_{D\to\infty}\mathcal E_{r_D}(f_D)\ \ge\ L/2.
$$

**Proof.** Choose $`2^c<g<g'<\sqrt R-1`$. Near $\theta$ the distance to it increases by a factor at least $g'$ at each step. The two starting points $\theta\pm g^{-D}$ therefore leave a fixed small neighbourhood in at most $D\log(g)/\log(g')+O(1)$ iterations. Their sides alternate at each step. The remaining number of iterations tends to infinity. Convergence to the outer cycle is uniform away from $\theta$, by squeezing each side between its endpoint and the closest allowed point to $\theta$ under the increasing two-step map. The two final means therefore differ in absolute value by $L+o(1)$.

Any degree-$`r_D`$ approximation to the root response on spin strings averages under the conditional leaf law to a polynomial $p(x)$ of degree at most $r_D$, with no greater uniform error. We can assume $`\|p\|_\infty\le2`$ since zero already gives error at most one. On a fixed interior neighbourhood of $\theta$ its derivative is $O(r_D)$. For completeness, $z^r p((z+z^{-1})/2)$ is a polynomial of degree at most $2r$ bounded by two on the unit circle. The maximum principle applied inside, and to the reversed polynomial outside, bounds its modulus by $2\max(1,|z|^{2r})$. Cauchy's derivative estimate on circles of radius $1/(2r)$ around points of the unit circle gives a derivative bound $4er$ there for $r>0$. Differentiating along the unit circle gives the stated interior bound for $p$ since the corresponding sine stays away from zero. Constant polynomials satisfy it directly.

Consequently $p$ differs by $O(r_D g^{-D})=o(1)$ between the two starting points. A uniform error of at least $L/2-o(1)$ is unavoidable. Section 1 transfers this to **all** predictors using only the retained moments. ∎

At $v=24/25$ the exponent is about 0.26346 and $L/2\simeq0.975916$. This establishes a worst-case obstruction for independently addressable updates on the full degree-three graph class. The tree proof leaves open the cold line with arbitrary schedules and the general cold graph with uniform random contacts. The sufficient bounds and the tree instability leave an intermediate range open. None of these thresholds is asserted to be a universal phase boundary.

Run **python3 approximation.py** with the Python standard library. The [recorded output](../../collection/Inside-Branches/approximation.txt) reports sufficient orders, exact-rational recurrence checks and rounded interval certificates. These are mathematical bounds for the specified prediction problem.

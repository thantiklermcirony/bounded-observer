# Does a bounded observer benefit from choosing when to look at random?

**Daniel John Murray · The Bounded Observer · R235 · Analytical extension**

[Guide](README.md) · [Endpoint model](Inversion.md) · [Test code](sampling.py) · [Report](sampling.txt)

A surprise in this model is that the **precision of the choice of where to look** can matter as much as the precision of the answer. The distinction is between an ideal continuous trigger and one whose possible choices can be listed in a countable set for each fixed history. This has a precise consequence even when a reading itself has no noise.

## 1 · One loss and four results

Use exactly the [diagonal Einstein–Maxwell family](Inversion.md). Its normalized mean material energy along a specified freely falling clock is

```math
 Q(h)=1-\tfrac14\int_0^1 h'(u)^2\,du,\qquad |h'|<2.
```

One query marks a phase in $[0,1]$. Grant the full local germ there, including $h,h'$, and both optical moments between every two marked phases. Endpoints 0 and 1 are free. This is powerful access. It includes the test-wave data specified in the endpoint paper. It excludes a sensor that integrates the target along its path. For an algorithm with at most $n$ additional queries, use worst-case root mean square error, taking the expectation over its choices **for each fixed history**, then the supremum over histories. The observer chooses a strategy before seeing the history. Write $\Theta_K$ for upper and lower bounds up to positive constants depending on the fixed $K$.

| Prior | Deterministic | Countably many possible phase paths on each input | Ideal continuous random phases |
|---|---|---|---|
| All smooth profiles as above | $1/2$ | $1/2$ | $\Theta(n^{-1/2})$ |
| Also $\lvert h''\rvert\le K$, fixed $K>0$ | $\Theta_K(n^{-2})$ | $\Theta_K(n^{-5/2})$ | $\Theta_K(n^{-5/2})$ |

The deterministic column was proved in [sections 4–6 of the endpoint paper](Inversion.md). Below we give both randomized columns. Exact measurability of the procedures and independence of the observer's random seed from the unknown profile are assumed. Continuous random phases here mean an allowed ideal query with a nonatomic distribution, precise actuation and pointwise readout. A physical random event might supply such a phase without storing its real coordinate. A digital random seed alone, consumed in finitely many bits before every query, does not.

## 2 · Finite random choices can all miss the same material

Run the strategy on the reference $h_0=\kappa u$ from section 4 of the endpoint paper. For any $\gamma>0$ select finitely many of its possible phase paths with total probability above $1-\gamma$. This requires only countably many possible finite phase paths on this one input. Take the union of their marked phases. Apply the two-moment repair construction on the gaps of this **one finite union**. The modified history has the same entire report at all these points while $Q$ can be made arbitrarily close to zero, with the reference arbitrarily close to one.

Use the same random seed in both runs. On the selected event the strategy receives identical answers and hence follows identical paths and returns the same estimate $z$. For target values $a,b$,

$$
 \tfrac12[(z-a)^2+(z-b)^2]=(z-(a+b)/2)^2+(a-b)^2/4 .
$$

On at least one of the two fixed inputs the mean squared error is at least $(1-\gamma)(a-b)^2/4$. Taking the limits proves the exact $1/2$ minimax root error. The argument also covers an almost surely finite adaptive stopping time with no uniform query bound, subject to the same countability condition. The adversary selects the two histories using the law of the algorithm. It never learns the realized seed.

In contrast, $n$ independent continuous uniform phases and direct local energy readings give an unbiased sample mean with variance at most $1/(4n)$. This calculation alone would obscure the distinction above.

## 3 · With a rate bound, remove the predictable part before sampling

Divide the interval into $m$ equal cells of length $D=1/m$. Query the $m-1$ interior boundaries. In each cell $I_j=[l_j,r_j]$ compute the chord slope $s_j=(h(r_j)-h(l_j))/D$. The following identity is exact,

$$
 \int_{I_j} h'^2 = D s_j^2 +\int_{I_j}(h'-s_j)^2 .
$$

The chord sum already gives a simple deterministic estimator if local values at the boundaries are available. Return $1-D\sum_j s_j^2/4$. It overestimates $Q$ by at most $K^2/(48m^2)$. In fact the mean square residual in a cell is half the average of $(h'(u)-h'(v))^2$ over two independent uniform points there, bounded by $K^2 D^2/12$. A quadratic $h$ with constant second derivative $K$ saturates this bound whenever its slopes are admissible. The optical-moment method in the endpoint paper requires different data.

The identity uses $\int_{I_j}(h'-s_j)=0$. Query one random phase $U_j$ in each cell and estimate

$$
 \widehat Q=1-\frac D4\sum_j \left[s_j^2+(h'(U_j)-s_j)^2\right].
$$

For independent continuous uniform choices the estimate is unbiased. Since $|h'-s_j|\le KD$, the squared residual lies between zero and $K^2D^2$. Its variance is at most $K^4D^4/4$. The standard deviation of the estimate is at most $K^2/(8m^{5/2})$. This uses $2m-1$ interior queries. Taking $m=\lfloor(n+1)/2\rfloor$ suffices.

**A finite implementation.** In each cell use a uniform choice among $L$ evenly spaced subcell midpoints. The residual square has Lipschitz constant at most $2K^2D$. Each point moves by at most $D/(2L)$ when coupled to a continuous uniform point in its subcell. The resulting absolute bias in the mean is at most $K^2/(4m^2 L)$. The variance bound still holds by independence and range. Taking $L$ a power of two at least $\sqrt m$ gives the same optimal order with at most $m\lceil\log_2(\sqrt m)\rceil$ fair random bits using the smallest such power. No inference of smoothness from the sampled points was made.

For imperfect answers, suppose each boundary value has error at most $\eta$ and each slope reading has error at most $\xi$. Then the computed chord changes by at most $b=2\eta/D$. Using $|s_j|\le2$ and $|h'-s_j|\le KD$ gives the additional worst absolute error

$$
 \tfrac14\left[b(4+b)+(\xi+b)(2KD+\xi+b)\right].
$$

This deliberately simple bound suffices for $\eta=O(m^{-7/2})$ and $\xi=O(m^{-3/2})$ at fixed $K$. Positional errors must be included in the reading errors or analyzed separately. These are sufficient specifications for this implementation. Their optimality is open.

## 4 · Why even ideal adaptive random choices cannot beat the exponents

Use the explicit two-profile construction in [section 7 of the endpoint paper](Inversion.md) independently in each of $M=2n$ equal bins in $s=\tan u$. Let $S=\tan1$, $\Delta=S/M$ and $W=1+s^2$. With $P$ the same smooth bump repeated periodically, set on each bin starting at $l$

```math
 f_j(s)=\delta \Delta^\beta P(j(s-l)/\Delta),\qquad
 j\in\{1,2\},\qquad h(u)=f_j(\tan u).
```

Use $\beta=1$ for the unrestricted smooth family and $\beta=2$ for the derivative-bounded one. There is a fixed positive $\delta$ small enough for $|h'|<2$ for all bins. For $\beta=2$, the chain rule also bounds $|h''|$ uniformly by a constant times $\delta$, so one may choose it for any $K>0$. The profiles agree on neighborhoods of all boundaries. Both optical moments across each complete bin are independent of the choice of bit $j$.

Let $H=\int_0^1 P'^2>0$. The weight cancellation in the endpoint paper gives the magnitude of the difference in the bin's contribution to $Q$,

```math
 d_l=\frac34\delta^2\Delta^{2\beta-1}H
 \left(\Delta^{-1}\int_l^{l+\Delta}W(s)\,ds\right)
 \ge\frac34\delta^2 H\Delta^{2\beta-1}.
```

Choose the bits independently and fairly, as a mathematical distribution over inputs. Even an oracle revealing the full bit of every visited bin needs only that one bit to answer the next query. All crossed complete bins contribute their fixed moments and previously visited bins have known bits. Unvisited bits are still independent and fair after any adaptive transcript and the observer's own seed. At least $M-n$ bins remain unvisited. The conditional variance of $Q$ is at least

```math
 (M-n)\,\frac14\left(\frac34\delta^2 H\Delta^{2\beta-1}\right)^2.
```

Every estimator pays at least this mean squared loss on average and thus on some input. Taking square roots gives the lower bounds of order $n^{-1/2}$ and $n^{-5/2}$ respectively. This applies even when the observer is free to choose any continuous distribution at each step.

## 5 · What a real clock could change

The discontinuity between countably many choices and continuous random timing is an adversarial result with **no common fine-scale regularity limit**. It is sensitive to the kind of access granted. It provides no evidence that physical spacetime is continuous or discrete. With a known bound on changing shear, a finite digital strategy regains the better rate. Without it, a genuine continuous interaction such as the [gravitating detector](Device.md) can collect information between selected events, outside this endpoint model.

[The check](sampling.py) enumerates small independent hidden-bit instances exactly. It also computes the bias and variance of the finite estimator on an explicitly solvable profile. The general proofs are analytical.

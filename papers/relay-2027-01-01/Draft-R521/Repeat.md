# Can we earn the assumption of a repeated setting?

**R521 · Exact theorem and finite version**  
[Guide](README.md) · [Sharp example](Delay.md) · [Memory and tomography](Memory.md) · [Shared facts](Shared.md)

Perform a trial but discard its result. Must the next reader give a different account of what happened? Try two positions for that lost reading. In a device of bounded predictive rank this tests whether every observation admits a fixed-setting explanation.

## The assumptions

Each run gives symbols from a finite alphabet of size $a$. Assume nonnegative initial word probabilities $p(w)$, normalized by $p(\varnothing)=1$ and consistent under summing the last symbol. The origin need not be stationary. A fresh randomized probe and its response can be recorded together as one symbol. We assume a specified run preparation and ordered trials that can continue arbitrarily far. Estimation from repeated runs requires defensible resets.

Assume an upper bound $r$ on the real rank of the infinite table $H_{u,w}=p(uw)$. This counts the independent directions needed to predict future words with their prefix weights. A finite subtable gives a **lower** bound. The alphabet size cannot supply the upper bound. All controllers and environmental influences affecting the predictions must be accounted for. No location, clock rate or spatial metric enters. Order, probability and a finite predictive description are substantial inputs.

A linear realization of dimension at most $r$ exists exactly under this rank bound. Span the functions $v_u(w)=p(uw)$. Prepending $i$ to a function argument gives $M_i v_u=v_{ui}$. Start at $v=v_\varnothing$, read out at the empty argument by $\ell$, and write $M_w$ with the earliest symbol acting first. Conversely $p(uw)=\ell M_w M_u v$ factors the table. Signed coordinates are allowed. Word probabilities must remain nonnegative.

## The test

For $r\ge2$ use the law of $r+1$ consecutive readings. Test every word $w$ of length $r-1$ and every symbol $i$.

```math
\begin{aligned}
p(w)&=\sum_b p(bw) &&\text{forget the first reading},\\
p(iw)&=\sum_b p(ibw) &&\text{keep the first and forget the second}.
\end{aligned}
```

A forgotten trial **still takes place**. Sum it out without selection. Summing final letters checks shorter words too. Both comparisons pass if and only if a single measure $\nu$ on symbol laws gives

```math
p(i_1\cdots i_h)=\int q_{i_1}\cdots q_{i_h}\,d\nu(q)\quad\text{for all }h.
```

The readings are independent and identically distributed (iid) conditional on one draw for the run. The measure is unique and has at most $r$ atoms. Rank one forces an ordinary iid law by scalar multiplication. For $r\ge2$ length $r+1$ is best possible even for stationary binary outputs. See [the matching construction](Delay.md).

An exceptional first draw followed by zeros passes only the second comparison. Alternation with uniform starting phase passes only the first. An iid mixture passes both by summing out a factor. To ask for one setting across restarts as well, check $\sum_i[p(ii)-p(i)^2]=0$. Once the comparisons pass, this sum of component variances vanishes exactly for one observable type. Internal motion can still exist.

### Step 1. Extend both comparisons

Write $N=\sum_i M_i$. The two residuals up to sign are $\ell M_w$ applied to $(N-I)v$ and $(N-I)M_i v$. The rows $\ell M_w$ with lengths below $r$ span all such rows. Start with one nonzero row. Each strict growth adds at least one dimension and a plateau gives invariance under all letters. Thus the identities hold at every length. Equivalently run the argument from each defect vector. [Insert.lean](Insert.lean) uses the latter approach. Its leftmost factor acts last, so reverse chronological words when applying it to column states.

### Step 2. From two identities to a mixture

Here is a finite argument even without a rank bound. Write $P_n$ for the law of the first $n$ symbols and $\mu_n$ for the law of positions 2 through $n+1$. Work with $L+h-1$ symbols for $L,h\ge1$. Let $\sigma$ be the largest total variation distance between $P_n$ and $\mu_n$ where available. Similarly define $\epsilon$ by comparing $P_{n+1}$ with the law of positions $1,3,\ldots,n+2$ wherever available. An empty maximum is zero. Total variation is half the sum of absolute differences.

Let $f_t$ predict the first symbol conditioned on the next $t$, using any probability vector on impossible suffixes. Choose $t$ uniformly from $0,\ldots,L-1$, draw $Z\sim\mu_t$ and let $\nu_L$ be the law of $f_t(Z)$. Then

$$
\boxed{\mathrm{TV}\left(P_h,\int q^{\otimes h}d\nu_L(q)\right)
\le (h-1)\sigma+
\frac{\sqrt a}{2}\left(\sum_{j=1}^{h-1}\sqrt j\right)
\sqrt{\frac{1-1/a}{L}+2\epsilon}.}
$$

Use mean squared prediction loss $`B_t=E\|e_{X_1}-f_t(X_2,\ldots,X_{t+1})\|^2`$ for the one-hot vector. It lies between zero and $1-1/a$ by comparison with uniform guessing. For $Y$ of law $\mu_{t+j}$ let $Z$ be its last $t$ letters. Conditional least squares gives

```math
E\|f_{t+j}(Y)-f_t(Z)\|^2
=E\|e_{X_1}-f_t(Z)\|^2-B_{t+j}
\le B_t-B_{t+j}+2j\epsilon.
```

The equality follows by expanding the square on each conditioning cell. For the inequality drop the second letter $j$ times. Each deletion costs at most $\epsilon$ by marginal contraction and the loss lies in $[0,2]$. Average over $t$. The risk differences telescope to at most $j(1-1/a)/L$. Cauchy–Schwarz bounds expected prediction TV by $\sqrt{aj((1-1/a)/L+2\epsilon)}/2$.

At stage $j$ take a suffix $Y\sim\mu_{t+j}$ and prepend $h-j$ independent letters from $f_t(Z)$, retaining the first $h$ positions of the list. Stage zero gives the proposed mixture after averaging. Replace the draw nearest the suffix by one from $f_{t+j}(Y)$. This costs the prediction TV just bounded. The enlarged suffix has law $P_{t+j+1}$. The remaining independent draws still use its last $t$ letters. Replace this law by $\mu_{t+j+1}$ at cost at most $\sigma$ to obtain the next stage. At $j=h-1$ omit this last replacement and retain the true first $h$ letters. Summation proves the bound. [Finite loss identities](Brier.lean) · [Numerical checks](forecast.txt).

With both identities at every length take $L$ to infinity. The measures $\nu_L$ are the same for every target horizon $h$. Probability measures on the compact finite simplex have a weakly convergent subsequence. Along it every word probability converges to the corresponding monomial integral, proving a single representation. The limit uses arbitrarily long laws. The displayed estimate is finite.

### Step 3. Count the settings

The table has entries $\int q^u q^w d\nu$ in word-monomial notation. It is a Gram table. Any $s$ distinct support points admit polynomials separating them by products of affine factors. These polynomials are independent in mean square since a continuous combination vanishing almost everywhere vanishes on the support. Hence $s\le r$. Conversely $s$ atoms factor the table through $s$ coordinates, so the actual rank equals $s$. Uniqueness follows by interpolation on the union of two candidate supports.

## Related work

Under stationarity reverse time in a two-sided stationary extension. Repeated deletion gives conditional identical distribution of future variables given a finite past in the reversed sequence. Kallenberg's characterization then gives exchangeability. See [Berti, Pratelli and Rigo](https://arxiv.org/pdf/math/0410105). The word-span argument is standard in [weighted automata](https://arxiv.org/abs/2009.01217). The finite tests and bounds here are presented for scrutiny without a claim of priority.

[Slow switching](Slow.md) proves a shorter test under a holding assumption. Its rotating example passes short deletion tests while already having negative pair covariance. The stronger [delayed witness](Delay.md) matches every short word of an actual iid mixture. [Memory](Memory.md) states the extra requirements for extending a claim to a physical channel.

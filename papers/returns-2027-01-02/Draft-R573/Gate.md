# Exact balance with a bounded source

**R573 · The finite alternative to Gaussian energy comparisons**  
[Exact enumeration](gate.py) · [Results](gate.txt) · [Formal identities](Odds.lean)

The [finite counterexample](Terminals.md) has the correct variances but the wrong race probability. Can we design a test whose expectation depends only on the variances? Yes. One instrument must change. Instead of comparing two sums of squares, spend a comparison bit on a random threshold. The first volume bit selects **which copy to measure**.

## 1. A four-bit adaptive procedure

Let $R_x,R_y>0$ be the second moments of the centered readings, $t=R_x/R_y$, $r=W_y/W_x$ and $p=r/(1+r)$. Require a known common positive ceiling $H$ on both squared readings. It may vary between pairs. The reading at either setting is repeatable with independent draws conditional on that pair. A hit at setting $i$ is a binary read obtained by comparing $Z_i^2$ to an independent threshold uniform on $[0,H]$. By conditioning on the reading,

```math
 \Pr(\mathrm{hit}_i)=\mathbb E[Z_i^2/H]=R_i/H .
```

For a discrete grid $Z_i^2/H=j/N$, it suffices to draw uniformly from $1,\ldots,N$ and report whether the draw is at most $j$. The model permits an internal comparator with access to the signal. The observer records only whether it fired. If the mean is unknown, take the difference of two independent readings and divide by $\sqrt 2$ before squaring. This gives the variance in expectation and requires an adjusted ceiling.

1. Draw two independent volume bits $B,B'$ of probability $p$.
2. If $B=0$ draw two independent hits at $x$. If $B=1$ draw two independent hits at $y$. The branch must not otherwise change the conditional reading laws.
3. If both hits succeed output $(2B'-1)(1-2B)$. Otherwise output zero.

Putting $u=R_x/H$ and $v=R_y/H$ gives

$$
 \mathbb E T=(2p-1)[(1-p)u^2-pv^2]
 =v^2\frac{(r-1)(t^2-r)}{(1+r)^2}.
$$

Exactly the same signed criterion as [Four](Four.md) now holds for arbitrary bounded centered sources. A common positive amplitude gain cancels from the sign if the ceiling is respected. No equality of higher moments between the two copies is needed. Schur elimination preserves the contrast variance in the independent source model of [Terminals](Terminals.md) even when the terminal shapes of the distributions change. A threshold set too low measures a clipped second moment and can invalidate the balance.

This is also minimal for a directed mean among procedures with only access to independent bits of probabilities $p,u,v$, unknown in the open unit cube. With at most three queries, even adaptively, an expectation is a polynomial of total degree at most three. At balance it vanishes for every $p=u^2/(u^2+v^2)$, hence is divisible by $(u^2+v^2)p-u^2$ by the primitive polynomial argument in [Four](Four.md). Only constant multiples fit, and their sign reverses on exchanging the copies. The lower bound concerns this class of oracles and no extra information about the order.

## 2. A separate version using only finite uniform binary draws

The volume sampler might itself be problematic. Supplying a probability $4/5$ from a fixed finite number of fair bits is impossible. Instead assume independent direct volume hits $A_i$ with probabilities $a_i=W_i/H_W$, where $H_W$ bounds both volumes. For example, sample one of a fixed finite list of equally weighted sites and test membership in a region. This supplies a volume law only when equal site weight has been independently justified.

Take four independent hits $`A_x,A_y,A'_x,A'_y`$ and independent pairs of threshold hits $U_1,U_2$ at $x$ and $V_1,V_2$ at $y$. Keep

```math
 T_8=(A'_y-A'_x)(A_x U_1 U_2-A_y V_1 V_2).
```

Its conditional expectation is

$$
 (a_y-a_x)(a_x u^2-a_y v^2)=(a_xv)^2(r-1)(t^2-r).
$$

The score needs eight reported binary outcomes. This is a sufficient budget, with no minimality claim for this variant. When the underlying source, thresholds and volume hits can all be sampled by a fixed number of fair bits, no unbounded random draw is needed.

## 3. Exact check where the old race fails

Use the normalized sum of $n=4^j$ fair signs in [the finite experiment](finite.txt). Square it at $y$ and multiply that square by two at $x$ in distribution, drawing fresh signs each time. Then $R_x/R_y=2$ and $H=2n$ suffices. Hit probabilities are $1/n$ and $1/(2n)$. The threshold has $2n^2$ equiprobable levels, a power of two. For the four-bit version supply a separate five-outcome volume source with $p=4/5$. The eight-bit version uses $a_x=1/8$ and $a_y=1/2$.

| Source signs per reading | Old race mean | Four-bit threshold mean | Eight-bit mean | Probability of a positive four-bit result |
|---:|---:|---:|---:|---:|
| 1 | 0.120000000 | 0 | 0 | 1/5 |
| 4 | 0.009559802 | 0 | 0 | 1/80 |
| 16 | 0.000170164 | 0 | 0 | 1/1,280 |
| 64 | 0.000330080 | 0 | 0 | 1/20,480 |
| 256 | 0.000055171 | 0 | 0 | 1/327,680 |

The zeros are exact. The [calculation](gate.txt) enumerates the rational hit probabilities and all output patterns. The price is visible in the last column. A conservative ceiling can make a correct test almost silent. At the last depth the four-bit design needs 163,840 trials on average for **one** nonzero result. A finite cap on the raw draws is a different constraint from the number of bits recorded or the statistical precision achieved.

A practical comparison would run the two tests with independent draws in the same calibrated setting. If the threshold law passes and the energy race fails, the evidence points toward the distributional or sampling assumptions behind the race. Neither outcome identifies a physical law without the separate volume, gain and source checks.

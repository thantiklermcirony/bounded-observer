[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Response.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Which disturbance did the network feel?

**R361 · Static network response · Written derivation and counterexample**

[Direct check](../../../papers/relay-2026-12-29/Draft-R361/response.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/response.txt) · [Clocks at different sites](../../../papers/relay-2026-12-29/Inside-R360/Clock.md) · [Matter on a network](Wilson.md)

A localized change and a localized change paid for by every other site can look alike at their origin. One of them cannot alter the mean of any global property at first order. Confusing them would obscure precisely the long-range effect we want to test.

## An exact separation

Let a finite ensemble of networks $T$ have $B$ sites, degrees $d_i$, and positive prior weights multiplied by $\exp[-\beta\sum_i(d_i-g_i)^2]$. Initially every target $g_i=g$. Pick a uniform marked site $i$. Write $D$ for the mean degree in a given network, $D_0=\mathbb E D$, and $\bar G$ for the within-network average of an observable $G_i$. Averages below refer to the unperturbed ensemble. Tilt the joint distribution of network and mark, or use a fixed equivalent mark in an exchangeable ensemble. Assume the observable itself is held fixed in the derivative.

* Lower target $i$ by $h$ and raise every target by $h/B$. The derivative at zero is $R_{\rm bal}=2\beta\mathbb E[(D-d_i)G_i]$.
* Lower only target $i$ by $h$. The derivative is $R_{\rm one}=2\beta\mathbb E[(D_0-d_i)G_i]$.

Indeed the derivatives of log unnormalized weight are $2\beta(D-d_i)$ and $2\beta(g-d_i)$. Differentiating the normalizer subtracts the mean of each. Consequently

$$R_{\rm one}=R_{\rm bal}-2\beta\mathrm{Cov}(D,\bar G).$$

For any statistic independent of the mark, $R_{\rm bal}=0$ exactly. For the total deficit $B(D_0-D)$ the other response is $2\beta B\mathrm{Var}(D)$. The two derivatives agree for all observables **if and only if** the ensemble fixes $D$ (for $\beta>0$). The lower-dimensional case where topology fixes the count can therefore hide this distinction.

For a ball with $n_i$ sites, a deficit relative to the current network is $M_i=\sum_{j\in{\rm ball}}(D-d_j)$. The same deficit relative to a fixed background is $M_i+(D_0-D)n_i$. When the ball fills the network, the former is identically zero. The latter retains the total response.

## A family where almost the entire signal disappears

Take two cycles of lengths $a$ and $B-a$. Join every edge of the first to every edge of the second to form tetrahedra. This triangulates a three-sphere. In the continuous join, the point with circle coordinates $u,v$ and angle $t\in[0,\pi/2]$ maps to $(u\cos t,v\sin t)$ in the unit three-sphere, with the unused coordinate forgotten at each end. The calculation only uses adjacency. For even $B\ge16$, take equal unperturbed probabilities for $a=4$ and $a=B/2$, by choosing the two prior weights accordingly. Set $2\beta=1$.

At a mark on the cycle of length $k$ the degree is $d=B-k+2$. The next shell has $s=k-3$ sites. Use $G=\log s-(2/3)\log(1+d+s/2)$, a common area-to-volume comparison. This statistic assumes an exponent and counts steps. It is not a derived metric or an exact derivative at fixed volume.

The equal-cycle network has degree $B/2+2$ everywhere and zero balanced response. The other has mean degree $10-32/B$. Its two mark classes have fractions $4/B$ and $1-4/B$ and their $G$ values differ by $O(\log B)$. Thus the total balanced response is $O(\log B)$. The mean $G$ values in the unequal and equal networks differ by $\log 2+(2/3)\log(3/2)+o(1)$. The correction is therefore $B[\log 2+(2/3)\log(3/2)]/8+o(B)$.

At 3,000 sites the balanced derivative is 16.8613 and the single-site derivative is 371.4853. The balanced measurement retains **4.54 percent** of the single-site response. [Independent exponential tilts](../../../papers/relay-2026-12-29/Draft-R361/response.py) check both derivatives. This intentionally broad ensemble demonstrates the magnitude of a possible mismatch. Its diameter is two. It supplies no estimate for an equilibrated large network with local moves, no fit to gravitational data, and no prediction that the correction has this sign elsewhere.

## A test that can fail

For each independent equilibrium sample record $D,\bar G,\overline{(D-d)G}$ for every radius and for every proposed choice of ruler. Measure **both** responses and their uncertainty. Compare the single-site result to direct small positive and negative shifts of that target. Treat runs from a single chain as correlated until mixing and autocorrelation have been checked. If the covariance term is small and the effect still decays too fast, this explanation of the fade fails. If the term matters, repeat the distance test with a consistent source before changing the interaction law. The distinction applies to clock, optical and combinatorial observables alike.

# What the two pointers actually show

**R476 · [Experiment](Main.md) · [Integer certificate](visible.py) · [Intervals](visible.txt) · [Physical matrix check](audit.txt)**

Run the four reader calls for the same integer duration $t$ each. Keep the writer duration fixed at 16,384. At the end look only at the signs of $c,d$. Include every launch and sum over all other outputs. What is the probability that **both** signs equal the initial source $\sigma$?

| Duration of each call | Source positive | Source negative |
|---:|---:|---:|
| 36,260 | [0.603455649, 0.603479978] | [0.721482811, 0.721507140] |
| 36,261 | [0.991051430, 0.991075759] | [0.992517218, 0.992541547] |
| 36,262 | [0.671304843, 0.671329173] | [0.772635911, 0.772660240] |

Changing **each of the four calls** by one tick changes the joint success substantially. The central setting exceeds 99.1% for either source. Both neighbours fall below 78%. These statements are specific to the scheduled device and exact preparation. A change in the time of final inspection alone is a different perturbation. The stricter event in [the main paper](Main.md) also demands restoration of other registers.

## 1. Trace out each reader without measuring it

All four calls use different probes. After each call the probe is parked and never controls another operation. Tracing it out immediately gives exactly the same final pointer statistics as retaining it until the end.

In the $X$ basis of the four signs let $i=(A,B,C,D')$ index their eigenvalues. For a call on $c$ use the three transport signs $xA,xB,xC$, where $x=\pm1$ is the vertex flip eigenvalue. For a call on $d$ replace $C$ by $D'$. For each $x$ let $j$ count the negatives among the three transport signs. Let $s_\ell$ be the five entries of $S$ in [the loop formula](Loop.md), and $r=(2,1,1,1,1)$. The initial vertex has amplitudes $1/\sqrt2$ in each $x$. The conditional output vector on route and vertex has components

$$
 u_i(x,\ell)=\frac{r_\ell}{4}\left[C_j+
 B_j\left(\frac{j-4s_\ell}{8}+i_{\rm c}\frac{s_\ell-1}{2}\right)\right],
 \quad C_j=\cos(t\theta_j),\quad
 B_j=\frac{\sin(t\theta_j)}{\sin\theta_j}.
$$

Here $i_{\rm c}^2=-1$ and $\cos\theta_j=(4+j)/8$. A density matrix entry $\rho_{ik}$ acquires exactly the factor $G_{ik}=\sum_{x,\ell} u_i(x,\ell)\overline{u_k(x,\ell)}$. Compose two calls by entrywise multiplication of the two Gram matrices. The unnormalized Walsh matrix $H$ on four bits satisfies $H^2=16I$. Thus each whole two-call map in the sign basis is

```math
 \rho\longmapsto H\,[G_c\odot G_d\odot(H\rho H)]\,H/256 .
```

No pointer is traced out. In particular the same pointers enter both sides of the writer.

Use the [outward Chebyshev bounds](gate.py) for $C_j(t)$ and $C_j(t-1)$. Their difference $C_j(t-1)-C_j(t)\cos\theta_j$ equals $B_j\sin^2\theta_j$. On a grid of denominator $D=2^{96}$ the code checks both scalar errors below $2/D$. The vectors multiplying each scalar in the loop formula have norms $1$ and $\sin\theta_j\le1$ in each vertex sector before weighting by $1/\sqrt2$. The error per call as a linear map with the probe launched is at most $4/D$ in operator norm. Distinct sign eigenstates and vertex sectors are orthogonal. The rounded amplitudes have common denominator $32D$.

## 2. Include the whole writer ring

The first two calls can populate any of the four initial sign words at $a,b$. Propagate all four separately with the [R475 integer recurrence](../Draft-R475/Finite.md), for each $\sigma$. A single common incident packet works because the launch and its one-site extension are in the free lead. Reconstruct the full route and spin amplitudes on both sheets. No cut on position is imposed.

For equal physical position on different sheets the source signs are opposite, whatever the initial detector word. Tracing out the source removes those cross terms. Within one sheet and one physical position the source and mirror signs are common to all four words. The only sign update on $a,b$ is a fixed permutation. With $d_0=1280$, $N=2597$, the three position intervals and their first-sheet permutations are

| Interval | Detector signs flipped |
|---|---|
| $[0,d_0+1)$ | Neither |
| $[d_0+1,d_0+2)$ | $a$ only |
| $[d_0+2,N)$ | Both |

On the second sheet toggle both signs in addition. The middle interval matters. Let $Y_i$ be the carrier amplitudes on one such interval for input word $i$, with the common normalization. Multiply each density entry by $\sum Y_i\overline{Y_k}$ over all positions, routes and spins in the interval. Extend this factor unchanged across pointer indices, then permute both density indices by the corresponding sign update. Sum the six terms. This is the exact partial trace if the amplitudes are exact. The script uses bounded approximations to those amplitudes. The final two calls act on this full reduced matrix. The tested probability is the sum of its final diagonal entries with $c=d=\sigma$.

## 3. Bound the probability error

Use $P=51841$, $Q=23184$ and $C=2^{45}$. The [earlier error and overflow argument](../Draft-R475/Finite.md) uses only the magnitude limit on the signs and the free incident region. It also covers the two same-sign words. The code rechecks the cap condition for every branch. The unnormalized state error after $T=16384$ steps is bounded by $T\Delta$, where

$$
 \Delta=\tfrac32\left(\lceil\sqrt{2N}\rceil+\frac{C}{96Q^2}\right).
$$

That estimate uses exact reconstruction of the rounded coefficients. For the final reconstruction we also replace $\sqrt5$ by $P/Q$ in the onsite route. Since $P^2-5Q^2=1$, the resulting extra error is at most $C/(12Q^2)$, allowing a route weight as large as one. The initial norm squared $M$ is exact because the packet sees only free sites. It is the midpoint of the two symmetric bounds in the weight routine. Reconstructed amplitudes have common denominator $3Q\sqrt{8M}$, so their Gram entries use the integer denominator $72Q^2 M$.

Distinct initial sign words remain orthogonal in the full physical state, also for the reconstruction errors. At a common position on the same sheet their pair labels differ. On opposite sheets the source differs. The normalized writer error in operator norm, including inputs entangled with the pointers, therefore obeys

$$
 e_w\le\frac{T\Delta+C/(12Q^2)}{\lfloor\sqrt{M}\rfloor}.
$$

Keep all probes as untouched environment registers for the error argument. The exact launched maps are isometries. An approximate map with error $\delta$ has norm at most $1+\delta$, so telescoping gives a total vector error bound

$$
 e=(1+4/D)^4(1+e_w)-1 .
$$

The error of any final projector probability is at most $e(2+e)$ by expanding the squared projected norms. This also bounds the possible departure of the computed trace from one. The code verifies the latter as a consistency check, never renormalizes the approximate state and rounds the endpoints outwards. Each resulting interval has width below $1/30000$.

Run `python -B visible.py` with NumPy and the adjacent R475 source folder. Only the bounded recurrence uses signed 64-bit updates. Route reconstruction, Gram matrices and channel composition use unbounded integers with common denominators. The proof of their physical interpretation is a written argument. The [separate floating-point check](audit.py) uses direct physical probe matrices.

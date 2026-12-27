[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Leak.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# When does a private timing choice cease to help?

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Deadline game](Game.md) · [Proof checks](../../../papers/relay-2026-12-28/Inside-R305/threshold.py) · [Output](../../../papers/relay-2026-12-28/Inside-R305/threshold.txt)

Take the [one-count game](Game.md). Before the input is chosen, a message reveals the exact scheduled time to the source with probability $\eta$, independent of the chosen time. Otherwise it reveals nothing. An **erasure flag** tells both parties whether this happened. The reader knows its own time throughout. The input may depend on what the source learned. The reader's decoder may depend on the time, count and flag. Every trial is scored.

**There is a sharp transition.** In the ideal game with access to the remaining body, equivalently the limiting light experiment, the critical reveal probability satisfies

$$
 \boxed{0.64285<\eta_c<0.64287.}
$$

Below it, some independent timing distribution strictly beats the best fixed packet. At it and above, choosing packet eight every time is optimal. The switch is decided by packet seven challenging the most vulnerable state of packet eight. The result optimizes over the distribution anew for each reveal probability. It does not assign a universal number to privacy.

The 521-packet version approximates every strategy value to within $4\cdot10^{-12}$ by [Recovery](Recovery.md). Arbitrarily close to a crossover that alone cannot certify the same exact switch for finite collection.

## 1 · Why a single input settles all schedules

Use the functions $f_t(X)$ from Game and put $v_t=\min_X f_t(X)$. Since the decoder can change with the flag and leaked input preparations can differ freely, the optimized score at distribution $p$ is

$$
 W_\eta(p)=(1-\eta)\min_X\sum_t p_t f_t(X)+\eta\sum_t p_t v_t .
$$

There is a unique minimizing density $X_8$ for $f_8$. Write $`l<h`$ for the extreme eigenvalues of the packet-eight effect. The certified spectral gaps below make both eigenvalues simple. The polar lower bound in [Recovery §3](Recovery.md) implies any minimizer must have half its diagonal mass at each extreme and zero elsewhere. Indeed every intervening direction projects strictly farther along the bisector. Positivity forces the matrix to be supported on these two indices. A nonzero off-diagonal entry would give $`\|\sqrt{E_8} X\|_1>\mathrm{Tr}(\sqrt{E_8}X)`$, because equality in the trace norm against identity requires a positive matrix. To see this, expand in singular vectors. Every positive singular value would need identical left and right vectors. Thus equality requires commutation, impossible for that off-diagonal entry. This proves uniqueness.

For each $t$ define

$$
 D_t(\eta)=(1-\eta)f_t(X_8)+\eta v_t-v_8 .
$$

If all are nonpositive then plugging $X_8$ into the minimum bounds every strategy by $v_8$. If some $D_t$ is positive, shift a small fraction $s$ of draws from time eight to $t$. The right derivative at zero is $D_t$. Indeed any minimizer $X_s$ of $(1-s)f_8+s f_t$ tends to $X_8$ by compactness, continuity and uniqueness. The difference quotient for the minimum lies between $f_t(X_s)-f_8(X_s)$ and $f_t(X_8)-f_8(X_8)$ by using the two minimizers. A positive derivative proves strict improvement. This also proves the exact test for other finite models having a unique worst input at their best fixed time.

A time with $f_t(X_8)\le v_8$ never helps. For each of the others the switch is at

$$
 \eta_t=\frac{f_t(X_8)-v_8}{f_t(X_8)-v_t}.
$$

The largest of these is the desired threshold. For the first six packets $v_t<0.863$ and $f_t(X_8)\le1$, so all their switches lie below $0.61$. Packet seven gives the displayed interval.

## 2 · A two-dimensional computation

Let $V$ have the two normalized extreme eigenvectors of $E_8$ as columns and $C=V^\dagger E_7 V$. Then $X_8=VV^\dagger/2$. The two singular values of $\sqrt{E_7}X_8$ are half the square roots of the eigenvalues of $C$, with zeros elsewhere. Squaring their sum, then repeating for the complementary effect, gives

$$
 f_7(X_8)=\frac{1+\sqrt{\det C}+\sqrt{\det(I-C)}}2 .
$$

The [integer replay](../../../papers/relay-2026-12-28/Inside-R305/threshold.py) uses [certified effects](Effect.md) and finds

| Quantity | Lower | Upper |
|---|---:|---:|
| $v_7$ | 0.8743845 | 0.8743846 |
| $v_8$ | 0.9174048 | 0.9174049 |
| $f_7(X_8)$ | 0.9948414 | 0.9948417 |

The ratio increases with the last entry and with $v_7$, and decreases with $v_8$. The replay uses unrounded enclosures for the comparison. The near coincidence of the threshold with $9/14$ is insufficient to infer that rational value.

**Error accounting.** For the first six packets, integer Rayleigh quotients bound the least eigenvalue above by 0.011011 and greatest below by 0.58 in the sense $l_t<0.011011,\ h_t>0.58$. For seven and eight the checker proposes complete ordered eigensystems $U,D$, checking Frobenius errors below $10^{-12}$ for both the column Gram and reconstruction residuals. The eigenvalues proposed are in $[0,1]$. Rounding $U$ to its polar unitary moves it by at most $10^{-12}$ in operator norm. Including effect error, the exact effect is within $5\cdot10^{-12}$ of the resulting unitary conjugate of $D$. The variational characterization gives the same error for each eigenvalue. Both outside gaps of $D$ at eight exceed 0.00401.

On either proposed polar endpoint vector, the residual against the exact effect at the proposed eigenvalue has norm below $5\cdot10^{-12}$. The spectrum other than the matching endpoint lies more than 0.004 away. Expanding in that eigenbasis bounds the orthogonal component by $5\cdot10^{-12}/0.004$. After phase alignment the unit-vector distance is at most $\sqrt2$ times this. Including the polar change gives below $2\cdot10^{-9}$ per column, hence below $3\cdot10^{-9}$ for the two-column frame. The compressed matrix changes by less than $7\cdot10^{-9}$ in operator norm including effect error, also for its complement. Each determinant changes by less than $2\cdot10^{-8}$ by multiplying the two enclosed eigenvalues, originally in $[0,1]$. Integer square roots bound the final radicals on a grid of $10^{-13}$.

## 3 · When the decoder receives no flag

The exact switch above assumes public knowledge of whether the message arrived. With no flag the upper bound still holds by granting the reader more information. A constructive lower bound comes from keeping the **same** recovery as the private witness in Game.

For each used time replace the weighted sum in the matrix $H$ of Game by that time's unweighted summand. [The game replay](../../../papers/relay-2026-12-28/Inside-R305/game.txt) checks individual lower matrix bounds of 0.296, 0.631, 0.795, 0.820 and 0.901 in order, each before a $10^{-10}$ residual. Their weighted sum is 0.827241312. After the branch and collection margins this strategy guarantees 0.82724 even if the source knows every time. On the unexposed trials it still guarantees 0.950612. Thus

```math
 (1-\eta)\,0.950612+\eta\,0.82724
```

is achievable as a lower bound without telling the reader which trials leaked. In particular the advantage over every fixed time survives a 26% reveal rate under this erasure mechanism. The exact hidden-flag crossover is open. A clock correlated with the input by some different mechanism needs its own analysis.

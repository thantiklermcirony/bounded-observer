[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Ring.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# Which one packet can the reader afford to count?

Daniel John Murray · R305 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R305/ring.py) · [Results](../../../papers/relay-2026-12-28/Inside-R305/ring.txt)

Take the eight-site body from the local study *The reader inside*, section 4. Count exactly one packet in the occupation basis, retain its classical value and keep every other packet coherent. Guess the starting configuration, uniformly chosen from 70. Allow arbitrary joint measurements on the retained packets after the count, conditional on it. There is no intervention back into the body and no copying the counted packet before the prescribed measurement.

**At 521 packets, and also in the infinite limit, the optimal probability of a correct guess lies in the following intervals.**

| Packet counted | Lower | Upper |
|---|---:|---:|
| First | 0.51808559 | 0.51808560 |
| Second | 0.77117165 | 0.77117167 |

Moving the count one beat later gains over 25 percentage points. The classical notebook is still one bit and the number of retained packets is unchanged. The second policy requires a coherent store from the first beat. The result prices endpoint performance with unrestricted coherent storage and control. It supplies no small streaming implementation.

## The effects of the two counts

Each occupied site can hop to an empty site on the ring at distance one or two with real matrix elements $1,3/5$ respectively. Add to the diagonal of $H$ the sum over occupied sites of $4/5$ times the fractional parts of the square roots of $2,3,5,7,11,13,17,19$ in order. The diagonal kick $K$ is $13/10$ per occupied nearest-neighbor bond. In each weight sector use

$$
U_w=(e^{-iH_w}e^{-iK_w})^8.
$$

These are eight internal ticks per packet. Use hard-core site occupations without fermionic signs. Start at weight four. Each beat applies the unitary and transfers the occupation of site $0,1,\ldots,7,0,\ldots$ in turn to an empty packet, leaving the site empty.

First grant the whole remaining body to the reader at the prescribed count. Every future read of the emitted packets induces a measurement on this larger resource. For count $b$, write $V_b$ for the surviving amplitude matrix, with unnormalized columns $v_{bx}$ for the 70 starts $x$. In both experiments $\sum_b V_b^\dagger V_b=I$.

* For the first count, $V_b$ consists of the 35 rows of $U_4$ with bit zero equal to $b$. Resetting that bit only relabels these rows. The effect $V_b^\dagger V_b$ is a projection.
* For the second count, retain the first packet $a$ coherently. For each $a$, multiply its first matrix on the left by the submatrix of $U_{4-a}$ with input site zero empty and output site one equal to $b$. Stack these two products as orthogonal **amplitude** blocks. They have 70 rows in total for $b=0$ and 56 for $b=1$. A joint read can interfere the two paths. The second effect compresses an occupation projection to the previously emptied input site. It need not be a projection.

For example, put $E_b=V_b^\dagger V_b$. The pretty good measurement (PGM) has amplitude matrix $\sqrt{E_b}$ by polar decomposition. Its indexed success obeys

```math
p_{\rm PGM}=\frac1{70}\sum_{b,x}(\sqrt{E_b})_{xx}^2
\ \ge\ \sum_b\left(\frac{\mathrm{Tr}\,\sqrt{E_b}}{70}\right)^2.
```

This lower bound is $1/2$ for the first count and at least $0.766927$ for the second in the granted experiment. The code lower bounds each trace by the real trace against a feasible measurement isometry, using the singular value decomposition. Thus even the simple read on packet two beats the best read on packet one. The split in performance comes largely from what the two counts remove.

One can see the difference in the dynamics. Immediately after the coherent first transfer, let $R$ project onto the 70-dimensional possible input space of the next step, with site zero empty. Let $P$ be the occupied-site-one projection pulled back by that step, with packet one a spectator. Up to the first isometry, $E_1$ is the compression of $P$ to $R$. Write $`s=\sum_b\mathrm{Tr}\,\sqrt{E_b}/70`$. Then

```math
\frac{\|(I-R)PR\|_F^2}{70}
=\frac{\mathrm{Tr}(E_1-E_1^2)}{70}
\ge \frac{(s^2-1)^2}{4}
>0.06625 .
```

The identity follows by inserting $I-R$ and using $P^2=P$. For a uniform draw $e$ from the eigenvalues of $E_1$, square the mean of $\sqrt e+\sqrt{1-e}$ and bound by the mean square, then apply Cauchy to $\sqrt{e(1-e)}$. The last inequality uses the same two trace certificates. This term would vanish if the second occupation test preserved the possible input space. It measures how far the second test is from a sharp split on the starting labels, without needing any comparison to random dynamics.

## Two ways of improving a read

Write a measurement as a matrix $Y$ with $YY^\dagger=I$ on the branch space, one column per guess. Its amplitude matrix is $M=Y^\dagger V_b$. The joint probabilities for $(b,i,x)$ are $|M_{ix}|^2/70$. For the first count the PGM takes $Y=V_b$. Any replacement is a unitary rotation of its 70 output rows, since both isometries extend to unitaries.

| First count, read | Indexed success | Information in count and outcome, bits |
|---|---:|---:|
| PGM | 0.508755 | 2.451242 |
| Rotation for guessing | 0.518086 | 2.525394 |
| Rotation for information | 0.447648 | 2.649973 |

The second-count guessing read gives 4.121114 bits. The information values are achieved examples within $0.000002$ bits, with no optimality claim. Each comparison includes every outcome.

For guessing, start all weights $w_i=1$, set $X=V_b\mathrm{diag}(w)$, $B=XX^\dagger$, $Y=B^{-1/2}X$, then replace $w_i$ by the real diagonal of $Y^\dagger V_b$. Iterate 512 times. For information, start from the PGM. Put $p_{ix}=|M_{ix}|^2/\sum_x|M_{ix}|^2$. Take the row polar factor of

$$
Y+\tfrac14\left[ V_b(M\odot\ln p)^\dagger+3Y\right]
$$

128 times. Here $\odot$ multiplies entries. The logarithm term follows by differentiating the negative conditional entropy. Floors for small numbers only affect the search. Neither iteration needs a convergence theorem.

**Upper bound against every measurement.** Use proposed factors $C,D$ near $B^{-1/4},B^{1/4}$. The certificate below implies

```math
\|(CD)^{-1}Cv_{bi}\|^2\le 1+2\cdot10^{-9}.
```

Since $D(CD)^{-1}C=I$, Cauchy gives $v_{bi}v_{bi}^\dagger\preceq(1+2\cdot10^{-9})DD^\dagger$. Multiply by the positive effect for guess $i$, take traces and sum. Completeness gives the upper bound $`(1+2\cdot10^{-9})\sum_b\|D_b\|_F^2/70`$. This includes arbitrary outcome sets grouped by final guess.

## Why actual light suffices

For each nonzero weight $w\le4$ form the no-emission amplitude for 64 beats starting at port one. Multiply by $U_w$ then zero the rows with occupied current port at each step. Square the eight-beat product three times. The largest squared Frobenius norm is below $0.0019$, so every nonempty state, including states entangled with earlier light, has probability below $0.002$ to go silent for this block. Start the bound at packet ten, which uses port one in both experiments. Eight such blocks end at packet 521.

At most three blocks may emit if the body ends nonempty. Insert imagined occupation counts only for computing this probability, since the emitted packets never interact again. For any five specified silent blocks with the body still nonempty the probability is at most $0.002^5$ by successive conditioning. The union bound is

$$
\epsilon=\binom85(0.002)^5<2\cdot10^{-12}.
$$

For each prescribed count the remaining total weight is known. Thus the reader can recognize emptying by total occupation of the retained packets. On the branch space the map to this successful sector has polar form $J\sqrt{I-F}$ with $J$ an isometry and $0\preceq F\preceq\epsilon I$ by the uniform bound. Pull the granted read through $J$ and assign any guess on failure. The success-sector vector differs from the ideal encoded vector by at most $\epsilon$ in norm for normalized input. Squared probabilities change in total variation by at most $2\epsilon$ including the failure. All these operations can be taken within fixed charge sectors. Extending the block argument to arbitrarily many blocks makes the loss tend to zero.

## Numerical certificate

The replay uses floating point only to propose frames and dual factors and display summaries. Both parts of each checked matrix are integers in units of $1/Q$, $Q=10^{30}$.

* The body calculation adapts the R303 integer exponential to eight ticks. Field rounding changes $H$ in norm by at most $8/Q$. Each complex product rounding costs at most $140/Q$ by Frobenius norm. The checked absolute row sums bound the scaled generators by $1/2$ after division by 32. Taylor terms through degree 24 leave remainder below $e^{1/2}2^{-25}/25!<1/Q$. Term errors obey $e'\le e/2+140/Q$, so the exponential before squaring costs below $7000/Q$ including the field error. Five squarings per exponential, one product and three squarings of the step give error below $2\cdot10^{-21}$ per beat by $e'\le3e+140/Q$ for squaring contractions with error below one. Thus branch matrix errors are below $10^{-19}$ and silent block operator errors below $10^{-16}$, amply inside the margin to $0.002$.
* The replay checks Frobenius residuals for $YY^\dagger-I$ and $CD-I$ below $10^{-12}$ on rounded products. Allow $2\cdot10^{-12}$ including arithmetic. Taking the exact row polar of the proposed $Y$ moves it by at most this much in operator norm by its singular values. For the first PGM use the exact body rows. The code checks $`\|C\|_F\le20`$ and every rounded $`\|Cv_{bi}\|^2\le1+10^{-9}`$. Hence the inverse bound used above follows from $(\sqrt{1+10^{-9}}+10^{-16})^2/(1-2\cdot10^{-12})^2$. In the second PGM trace test, subtracting $10^{-10}$ after dividing the proposed trace by 70 covers all frame and body errors.
* Each branch amplitude error is below $3\cdot10^{-12}$ in operator norm. Combining two branches on each start, the squared probabilities change in summed absolute value by less than $10^{-10}$ by Cauchy. Renormalizing the integer table and allowing finite emptying still leaves total variation below $10^{-9}$. This also bounds changes in guess probabilities. Writing information as $\log_2 70+H(b,i)-H(b,i,x)$, its change is at most $2[h_2(\delta)+\delta\log_2 9800]$ at $\delta=10^{-9}$ by coupling the two distributions with mismatch probability at most $\delta$ and conditioning on mismatch. Here $h_2$ is binary entropy.
* Integer logs reduce the argument to $[1,2]$ and use 22 odd terms for $`2\mathrm{atanh}\, z`$ with $z\le1/3$. The tail is below $10^{-21}$. With unit $10^{-20}$ the rounded square error is below three units and the successive power errors stay below five units by contraction by $1/9$. Even allowing 220 multiples of the computed $\ln 2$, log errors stay below $10^{-14}$. Averaging weighted logs and converting to bits costs below $10^{-12}$.

## Comparison with random stirring

For a Haar unitary of dimension 70 followed by a fixed 35 against 35 split, first-count PGM averages are 0.507042 indexed success and 2.423808 bits. Indeed a diagonal entry of the rank-35 projection is a ratio of sums of independent complex normal squares, hence $\mathrm{Beta}(35,35)$. Weighting by that outcome changes it to $\mathrm{Beta}(36,35)$. This entry is also the posterior probability of its own label. The normalized remaining probabilities are independently uniform on the simplex of 69 components by rotational symmetry fixing that coordinate. Integrating the binary entropy and the remaining simplex entropy gives, in nats,

$$
\ln70-H_{71}+
\frac{36H_{36}+35H_{35}-35(H_{69}-1)}{71},
\qquad H_j=\sum_{i=1}^j\frac1i.
$$

These are averages for a specified read. Close first-count performance gives no license to replace later emissions by fresh independent random divisions. The two schedules above keep the same dynamics and differ only in where the reader discards coherence. All results concern a finite model with calibrated amplitudes and ideal storage. No observation of a physical horizon enters the calculation.

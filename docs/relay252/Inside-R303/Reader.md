[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Reader.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# A reader that changes two measurements

Daniel John Murray · Bounded Observer · R303 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R303/reader.py) · [Results](../../../papers/relay-2026-12-28/Inside-R303/reader.txt)

The deterministic eight-place model in *Count the telling* asks whether choosing how to read each piece after seeing earlier outcomes helps. **Yes, if the reader has matched phase references.** Two changed measurements on one rare branch strictly improve the mutual information of the full 48-piece transcript. The gain is small. This resolves the comparison with counting for this device and leaves the optimal reader and large-size scaling open.

## 1. A rule fixed before launch

Use all 70 equiprobable starts. Number beats from one. Count occupations for the first sixteen pieces. If and only if the occupied beats are exactly **2, 7 and 16**, use equatorial two-outcome measurements on beats **17 and 21** at respective phases $0$ and $-\pi/4$. Count every other piece. Keep the signs and all the counts. Discard no runs.

Each phase measurement consumes a fresh independent reference on charge levels $0,\ldots,L-1$ with real amplitudes proportional to $c_j=\min(j+1,L-j)$. Both are prepared with the same phase convention. In total charge $n=1,\ldots,L-1$ distinguish the two vectors

$$
 (|0,n\rangle\pm e^{-i\theta}|1,n-1\rangle)/\sqrt2 .
$$

At charges zero and $L$ return a fair sign. Keep only the sign. The effects on the incoming piece have diagonal $1/2$ and upper off-diagonal $\pm r e^{i\theta}/2$, where $r=\sum_{j=1}^{L-1}c_{j-1}c_j/\sum_j c_j^2$. This uses charge-preserving measurements and a supplied phase resource. The reader carries no quantum state obtained from one piece into the next. A classical trigger flag and beat schedule control the switch. The two references cost mean charge $L-1$ together per triggered run. Independent randomization of their phases would remove the interference.

## 2. Only three count histories need recomputing

For each start $x$, after the specified prefix only one unit remains. Let $A_x,B_x$ be the unnormalized amplitudes for its emission at beat 17 or 21 respectively. Let $v_x$ be the joint probability of that prefix and no further emission through beat 48. These include the probability of the prefix given $x$.

If a count elsewhere in the suffix fires, both tested pieces were empty. The random signs on those histories add no information and lose none. Otherwise the two one-emission alternatives end in the same empty body. The residual-body alternative is orthogonal. Thus the two signs convey information only through their product, with joint weights

$$
 q_{\pm,x}=\frac{v_x+|A_x|^2+|B_x|^2}{2}
 \ \pm r^2\mathrm{Re}\big(e^{-i\pi/4}\overline{A_x}B_x\big).
$$

For a vector of likelihoods put $`F(q)=\mathrm{mean}_x(q_x\log_2 q_x)-\bar q\log_2\bar q`$. It is the contribution of one transcript to mutual information. The change over **all** launched starts, in bits, is exactly

$$
 G=F(q_+)+F(q_-)-F(v)-F(|A|^2)-F(|B|^2).
$$

The trigger occurs with probability $0.000361763176$. The affected count terms contribute $0.000098773691$ bits. These calculations include the cost in information of losing the distinction between late silence and a late emission.

| Reference levels per measurement | Single-piece visibility | Change in bits per launch |
|---|---:|---:|
| At most 7, upper comparison | $37/40$ | $-0.000001300564$ |
| 8 | $56/60$ | $+0.000000015178$ |
| 9 | $80/85$ | $+0.000001299490$ |
| 17 | $480/489$ | $+0.000008729052$ |
| Ideal reference | $1$ | $+0.000012669367$ |

For $L=17$ this is about $0.0241$ additional bits per trigger. The advantage compares this policy with fixed occupation counting. It gives no ranking against every possible preset phase policy. The uniform prior and known dynamics were used to select the rule.

**Eight levels is sharp for this switch with the stated phases and independent references of equal maximum length.** For any aligned amplitudes the adjacent overlap is at most $\cos(\pi/(L+1))$. Indeed the tridiagonal matrix with off-diagonals $1/2$ has the sine modes with eigenvalues $\cos(k\pi/(L+1))$, $1\le k\le L$. Taking absolute values bounds complex amplitudes too, and mixing cannot improve the maximum. With at most seven levels the visibility is below $37/40$. Smaller product visibility at fixed phases is obtained by a random sign flip, so cannot increase the information. This threshold is specific to these balanced sign measurements, their coarse graining and this trigger.

## 3. Reproducing the device and the sign of the gain

The [replay](../../../papers/relay-2026-12-28/Inside-R303/reader.py) implements the law specified in *Count the telling* directly in integer bit masks. On each remaining weight sector the hopping matrix $H$ moves one occupied site to an empty neighbor at distances one and two with amplitudes $1$ and $3/5$. The diagonal sums $4/5$ times the fractional parts of the square roots of $2,3,5,7,11,13,17,19$ on the occupied sites in that order. The diagonal kick $K$ counts occupied nearest-neighbor bonds with factor $13/10$. Apply $(e^{-iH}e^{-iK})^{32}$ each beat. Extract site $(t-1)\bmod8$ and replace it with an empty site. No fermionic reordering signs enter this model. The program follows only the required branch and the two emission amplitudes. After the last unit leaves, the empty state has phase one.

For numerical control the entries of both parts of each complex matrix are integer multiples of $1/Q$ with $Q=10^{30}$. Integer square roots and rounding the fields give operator error at most $8/Q$ in $H$. Every real or imaginary part rounded after a product has entry error below $1/Q$, hence complex operator error at most $140/Q$ by the Frobenius norm. All matrix dimensions are at most 70.

* The checked row norm gives $`\|H/32\|,\|K/32\|\le1/2`$ for the rounded generators. The exponential Taylor tail after degree 24 is bounded by $e^{1/2}2^{-25}/25!<1/Q$. Recursing terms multiplies previous error by at most $1/2$ and adds at most $140/Q$. Summing gives error below $7000/Q$ including the generator rounding, using the integral difference formula for unitary exponentials.
* Squaring an approximate unitary with error $e<1$ gives error at most $3e+140/Q$. Five squarings for each exponential, one product and five further squarings give beat error below $2\cdot10^9/Q$. Extraction and the selected count maps are contractions. Over 48 beats the accumulated error is below $10^{-18}$ in operator norm, using a factor at most $1+2\cdot10^9/Q$ per beat.
* The likelihood errors including the rounded $\sqrt2$ in the phase term are below $10^{-16}$. The code checks every logarithm input for the transcript terms exceeds $10^{-14}$. On the resulting interval the derivative of $z\log_2 z$ has magnitude below 50. Thus the gain error is below $10^{-12}$ bits including 45-digit decimal logarithms and displayed rounding. This conservative bound resolves even the eight-level sign.

This is a deterministic model calculation. It supplies no measured information gain in a radiating physical system.

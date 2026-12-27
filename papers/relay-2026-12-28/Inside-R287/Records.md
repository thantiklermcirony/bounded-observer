# What the simpler measurements determine

R287 · [Guide](README.md) · [Sharp single test](Forecast.md) · [Reader design](Lab.md) · [Finite-store version](Hidden.md)

The shortest support test may be costly to build. There is another route using elementary comparisons on a fixed four-letter alphabet. This note gives the exact stationary classification and a finite-error estimate with no bound on hidden memory. All lengths below refer to cells. Work at $S\ge1$.

## The list of comparisons

For each pair below reject the normalized difference of the two word kets. Project within one total charge sector. The written order is time order.

* Compare $h$ to $k$, $hu$ to $uh$, and $hd$ to $dh$.
* Compare $u^j d^j u$ to $u^j d^{j-1}hh$ for $1\le j\le S$, and also exchange $u,d$.
* Reject each individual word $u^{S+1}$ and $d^{S+1}$.

Every width $s\le S$ target in [Forecast](Forecast.md) passes. Neither a target width nor any internal law of the actual stream is assumed here. Let $\epsilon$ be the sum of the $2S+5$ unconditional rejection probabilities. For a consistent stationary stream, there is **one set of weights** $w_s\ge0$, $\sum_s w_s=1$, and a finite width-dependent constant $C_S$ such that for all $n\ge1$

```math
 D\left(\rho_n,\sum_{s=0}^S w_s\sigma_n^s\right)
 \le \min\{1,C_S\sqrt{n\epsilon}\}.
```

Thus at zero error these measurements select exactly the convex hull of whole sine processes. One more probability $p_h$ selects the largest width if it is $1/\eta_S$, the lowest possible value on that hull. The bound is independent of hidden dimension. Its constants are too large to price a useful experiment. A different finite test with explicit resources is in [Lab](Lab.md).

## What the tests remember

Read a word as steps of height $+1,-1,0,0$ on $u,d,h,k$ starting at zero. Each new high adds $u$ to a signature $\xi$ and each new low adds $d$. Record also the final height $j$ above the lowest point visited. Write $r=|\xi|$. Thus $r$ is the range visited and the initial height in the visited interval is the number of $d$ symbols in $\xi$. The record includes the order in which previously unseen levels were reached.

All two-word comparisons preserve this record in any surrounding context. The two long alternatives make the same new discoveries in the initial run and do not extend the visited interval differently afterward. Let $G_n$ denote the joint kernel of all rejections placed anywhere on $n$ cells, using only tests that fit. Here $G_n$ denotes a subspace, separately from the Gram matrix notation in Forecast.

**Normal form.** Rewrite $k$ to $h$, move holds to the right past steps, and shorten the indicated turns to their two-hold alternatives. Stop on the forbidden straight run of length $S+1$. Each shortening creates two holds, each hold moves right at most $n$ times, and no hold is removed. Including conversions this takes at most $2(n+1)^2$ rewrites. At a terminal word with no forbidden run, step-run lengths increase strictly up to the penultimate run. Otherwise a run of length $j$ preceded by a run at least as long and followed by a further step is exactly a reducible turn. So each nonlast run ends beyond the preceding extreme. The last run may stop anywhere along the return or extend the range again. Such a word follows the direct route to each successive discovery, then to its endpoint, and pads with holds. It is unique for its record. Its visited range is the length of its longest run.

A word of range above $S$ must therefore reduce to a forbidden run. All legal words of the same record are connected by the comparisons. Projecting out differences equates amplitudes and a forbidden word sets an amplitude to zero. Hence $G_n$ has an orthonormal basis of normalized uniform sums over nonempty legal records. Its dimension is bounded by

$$
 \sum_{r=0}^S (r+1)2^r=S2^{S+1}+1 ,
$$

with equality when $n\ge S(S+1)/2+S$ by the direct route. The [word calculation](records.py) checks all components for 348,416 words across small sizes. Finite intervals have many more boundary degrees of freedom than the eventual stationary mixtures. Ignoring them would give a false short proof.

## Uniform estimates inside a record

Write $M_r(t)=A_r^t$ for the path counts, and use $\eta_r,v^{(r)}$ as in Forecast. A uniform length-$`N`$ path from fixed endpoints on $[0,r]$ will be called a bridge. Given heights at cuts, its segments are independent uniform bridges.

Take $t=2S(S+2)^2$. For every full signature of length $r\le S$ and each final height, a bridge from its prescribed initial height has probability at least $\kappa>0$ of realizing that signature at time $t$. Take the minimum of the finite positive fractions given by the direct route with padding, or use the exact counts in [gap.py](gap.py). This lower bound holds at every later length by conditioning on the height at $t$. Once both walls have been reached the signature is fixed.

Choose $\ell\ge t$ so that for each $1\le r\le S$

```math
 2\max_{a,b<r} \frac{M_{r-1}(\ell)_{ab}}{M_r(\ell)_{ab}}\le\kappa/1024,\qquad
 \frac{R_r-1}{R_r+1}\le1/64,\qquad
 R_r=\left(\frac{M_r(\ell)_{00}}{M_r(\ell)_{0r}}\right)^2 .
```

These choices exist by the sine spectrum. A segment misses the top precisely when it stays in the smaller interval, with the count interpreted as zero if an endpoint is at the top. Reflect for the bottom. Conditional on all segment endpoints, missing a wall over $j$ successive $\ell$ pieces requires each piece to miss a wall. Imposing a prescribed full signature on the entire bridge costs at most $1/\kappa$. Thus any specified $j\ell$-cell segment in a uniform record class fails to span its full interval with probability at most $1024^{-j}$. For $r=0$ coverage is automatic.

All ordered two-by-two minors of $A_r$ are nonnegative. A nonzero crossed product requires the adjacent principal square, whose determinant is positive. Cauchy–Binet preserves this property in powers. Hence the largest cross ratio is the corner ratio $R_r$ by monotonicity of row ratios and reflection symmetry. Put

```math
 K_{ab}=\frac{M_r(\ell)_{ab}}{\eta_r^\ell v_a^{(r)}v_b^{(r)}} .
```

The weighted row and column averages with weights $(v_i^{(r)})^2$ equal one. Comparing a row ratio across columns and averaging against a column shows that within a row the largest value is at most $R_r$ times the smallest. Thus $1/R_r\le K_{ab}\le R_r$, and $|K_{ab}-1|\le2/63<1/16$. Centered kernels multiply under weighted convolution because their means vanish. At lengths at least $j\ell$ the error is at most $16^{-j}$, since any remainder acts by weighted averaging.

## Erasing the ends of a record

Take any state supported in $G_N$ with a central observable and at least $2j\ell$ unused cells on either side, $j\ge1$. Retain the words whose very first and very last $j\ell$ cells each span the entire visited interval. As the record classes have disjoint word supports the lost probability is at most $2\cdot1024^{-j}$ even in a coherent superposition. Projecting and normalizing changes trace distance by at most its square root, by projection on a purification.

Trace those two fringes. The left one determines the global signature and range. The right one, now known to span exactly that range, determines the final height. Different surviving records therefore have no cross terms. Inside a fixed record, once the fringes are fixed, every intervening path staying inside that interval with the required endpoints is legal and equally weighted in amplitude. Between the fringes and the center there remain two buffers of at least $j\ell$. Tracing them gives the central sum of $|D_{ab}\rangle\langle D_{ab}|$ with coefficients proportional to the two buffer counts. Replacing the counts by their leading sine terms gives $\sigma^r$. Each count changes by relative error at most $16^{-j}$ against its leading term. The two-outcome normalization bound in Forecast gives trace distance at most $16^{-j}$ after this replacement.

Consequently a Hermitian observable $F$ of norm at most $B$ whose expectation vanishes in **all** target widths has compression to $G_N$ of norm at most $`4B\,16^{-j}`$. Indeed its expectation changes by at most twice its norm times the sum of the two distance errors. At $j=0$ use the trivial bound $B$. This argument alone suffices at zero error. The following controls how much is lost at nonzero error.

## A gap for overlapping record tests

Group $m=2\ell$ cells into a tile. On three tiles $A,B,C$ compare the projections onto $G_{AB}$ and $G_{BC}$, tensored with the missing identity. Their intersection is $G_{ABC}$ since each local test fits in some pair. We bound the singular values of the overlap outside this intersection by $3/32$.

Use rows consisting of a normalized $AB$ record and a literal $C$, columns of a literal $A$ and a normalized $BC$ record. Entries count common words divided by the separate square roots of class sizes. Both labels determine a global record, because appending or prepending a fixed word preserves equality of records. Thus the overlap splits into blocks including possibly illegal global ranges.

Delete words on which the **same first half of B** fails to span either the $AB$ or the $BC$ interval. The loss in operator norm is at most $1/32$ for the first deletion. On the row isometry the lost columns of the word expansion have disjoint supports between rows and squared norm at most $1/1024$ per row. Compose with the column isometry. The second deletion costs at most $1/32$ by the column argument, even with the first restriction imposed. Surviving words have identical visited intervals on both sides, so none are globally illegal.

Fix a legal global record $(\xi,j)$ of range $r$. A surviving row has $AB$ signature $\xi$ and a literal $C$ starting at a height $b$ fixed by $j$ and the steps in $C$. A surviving column has a literal $A$ and $BC$ signature $\beta$ of length $r$, with final height $j$. The first half of $B$ realizes all of $\beta$. Its start is fixed by $\beta$, and must agree with the end of $A$. Appending that signature to $A$ must produce $\xi$. These are column conditions. The path $C$ from $b$ to $j$ must stay in the interval, a row condition. Conversely they suffice. After the first half of $B$, only the ending height $b$ of its second half is prescribed. The surviving count is

```math
 \sum_z N_\beta(\ell,z) M_r(\ell)_{zb}
```

where $N_\beta$ counts first halves ending at $z$ with signature $\beta$. Replace $M_{zb}$ by $M_{z0}M_{0b}/M_{00}$ for $M=M_r(\ell)$. This is at most the true entry and at least $1/R_r$ times it. Thus the relative error against the actual count is at most $1-1/R_r\le 2/65<1/32$. The replacement has rank at most one per legal block even after the separate row and column normalizations. Entrywise domination by $1/32$ times the original nonnegative overlap bounds operator error by $1/32$ by taking absolute values of test vectors. Each legal block has an exact common uniform vector. Hence all further singular values are at most $3/32$, with the illegal blocks already bounded by $2/32$. See the independent [integer overlap checks](weighted.py). This estimate relies on sufficient overlap. It need not hold for small tiles.

Adding the two adjacent failure projections gives a gap at least $1-3/32$ off their common kernel. This follows on the principal two-dimensional planes by diagonalizing the sum of the two rank-one projectors. Squaring and summing as in Forecast yields a gap at least $13/16$ for the adjacent failure sum on any $p\ge2$ tiles. Let $e$ be the failure probability on $G_{2m}$. The failure probability on $G_{pm}$ is at most $(p-1)e/(13/16)$. At the fixed finite length $2m$ let $\Delta>0$ be the smallest positive eigenvalue of the sum of all translated elementary rejection projections. Then $e\le2m\epsilon/\Delta$. Existence uses only finite dimension and the stated kernel. No small value of its reciprocal is assumed.

## A common choice of weights for every observation

For $0\le r\le S$ take the rank-one projector $Z_r$ onto the following normalized four-word sum

$$
 \tfrac12\left(|u^r hhhh\rangle-|d u^{r+1} hh\rangle
             -|u^{r+1}d hh\rangle+|d u^{r+2}d\rangle\right).
$$

All four terms end at displacement $r$. For a legal base path starting at $a$ on width $s$, the second term tests $a>0$, the third tests $`a+r<s`$, and the last tests both. Inclusion and exclusion leave exactly $a=0,s=r$. If the base is illegal all four are illegal. Thus $`\sigma^s(Z_r)=c_r\,\mathbf 1_{s=r}`$ where $c_r=(v_0^{(r)})^2/(4\eta_r^{r+4})$. This is a mathematical selector. It need not be implemented in the simple reader.

For any effect $O$ on $n$ cells put $F=O-\sum_r \sigma^r(O) Z_r/c_r$, embedding all terms at the same starting position using identities. Its norm is bounded by $B=1+\sum_r 1/c_r$. All target expectations vanish. Use $q=\max(2,\lceil\max(n,S+4)/m\rceil)$ and $a_r=\rho(Z_r)/c_r\ge0$. Apply the nested projection sum from Forecast with the just-proved compression estimate to obtain

$$
 \left|\rho(O)-\sum_r a_r\sigma^r(O)\right|
 \le 8B(16/15)^2\sqrt{(q+1)e/(13/16)}=:E_n .
$$

Using the identity effect shows $|1-\sum_r a_r|\le E_n$. Normalizing the same weights for every length at most doubles the error. If all are zero then $E_n\ge1$ and any one set of weights works. This proves the claim, with uniqueness of the exact mixture from the selectors.

Finally the mass below width $S$ is at most
$(p_h-1/\eta_S+2E_1)/(1/\eta_{S-1}-1/\eta_S)$ when the weights are normalized as above. Add that mass to $2E_n$ for a bound against the single full-width target. At zero error the hold rate can choose it without ever measuring $Z_r$. At finite precision a short list of small rejection rates does not by itself provide a practical numerical certificate.

The work is a paper proof plus small checks. The formal file covers selected identities. Neither the full graph classification nor the full gap argument is machine formalized.

# Are we still talking about the same part tomorrow?

[Guide](README.md) · [Translation across labs](Sharing.md) · [Simulated transfers](compare_days.py) · [Results](compare_days.txt)

The clock readings can be perfect in both labs even if the first lab's protected part becomes the second lab's active part. Here is a test that needs a path between the labs. No prior alignment of their qubit axes is required.

## A square that has to close

At each end of a link, establish an ideal four-level pair as in the [clock theorem](Clocks.md). Average the identity and its three derived involutions. Call the resulting real linear maps $E$ at departure and $F$ at arrival. Both are orthogonal projections of rank four in the trace pairing. They retain the protected partner and average out everything else. Let $T$ transport a record in the calibrated sector between the two ends. Assume a stable positive trace-preserving linear map with independent uses. All preparations and returns stay in their respective sectors.

There are two routes. One averages first and then sends the record. The other sends first and averages upon arrival. A meaningful test of the same retained information asks whether

$$
TE=FT
$$

and whether the link actually carries that information. An invertible $T$ with this equality carries both the retained space and the discarded space exactly to their counterparts. If only the retained part matters, injectivity there and the equal ranks already suffice for its image to fill the other retained space. These statements concern subspaces. Reversible preservation of probabilities and of the product needs more, as explained below.

## A single sign for a reversible link

Assume the transport preserves the trace pairing, is positive with positive inverse, and preserves normalization. Such transport is a unitary or antiunitary change of chart by the same pure-state argument as in the clock proof. Equivalently the isometry can be tested with a full pair table. A positive trace-preserving trace isometry here maps pure states to pure states and is unital since it preserves the trace functional. Its orthogonal inverse is positive by self-duality of the full cone.

Draw one departure label from the [68-preparation ensemble](Sharing.md). Use it twice independently. Send one copy by each route and compare at arrival. Each average is realized by choosing a random word independently. Let $s$ be the expected sign, with no selection by outcome. In the ordinary, unnormalized Frobenius norm of a real superoperator,

```math
\boxed{\quad 2/5-s=\|TET^{-1}-F\|_{\rm F}^2/40 .\quad}
```

Indeed for two real linear maps $L,M$ the second moment contracts to

```math
\mathbb E_P \langle LP,MP\rangle
=\frac{\langle L(I),M(I)\rangle+\mathrm{tr}(L^*M)}{20}.
```

Here the adjoint uses the Hilbert–Schmidt pairing. Substituting $TE,FT$ gives $(4+\mathrm{tr}(TET^{-1}F))/20$ by unitality and cyclicity. Both projections have squared Frobenius norm four. Expanding the square proves the formula. Their ranges contain the identity, so $1/4\le s\le2/5$. The corresponding plus probabilities are $5/8$ and $7/10$.

| Situation | Local clock tests | Cross-link mean sign |
|---|---|---:|
| Same division carried unchanged | Ideal at both ends | $2/5$ |
| Active and protected parts exchanged, link unchanged | Ideal at both ends | $1/4$ |
| Parts exchanged and the link carries the same swap | Ideal at both ends | $2/5$ |

For the middle row the two ranges share just the scalar direction and their traceless parts are orthogonal. The last row explains the scope of the result. It identifies a relation to a physical carrier. A common relabeling of both instruments and their transfer remains invisible.

**Finite and changing data.** For $n$ independent signs and a lower confidence limit $s_0=\hat s-\sqrt{2\log(1/\alpha)/n}$, Hoeffding's one-sided inequality gives coverage at least $1-\alpha$ for the average mean. Under either of the first two simple hypotheses, 1,066 independent trials give a midpoint classification bound below 5% per hypothesis. This calculation excludes systematic error. If the lower limit exceeds $2/5$, report a tension with the model.

The identity holds conditionally if the clocks and link change between trials while remaining fixed for both routes within each trial, independently of the random label and word choices. At confidence $1-\alpha$ the mean **squared** discrepancy is then at most $40(2/5-s_0)$ for independent contexts, provided the assumed model holds. The fraction with Frobenius discrepancy at least $h>0$ is bounded by this number divided by $h^2$ by Markov's inequality. Correlated errors across trials need their own sampling model. The same-label copies and the common link law are essential.

For a chain of calibrated isometric links let $s_j$ be the true cross-link score per leg. Transport all projection differences to the final lab. Frobenius norm is unchanged by orthogonal transport, so the triangle inequality gives

$$
\sqrt{2/5-s_{\rm end}}\ \le\ \sum_j\sqrt{2/5-s_j}.
$$

Tiny local errors can still accumulate. Rotating the active and protected parts continuously by $`\exp(it\,\mathrm{SWAP})`$ from $0$ to $\pi/2$ with identity links gives vanishing one-step losses as the number of legs grows. The endpoint loss stays $3/20$. A long baseline test can therefore contradict an extrapolation from apparently stable short transfers.

## When transport can lose information

For a general positive trace-preserving link, estimate three comparisons on independent copies with the same departure label. Compare twice via the first route, twice via the second, and once via each. With $L=TE$, $M=FT$, subtract twice the cross mean from the sum of the two same-route means. This yields

```math
J_T=\mathbb E_P\|(L-M)P\|_{\rm HS}^2
=\frac{\|(L-M)I\|_{\rm HS}^2+\|L-M\|_{\rm F}^2}{20}.
```

Zero is equivalent to equality on the entire sector. **Zero alone is inadequate.** Sending every input to the maximally mixed state gives zero for every choice of parts. The observer has then lost the very distinctions whose agreement was being tested.

On a basis $b_i$ of the retained space compare both the inputs and their transported outputs. Let the respective Gram matrices be $H$ and $Y$. A certified $Y\succeq g^2H$, $g>0$, bounds the smallest retained stretch from below. For every retained $x$, the worst fractional leakage then satisfies

```math
\|(1-F)Tx\|_{\rm HS}\le \frac{\sqrt{20J_T}}{g}\|Tx\|_{\rm HS}.
```

This follows from $`\|L-M\|_{\rm op}\le\|L-M\|_{\rm F}`$ and $Ex=x$. With finite tables one needs a positive lower bound after all estimation errors. This is a retention test, with no guarantee that nonisometric transport is physically reversible. Full matching of comparisons and products can be challenged by the [translation tests](Sharing.md).

**A solvable drift model.** In the interactive example the second division changes by a partial swap of angle $t$ relative to the transported first. Transport also replaces a record by $I/4$ with probability $1-p$. The overlap of the two traceless partner bases is $\cos^2(t)I_3$. Indeed expand $`\exp(it\,\mathrm{SWAP})=\cos(t)I+i\sin(t)\mathrm{SWAP}`$. The swapped traceless basis is perpendicular to the original one. The cross term pairs to zero because $\mathrm{Tr}[(A\otimes B)\mathrm{SWAP}]=\mathrm{Tr}(AB)$ and the trace of a commutator is zero. Thus the sum of squared overlaps is $3\cos^4 t$. The two same-route means are $1/4+3p^2/20$ and the cross mean is $1/4+3p^2\cos^4(t)/20$. The squared mismatch is $3p^2(1-\cos^4 t)/10$. For $p=0$ the score alone loses all power.

Both protocols require independent word choices. With equal labs, identical pure inputs and the same random Pauli draw on both routes, the comparison always returns plus. Its mean is one, outside the claimed interval. The independent-draw condition therefore needs a direct control.

Both protocols require repeatable transport and comparison of independent copies. A common change hidden in the link and the instruments cannot be separated by these data. The calculation makes a claim about what can be shared under explicit resources. It does not explain the origin of the resources.

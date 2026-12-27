[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Flag.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# What is the receipt worth?

Daniel John Murray · R306 · 27 December 2026 UTC

[Guide](README.md) · [Integer checks](../../../papers/relay-2026-12-28/Inside-R306/flag.py) · [Results](../../../papers/relay-2026-12-28/Inside-R306/flag.txt)

In R305 the source sometimes learned when the reader would count. Both parties knew whether that message arrived. Here **only the source knows if it arrived**. The reader knows its own scheduled time and the count result. Every trial must be decoded.

The optimal timing distribution can strictly outperform the best fixed time precisely below a critical reveal probability. In the ideal eight-packet game the change is

| Reader knows whether the source received the time | Critical reveal probability |
|---|---:|
| Yes, R305 | 0.64285 to 0.64287 |
| No, this calculation | **0.62940 to 0.62943** |

At a reveal probability of 0.635, for example, that single receipt bit changes whether a private schedule has any advantage. The receipt tells the reader which recovery to use. Its value depends on the dynamics and the permitted controls.

## 1 · The game

Use the eight-tick, eight-site body of R305, with 70 orthogonal starts and arbitrary coherent inputs on their span. Count one packet $t$ among the first eight. Keep its answer and all other light coherently available except for the measured coherence. Grant the remaining body after the count, equivalently take the limiting light experiment. Recovery targets the entire input, including entanglement with an inaccessible reference. The score is the probability of passing the projection onto its original purification.

The reader chooses a distribution on $t$. Independently, with probability $\eta$ the source learns $t$ before committing its input. Otherwise it learns nothing. Write $X$ for the input density on unexposed trials and $Y_t$ on exposed trials. The reader has no other evidence of receipt. The allowed post-count channels can depend on time and count. The score averages over the timing and exposure choices **before** taking the worst preparation. No information about the timing distribution is concealed.

Let $E_t$ be the input effect for occupation and put $A_{t1}=\sqrt{E_t}$ and $A_{t0}=\sqrt{I-E_t}$. Undoing the branch isometry on its range leaves these positive operators. For channels $R$ with Kraus operators $R_{bk}$ after answer $b$, the entanglement fidelity and its two-input optimum are

$$
 F_t(X,R)=\sum_{b,k}|\mathrm{Tr}(R_{bk} A_{tb} X)|^2,\qquad
 g_t(X,Y)=\max_R [(1-\eta)F_t(X,R)+\eta F_t(Y,R)].
$$

The game value is exactly

$$
 W_\eta=\min_{X,Y_1,\ldots,Y_8}\ \max_t g_t(X,Y_t).
$$

Indeed use channels weighted by the probabilities of their times as reader variables. Their Choi matrices are positive with output partial traces equal to $p_t I$ for both answers at time $t$. These form a compact convex set. The payoff is affine in them and convex continuous in the input densities. Finite-dimensional convex minimax interchanges the players. For given inputs the best reader may then choose a single time. Randomizing preparations cannot lower this minimum by convexity.

Write $f_t(X)=\max_R F_t(X,R)$ and $v_t=\min_X f_t(X)$. For a given $X$ the branch optimum is $`\|A_{tb}X\|_1^2`$. The norm of the vector of Kraus traces is the maximum absolute trace against a unit linear combination of the Kraus operators. Such a combination is a contraction. A unitary from the polar decomposition attains the trace norm. The fixed-time value, for effect endpoints $l,h$, is

$$
 v_t=\frac{1+\sqrt{lh}+\sqrt{(1-l)(1-h)}}2 .
$$

Taking both channels to be identity scores the squared norm of a convex combination of $(\sqrt e,\sqrt{1-e})$ for eigenvalues $e$. The closest point is the midpoint of the two outermost vectors. The equal mixture of their eigenstates attains this upper bound against every channel by the trace-norm formula. Time eight is best, with $`0.9174048<v_8<0.9174049`$.

## 2 · The full set of preparations holding time eight to its minimum

Let $V$ have as columns the normalized eigenvectors at the two simple ends of $E_8$. For $0<\eta<1$ define

```math
 X(z)=\tfrac12 V
 \begin{pmatrix}1&z\\\bar z&1\end{pmatrix} V^\dagger .
```

Then $g_8(X,Y_8)=v_8$ **if and only if**

$$
 X=X(z),\qquad Y_8=X(-(1-\eta)z/\eta),\qquad
 |z|\le\min(1,\eta/(1-\eta)).
$$

For necessity, the identity channels already guarantee $v_8$ separately on each preparation. Equality requires balanced endpoint diagonals, since all intervening directions project strictly farther onto the bisector. Positivity then excludes support off that plane. By convexity the weighted mean density must also minimize $f_8$. Its unique minimizer is $X(0)$. Indeed equality of $`\|A X\|_1`$ and $\mathrm{Tr}(A X)$ for positive $A,X$ requires $A X$ positive, hence commuting factors. Distinct endpoint eigenvalues force zero off-diagonal entry.

For sufficiency, write one branch factor in this plane as $\mathrm{diag}(a,b)$. For one Kraus operator $R$ compressed to the plane,

$$
 2\mathrm{Tr}(R A X(z))=
 aR_{11}+bR_{22}+azR_{21}+b\bar z R_{12}.
$$

Averaging the squared modulus cancels cross terms between the diagonal and off-diagonal groups. Since $|z|\le1$, Cauchy bounds the result by

$$
 (a+b)[a(|R_{11}|^2+|R_{21}|^2)+b(|R_{22}|^2+|R_{12}|^2)].
$$

Sum over Kraus operators. The squared column norms sum to at most one. Restoring the factor $1/4$ and adding both answers gives $v_8$. Thus the source can hide opposite coherences in the two preparations even though their mean has none.

## 3 · The exact switch reduces to a single challenger

For $\eta\ge0.61$, times one through six can each be held below $v_8$ for **every** common $X$. Their fixed values are below $0.863$, so choosing separate fixed minimizers on exposed trials gives at most $1-\eta+0.863\eta$. The disk in section 2 is now full. Consequently, for $0.61\le\eta<1$,

$$
 W_\eta>v_8\quad\Longleftrightarrow\quad
 \Phi(\eta)>v_8,\qquad
 \Phi(\eta)=\min_{|z|\le1,\ Y} g_7(X(z),Y).
$$

If the right side fails, choose that minimizing pair, the matching $Y_8$, and the first six fixed minimizers. Conversely equality of the game with $v_8$ requires just such a pair by compactness. This is a test for the switch, not a formula equating $\Phi$ to the value away from it.

Interchanging players once more gives

$$
 \Phi(\eta)=\max_R\left[
 (1-\eta)\min_{|z|\le1}F_7(X(z),R)+
 \eta\min_Y F_7(Y,R)\right].
$$

This is convex and nonincreasing. It ends at $`v_7<v_8`$, so it can cross $v_8$ only once. The full game is nonincreasing for every $\eta$, since for each fixed reader the source can always ignore newly available information. The lower witness below therefore covers smaller reveal probabilities too.

## 4 · How to check the bracket

The [replay](../../../papers/relay-2026-12-28/Inside-R306/flag.py) uses the integer effect routines from R305. Floating point proposes witnesses. The inequalities that certify them use integer products and rational bounds. All checks below use both answers at time seven.

**Lower bound.** Propose two Kraus operators per answer as products $T_{bk}=R_{bk}A_{7b}$. For each preparation class $i$ choose separate complex tangent coefficients $c_{ibk}$ and form

$$
 H_i=\sum_{b,k}(\bar c_{ibk} T_{bk}+c_{ibk}T_{bk}^\dagger),
 \qquad d_i=\sum_{b,k}|c_{ibk}|^2.
$$

The score at $Z$ is at least $\mathrm{Tr}(H_i Z)-d_i$ by the squared distance inequality. For the common preparation, the least linear term on the disk is $`\mathrm{Tr}(V^\dagger H_0 V)/2-|(V^\dagger H_0 V)_{12}|`$. For the exposed preparation use the least eigenvalue of $H_1$. The physical decoder is the same in both terms. At $\eta=0.62940$ the resulting bound exceeds **0.917406**.

**Upper bound.** At $\eta=0.62943$ exhibit $Z_0=X(z)$ and $Z_1=Y$. In each answer branch put $B_i=\sqrt{p_i} A_{7b} Z_i$ with $(p_0,p_1)=(1-\eta,\eta)$. A common left factor $B_i=L D_i$ gives the following bound valid for every decoder,

```math
 \sum_{k,i}|\mathrm{Tr}(R_k B_i)|^2
 \le\|L\|_F^2\lambda_{\max}
 \big[(\mathrm{Tr}\,D_i^\dagger D_j)_{i,j=0,1}\big].
```

Indeed the two traces are Hilbert–Schmidt inner products against a pair of matrices with this Gram spectrum. Apply the Gram bound to each $R_k L$ and sum by channel completeness. Crucially the **same** $R_k$ must serve both inputs. Adding the branch bounds gives less than **0.9174043**. This proves strict separation from the public-receipt threshold.

## 5 · Error margins and limits

* The R305 effect error is below $4\cdot10^{-20}$ in operator norm. The packet-eight eigensystem has Gram and reconstruction residuals below $10^{-12}$ in Frobenius norm. Polar normalization moves the frame by at most $10^{-12}$ in operator norm, giving spectral error below $5\cdot10^{-12}$. The two endpoint gaps exceed $0.004$. Expanding each endpoint vector in the true eigenbasis bounds the perpendicular component by $5\cdot10^{-12}/0.004$. After phase alignment the two-column error is below $3\cdot10^{-9}$. This phase convention is immaterial to the disk. Substituting the rounded frame changes each disk state by less than $6.1\cdot10^{-9}$ in trace norm.
* Each proposed stacked $T$ or square upper factor $C$ approximating $A_{7b}$ has Gram error below $1.1\cdot10^{-13}$ against the true effect. The effect floors exceed $0.0059$. Replacing the positive polar factor by the exact square root moves either stack by less than $10^{-12}$ in operator norm. To see this evaluate the difference of the two squares on an extreme eigenvector of the difference of the positive roots, then divide by the sum of their least eigenvalues. The tall stack now gives an actual channel. A left unitary in the square case can be absorbed into the arbitrary decoder.
* The lower coefficients satisfy $d_i<2$, so the linear operators have norm below 5 by Cauchy and the stack bounds. The lower calculation subtracts $5\cdot10^{-8}$ to cover the frame and channel replacements. Lower eigenvalue tests subtract a candidate floor and check a Cholesky reconstruction with residual below $10^{-11}$, charged explicitly. Scalar radicals are enclosed by integer square roots.
* The exposed upper density is normalized as $J J^\dagger/\mathrm{Tr}(J J^\dagger)$ and the common two-dimensional density is checked directly. Before frame and channel corrections each product factorization has Frobenius residual below $10^{-11}$ using rounded square-root weights with squared error in the weights below $10^{-14}$. The residual costs at most $\sqrt{70}$ times its Frobenius norm in trace norm. Including corrections, each $B_i$ changes by less than $7\cdot10^{-9}$ in trace norm. The Kraus trace-vector bound of section 1 then changes the combined four-part vector by less than $1.4\cdot10^{-8}$. Its true norm is at most one. The upper calculation adds $6\cdot10^{-8}$ for the squared score.
* The search uses a 35-dimensional sector and an extension to its complement for speed. Certificates act on all 70 dimensions. Neither a convergence assumption nor exact sector identification enters the bounds.

The exact switch refers to the ideal game. R305 bounds the loss of a 521-packet realization by $4\cdot10^{-12}$ in strategy value. That alone does not transfer a statement of exact equality at the switch. No physical mechanism for the independent timing and reveal choices is assumed to follow from this calculation.

# From six imperfect returns to a transferable qubit

**R520 · Written result in the four-level sector** · [Single clock](Return.md) · [Channel bound](Kraus.md) · [Calculator](bounds.py) · [Output](bounds.txt)

## 1. The six readings

Use R519's calibrated complex four-level model, with the full positive cone and a single repeatable positive trace-preserving action per clock $A,B$. Composition applies the rightmost step first. With $`r(M)=\mathrm{tr}_{\rm super}(M)/16=(5s(M)-1)/4`$, take upper bounds

```math
\begin{aligned}
1-s(A^3),\ 1-s(B^3),\ 1-s((AB)^2)&\le\delta,\\
|r(A)-1/4|,\ |r(B)-1/4|&\le u,\qquad r(AB)\le v .
\end{aligned}
```

The last score need not be positive for an arbitrary positive map. Use a nonnegative upper bound. All six quantities can be computed from calibrated transition tables. Alternatively each $s$ is a mean comparison sign with the same preparation sampled from the R519 second-moment ensemble. This result permits nonzero errors on **all** six readings.

The conclusion when the checks pass is the existence of an exact nearby pair that acts on one common qubit and leaves its partner unchanged. The actual maps may have **no exactly fixed qubit**. We bound the distance of the averaged operation from the projection keeping the ideal partner, so two proposed partners can differ by at most the sum of their certified projection errors. No tensor division is supplied as an input.

## 2. Round the individual clocks

Use either row below. Every distance on channels in the second row uses the diamond norm without a factor of one half. Define $g_l(k)=\sum_{j=0}^{l-1}(1+k)^j$. Require the window in the indicated single-clock result.

| Choice | Error of each step after individual rounding | Error in one $r$ | Error in $r(AB)$ | Bound $z$ on $`\|(A_0 B_0)^2-I\|_{\rm F}`$ |
|---|---|---|---|---|
| [Positive maps](Return.md) | $\rho=\rho_4(\delta)$ in Frobenius | $\rho/4$ | $g_2(k)\rho/4$ | $\sqrt{40\delta}+g_4(k)\rho$ |
| [Quantum channels](Kraus.md) | $`B_*=B(\delta)`$ in diamond | $`B_*/2`$ | $`B_*`$ | $`\sqrt{40\delta}+8\sqrt2 B_*`$ |

Here $A_0,B_0$ are the exact cube-return conjugations. In either row require $u$ plus the single-score error to be strictly below $3/16$. The possible lifted multiplicities of cube roots in dimension four are $(4,0,0),(3,1,0),(2,2,0),(2,1,1)$ up to permutation. Their $r$ are $1,7/16,1/4,1/16$. Thus both rounded clocks are balanced, with multiplicities $(2,2,0)$.

For the first row telescope an $l$-step word, bounding each original induced norm by $1+k$ and rounded norms by one. Taking a normalized supertrace costs at most one quarter of a Frobenius error. For the second row the diamond error of a word is at most $`l B_*`$. A difference of channels has a traceless Hermitian normalized Choi difference with trace norm at most the diamond error. Its Hilbert–Schmidt norm is at most that error divided by $\sqrt2$ by separating positive and negative parts. Reshuffling and undoing trace normalization costs a factor four. In either row a true return deficit at most $\delta$ puts the actual four-step word within $\sqrt{40\delta}$ of identity in Frobenius norm by Section 2 of the single-clock proof.

## 3. Fit one common partner

Require $z^2<32$ and $v$ plus the product-score error to be strictly below $1-z^2/32$. Put

```math
W_*=1-\sqrt{1-z^2/32},\qquad
\theta_0=\arccos(1/3),\qquad
c_*=\frac{2\sqrt{W_*}}{\cos((\pi-\theta_0)/4)} .
```

We give the argument to avoid taking a further square root of a first-order score error. In the balanced lifts write $U=(I+i\sqrt3 P)/2$, $V=(I+i\sqrt3 Q)/2$ with Hermitian involutions having two signs each. The singular value decomposition of overlaps of the two positive eigenspaces splits the four levels into two planes. In a plane write $P=Z$ and $Q=\cos\theta_j Z+\sin\theta_j X$ with Pauli matrices $Z,X$ and $0\le\theta_j\le\pi$. Indeed each principal pair of plus eigenvectors spans its own plane, their angle being $\theta_j/2$. A coincident pair can be completed with a spare common negative vector.

Put $t_j=(1-3\cos\theta_j)/4$, $m=(t_1+t_2)/2$ and $W=t_1^2+t_2^2$. On each plane $UV$ has determinant one and half trace $t_j$. Its square has half trace $2t_j^2-1$. Hence

$$
r(A_0 B_0)=m^2,\quad r((A_0 B_0)^2)=(W-1)^2\ge1-z^2/32.
$$

The last inequality follows by expanding the squared Frobenius distance of an orthogonal map from identity. Since $-1/2\le t_j\le1$, we have $2t_j^2\le1+t_j$ and $W-1\le m$. Our strict check yields $m^2<(W-1)^2$, forcing $W<1$. Thus $`W\le W_*`$. This uses the **norm of the four-step error** before conversion to an overlap, retaining the square-root rate in the original deficit.

In each plane rotate both axes toward their target angle, preserving the midpoint and changing each direction by $|\theta_j-\theta_0|/2$. The two lifted errors in operator norm are $\sqrt3\sin(|\theta_j-\theta_0|/4)$. From the cosine difference formula and $\sin((\theta_j+\theta_0)/2)\ge1/\sqrt3$,

$$
\sqrt3\sin(|\theta_j-\theta_0|/2)\le 2|t_j|.
$$

Dividing by twice the cosine of the quarter difference bounds the lift errors by $`c_*/2`$. Hence the change of each conjugation is at most $`c_*`$ in either induced Hilbert–Schmidt or diamond norm by telescoping the left and right factors. An independent basis change in each plane aligns the two corrected axes. Both corrected maps now act identically on the two planes. The plane label is the unchanged qubit partner.

## 4. What reaches the next laboratory?

Let $C=AB$ and implement the random average

$$
\widetilde E=(I+C+A C A^2 + A^2 C A)/4 .
$$

Use the actual steps in these words. Their lengths are $0,2,5,5$. The corrected lifts on a plane have product of trace zero. Its three conjugates by the first lift give orthogonal Pauli axes. Indeed the product is proportional to $`i\,n\cdot\sigma`$ with the absolute projection of $n$ on the first clock axis equal to $1/\sqrt3$ by direct multiplication at $\cos\theta_0=1/3$. A turn by $120^\circ$ then sends it to an orthogonal direction. The corrected average $E$ is the orthogonal projection retaining only the partner, by Pauli averaging.

By telescoping the words again, the error $`\|\widetilde E-E\|`$ is at most

```math
\frac{g_2(k)+2g_5(k)}4(\rho+c_*)\quad\text{in induced Hilbert–Schmidt norm,}
\qquad
3(B_*+c_*)\quad\text{in diamond norm for channels.}
```

A bound above the diameter in the relevant class is vacuous. A diamond bound implies the same Hermitian trace-norm bound, and at most $\sqrt2$ times that bound in induced Hilbert–Schmidt norm on four levels. For the latter use $`\|x\|_1\le2\|x\|_2`$ and tracelessness of the output difference.

Now let the two ends have induced Hilbert–Schmidt errors $a,b$ on their averages, and let the same link $T$ with induced norm at most $L$ connect them. Suppose the measured two-route mean squared discrepancy is $J$ for the actual averages. By the second moment calculation in [the transport study](Blind.md), $`\|\widetilde L\|_{\rm op}\le\sqrt{20J}`$ for $\widetilde L=T\widetilde E-\widetilde F T$. For an ideal retained input $Ex=x$ with $`\|Tx\|\ge g\|x\|`$, $g>0$,

```math
\boxed{\|(I-F)Tx\|\le
\left(b+\frac{\sqrt{20J}+La}{g}\right)\|Tx\| .}
```

The difference of the two route defects is bounded by $`La\|x\|+b\|Tx\|`$. This establishes the formula and explains the placement of $b$ outside the division. The [formal proof](Routes.lean) takes the pointwise estimates as hypotheses. A conservative $L=2$ is available by Hermitian trace-norm contraction. Lower stretch on the retained inputs still has to be tested. Erasure passes a route agreement test without it.

## 5. A scale check

Using $u=v=0$ as central inputs and allowing the same upper deficit on the three returns gives the following conservative bounds. They show the size of different guarantees. The norms in the two columns differ.

| Deficit | Average error, positive model, induced Hilbert–Schmidt | Average error, channel model, diamond |
|---:|---:|---:|
| $10^{-8}$ | 0.02867 | 0.00186 |
| $10^{-6}$ | 0.28938 | 0.01858 |
| $10^{-5}$ | 0.93740 | 0.05875 |
| $10^{-3}$ | Outside the window | 0.58813 |

The averaging error here refers to a bound on the random-word operation itself. It is not a statistical standard error. Use actual intervals for $u,v$ and every return. If all trials of a return give plus, the probability of that event with mean sign at most $1-\delta$ is at most $(1-\delta/2)^n$ over $n$ independent trials. At $\delta=10^{-6}$ even this favorable one-setting scenario takes nearly six million trials to reduce that probability to 5%. Simultaneous confidence across settings costs more.

The [simulation](roundtrip.py) checks the individual rounding construction, the absence of complete positivity in some examples, and the pair bounds against injected target pairs. [The drift tests](Blind.md) use different hypotheses, allowing an unobserved setting to change between trials. One may combine them with a uniform calibration guarantee on each relevant setting. A pooled average alone does not supply that guarantee.

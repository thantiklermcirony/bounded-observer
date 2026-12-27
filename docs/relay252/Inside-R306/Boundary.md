[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Boundary.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# One inaccessible site can change the best strategy

Daniel John Murray · R306 · 27 December 2026 UTC · [Guide](README.md) · [Body](Model.md) · [Sector result](Charge.md) · [Integer checks](../../../papers/relay-2026-12-28/Inside-R306/boundary.py) · [Replay](../../../papers/relay-2026-12-28/Inside-R306/boundary.txt)

Give setting $t$ charge $t-1$. The pointer and $n$ balancing sites together carry $m+6$ units. Thus $M_t=m+7-t$ sites are occupied at setting $t$. Assume $1\le m\le n-6$. Let $h$ be the number of sites **outside** the source's access. The source chooses the other $n-h$. Both parties can infer the count in this fragment by charge conservation. No separate timing message is supplied.

For fourteen sites and one outside access there is a sharp answer in the ideal collection limit. Optimizing over all draws on packets one through eight and all allowed preparations of the sites,

* at $m=1,2,3,4$, always counting packet eight is optimal,
* at $m=5,6,7,8$, a draw between packets seven and eight already strictly beats every fixed choice.

At $m=5$ the positive margin is unusually small. At $m=8$ an [independent calculation](Joint.md) gives the full optimum between **92.45% and 92.50%**, even with only 521 packets collected.

## 1 · A test that uses overlap rather than a guess

Write $H_t(j)$ for the hypergeometric probabilities in [Charge](Charge.md). Put $v_t=\min_X f_t(X)$, and let $X_8$ be the unique worst density for packet eight from [Model](Model.md). The probability under time seven of a count also possible at time eight is

$$
 \alpha=\sum_{j:H_8(j)>0} H_7(j)
        =1-\frac{\binom{n-m}{h}}{\binom nh}.
$$

Indeed the supports are integer intervals. Only a count of all $m$ can exclude time eight on time-seven trials. This requires no occupied site among the $h$ hidden ones. In particular $\alpha=m/n$ for one hidden site.

For a small fraction $s$ of draws moved from time eight to time seven, the right derivative of $W$ at zero is

$$
 D=\alpha f_7(X_8)+(1-\alpha)v_7-v_8 .
$$

For each shared count the minimizing density at zero is $X_8$. Minimizers at positive $s$ converge to it by compactness and uniqueness. Bounding the difference quotient by evaluation at these minimizers and at $X_8$ proves the derivative. A count possible only at seven contributes its own minimum from the first draw. The function is concave as a sum of minima of affine functions. Thus a two-time improvement exists **if and only if**

$$
 \alpha>\alpha_c=\frac{v_8-v_7}{f_7(X_8)-v_7},\qquad
 0.35714221<\alpha_c<0.35714223 .
$$

In a separate public erasure test the complement $1-\alpha_c$ is the critical time-reveal probability. These tests agree on this derivative. Their observations and scores at general timing weights need not agree.

A useful control keeps only settings seven and eight. For $n=14,h=1$ compare $m=4$ and $m=11$, allowing the latter because the first six settings are removed. With equal prior weights, the best probability of guessing which of the two was used is $6/7$ in both examples. Yet varying the time helps only in the second. The cost of predicting a label and the cost of protecting a vulnerable input differ. Here the direction of the overlap matters.

## 2 · Ruling out every earlier time simultaneously

The result extends beyond two choices. Assume $n\ge14$. In each of the following ranges the threshold in §1 is **necessary and sufficient for an improvement even with all eight times available**.

* At most one site is hidden.
* At most one twentieth of the sites are hidden.
* $m\ge9$ with any number hidden.

To prove necessity suppose $\alpha\le\alpha_c$. The source uses $X_8$ for all counts in the support of time eight and the fixed-time minimizer $X_t$ for $j=M_t$ at each earlier time $t$. These assignments do not conflict. Use arbitrary densities elsewhere. At time seven this gives at most $v_8$ by §1. For $t\le6$, having count $M_t$ with probability $q_t$ gives an upper bound $1-q_t(1-v_t)$. In the first six positions use the respective upper bounds

$$
 (0.501,\ 0.512,\ 0.647,\ 0.752,\ 0.817,\ 0.86036).
$$

When $h/n\le1/20$, imagine adding $7-t$ occupied sites to the time-seven word. Each extra site has probability $h/n$ of lying in the hidden part. A union bound gives

$$
 q_t\ge1-\alpha-(7-t)h/n > 9/14-(7-t)/20.
$$

Each resulting score is below 0.9174048. Also $1-\alpha\le(1-h/n)^m$ by sampling without replacement. For $m\ge9$, $(19/20)^9<9/14$ forces this same thin-fragment range under the no-gain hypothesis.

For $h=1$ the remaining cases are $14\le n\le19$. Substitute $m\le\lfloor(5n-1)/14\rfloor$ and $q_t=1-(m+7-t)/n$. For the single tight case $n=17,t=6$, the alternate count $M_6-1=M_7$ uses $X_7$ and the stronger bound $f_6(X_7)<0.9981$. The [checker](../../../papers/relay-2026-12-28/Inside-R306/boundary.py) verifies all six rows at all six sizes. The same upper strategy works for arbitrary preparations by the subset-average bound in Charge. This proves necessity. Sufficiency uses just seven and eight. Outside the stated ranges the two-time criterion still holds and earlier challengers can require more analysis.

## 3 · The five-of-fourteen case at a finite deadline

The strict derivative at $5/14$ exceeds $7.6\cdot10^{-8}$. A limiting derivative alone need not give a finite-collection win. Here is a conservative quantitative bound.

Let $e=f_8(X)-v_8$, and let $P$ project onto the two extreme eigenvectors of the time-eight effect. We claim

```math
 \|X-X_8\|_1\le80\sqrt e .
```

Use the plane of unit probability-amplitude vectors in Model. Write $\phi$ for half the arc between the extremes, so $\cos^2\phi=v_8$, $\sin\phi>0.28$ and $\cos\phi>0.95$. Both outside spectral gaps exceed 0.004. The angle $\arcsin\sqrt x$ has derivative at least one. Each intermediate unit vector thus projects on the bisector at least $\cos(\phi-0.004)-\cos\phi>0.0011$ farther than an endpoint, by integrating sine over that interval. With $u=\mathrm{Tr}((I-P)X)$ the squared projection gives $e\ge0.002u$.

Let $d$ be the difference of endpoint diagonal weights and $z$ their off-diagonal entry. The transverse projection is $d\sin\phi+w$ up to orientation, where $|w|\le u\sin\phi$. In a branch whose two extreme amplitudes are $a,b$, allow a unitary rotation only on those two coordinates, setting its phase to align the two off-diagonal terms. The endpoint trace $r=aX_{11}+bX_{22}$ can be raised to $\sqrt{r^2+(a-b)^2|z|^2}$ by optimizing the rotation angle. The remaining diagonal trace is nonnegative. Squaring and adding the two branch improvements yields at least $`4\sin^2\phi\,|z|^2`$, the squared chord times $|z|^2$. Consequently

```math
 e\ge (d\sin\phi+w)^2+4\sin^2\phi\,|z|^2,\qquad
 \sqrt{d^2+4|z|^2}\le u+\sqrt e/\sin\phi.
```

The trace norm of $PXP-X_8$ is $\max(u,\sqrt{d^2+4|z|^2})$. Also $`\|X-PXP\|_1\le2\sqrt u`$ by writing $(I-P)X+PX(I-P)$ and splitting $X$ into two square roots. Since $u\le\sqrt u\le\sqrt{500e}$, the claimed factor 80 follows.

Each $f_t$ varies by at most twice trace distance in the **trace norm** convention, $`|f_t(X)-f_t(Y)|\le2\|X-Y\|_1`$. For a fixed recovery the vector of Kraus traces is linear and has norm at most one on densities. The Jordan decomposition therefore bounds the change of that vector by the trace norm. Square the norm and maximize over channels.

For one hidden site the only shared count has probabilities $\alpha=m/n$ at seven and $\beta=(n-m+1)/n$ at eight. On it, minimizing the loss using the preceding inequality costs at most the result of completing the square in $\sqrt e$. The total improvement is bounded below by

$$
 sD-\frac{6400s^2\alpha^2}{(1-s)\beta}.
$$

Take $m=5,n=14,s=3/10^{11}$. The [rational check](../../../papers/relay-2026-12-28/Inside-R306/boundary.txt) gives more than $1.2\cdot10^{-18}$ before collection loss. Using 11 silent-block tests in Model costs at most $2\binom{11}3(0.002)^8$. Thus 713 packets suffice for a strict gain above $10^{-18}$ over the **ideal** fixed-time ceiling. This is an existence proof with severe precision requirements. It gives no realistic detection claim. In the no-gain cases the equality is for ideal collection, with only a finite interval guaranteed at a finite deadline.

## 4 · Resolving the near coincidence

[boundary.py](../../../papers/relay-2026-12-28/Inside-R306/boundary.py) refines the R305 arithmetic. For each of the first six effects use two Rayleigh quotients on rounded extremal vectors with $10^{-14}$ allowance. For times seven and eight, ordered eigenvalue proposals in $[0,1]$ and frame and reconstruction Frobenius errors with squares below $10^{-27}$ are checked by integer products. Taking the unitary polar factor of the frame changes it by less than $3.17\cdot10^{-14}$ in operator norm. Including [effect error](Effect.md), the conjugate of the diagonal differs from the true effect by less than $2\cdot10^{-13}$. Each eigenvalue has the same bound. The proposed exterior gaps exceed 0.00401.

The residual of either proposed polar endpoint against the true matrix is at most $2\cdot10^{-13}$. Its component orthogonal to the matching true direction is at most this divided by 0.004, by expansion in the true eigenbasis. After phase alignment the vector distance is at most $\sqrt2$ times this plus the frame correction, below $7.1\cdot10^{-11}$. The two-column frame changes by less than $1.01\cdot10^{-10}$. For such an endpoint frame $V$ and another effect $E$, put $C=V^\dagger E V$. The compressed matrix changes by less than $2.1\cdot10^{-10}$, so the determinants of both $C$ and $I-C$ change by less than $8\cdot10^{-10}$ by the eigenvalue bounds. Since $X=VV^\dagger/2$,

$$
 f(X)=\frac{1+\sqrt{\det C}+\sqrt{\det(I-C)}}2
$$

by summing the two squared trace norms in Model. Integer square roots bracket the radicals. Substituting the rational endpoints into the monotone expressions gives the displayed threshold. In particular the complementary threshold differs strictly from $9/14$. The simple ratio was a close numerical coincidence.

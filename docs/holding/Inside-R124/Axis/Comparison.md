[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Axis/Comparison.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many marks does an old record need?

[Paired reader](README.md) · [Tests](../../../../papers/records-2026-12-25/Inside-R124/Axis/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R124/Axis/check.txt)

The paired reader changes the preparation. Here the original $N$ witness spins start independently in positive $X$, each with the same writing response. A reader receives the output and no access to the source. It uses a finite set of independently prepared orientation marks. There are two questions. Does the apparatus have a calibrated energy axis? Can it compare states without knowing any axis at all?

## 1. The blind spot is exact

For every witness string $z_i=\pm1$ in the $Z$ basis, the amplitude after writing is proportional to
$$
 \exp\left[-i\phi\left(4j+s\sum_i z_i,r\right)\right].
$$
The probability and the relative phases inside every fixed-excitation block are identical for both signs. Thus every spin effect conserving excitation is blind even for arbitrarily many witnesses. Conditional knowledge of $P$ does not help. Coherent access to the old gravitational clock is a different problem.

For later bounds use ideal product states of $N$ identical spins $|\chi_j\rangle=(|0\rangle-ij|1\rangle)/\sqrt2$. The actual state's weight outside this product is at most
$$
 q_N=N\left[(1.2\times10^{-6})^2+(0.43)^2s^2(N-1)\right]/2
$$
for $N\le32$. To see this, trace all but one spin in the $Z$ basis. The spectator sum $S$ of the other signs has mean zero and second moment $N-1$. For the plus source the phase is $D(4+sS,r)$, writing $D(k,r)=\phi(k-s,r)-\phi(k+s,r)$. For minus reflect the spectator signs. Differentiating twice under the root gives
$$
 |\partial_kD|\le P_0s\int_1^2 q(a)^2 da/(1.9)^{3/2}<0.43 .
$$
The radicands exceed 1.9, and $\int q^2=1/180180$. Use the single-spin band estimate, $(u+v)^2\le2u^2+2v^2$, and the union bound on the commuting individual projections. No independence assumption on the final outcomes is needed.

For any bad event whose probability on the ideal spin product is $e$, its actual probability is at most $(\sqrt e+\sqrt{q_N})^2$. Purify, resolve the vector into its ideal projection and the orthogonal residual, apply the square root of the effect and use the triangle inequality. The same proof covers ancillary systems when the ideal bound is uniform over their conditional state.

## 2. No axis supplied

Supply $d\ge1$ marks in the state $\chi_+$, with a common unknown rotation of all $M=N+d$ spins. The marks are a direction sample, not a free measurement of that direction. Both signs have equal prior probability. For ideal inputs the optimum average error guaranteed uniformly over the common rotation is
$$
 e_{\rm iso}=\frac{1}{2C},\qquad C=\binom{M}{d}.
$$
Project onto the fully symmetric subspace and say plus there. Plus always passes. Minus has $N$ identical spins orthogonal to the $d$ marks. Its permutation orbit consists of $C$ orthogonal words with equal multiplicities. The symmetric projection has squared norm $1/C$.

For optimality, average any test over common rotations. The average cannot worsen its worst orientation. The symmetric subspace is the unique spin $M/2$ irreducible representation. Indeed its top weight space has dimension one, and repeated collective lowering spans all normalized weight vectors there. A rotation-invariant effect has no cross terms to the orthogonal complement and is scalar $a$ on that subspace. Its plus probability for minus input is $a/C+(1-1/C)b$ with $0\le b\le1$. Minimizing the average error gives $a=1,b=0$. If minimizing the larger conditional error instead, $a=C/(C+1), b=0$ ties both errors at $1/(C+1)$.

The comparison does not prescribe an absolute $Y$ axis. It remains valid even if all spins jointly interact with a common environment through a Hamiltonian commuting with every permutation. That Hamiltonian commutes with all the controlled swaps below, including when the environment is quantum and entangled with the sender. The claim concerns the outcome probabilities. Differential phases acquired before the marks enter are not common rotations. In particular the reader cannot wait until an unknown independent clock has erased the relative alignment and then introduce fresh undrifted marks.

### Local implementation with the traveling token

Use the constant linear chain Hamiltonian of the [paired study](README.md) and fold its clock path into consecutive visits to the stationary spin sites. A visit is a distinct local token mode. A forward or backward step acts on neighboring sites or two modes of one site. The $N$ original witnesses lie in their symmetric subspace by preparation and by the writing law.

For $m=N+1,\ldots,M$ add the mark at site $m$ as follows.

1. Prepare the token's selector uniformly over $l=1,\ldots,m$ by one local transition at site $m$.
2. Walk left across the $m-1$ bonds in descending order. At bond $k,k+1$ swap the spins if $l\le k$. This inserts the last spin at position $l$. Return by $m-1$ idle steps.
3. On the hop from $m$ to $m+1$ undo the selector's preparation unitary. Increment a token counter modulo $d+1$ if the selector did not return to its input label. Swap the selector into a fresh local memory, leaving the token's selector blank.

These operations extend to unitaries. Selector dimension $M$, counter dimension $d+1$ and a saved selector per mark suffice, with unused levels fixed. All these labels are degenerate. A zero final counter means that every selector returned. The corresponding amplitude at step $m$ is the average over the $m$ insertion permutations. On the previous symmetric subspace this is exactly the full symmetrizer, since the insertions represent the cosets of permutations of the first $m-1$ spins. The desired outcome therefore uses one scalar counter test. Each gate preserves a common additive spin energy and even arbitrary permutation-invariant spin loads. Reverse travel uncomputes the steps. The construction requires coherent processing of many spatially accessible spins and can disturb the original witnesses.

The comparison takes $E=\sum_{m=N+1}^{M}2m=d(2N+d+1)$ links. Use another 128 idle links, then 64 local reporters copying whether the counter is zero. With $N=32,d=12,L=2048$ the comparison ends on link 924 and the last reporter on 1116. The same timing window gives a missed arrival probability below $10^{-70}$ by the binomial tail. At any one query there, for either source sign, the probability of any blank or wrong reporter is below
$$
 (\sqrt{q_{32}}+1/\sqrt{21090682613})^2+10^{-70}<1.5\times10^{-10}.
$$
This is the spatial linear model with exact marks and common later dynamics, without a gravitational calculation for the new marks and controller. The paired model has a separate load calculation.

## 3. If the energy axis is given

For ideal product data assume instead that the reader knows $Z$, and can perform arbitrary tests commuting with total excitation number. Supply one independent pure reference with charge probabilities $q_m$ supported on $0,\ldots,d$. Extra degeneracy makes no difference for a pure reference. A mixed reference cannot outperform the best pure one by convexity of distinguishability. Write $b_k=2^{-N}\binom Nk$ within range and zero outside. In total excitation block $l$, the two vectors have equal squared norm and overlap up to sign
$$
 p_l=\sum_m q_m b_{l-m},\qquad r_l=\sum_m(-1)^m q_m b_{l-m}.
$$
This follows since the two data amplitudes differ by $(-1)^k$ at data weight $k$. The difference of the unnormalized pure projectors has two possible nonzero eigenvalues $\pm\sqrt{p_l^2-r_l^2}$ by its trace and squared trace. Thus the exact equal-prior error for this reference is
$$
 e(q)=\tfrac12\sum_l(p_l-\sqrt{p_l^2-r_l^2}).
$$
The positive projections in each block attain it. This need not be a short-range implementation.

Here is a uniform lower bound with the sharp leading constant for fixed $d$ as $N$ grows. Define

```math
 K(l)=[z^d]\,(1-z)^l(1+z)^{M-l},\qquad
 B=\sum_{i=0}^d\binom Ni\binom di^2 .
```

$K(l)$ is the sum of products of every $d$ distinct signs in a string of $M$ entries with $l$ negatives. Conditional on reference charge $m$, the $N$ data signs are independent fair signs. Only the product of the $d$ reference signs has nonzero mean, giving $(-1)^m$. Grouping terms by their subset of data signs, the squared coefficient for each subset of size $i$ is at most $\binom di^2$. Orthogonality then gives $\sum_l r_l K(l)=1$ and $\sum_l p_l K(l)^2\le B$. Cauchy–Schwarz, omitting zero blocks, gives
$$
 e(q)\ge\frac14\sum_l r_l^2/p_l\ge\frac1{4B}.
$$

For the binomial reference $q_m=2^{-d}\binom dm$ all signs are fair. Conditioning on the total gives $r_l/p_l=K(l)/C$ by permutation symmetry. Orthogonality gives $\mathbb E K^2=C$. For $u=K^2/C^2$ one has $u/4\le(1-\sqrt{1-u})/2\le(u+u^2)/4$. Furthermore
$$
 \mathbb E K^4=\sum_{i=0}^{\min(d,N)}
 \binom M{2i}\left[\binom{2i}i\binom{M-2i}{d-i}\right]^2.
$$
Indeed each ordered pair of $d$-subsets contributes to the coefficient of its symmetric difference in $K^2$. The bracket counts the pairs with a specified difference of size $2i$. Squaring coefficients and summing gives the displayed moment. This is $O_d(M^{2d})$. As $B/C\to1$, the best ladder error for fixed $d\ge1$ is asymptotic to
$$
 \boxed{\ \inf_q e(q)\sim\frac{1}{4\binom{N+d}d}\sim\frac{d!}{4N^d}.\ }
$$
The binomial reference attains this asymptotically. The separate axis-free test costs a factor of two asymptotically for these product marks. No finite independent reference confined to these charges makes the error exactly zero. The paired code avoids the premise by preparing the reference jointly with the data before writing.

Universal comparison via permutation symmetry has prior art in [Jex, Andersson and Chefles](https://arxiv.org/abs/quant-ph/0305120). See also [relative quantum measurements](https://arxiv.org/abs/quant-ph/0310009). The formulas here address the stated binary alternatives with specific access restrictions. No empirical result or universal optimum over different preparations is asserted.

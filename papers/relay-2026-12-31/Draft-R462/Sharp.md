# Sharp constants for a random wait

**Daniel John Murray · The Bounded Observer · R462 · Written proof for review**

[Experiment](Wait.md) · [Exchange graph](First.md) · [Numerical checks](sharp.py) · [Output](sharp.txt)

A single randomly timed comparison can miss a large error. How large can the worst error be relative to the average probability of detecting a difference? For a uniform wait the factor is exactly **24** for a uniformly random permutation and **$12(n-1)$** for a uniformly random transposition. The first number is independent of the number $n$ of tracks. The key is that the average over permutations separates the time signal into nonnegative contributions from individual frequencies.

## Statement and experimental assumptions

Let $n\ge2$. Work in finite dimension with a unitary representation $\pi\mapsto P_\pi$ of the permutation group on $n$ tracks. Its complex linear span is the exchange algebra $\mathcal A$. Let $\rho$ be a density matrix commuting with all $P_\pi$ and with both time-independent Hermitian generators $H,K$. Restrict everything to the support of $\rho$. Define the complex inner product and norm

```math
 \langle X,Y\rangle_\rho=\mathrm{Tr}(\rho X^\dagger Y),\qquad
 \|X\|_\rho^2=\langle X,X\rangle_\rho .
```

Use continuous groups $U_t=e^{-itH}$ and $V_t=e^{-itK}$, with Heisenberg actions $\alpha_t(A)=U_t^\dagger A U_t$ and $\beta_t(A)=V_t^\dagger A V_t$. Require $\beta_t(\mathcal A)=\mathcal A$ for every real $t$. The true action $\alpha_t$ can leave $\mathcal A$. The candidate $K$ is fixed before validation.

Define

```math
 d(t)=\sup_{A\in\mathcal A,\ \|A\|_{\rm op}\le1}
 \|\alpha_t(A)-\beta_t(A)\|_\rho .
```

In the [coherent test](Wait.md), interfere the branches $P U_t$ and $U_t\beta_t(P)$ with equal amplitudes. That requires controlled operations, a phase reference and the same actual wait on both branches. The probability of the minus result is

```math
 p(P,t)=\tfrac14\|\alpha_t(P)-\beta_t(P)\|_\rho^2 .
```

Let $q(t)$ average this over all $n!$ permutations, and let $r(t)$ average it over the $\binom n2$ transpositions. Write $\mu_P$ and $\mu_e$ for their averages over a time set $I$, independently of the chosen permutation. Use either a uniform interval $I=[0,T]$ with $T>0$, or a uniform grid $`I=\{0,h,\ldots,Lh\}`$ with $h>0$ and integer $L\ge1$.

Then
$$
 \boxed{4\mu_P\ \le\ \sup_{t\in I}d(t)^2
       \ \le\ 24\mu_P\ \le\ 12(n-1)\mu_e .}
$$
Also $4\mu_e\le\sup_{t\in I}d(t)^2$. Both upper constants are sharp for continuous intervals and as universal constants over grids. A grid certifies only the listed times. These are state-weighted errors and can understate the operator error in a rarely occupied sector.

## 1 · The fixed-time comparison

Put $W=U_t V_t^\dagger$ and $\bar W=\mathbb E_\pi P_\pi W P_\pi^\dagger$. The conjugations are unitary for the weighted inner product, so their average is the orthogonal projection onto the commutant. Left and right multiplication by unitaries commuting with $\rho$ preserve the norm. Thus

```math
 \|\alpha_t(A)-\beta_t(A)\|_\rho=\|[W,A]\|_\rho,\qquad
 4q(t)=2\|W-\bar W\|_\rho^2 .
```

The second identity follows by expanding the mean squared distance of $W$ from its conjugates. Every $A$ in the supremum commutes with $\bar W$ and $\rho$, so each of the two products in $[W-\bar W,A]$ has norm at most $`\|W-\bar W\|_\rho`$. Hence $d(t)^2\le8q(t)$. The two lower bounds follow since the sampled unitaries are contractions.

For a transposition $e$, write $C_e(X)=P_e X P_e^\dagger$. The operator $\mathcal L=\sum_e(I-C_e)$ is at least $nI$ off the invariant vectors, as proved below. Therefore

```math
 4\binom n2 r(t)=2\langle W,\mathcal L W\rangle_\rho
    \ \ge\ 2n\|W-\bar W\|_\rho^2=4nq(t).
```

In particular $q(t)\le(n-1)r(t)/2$. We will average over time using $q$, even when the actual experiment samples only transpositions.

### An elementary proof of the gap

For any unitary representation $C$ of the permutation group, restrict to the complement of its invariant vectors. For $n=2$ the single transposition acts there as $-I$. For $n>2$ let $Q_i$ average over permutations fixing $i$. It projects onto the vectors invariant under that subgroup.

Take $v$ in the range of $Q_i$. Put $v_i=v$ and $v_j=C_{(ij)}v$ for $j\ne i$. These vectors transform by permuting their indices because the action on $v$ depends only on the image of $i$. Their sum is invariant and hence zero. For $j\ne i$, averaging over the permutations fixing $j$ now gives
$$
 Q_jv=\frac1{n-1}\sum_{k\ne j}v_k=-\frac{v_j}{n-1}.
$$
Thus $Q=\sum_j Q_j$ acts by $n/(n-1)$ on each range of $Q_i$, and vanishes on their common orthogonal complement. In particular $Q\le nI/(n-1)$.

Apply the induction hypothesis to each subgroup fixing one index. Each transposition is counted $n-2$ times, giving
$$
 (n-2)\mathcal L\ \ge\ (n-1)(nI-Q)\ \ge\ n(n-2)I .
$$
This proves the gap, including for the conjugation representation used above.

## 2 · Why the frequency weights are nonnegative

On the Hilbert space of operators introduce the positive operator
$$
 M X=\mathbb E_\pi P_\pi\langle P_\pi,X\rangle_\rho .
$$
Its trace is one. Write $`\mathrm{Tr}_{\rm op}`$ for trace on this operator space. Left or right multiplication by a fixed permutation is unitary and permutes the list being averaged. Thus $M$ commutes with left and right multiplication by every element of $\mathcal A$.

We need $M\beta_t=\beta_t M$. This follows immediately when $K\in\mathcal A$. For the more general hypothesis above, let $K_0$ be the orthogonal projection of $K$ onto $\mathcal A$ for the ordinary Hilbert–Schmidt inner product. It is Hermitian. This projection commutes with left and right multiplication by elements of $\mathcal A$, since the algebra is closed under adjoints. Differentiating the invariance of $\mathcal A$ gives $[K,A]\in\mathcal A$, so projecting that commutator gives
$$
 [K,A]=[K_0,A]\qquad(A\in\mathcal A).
$$
The candidate action on $\mathcal A$ is therefore implemented by $e^{-itK_0}$. The weighted orthogonal complement of $\mathcal A$ is invariant under $\beta_t$ by unitarity, and $M$ vanishes there. This proves the needed commutation on the whole operator space.

Use the spectral decompositions of the two continuous unitary groups on this space,
$$
 \alpha_t=\sum_j e^{ita_j}A_j,\qquad
 \beta_t=\sum_\ell e^{itb_\ell}B_\ell .
$$
Here $A_j,B_\ell$ are orthogonal spectral projections in their respective decompositions. The cross term in the squared error is $`\mathrm{Re}\,\mathrm{Tr}_{\rm op}(M\beta_t^\dagger\alpha_t)`$. Consequently

```math
 q(t)=\tfrac12\sum_{j,\ell} c_{j\ell}
       (1-\cos((a_j-b_\ell)t)),\qquad
 c_{j\ell}=\mathrm{Tr}_{\rm op}(M B_\ell A_j).
```

Because $M$ commutes with $B_\ell$, their product is positive. Sandwiching it by $A_j$ does not change the displayed trace, so each coefficient is nonnegative. They sum to one. There is no assumption that the true and proposed groups commute with each other.

## 3 · One frequency costs a factor of three

For $x=|\omega|T\le\pi$ and $0\le u\le1$, concavity of sine on $[0,\pi/2]$ gives
$$
 1-\cos(ux)\ge u^2(1-\cos x).
$$
The maximum is attained at $u=1$ and the mean of $u^2$ is $1/3$. For $x\ge\pi$ the mean deficit is $1-\sin(x)/x\ge1-1/\pi>2/3$, while the maximum is at most two. Each mode therefore has maximum at most three times its mean.

On a grid reduce the angle $\omega h$ by periodicity and reflection to $\theta\in[0,\pi]$. If $L\theta\le\pi$, the same argument works because the grid mean of $(j/L)^2$ is $(2L+1)/(6L)\ge1/3$. If $L\le2$, the grid has at most three points, which suffices for any nonnegative function.

It remains to handle $L\ge3$ and $L\theta>\pi$. The grid mean of the cosine is
$$
 \frac1{L+1}\sum_{j=0}^L\cos(j\theta)
 =\frac{1+\sin((L+1/2)\theta)/\sin(\theta/2)}{2(L+1)} .
$$
If the numerator sine is nonpositive, this is at most $1/3$. Otherwise $(L+1/2)\theta\ge2\pi$. For $L\ge4$ use $\sin(\theta/2)\ge\theta/\pi$ to bound the mean by $(L+5/2)/(4(L+1))\le1/3$. For $L=3$ use $\theta/2\ge\pi/(3+1/2)>\pi/4$ to bound it by $(1+\sqrt2)/8<1/3$. Thus the mean deficit is at least $2/3$ in these remaining cases.

Nonnegative weights now give $\sup_{t\in I}q(t)\le3\mu_P$. Combining with section 1 proves both upper bounds.

## 4 · Examples approaching equality

Use the natural action of the permutations on $\mathbb C^n$, the normalized trace state $\rho=I/n$, and the idle candidate $K=0$. Let $u$ be the uniform unit vector, $v$ a unit vector perpendicular to $u$, and put
$$
 J=uv^\dagger+vu^\dagger,\qquad A=2uu^\dagger-I.
$$
The reflection $A$ is an exchange-algebra contraction because the permutation average of the natural matrices is $uu^\dagger$. It anticommutes with $J$. The permutation average of $J$ under conjugation is zero and $\mathcal L J=nJ$, since $\sum_e(I-P_e)$ acts as $nI$ on $u^\perp$.

**Continuous interval.** Set $H=J$ and let $T$ decrease to zero. With $`s=\|J\|_\rho^2`$, expanding $U_t$ and using section 1 gives

```math
 q(t)=\tfrac12 s t^2+O(t^3),\qquad
 r(t)=\frac{s t^2}{n-1}+O(t^3),\qquad
 \|[U_t,A]\|_\rho^2=4s t^2+O(t^3).
```

Use the last expression at $T$ and average the first two over the interval. The ratios of this one observable's squared error to $\mu_P$ and $\mu_e$ approach $24$ and $12(n-1)$ respectively.

**Uniform grid.** Take the three times $0,1,2$. For a small angle $x$ put $w=\cos(x/2)u-\sin(x/2)v$ and $H=\pi ww^\dagger$. Then $U_0=U_2=I$ and
$$
 U_1=I-2ww^\dagger=-A+xJ+O(x^2).
$$
The term $-A$ commutes with all permutations. Thus the same leading terms apply at time one with $x$ replacing $t$. The other two times contribute zero, so dividing by the grid means gives the same limiting ratios. This example proves sharpness over the class of grids without claiming that every grid length attains the constants.

## 5 · A finite decision

Fix a tolerance $0<\epsilon\le2$ and a false certification risk $0<\delta<1$. Choose the full permutation or single transposition protocol and put $C=24$ or $C=12(n-1)$ respectively. If $d(t)\ge\epsilon$ anywhere on the tested set, each independent trial detects a minus result with probability at least $\epsilon^2/C$. A rule that certifies only after an all-plus record of length
$$
 m=\left\lceil\frac{\log\delta}{\log(1-\epsilon^2/C)}\right\rceil
$$
has false certification probability at most $\delta$. At $\epsilon=0.1$ and $\delta=0.01$, the full permutation bound requires **11,051 trials**. This is a sufficient trial count. The proof of sharpness concerns the ratio of squared error to mean detection probability.

For a continuous wait with density at least $c/T$ throughout $[0,T]$, $`0<c\le1`$, the uniform guarantee applies with $C/c$. This assumes the same actual time in both branches. The test needs independent repetitions with fresh preparations and a fixed comparison group. The bounds alone give no calibration against a timing mismatch, control noise or a time-dependent drive.

[The computation](sharp.py) checks the scalar inequalities, compares direct branch probabilities with the frequency sum in a nonuniform stationary state, and tests both sharp examples under the normalized trace. It uses deterministic quadrature on the interval and explicit sums on the grids. The [transcript](sharp.txt) includes a separate integer check of the trial count. These are synthetic finite examples.

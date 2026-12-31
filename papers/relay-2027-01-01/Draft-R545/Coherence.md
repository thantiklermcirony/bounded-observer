# Can the reader check the starting state?

**Daniel John Murray · Bounded Observer R545 · Checking stationarity**

[Counting bound](Forecast.md) · [Memory threshold](Timer.md) · [Calculation](coherence.py) · [Replay](coherence.txt)

A counter can pass every short test and fail the very next one. What if the reader can compare a fresh source with a second one advanced by a few steps? **No training run has to reach the predicted count.** Section 2 gives a bound for every finite horizon. Sections 3 and 4 treat the next count more closely. If the first $M$ failure probabilities vanish, the coefficient multiplying a dimension-adjusted measure of source change falls like $1/\sqrt M$. A clean sample alone cannot establish these exact zeros.

## 1. Two ordinary overlaps

Use the same fixed unitary step $U$, fixed unitary probe $S$ and fixed initial density matrix $\rho$ as in [Forecast](Forecast.md). All memory belongs to the device. Let $D$ bound its dimension. Set

```math
 \rho_j=U^j\rho U^{-j},\qquad
 p_j=\tfrac14\|(SU^j-U^jS)\sqrt\rho\|_F^2,\qquad
 s_j=\mathrm{tr}\,\rho^2-\mathrm{tr}(\rho\rho_j)
     =\tfrac12\|\rho-\rho_j\|_F^2.
```

Use ordinary unnormalized trace and Frobenius norm. The order test measures $p_j$. A **full swap** on two independent, identically prepared devices has expectation $`\mathrm{tr}\,\rho^2`$. Advancing just one copy by $j$ first gives $\mathrm{tr}(\rho\rho_j)$. Indeed the swap has expectation $\mathrm{tr}(AB)$ on $A\otimes B$, by expanding in a basis. All internal memory must be exchanged. A swap on one visible part, as used for a different purpose in [Forecast](Forecast.md), cannot establish this premise.

Exact $s_1=0$ proves stationarity. A very small positive value needs interpretation. The difference of two means can be costly to resolve. A fixed positive failure effect on any finite number of copies that never fires for a maximally mixed source must vanish, by full rank. Thus a universal zero-failure test of stationarity of this form cannot replace the subtraction.

## 2. A bound for every horizon

Let $m$ and $\bar s$ be the respective uniform means of $p_j$ and $s_j$ for $1\le j\le M$. For each $K>M$ put $C=6K^2/((M+1)(2M+1))$. Then
$$
 \boxed{\displaystyle \max_{1\le k\le K}p_k
 \le C m+(C+\sqrt C)\sqrt{D\bar s/2}.}
$$
Cap all probability bounds at one. The coefficient of $m$ is sharp by the stationary examples in [Forecast](Forecast.md). We make no optimality claim for the additive term here. If checking only one step, use $\bar s\le (M+1)(2M+1)s_1/6$ by telescoping.

**Proof.** For $B_j=S^\dagger U^{-j}S U^j$ and $\sigma=\rho_{-j}$ compare

```math
 p_j=\tfrac12(1-\mathrm{Re}\,\mathrm{tr}\,B_j\rho),\qquad
 q_j=\tfrac14\|U^{-j}(S\sqrt\rho)U^j-S\sqrt\rho\|_F^2
     =\tfrac12(1-\mathrm{Re}\,\mathrm{tr}\,B_j\sqrt\sigma\sqrt\rho).
```

In a left eigenbasis of $\sigma$ and a right eigenbasis of $\rho$, each entry of $\rho-\sqrt\sigma\sqrt\rho$ equals the corresponding entry of $\rho-\sigma$ times $\sqrt{\lambda}/(\sqrt{\lambda}+\sqrt{\mu})$, with $\lambda$ the column eigenvalue of $\rho$ and $\mu$ the row eigenvalue of $\sigma$. Both entries vanish at a zero denominator. This contracts Frobenius norm, so Cauchy–Schwarz gives $|p_j-q_j|\le\sqrt{D s_j/2}$.

Both $q_j$ and $s_j$ are nonnegative mixtures of sine squares. Each is a constant times the squared displacement of a single vector under powers of a unitary on matrix space. Expand that vector in an eigenbasis. Thus $q_k\le C\bar q$ and $s_k\le C\bar s$ by the counting bound. Averaging the comparison and using $\overline{\sqrt s}\le\sqrt{\bar s}$ proves the claim. The matrix square roots appear only in the proof.

**An alternative with coherent return control.** If the reader can compare $U^j$ directly with the identity at a consistent phase, put $`t_j=(1-\mathrm{Re}\,\mathrm{tr}\,\rho U^j)/2`$. Use instead $`q'_j=\|(U^j-I)S\sqrt\rho\|_F^2/4`$. Both $`q'_j,t_j`$ are positive mixtures and $`|\sqrt{p_j}-\sqrt{q'_j}|\le\sqrt{t_j}`$ by the triangle inequality. The same count bound and the triangle inequality on the training list give
$$
 \sqrt{p_k}\le\sqrt{C m}+2\sqrt{C\bar t}.
$$
This needs neither two copies nor a dimension bound. Even a perfectly stationary mixture can have large $\bar t$. It tests a stronger premise.

## 3. A sharp penalty near a clean record

Choose integers $n,h,d\ge1$ with $nh\le M$, $d+(n-1)h\le M$ and $k=nh+d>M$. Every count $`M<k\le 2M`$ admits this choice. For instance take $h=k-M$, $n=\lfloor M/h\rfloor$ and $d=k-nh$. Use
$$
 e=\sum_{a=1}^n p_{ah},\qquad
 f=2p_d+\sum_{a=1}^{n-1}p_{d+ah},\qquad
 g=\frac{\sqrt{2Ds_d}}{1+\sqrt n}.
$$
Then
$$
 \boxed{\displaystyle p_{nh+d}\le\left(\sqrt f+\sqrt{4e+g}\right)^2 .}
$$
In particular $e\le M m$ and $f\le 2M m$. Only the source comparison at $d$ is used. At the first untested count take $n=M$, $d=h=1$. If the preceding probabilities vanish, this reads
$$
 p_{M+1}\le\frac{\sqrt{2D s_1}}{1+\sqrt M}.
$$
The coefficient is attained for every square $M$ at suitable dimension, even for arbitrarily small nonzero $s_1$. Section 4 gives the devices. Positive training errors carry the displayed allowance. The constants on these errors are sufficient bounds.

**Proof by keeping the first failure.** The following repeated test is a mathematical device. The measured $p_j$ remain separate trials starting from the same source. On the direct sum of two copies of the state space put
$$
 Vx=(x,Sx)/\sqrt2,\qquad P=VV^\dagger,\qquad W=U\oplus U.
$$
Then $`\|(I-P)W^jV\sqrt\rho\|_F^2=p_j`$ by resolving the two branches into their sum and difference after undoing $S$ on the second. Set $B=V^\dagger W^h V$, a contraction. Taking $h$ steps then projecting onto $P$ has surviving amplitude $VB$. The effects for first failure on attempt $a$ and survival through all attempts are
$$
 F_a=(B^{a-1})^\dagger(I-B^\dagger B)B^{a-1},\qquad
 R=(B^n)^\dagger B^n .
$$
They sum to $I$ by telescoping. Since $F_{a+1}=B^\dagger F_a B$, their traces decrease. With $`u=\mathrm{tr}\,F_n`$ and $`v=\mathrm{tr}\,R`$ this gives $nu+v\le D$.

Write $`\alpha=\mathrm{tr}\,\rho(I-R)`$ and $`b=\mathrm{tr}\,\rho_d F_n`$. The crucial estimate is $b\le\alpha+g$. If $z=b-\alpha>0$, the last outcome gains at least $z$ under $\rho\mapsto\rho_d$ and the survival outcome loses at least $z$. For $\Delta=\rho_d-\rho$ and any effect $E$,

```math
 |\mathrm{tr}\, E\Delta|^2\le(\mathrm{tr}\,E)\mathrm{tr}(E\Delta^2)
```

by Cauchy–Schwarz. As $F_n+R\le I$, both traces are positive in this case and

```math
 z^2(1/u+1/v)\le\mathrm{tr}\,\Delta^2=2s_d,\qquad
 (1/u+1/v)(nu+v)\ge(1+\sqrt n)^2.
```

This is where the length of the earlier record enters.

Two estimates transfer these probabilities back to undisturbed runs.

1. Put $X_a=W^{ah}V\sqrt\rho$ and $Y_0=X_0$, $Y_a=P W^hY_{a-1}$. Write $L_a=(I-P)W^hY_{a-1}$. The sum of $`\|L_a\|_F^2`$ is $\alpha$. Telescoping real inner products gives
   $$
   \alpha/2\le 1-\operatorname{Re}\langle X_n,Y_n\rangle
     =\sum_{a=1}^n\operatorname{Re}\langle (I-P)X_a,L_a\rangle
     \le\sqrt{e\alpha}.
   $$
   Here $`\|Y_n\|_F=\sqrt{1-\alpha}`$. Thus $\alpha\le4e$, [Gao's quantum union bound](https://arxiv.org/abs/1410.5688) in this setting. See also the short proof by [O'Donnell and Venkateswaran](https://arxiv.org/abs/2103.07827).
2. Restart with $X_a=W^{d+ah}V\sqrt\rho$ and $Y_0=VU^d\sqrt\rho$, using the same recurrence for $Y_a$. The initial squared difference is $2p_d$. At each projection,
   $$
   \|X_a-Y_a\|_F^2
    =p_{d+ah}+\|P W^h(X_{a-1}-Y_{a-1})\|_F^2.
   $$
   Hence the difference before the final attempt has norm at most $\sqrt f$. Applying $(I-P)W^h$ to both amplitudes gives $\sqrt{p_k}\le\sqrt b+\sqrt f$.

Combining the estimates proves the bound. A fixed independent random choice of probe also works. Condition on it throughout the proof and average the expanded square using Cauchy–Schwarz on its cross term.

## 4. The sharp constant at every length

If $p_h=p_{2h}=\cdots=p_{nh}=0$ exactly, the best constant independent of dimension in the following form is

```math
 p_{(n+1)h}^2\le 2D s_h\, A_n,\qquad
 A_n=\max_{\ell=1,2,\ldots}\frac{\ell}{(\ell+1)(\ell+n)} .
```

It suffices to try the integers on either side of $\sqrt n$, since the reciprocal is $\ell+n+1+n/\ell$. This recovers section 3 at squares and improves it between squares. This refinement requires exact zeros.

**Counting available directions.** Write $T=U^h$, let $H_0$ be the support of $\rho$ of dimension $r$, and let $H_j$ span $H_0,TH_0,\ldots,T^jH_0$. Increments in dimension are nonincreasing because $T$ induces a surjection $H_j/H_{j-1}\to H_{j+1}/H_j$ for $j\ge1$. Let $t=\dim H_n-\dim H_{n-1}$. Hence $r+nt\le D$.

Set $A=[S,T^n]/2$, a contraction killing $H_0$. The earlier zeros give $[S,T]T^a=0$ on $H_0$ for $`0\le a<n`$ by subtracting consecutive commutators. Thus $[S,T]$ kills $H_{n-1}$. On $H_0$ we have
$$
 AT=[S,T^{n+1}]/2=[S,T]T^n/2.
$$
The image $L=AT H_0$ consequently has dimension at most $t$. If $P_L$ projects onto $L$, the effect $A^\dagger P_L A$ is bounded above by the projection $Q$ onto $A^\dagger L$, orthogonal to $H_0$ and of rank at most $t$. It follows that $p_{(n+1)h}=\mathrm{tr}(\rho_h A^\dagger P_L A)\le\mathrm{tr}(\rho_h Q)$.

**Counting weights.** Diagonalize $\rho$ and $Q$ together, with source eigenvalues $\lambda_i$. Let $J$ be the indices selected by $Q$, all of weight zero. We have
$$
 \mathrm{tr}(\rho_h Q)=\sum_{i\in J,j}|T_{ij}|^2\lambda_j,\qquad
 2s_h=\sum_{i,j}|T_{ij}|^2(\lambda_i-\lambda_j)^2 .
$$
The matrix of squared moduli is doubly stochastic. By the Birkhoff–von Neumann theorem it is a mixture of permutations. For the squared first expression to be bounded by $D A_n$ times the second, convexity makes it enough to prove the bound on each permutation.

Follow each cycle in the direction from column to row. Every positive donation $x$ to $J$ ends a run of $m$ consecutive positive weights starting just after a zero. Their path from zero to $x$ costs at least $x^2/m$ in squared differences by Cauchy–Schwarz. The final step back to zero costs $x^2$. These runs use disjoint edges, at most $r$ positive positions and at most $t$ endpoints. Therefore
$$
 \left(\sum x\right)^2
 \le \sum x^2(1+1/m)\ \sum\frac{m}{m+1},\qquad
 \sum\frac{m}{m+1}\le A_n\sum(m+n)\le A_n D .
$$
This proves the refinement. It is uniform over dimensions. For a particular small $D$ the [memory threshold](Timer.md) can even force zero.

**Equality.** Choose a maximizing $\ell$ and put $M=nh$. Use a cyclic shift by one on $h(\ell+n)$ positions arranged as $\ell+n$ consecutive blocks of size $h$. Give each position a two-level register, so $D=2h(\ell+n)$. Only when crossing from the last position to the first, the step applies $Z=\mathrm{diag}(1,-1)$ to the register. Let $S$ flip the register everywhere. The source is diagonal, uniform over positions and register levels within each of the first $\ell$ blocks, with block $i$ having mass $ic$, where $1\le i\le\ell$ and $c=2/(\ell(\ell+1))$.

No position with initial weight crosses the boundary through count $M$. At $M+h$ exactly the last occupied block crosses. Since the flip anticommutes with $Z$, this gives $p_{M+h}=\ell c$. Advancing the source by $h$ subtracts $c/(2h)$ at each of $2\ell h$ initial levels and adds $\ell c/(2h)$ at each of $2h$ new ones. Hence $2s_h=(\ell+\ell^2)c^2/(2h)$ and $p_{M+h}^2=2D s_h A_n$. For exact equality at arbitrarily small deficit, tensor the device with a maximally mixed idle factor of size $r$. This multiplies $D$ by $r$ and divides $s_h$ by $r$ with no change in the failures.

The last observation matters even if $`\mathrm{tr}\,\rho^2`$ is also measured. Start with the [hidden counter](Forecast.md) on $M+2$ positions, dilute it with a maximally mixed idle factor of size $r$ and give that whole sector weight $1-a$. Put weight $a>0$ on a stationary, perfectly passing level. For $1\le j\le M$,

```math
 p_j=0,\quad \mathrm{tr}\,\rho^2=a^2+(1-a)^2/r,\quad
 s_j=(1-a)^2/r,\quad p_{M+1}=1-a.
```

Both the absolute and the fractional purity deficits can tend to zero while the next failure is arbitrarily close to certain. Even a dimension bound on just the visible device is insufficient.

## 5. What finite records buy

For a prospective example let $D=30$, $M=25$ and predict count 26. In 100,000 independent order trials choose the count uniformly through 25. If no failures occur, use $m\le 1-0.025^{1/100000}$. Independently, on each of ten million pairs choose with equal probability between a fresh pair and one with the second copy advanced once. Record twice the swap sign on fresh pairs and minus twice the sign on advanced pairs. The mean of this variable in $[-2,2]$ is $s_1$. If the sample mean is zero, Hoeffding's one-sided allowance gives $s_1\le\sqrt{8\log(40)/10^7}$. For other readings add that allowance to the sample mean and clip below at zero. After any order failure this particular rule returns the trivial upper bound.

Together the two one-sided rules give at least 95 percent coverage by the union bound. For the stated hypothetical readings section 3 gives **$p_{26}<0.0796$**, rounded upwards. The calculation assumes calibrated trials, independent copies and stable operations. The many pairs illustrate the price of estimating a difference of nearly equal means. Known one-sided biases in those means must be added before applying the formulas.

These are written finite-dimensional arguments and prospective tests. No physical data, independent validation, priority claim or formal proof is supplied. Run **python -B coherence.py** with Python 3.11, NumPy and assertions enabled. The numerical tests check the proof steps, equality cases and examples.

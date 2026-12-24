# What a detector cannot learn about itself

[R98](../README.md) · [R97 tag identity](../../R97/Label/README.md) · [R97 gain families](../../R97/Gains/README.md) · [Exact checks](check.py) · [Results](results.txt)

**Where the first trusted operation occurs matters.** All permutations of an unknown source, followed by an unknown fixed detector, leave precisely one scalar ambiguity in the informative case. The R97 changed-weight law fixes it if assumed. The same data cannot independently establish that law. A duplicate of the same classical tag, routed twice before the detector, gives an independent test without a calibrated source or a model of the source strengths.

## 1. One tag and any permutation

Let $p_s$ be the unknown distribution of a classical tag $j=1,\ldots,n$ at preparation $s$, with $n\ge2$. In the occupied-sector version, readiness is independently distinguished from blanks, and these are probabilities per ready trial. Record **all** outcomes, including losses, per such trial. The detector includes any unknown selector noise **after** a trusted permutation $\pi$. Its raw probabilities are

$$
y_{a,\pi,s}=\sum_j M_{a,\pi(j)}p_{js},
$$

with a fixed nonnegative column-stochastic matrix $M$. A selector and a detector in series are described by their product. Multiple readout choices, including every subset of a noisy output alphabet, may be stacked as separate blocks of rows. The same $p_s$ must apply to every choice. This assumes the switches do not select or change the sampled population. Normalizing by accepted events after unknown input-dependent losses can break linearity.

Write $u=\mathbf1/n$, $U=u\mathbf1^\top$, $C_t=U+t(I-U)$ and $\mu=M u$. Uniform permutation averaging gives $\mu_a=\mathbb E_\pi y_{a,\pi,s}$. Conditioning the permutation on where one input goes gives

$$
K_{ai,js}:=\frac{n-1}{n}\big[\mathbb E_\pi(y_{a,\pi,s}\mid\pi(j)=i)-\mu_a\big]
=(M_{ai}-\mu_a)(p_{js}-1/n).
$$

Indeed the other inputs are each routed uniformly over the other $n-1$ destinations. These expectations are averages of the full menu of permutation settings. A uniform random switch also suffices in the population limit.

**Complete ambiguity theorem.** If at least one preparation is nonuniform and some detector row is nonconstant, $K$ is a nonzero rank-one matrix in the two indicated index groups. Any other model with identical observations has

```math
p'_s=C_t p_s,\qquad M'=M C_{1/t},\qquad t\ne0 .
```

Proof follows by uniqueness of a nonzero outer product up to reciprocal factors, and the observed common mean. Conversely these transformations preserve every record since $C_t$ commutes with every permutation and $C_{1/t}C_t=I$. Exactly those $t$ giving nonnegative transformed sources and detectors are allowed. The factors $C_t$ need not themselves both be stochastic. No invertibility of $M$ or span of source states is required. If $K=0$, either every source is uniform or the detector has identical columns. The data alone may not say which.

This is the normalized permutation commutant. Invariance under simultaneous row and column permutation forces a commuting matrix to have constant diagonal and constant off-diagonal entries. The rank-one proof also covers incomplete source families. As an exact check on arbitrary data require a common mean, a physical factorization and reconstruction of **all** measured probabilities. Moments alone need not detect a setting-dependent device.

## 2. What the R97 premise buys

Suppose a known nonempty proper subset $E$ denotes changed tags. Put $f=|E|/n$ and $q_s=\sum_{j\in E}p_{js}$. Assume only

$$
q_s=O/\xi_s,\qquad O>0,\qquad
(\xi_G,\xi_A,\xi_B,\xi_{AB})=(x,x-a,x-b,x-a-b),\quad
a,b>0,\quad x>a+b .
$$

Then the ambiguity disappears **inside this family**. In another representation $`q'_s=f+t(q_s-f)`$, so

```math
1/q'_s=\frac{\xi_s}{(1-t)f\xi_s+tO}.
```

If $t\ne1$, the function on the right is strictly convex or strictly concave between the extreme strengths. Its denominator is positive throughout by positivity at both endpoints. Its second derivative is $-2tO(1-t)f$ divided by the denominator cubed. Integrating this derivative over the two positive increments shows the opposite-corner sums cannot agree. Yet the reciprocal rectangle requires exactly that equality. Thus $t=1$.

For an explicit reconstruction choose a row and destination with $v_s=\sum_{j\in E}K_{ai,js}$ varying over preparations. Then $v_s=c(q_s-f)$ for $c=M_{ai}-\mu_a\ne0$. Set

$$
r=\sqrt{\frac{(v_G-v_A)(v_B-v_{AB})}{(v_G-v_B)(v_A-v_{AB})}}=\frac ab,\qquad
R=\frac{r}{r+1}\frac{v_{AB}-v_G}{v_A-v_G}=\frac{q_{AB}}{q_A}>1 .
$$

The first equality follows by cancellation of reciprocal denominators. The second compares increments $a+b$ and $a$. Therefore

$$
c=\frac{v_{AB}-R v_A}{f(R-1)},\qquad p_{js}=\frac1n+\frac{K_{ai,js}}c .
$$

A nonzero centered entry then recovers every detector row. This works even for $a=b$. The recovered tag shares permit the [R97 family and gain tests](../../R97/Gains/README.md) within their additional hypotheses. A trusted nonuniform reference or a known zero probability can also fix $t$ directly.

## 3. Two physically different ways to hide a change

### A. A changed interaction survives every switch test

Let $V$ be the original transition, $X=V^\dagger V$ and $\Pi_j$ its occupied tag projectors, with all other occupied degrees of freedom denoted by $h$. Add the same unused occupied space in both models. Replace $V$ by $V_t=W_t V$ using the isometry

```math
W_t|i,h\rangle=\sum_j\sqrt{(C_t)_{ji}}\ |j\rangle_{\rm visible}|i,j,h\rangle_{\rm hidden},\qquad 0<t\le1 .
```

The hidden records are orthogonal. This is a linear transition in a Hermitian block Hamiltonian, with the same detuning on every occupied direction. The two isometries for $t=1$ and $t=1/2$ are related by a unitary on the common padded output space. Hence the full spectra, including the dark multiplicities, coincide. From any empty input the occupancy curves agree at every time, and the visible tag distribution in the second model is $C_{1/2}p$ whenever ready. The physical distinction is relative to fixed visible port projectors. Access to the hidden records would change the experiment.

Take the following strictly positive, invertible, doubly stochastic selectors **after** any permutation $P$.

| Transition | Selector | Visible raw law |
|---|---|---|
| $V_1$ | $C_{1/3}$ | $C_{1/3}Pp$ |
| $V_{1/2}$ | $C_{2/3}$ | $C_{2/3}P C_{1/2}p=C_{1/3}Pp$ |

Every subsequent mask, common loss mechanism, blank count and repeated independent sample therefore agrees. But on the neutral space the unnormalized changed weight becomes

$$
V_t^\dagger\Pi_E^{\rm visible} V_t=tO I+(1-t)fX.
$$

It is no longer scalar when $t\ne1$ and $X$ has distinct strengths. With the four bank tags (left and right changed, left and right unchanged) in the real R97 example, $528$ at every preparation becomes $682,676,678,672$. The ambiguity concerns which side of the trusted switch introduced the mixing. It does not contradict section 2 because the second interaction leaves that restricted family.

### B. Noise before the first trusted switch hides even the R97 family

If a common confusion channel $B$ precedes **every** accessible switch, the input to section 1 is $Bp_s$. Any pair of physical factorizations giving the same product is indistinguishable downstream. In particular $`p'_s=A p_s`$, $B'=B A^{-1}$ works whenever these objects remain physical. Commutation with the switches is unnecessary.

Use the [R97 matched examples](../../R97/Gains/README.md). The real device has $T=X_{\rm spin}=1$. The complex device has $T=44/195$, $X_{\rm spin}=44/65$ and squared coupling scaled by $65/66$. At the four stated preparations $\xi^{\rm complex}=(66/65)\xi^{\rm real}$, giving identical bright masses and occupancy curves for common detuning and offset. The true complex changed share is $65/33$ times the real one.

Let $h,\ell$ be different strictly positive distributions on a common visible alphabet. In the real device send each changed tag to $h$, every other tag to $\ell$. In the complex device send each changed tag to $(33/65)h+(32/65)\ell$, all others to $\ell$. These are ordinary fixed stochastic channels within each apparatus. Both present $\ell+q_{\rm real}(h-\ell)$ to the first trusted switch. The four distributions vary, yet every downstream raw record agrees. This channel discards bank detail. The equivalence covers the selected bright spectra, without any claim that the whole microscopic Hilbert spaces or all other probes match. A trusted bank test before the confusion could separate the devices.

## 4. A way out using two copies of one tag

For $n\ge3$, copy a **single classical tag** faithfully into two registers before either noisy readout. Route them by separately chosen permutations $P,Q$. Permit arbitrary correlated noise downstream. For a fixed raw outcome its probability is

$$
Y(P,Q)=\sum_\ell p_\ell J_{P(\ell),Q(\ell)}
$$

where the unknown table $J$ must remain fixed. Choose two destinations $a,b$ on the first side and $c,d$ on the second with nonzero rectangle $D=J_{ac}-J_{bc}-J_{ad}+J_{bd}$. Independent informative readouts suffice, since a joint outcome then has $J_{ac}=M_{\alpha a}N_{\beta c}$. Independence is unnecessary.

For each target $i$, choose distinct $j,k$ different from $i$. Arrange $P(i)=a,P(j)=b,Q(i)=c,Q(k)=d$. Let $P'$ swap the assignments of $i,j$ and $Q'$ those of $i,k$. Then

$$
W_i=Y(P,Q)-Y(P',Q)-Y(P,Q')+Y(P',Q')=D p_i .
$$

Only tag $i$ changes on both sides. Using the same four destinations for every $i$ gives

$$
\boxed{D=\sum_i W_i,\qquad p_i=W_i/\sum_jW_j .}
$$

One can search for a nonzero rectangle using the sum itself, even with a uniform source. If all rectangles vanish each response is additive in its two inputs and the single-tag ambiguity can persist. For one fixed contrast the protocol costs at most $4n$ settings per preparation. If each raw probability has error at most $\epsilon$, the denominator error is at most $4n\epsilon$. For $|D|>4n\epsilon$ the absolute error of the reconstructed $`i`$th weight is at most $4\epsilon(1+n p_i)/(|D|-4n\epsilon)$.

A faithful classical copy can be implemented on orthogonal records by $|i,0\rangle\mapsto|i,i\rangle$. For a coherent source use a classical recording step or a readout diagonal in these labels. No copying of an arbitrary unknown quantum state is assumed. Two fresh draws give $(p_i-p_j)(p_i-p_k)D$ instead. Noise before copying is still inaccessible. A trusted subset compression before the noise, an independent blank reference, or additional joint probes change the available operations and can also change identifiability.

## 5. Replay

Run **python -B check.py** with the standard library. [Exact rational tests](check.py) recover the sources and detector for three rectangles, check 1,536 permutation and subset cases with a lossy readout, compare the four matched bright blocks from the two R97 families, and recover ten distributions using a correlated joint detector. The [results](results.txt) are synthetic. The isometry and all-delay equivalence are proven above, with no empirical identification of such devices.

# When does a record of noise save trials?

**Daniel John Murray · Bounded Observer · R483 · Written proof**

[Main paper](Main.md) · [Six moving arms](../Draft-R482/Moving.md) · [Witness channels](../Draft-R482/MovingCost.md) · [Calculations](noise.py) · [Transcript](noise.txt)

An observer receives three carriers over noisy links. How valuable is a note recording which transmissions succeeded? Suppose each failed transmission independently replaces the carrier by a completely mixed state, and the probability all three survived is $p$. Hidden failures cost a factor $1/p^2$ in trial count for the order comparison. A trustworthy record of success reduces this to $1/p$. The more general quantity is **the mean square of the response predicted by the record**. The lower bound below allows the stations to adapt their measurements to the record and to each other.

## The model

Use the six arms, notation and arbitrary ensembles of [R482](../Draft-R482/Moving.md). Each trial yields one product draw on six $D$-level science carriers, three reaching A and three reaching B. The science input may be chosen separately on each trial, with no quantum system retained at the source or passed around those arms. The readout stations have the real swap controls of this paper, independent local mixed carriers, arbitrary classical communication, local storage within a trial and only classical storage between trials. They have exactly three additional one-way transmissions, all from A to B, possibly interleaved with local operations. There is no prior shared quantum state. Count a trial whether the links work or fail.

On those three links let $V=V_1\otimes V_2\otimes V_3$ be a product of unitaries. Their joint distribution may include arbitrary correlations. A classical label $c$ supplies partial information about this draw. The pair $(c,V)$ is independent of the science draw, the devices' private random seeds and the past. Draws of both experiments are fresh and identically distributed. The label can be known even before the trial. It enables classical control within the same allowed operations. It supplies no additional physical reference. The conditional responses below are known, which is a calibration assumption.

Write $R$ for a three-cycle, $L=(R-R^\dagger)/(2i)$, $\ell=D^3-D$, $r=\lfloor D/2\rfloor$, and define
$$
 \lambda_c=
 \frac{\mathbb E[\mathrm{Tr}(L V L V^\dagger)\mid c]}{\ell/2},
 \qquad
 w=\mathbb E_c\lambda_c^2.
$$
The trace ratio before averaging is $(T_{\rm link}-K_{\rm link})/\ell$ by [the cycle identities](../Draft-R482/Moving.md). Its magnitude is at most one. The targets below concern the **science** arms. Their $\Delta=T-K$, $J=1-K/D$ and $6\ell F=D^3-5D+DS+2T-K$ retain the R482 normalizations.

## Trial theorem

For $0<\delta\le1/3$ the following numbers of trials are necessary and sufficient up to universal constant factors to estimate one chosen mean, uniformly over science ensembles, with absolute error at most $\varepsilon$ and failure probability at most $\delta$.

| Target | Accuracy range | Trials for $w>0$ |
|---|---|---|
| $\Delta$, $K$ or $T$ | $0<\varepsilon\le1/12$ | $\Theta(D^{12}\varepsilon^{-2}w^{-1}\log(1/\delta))$ |
| $J$ | $0<\varepsilon\le1/12$ | $\Theta(D^{10}\varepsilon^{-2}w^{-1}\log(1/\delta))$ |
| $F$ | $0<\varepsilon\le r/(8\ell)$ | $\Theta(D^6\varepsilon^{-2}w^{-1}\log(1/\delta))$ |

For $w=0$ these requests are impossible. The constants in the bounds can be large. These rates do not address the overhead of calibrating the channel.

For independent links which pass their input with probabilities $p_i$ and otherwise replace it with the maximally mixed state, put $p=\prod_i p_i$. Replacement is equivalently an independent unrecorded Haar rotation. Losing any one link removes the $L$ term because each one-slot partial trace of $L$ vanishes. Thus $w=p^2$ if success is hidden and $w=p$ if the all-success bit is given. A label recording just a subset of the individual flags contributes one factor $p_i$ per recorded link and $p_i^2$ per unrecorded link. A common rotation across all three changes nothing. More generally, refining a label cannot decrease $w$, by conditional variance. The improvement can include lifting $w$ from zero when positive and negative responses cancel.

For a concrete cancellation take qubits. With probability $1/4$ all links act as the identity. Otherwise the third applies $\mathrm{diag}(1,-1)$ and the first two act as the identity. Their respective trace ratios are $1$ and $-1/3$. With no label the mean response is zero and the order is unidentifiable. A single bit identifying which motion occurred gives $w=1/3$. Even the trials with negative response contribute information.

## An estimator with the right variance

Put $Q=2iL$. The seven-carrier identity of this paper realizes $Q\otimes Q$ as a signed effect with individual weights bounded by $b=80+8/D$. Sample the three words in proportion to their absolute coefficients. Reversing the word order on mixed inputs realizes the signed preparation $(Q\otimes Q)/D^6$ with the same bound. Use one such preparation at A, three transmissions and one such effect at each end as in the [main construction](Main.md). Include the product of the three uncentred science input signs. The final signed weight $Z$ has $|Z|\le b^3$ and
$$
  \mathbb E[Z\mid c]
    =\frac{4\ell^2}{D^6}\lambda_c
           \frac{-2\mathbb E\Delta}{D^6}.
$$
Here the first factor comes from contracting the two reference triples. The science trace gives the second fraction. Hence $-D^{12}\lambda_c Z/(8\ell^2 w)$ estimates $\mathbb E\Delta$ without bias and has second moment $O(D^{12}/w)$. This weighting uses the sign as well as the size of the response.

Local adjacent swaps estimate $\mathbb E(T+K)$ with a weight bounded by $2D^6$. Local pair comparisons estimate $\mathbb E S$ with a weight bounded by $3D^4$. Combining independent settings in fixed-size blocks gives the corresponding variances in the table, since $2T-K=(T+K)/2+3\Delta/2$. For a variance bound $v$, average at least $8v/\varepsilon^2$ independent blocks per group. Chebyshev bounds the failure chance of a group by $1/8$. The median of an odd number $g$ of groups has failure chance at most $2^g(1/8)^{g/2}$ by summing over possible sets of bad groups. This proves the upper orders.

## A bound that prevents rare outcomes from beating the rate

The main difficulty is to control events with tiny probability. Multiplying only the absolute signal by $\lambda_c$ would give no such control. We need a dimension-independent lower bound on a real part of the link probability.

Let $H=(R+R^\dagger)/2$, $P=2(I-H)/3$ and $m=\ell/3$. The real permutation algebra on three slots acts on the range of $P$ by $m$ copies of the two-dimensional standard representation. Its other summands are symmetric or antisymmetric, with $L=0$ there. Indeed $P$ projects onto the two nontrivial cycle eigenvalues. On this range $(R-R^\dagger)/\sqrt3$ is a real orthogonal matrix squaring to $-I$ and anticommuting with each swap. It pairs an orthonormal basis for the positive eigenspace of one swap with a basis for the negative eigenspace, giving identical real planes. The rank follows from $`\mathrm{Tr}\,R=D`$. On each plane the swaps $S_i$ are three reflections summing to zero, $H=-I/2$, and $L$ is purely imaginary with eigenvalues $\pm\sqrt3/2$.

For a real unit vector $v$ in the standard plane let $P_v$ project onto its line in all $m$ copies, vanishing off $P$. This lies in the real permutation algebra since the three reflections span the traceless real symmetric two-by-two matrices. Set $u_i=\mathrm{Tr}(S_i P_v)/m$, so $\sum_i u_i=0$ and $|u_i|\le1$.

**Survival lemma.** For every product unitary $V$,
$$
  \frac1m\mathrm{Tr}(P V P_v V^\dagger)\ \ge\ \frac19.
$$
To prove it, split
$$
 H= I/D^2+\sum_i (S_i-I/D)/D+H_0.
$$
In the real symmetric permutation algebra the three centered swaps span separate pair supports and $H_0$ spans full traceless support, disappearing at $D=2$. Support here specifies exactly which slots carry traceless rather than identity factors. These facts follow by partial trace as in [R482](../Draft-R482/MovingCost.md). Conjugation by $V$ preserves the separate supports. Projecting back to the permutation span and taking the real part therefore multiplies each centered swap by $a_i=(|\mathrm{Tr}(V_j^\dagger V_k)|^2-1)/(D^2-1)$ for its pair $jk$, and $H_0$ by some $a_H$ of modulus at most one. The same diagonal entries apply to $V^\dagger$. Imaginary terms have zero pairing with $P_v$. Thus
$$
 \frac{\mathrm{Tr}(H V P_v V^\dagger)}m
   =D^{-2}+\sum_i a_i(u_i-1/D)/D+a_H(-1/2+2/D^2).
$$
The positive parts of $u_i-1/D$ sum to at most $1-1/D$, since any one or two $u_i$ sum to at most one. The absolute negative parts then sum to at most $1+2/D$. Using $-1/(D^2-1)\le a_i\le1$, the right side is at most
$$
 1/2-1/D^2+
 \frac1D\left(1-\frac1D+\frac{1+2/D}{D^2-1}\right)\le5/6.
$$
At $D=2$ this is equality in the numerical bound. At $D\ge3$ use $(1+2/D)/(D^2-1)\le2/D$ to get at most $1/2+1/D$. This proves the lemma. For qubits the constant is attained by $V=I\otimes I\otimes\mathrm{diag}(1,-1)$ and the positive eigendirection of the first-pair swap.

**Branch inequality.** Freeze all classical choices, outcomes and the label in one trial. On A, retaining each outgoing wire formally as an output defines a positive linear map $f$ from science operators to three-wire operators. On B, contracting the local effect with the science operator gives a positive linear map $g$ to three-wire effects. The maps need not preserve normalization. This separation works because all three transmissions go the same way. A later classical message fixes a local choice on this transcript. It introduces no further quantum leg. Unused wires can be filled and discarded. Both maps preserve reality, adjoints and collective unitary covariance. In particular
$$
 A=f(I),\quad B=g(I),\qquad f(L)=\alpha L,\quad g(L)=\beta L.
$$
Indeed the invariant Hermitian purely imaginary part has dimension one by the [three-slot commutant](../Draft-R482/Five.md). Let $a,b$ here denote the real positive semidefinite two-by-two restrictions of $A,B$ on the standard plane. Positivity applied to $I\pm L$ gives $3\alpha^2/4\le\det a$ and $3\beta^2/4\le\det b$.

Choose real orthonormal eigenbases $v_i,t_j$ for $a,b$, with eigenvalues $a_i',b_j'$. The matrix $C_{ij}=\mathrm{Tr}(P_{t_j} V P_{v_i} V^\dagger)/m$ has nonnegative entries and every row and column sum is at least $1/9$ by the lemma for $V,V^\dagger$. Therefore
$$
 \mathrm{Tr}(B V A V^\dagger)
 \ge m\sum_{ij}a_i'b_j'C_{ij}
 \ge \frac{2m}{9}\sqrt{\det a\det b}.
$$
The first inequality drops positive terms from the other summands. For the second, apply the arithmetic–geometric mean inequality on the two diagonals separately. The sum of their two entrywise minima equals the smallest row or column sum. Since $\mathrm{Tr}(L^2)=3m/2$, taking the conditional link average now gives

```math
 \left|\mathbb E[\mathrm{Tr}(g(L)V f(L)V^\dagger)\mid c]\right|
 \le 9|\lambda_c|\,
 \mathbb E[\mathrm{Tr}(B V A V^\dagger)\mid c].
```

The bound includes singular $a,b$ and zero-probability events. It uses only the permitted control symmetry and the product form of the links.

## Adaptive lower bound

Let $\mathcal U_+,\mathcal U_-$ be the hidden six-arm ensembles of [R482, section on the order and commutator](../Draft-R482/MovingCost.md), and $\Omega$ independent complete depolarization of the six science arms, realizable by unrecorded independent Haar draws. The two witnesses match on all pair means and $K+T$. Their differences in $(\Delta,K,T)$ are $(4r,-2r,2r)$. Their full channel difference on a normalized input $M$ is
$$
 (\mathcal U_+-\mathcal U_-)(M)=
 \frac{8r}{\ell^2}(L\otimes L)
   \frac{\mathrm{Tr}(XM)}{(D^2-1)^3},
 \quad X=\prod_{i=1}^3(S_{i,i+3}-I/D).
$$
Use the alternatives
$$
 \mathcal E_\pm=\tfrac12\Omega+
 \tfrac14(1\pm\theta)\mathcal U_+
 +\tfrac14(1\mp\theta)\mathcal U_-.
$$
Each supplies at least half the probability of the depolarized science input to the readout. For transcript probabilities $p_+,p_-$ conditional on the label and past history, the branch inequality and $|\mathrm{Tr}(XM)|\le(1+1/D)^3$ imply

```math
 |p_+-p_-|
 \le \underbrace{72\left(\frac D{D-1}\right)^3
              \frac{r\theta}{\ell^2}}_{\gamma}
       |\lambda_c|\,p_- .
```

The factor $D^6$ from normalizing the mixed science state combines with $(1+1/D)^3/(D^2-1)^3$ to give $(D/(D-1))^3$. Unnormalized source weights cancel on both sides. Summing over any unreported choices preserves the inequality at fixed label.

Under the minus alternative the conditional second moment of the likelihood ratio is at most $1+\gamma^2\lambda_c^2$ since its conditional mean is one. Averaging over the fresh label, the factor per trial is at most $1+\gamma^2 w$, uniformly over the prior history. Iteration bounds the full likelihood second moment by $(1+\gamma^2w)^n$. A test succeeding with error at most $\delta$ under each alternative requires this moment to be at least $(1-\delta)^2/\delta$ by Cauchy–Schwarz on its plus-decision event. This proves
$$
 n\ge\frac{\log((1-\delta)^2/\delta)}{\gamma^2 w}
$$
when the denominator is positive. If $w=0$ the alternatives give identical transcripts.

Choose $\theta$ equal to $2\varepsilon/r$ for $\Delta$, $4\varepsilon/r$ for $K,T$, $4D\varepsilon/r$ for $J$ or $8\ell\varepsilon/r$ for $F$. These lie in $[0,1]$ on the indicated ranges. Each pair of target means differs by $4\varepsilon$, so an accurate estimator supplies the required test. This completes the lower bounds.

## Which part of memory actually needs the links?

If $\varepsilon\ge D/\ell$ and $\varepsilon\le1/16$, the trial count for $F$ is $\Theta(D^6\varepsilon^{-2}\log(1/\delta))$ even with **no links**. Indeed replace $2T-K$ by $2(T+K)$ in the memory formula. The bias is at most $D/(2\ell)$ and the two local estimators suffice. The unrestricted [R482 lower bound](../Draft-R482/MovingCost.md) applies. In contrast, at $\varepsilon\le r/(8\ell)$ the noisy comparison enters at full strength. These two regimes locate the change on the scale $D^{-2}$. They leave the precise intermediate transition open. This scale concerns separating the stations while keeping all six outputs. Discarding an output is a different experiment.

The [checks](noise.py) include the qubit equality case, direct matrix comparisons through $D=6$, finite rational bounds and all partial flag counts for an example. The proof for arbitrary dimensions and adaptive protocols is on paper. No physical performance or calibration data are assumed to have been measured.

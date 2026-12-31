# How much of the exchange phase must the reader retain?

**Daniel John Murray · Bounded Observer · R482 · 31 December 2026 · Research draft**

[Main paper](Main.md) · [Real exchange measurements](Three.md) · [Cost bounds](Cost.md) · [Independent tests](phase.py) · [Transcript](phase.txt)

A reader using three active carriers can dispense with all bypasses if it can implement a partial exchange at each end and preserve enough information about the relative directions of those exchanges. It can lose both absolute directions. In a specified sign-error model we give an exact threshold for recovery and the cost of approaching it.

## 1. Two parity readings and two rotations

Use three initially maximally mixed carriers of equal dimension $D\ge2$. The unknown operation is $V=A\otimes B\otimes C$, used once in parallel. The ensemble, if any, is independently sampled from the same distribution across all settings. Write $d=D^3$. Retain the [R481 conventions](../Draft-R481/Trial.md) for the ordinary traces $T,K$ and put $\Delta=T-K$. Define
$$
 S=S_{12},\quad P=S_{23},\quad R=SP,\quad
 L=(R-R^\dagger)/(2i),\quad H=(R+R^\dagger)/2 .
$$
Use the normalized pairing $\langle X,Y\rangle_V=\mathrm{Tr}(YVXV^\dagger)/d$. Expanding the cycles gives
$$
 \langle L,L\rangle_V=\Delta/(2d),\qquad
 \langle H,H\rangle_V=(T+K)/(2d).
$$
The second quantity is already available by multiplying two adjacent parity outcomes on either side of the stage, as in [Three](Three.md).

Add the ability to implement $U(\alpha)=\exp(i\alpha S)$. At $\alpha=\pi/4$ this is a square root of swap up to a global phase. Since $S^2=I$ and $SPS=S_{13}$,

```math
 U(\alpha)P U(\alpha)^\dagger
   =\cos^2\alpha\,P+\sin^2\alpha\,S_{13}-\sin(2\alpha)L .
```

1. Choose independent fair signs $u,v$. Measure the parity of $P$ with Lüders update, obtaining $s$. Apply $U(u\alpha)$.
2. Use the unknown product once. Apply $U(-v\beta)$ and measure the parity of $P$ again, obtaining $t$.
3. Keep $X=uvst$.

The minus sign at the output puts the same conjugation in the backward effect as in the forward state. Weighting the input parity by $s$ gives $P/d$ before the first rotation. Weighting the output by $t$ gives the effect $P$ after the second rotation. The two independently randomized signs cancel the even terms at each end. Hence

```math
 \boxed{\mathbb E[X\mid V,\alpha,\beta]=
       \sin(2\alpha)\sin(2\beta)\,\Delta/(2d).}
```

The actual angles in this formula must be independent of the **commanded** random signs, with the commands implementing sign reversal. Unknown angular errors may be correlated with one another. At an ideal quarter angle one can implement the opposite command up to a global phase by following the rotation with $S$. The protocol above uses explicit sign reversal.

The use of a partial exchange for imaginary correlations appears in [Hofmann, equation 10](https://arxiv.org/pdf/1111.5910#page=3). Weighted sequences giving commutator and anticommutator averages for involutions are developed in [Dressel, González Alonso, Waegell and Yunger Halpern, Section II](https://arxiv.org/pdf/1805.00667#page=2). The question here concerns the two-end correlation required to identify the particular return $\Delta$ under imperfect control.

## 2. What an imperfect reference supplies

Assume the control errors and any recorded calibration label $Z$ are independent of the sampled triple. The control variables are drawn afresh per trial. The label can be known after measurement. For the two-pulse protocol let
$$
 \rho(Z)=\mathbb E[\sin(2\alpha)\sin(2\beta)\mid Z],
 \qquad \eta=\mathbb E[\rho(Z)^2].
$$
When these calibration statistics are known and $\eta>0$,

```math
 Y=2d\,\rho(Z) X/\eta,\qquad
 \mathbb E Y=\mathbb E\Delta,\qquad
 \mathbb E Y^2=4d^2/\eta .
```

Among estimators $`2d\,w(Z)X`$ unbiased for all triples this minimizes the second moment. The constraint $\mathbb E[w\rho]=1$ implies $\mathbb E[w^2]\ge1/\eta$ by Cauchy–Schwarz. If $h$ is the mean of the real adjacent-parity experiment, then $\mathbb E K=dh-\mathbb E\Delta/2$ and $\mathbb E T=dh+\mathbb E\Delta/2$. The three pair tests in R481 supply the other terms of the memory score.

A trusted calibration stage $V=I$ yields $\mathbb E[X\mid Z]=\rho(Z)(1-D^{-2})/2$. This permits a separate check on the signed response if the errors have the same law in calibration and use. Calibration is an extra premise. The exact estimator assumes the response is known. For a scalar response estimated by $\tilde\rho\ne0$ in place of $\rho$, the recovered mean is multiplied by $\rho/\tilde\rho$. A shift in the apparatus can therefore mimic a change in the return.

* **Common drift.** At ideal quarter angles with the same random orientation at both ends, $\rho=1$ even when neither orientation can be named. A guaranteed opposite orientation gives $\rho=-1$. In either case no per-trial orientation label is needed.
* **Angle errors.** For $\alpha=e_1(\pi/4+a)$ and $\beta=e_2(\pi/4+b)$, the transfer factor is $e_1 e_2\cos(2a)\cos(2b)$. If the signs are locked and $|a|,|b|\le\lambda<\pi/4$, its magnitude is at least $\cos^2(2\lambda)$. A fixed but unknown sign of this transfer still needs calibration.
* **Signs retained separately.** At ideal magnitudes independent fair unrecorded orientations give $\rho=0$. Recording their product alone gives $\eta=1$. A noisy binary report of their fair product, flipped independently with probability $p$, gives $\eta=(1-2p)^2$. The unconditional mean of the physical product is still zero.

If control errors depend on the unknown motions, the experiment measures a weighted return. Division by an average calibration need not recover the unweighted return. For general angle errors $\eta=0$ only shows that this weighted two-pulse statistic has lost the signal. Other pulse lengths can change the conclusion.

## 3. A necessary and sufficient condition in the sign model

Here is a stronger statement with narrower hypotheses. Permit any finite sequence of partial exchanges, real slot permutations and Lüders swap measurements, with classical adaptation. Use one fresh trial at a time, no stored quantum system across trials, and initially **no bypass slots**. On each side all commanded partial exchanges receive one common hidden sign $`e_i\in\{-1,1\}`$ on their angles. Reversing that sign conjugates the entire local apparatus entry by entry. Commanded magnitudes are exact. The pairs of signs and exogenous labels $Z$ are independent draws from a known joint law, independent of the triple. A label can predict either sign, both or neither. The reader has no additional source of complex phase.

Set $\rho(Z)=\mathbb E[e_1e_2\mid Z]$. No centering of the product is intended. This is the response above for two quarter-angle pulses.

**Theorem.** For all fixed triples, or for all independently sampled ensembles, the means of $K,T,\Delta,J,F$ are individually identifiable with no bypasses exactly when $\eta>0$. With a fresh common output rotation allowed on every trial, $\eta=0$ leaves the sharp threshold of [three bypasses](Three.md) unchanged. In particular, full complex exchange control on one side alone cannot guarantee recovery.

Sufficiency follows from Section 2. For necessity, fix a transcript including choices, measurement outcomes and any classical randomization. The unnormalized forward state and the backward effect are Hermitian elements in the span of permutations, since the Kraus operators are combinations of permutations. On three carriers the real symmetric part lies in the span of
$$
          I,\quad S_{12},\quad S_{23},\quad S_{13},\quad H .
$$
The purely imaginary part is a real multiple of $L$. This follows by pairing each permutation with its inverse. The two end operators therefore have the form $M+e_1 aL$ and $N+e_2 bL$, with $M,N$ real symmetric and $a,b$ real. Classical adaptation still has this form on each specified branch. One-sided phase access makes $a$ or $b$ zero.

The [indistinguishable alternatives](Cost.md) there mix each triple with its entrywise conjugate. This preserves the target values and cancels all pairings of one real symmetric operator with one purely imaginary operator. Their real tables agree. Their $L,L$ entry is multiplied in every branch by $\rho(Z)$ after averaging over the signs. Thus $\eta=0$ destroys all distinctions between those alternatives, including for an adaptive reader. This reasoning uses probabilities of full transcripts before selection of any outcomes.

### Even fixed triples can hide the difference

The following pair avoids any mixing with the conjugate device. It also separates the role of the *apparatus* conjugation from the assumption of a fluctuating stage.

Take $A=I$. Choose unit quaternions on the leading two-dimensional block of $B,C$, with scalar parts $b=-3\sqrt{10}/16$ and $c=-\sqrt{10}/16$ and mutual dot product $h=\pm1/2$. Both choices exist since $1-b^2-c^2-h^2+2bch\ge31/128$. In the remaining $r=D-2$ slots take scalar entries on $B$ in pairs $1,-1$, with one final $u=(3+i)/\sqrt{10}$ if $r$ is odd. On $C$ take $i$ times those same scalar entries. With $s=r\bmod 2$, the three relative traces are
$$
      2b+su,\qquad 2h+ir,\qquad 2c+s\overline{iu}.
$$
Their squared magnitudes agree for the two alternatives. The first and third multiply to **exactly** $4bc$ since $2cu+2b\overline{iu}=i$. Thus the complex trace product changes by the real number $8bc=15/16$ when going from minus to plus. The complex reverse trace is real, equal to $D-4(1-b^2-c^2-h^2+2bch)$ by the [qubit commutator calculation](Fixed.md), and changes by $-15/16$.

Consequently the real symmetric table is the same by [Three](Three.md). The mixed entries with $L$ are also identical. Against identity or a swap the two cycle contractions entering their difference are equal real numbers. Against $H$ only imaginary parts of the complex trace product and reverse trace enter, by expanding both cycles. Those imaginary parts agree. The only distinct entry is $L,L$, whose unnormalized difference is $15/16$. All the stated targets differ. With $\rho=0$ almost surely, every full transcript has identical probability under the two fixed alternatives. The two ends may even have nonzero individual mean signs.

### Allowing up to two bypasses under drift

Multiply all three active outputs by the same fresh Haar unitary. This does not change any target. As in [Three](Three.md), after averaging the backward effect is invariant under collective rotations of the active and bypass slots separately. On at most two bypasses the only invariant basis elements required are identity and swap, both real symmetric. The averaging commutes with conjugation because Haar measure is invariant under it. Thus each active coefficient has the form $N+e_2 bL$ above. Contracting the incoming operator against the corresponding real bypass factor gives a Hermitian active invariant of form $M+e_1aL$. Apply the same two tables term by term. This proves necessity for up to two bypasses in this drifting problem. Three suffice by ignoring complex control. No fixed-frame claim for positive bypass count is needed here.

## 4. Trial cost of a partially retained sign

Count each fresh draw of the signs and its label as one trial, including any draw the reader chooses to discard. Free advance screening of labels would be another resource. Under the sign model and no bypasses, consider arbitrary independent triple draws with a fixed common law. Let $0<\varepsilon\le1/12$ and $0<\delta\le1/3$. The minimax trial count for any one of $\mathbb E\Delta,\mathbb E K,\mathbb E T$ to absolute error $\varepsilon$ with failure probability at most $\delta$ is

```math
       \Theta\!\left(\frac{D^6}{\eta\varepsilon^2}\log(1/\delta)\right)
       \qquad(0<\eta\le1).
```

For $\mathbb E J$ replace $D^6$ by $D^4$. These are worst-case ensemble statements. They need not describe the cost for two promised devices or a fixed triple.

**Upper bound.** The estimator $Y$ has second moment $4d^2/\eta$. In an independent trial take an adjacent-parity sign of mean $h$. Multiplying this sign by $d$ and adding or subtracting $Y/2$ estimates $T$ or $K$. Its second moment is at most $4d^2/\eta$ by $(a+b)^2\le2a^2+2b^2$. For any of the three targets, average at least $16d^2/(\eta\varepsilon^2)$ such samples in a group. Chebyshev's inequality bounds the probability of an error greater than $\varepsilon$ by $1/4$. With an odd number $m$ of independent groups the median fails only if at least half fail. Applying Markov's inequality to three raised to the number of failed groups bounds this probability by $(\sqrt3/2)^m$. Choose $m\ge\log(1/\delta)/\log(2/\sqrt3)$. For $J$ use tolerance $D\varepsilon$ for $K$. This procedure avoids a second inverse power of $\eta$ when only a small proportion of labels are informative.

**Lower bound.** Use the ensemble pair $\mathcal E_\pm$ from [Cost](Cost.md), where $r_0=\lfloor D/2\rfloor$ and $\ell=d-D$. Their channel difference is proportional to $M\mapsto L\mathrm{Tr}(LM)$ and each has a half-weight completely depolarizing component. With perfect controls, the probability difference of any branch is bounded by $\alpha$ times its probability under that half-weight component alone, where
$$
                  \alpha=6dr_0\theta/\ell^2 .
$$
For clarity, the channel difference is $(4r_0\theta/\ell^2)L\mathrm{Tr}(LM)$. For positive input and effect, use $`\|L\|_\infty^2=3/4`$ and divide by $\mathrm{Tr}(M)\mathrm{Tr}(N)/(2d)$ for the depolarizing component. This applies also to subnormalized inputs. Conjugating either endpoint preserves this component. The difference alone picks up the product $e_1e_2$ because $L$ is purely imaginary. Conditional on $Z$ the absolute probability difference is therefore bounded by $\alpha|\rho(Z)|$ times the minus probability. This holds for every branch even if its controls depend on $Z$ and the earlier transcript.

Under the minus experiment the one-trial likelihood ratio has mean 1 and conditional second moment at most $1+\alpha^2\rho(Z)^2$. Integrating over the fresh label and iterating over $n$ trials bounds the second moment of the total likelihood ratio by $(1+\alpha^2\eta)^n$. The Cauchy–Schwarz testing argument in [Cost](Cost.md) then requires
$$
 n\ge\frac{\log((1-\delta)^2/\delta)}{\alpha^2\eta}.
$$
Choose $\theta=2\varepsilon/r_0$ for $\Delta$, $4\varepsilon/r_0$ for $K,T$, and $4D\varepsilon/r_0$ for $J$. Each lies in $(0,1]$ and gives a gap of $4\varepsilon$. This matches the upper orders.

**How accurately must we predict the memory?** The normalized fidelity $F$ has two different regimes. Write $S_0$ for the sum of the three squared pair traces, reserving $S$ for the swap. By [R481](../Draft-R481/Six.md),

```math
 \begin{aligned}
 6\ell\,\mathbb E F
 &=d-5D+D\mathbb E S_0+dh+\tfrac32\mathbb E\Delta\\
 &=d-5D+D\mathbb E S_0+4dh-3\mathbb E K .
 \end{aligned}
```

The first formula gives an estimator with second moment bounded by a universal constant times $1/\eta$ for positive $\eta$. Use $Y$ for $\Delta$ and a uniformly selected pair's parity product times $3D^2$ for $S_0$. The other terms divided by $6\ell$ are uniformly bounded. Median amplification as above therefore costs $O((\eta\varepsilon^2)^{-1}\log(1/\delta))$. For $\varepsilon\le r_0/(8\ell)$ this order is necessary. The same alternatives have identical pair data and $h$ and a fidelity gap $r_0\theta/(2\ell)$. Take $\theta=8\ell\varepsilon/r_0$ so the gap is $4\varepsilon$ and $\alpha=48d\varepsilon/\ell$.

When $\varepsilon\ge D/\ell$, even total loss of sign information is tolerable for this accuracy. Omitting $K$ in the second formula incurs bias at most $D/(2\ell)\le\varepsilon/2$. The other terms can be estimated to the remaining tolerance with $O(\varepsilon^{-2}\log(1/\delta))$ trials using only real swap measurements. The identity-versus-random mixture argument in [Cost](Cost.md) makes this order necessary on the stated range $\varepsilon\le1/12$. The two regimes locate the change at scale $D^{-2}$ up to constants. The bounds leave an interval of intermediate tolerances. Exact identifiability and useful prediction at a specified tolerance can differ.

**A record measured in bits.** If $W=e_1e_2$ is fair, the mutual information in bits between $W$ and $Z$ satisfies
$$
 \frac{\eta}{2\ln 2}\le I(W;Z)\le\eta.
$$
Indeed the posterior probability of a positive product is $(1+\rho(Z))/2$. Substituting into the binary entropy formula gives the expectation of
$\sum_{n\ge1}\rho^{2n}/[2n(2n-1)\ln2]$. This series follows by integrating the power series for the inverse hyperbolic tangent and by continuity at the endpoints. Its positive coefficients sum to 1. Retain the first term for the lower bound and use $\rho^{2n}\le\rho^2$ for the upper bound. In this specific fair-product model the worst-case trial cost is therefore inversely proportional, up to constants, to the information per trial about the relative sign. A physically locked product can be known without storing any such bit. The fair-product proviso matters.

## 5. A comparison and checks

At ideal angles with perfect relative orientation the single-sample magnitude for $\Delta$ is $2D^3$. At $D=6$ this is 432, compared with the [four-row real protocol](Cost.md) bound $519264/37$ using three extra carriers. Both scale as $D^3$. These are estimator ranges for two different control assumptions. The comparison supplies neither a hardware cost model nor an experimental speedup.

[The script](phase.py) checks the fixed pair at dimensions 2 through 7, the coefficient differences by rational arithmetic, a noisy record with zero unconditional sign product mean, and 128 direct projective readouts plus 32 identity calibrations. These are synthetic checks. The lower bounds rely on the specified sign errors, classical intertrial memory and a single visit to a hidden draw. A second independent phase standard, stored quantum correlations, extra visits, or control errors coupled to the motion would require a fresh analysis.

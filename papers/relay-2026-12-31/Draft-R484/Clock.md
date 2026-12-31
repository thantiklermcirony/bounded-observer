# How long must the observer wait to test a protected memory?

**Daniel John Murray · Bounded Observer · R484 · 31 December 2026 · Written theorem and finite checks**

[Main paper](Main.md) · [What a protected memory means](../Draft-R481/Capacity.md) · [Direct calculations](clock.py) · [Transcript](clock.txt)

There are two ways of testing the same memory. One recycles two carriers. The other compares several independently travelling carriers in parallel. The second uses more hardware but gives a **monotone upper bound** on the lasting signal at every finite time. A sufficiently small reading rules out the memory even if the observer has no estimate of the time needed for mixing. A large reading can be temporary.

## The clock and the target

The same finite set of reversible $D$-level motions is available at every step. Assume a symmetric random step, meaning that each matrix and its inverse have the same probability, with probability at least $1/2$ on identity. The support generates the histories under study. Every new word uses independent steps. Time $t$ counts steps, including idle ones. This extra assumption makes the finite-time conclusions particularly simple. It applies, for example, to randomly chosen involutions with an extra fair decision to stay put.

In the [R481 decomposition](../Draft-R481/Capacity.md) the action is a direct sum of inequivalent sectors with motion dimension $n_i$ and repetition count $m_i$, so $D=\sum_i n_i m_i$. A single protected quantum memory of dimension $k$ exists exactly when some $m_i\ge k$, under the encoding, decoding and hidden-history assumptions there. This is about existence. Detecting capacity by swap tests does not in itself implement the requisite encoder.

For $2\le k\le D$ put

```math
 r=2k-1,\qquad P_k(x)=x\prod_{j=1}^{k-1}(x^2-j^2),\qquad
 a_*=\frac{\sum_i n_i^{2-r}P_k(m_i)}{P_k(D)}.
```

Every summand is nonnegative on integer multiplicities, vanishing precisely below $k$. The minimum **positive** value in dimension $D$ is

```math
 \boxed{\tau_k=\frac{(2k-1)!}{\lfloor D/k\rfloor^{2k-3}\,P_k(D)}}.
```

Indeed $P_k(k)=(2k-1)!$, $P_k$ increases from there and any contributing $n_i$ is at most $\lfloor D/k\rfloor$. To attain equality use one sector of size $n=\lfloor D/k\rfloor$ with multiplicity $k$. Give the remaining $`D-nk<k`$ dimensions an inequivalent trivial action. For $n>1$ a cyclic shift and a diagonal with all distinct $`n`$th roots of unity generate the full matrix algebra on that sector. A matrix commuting with the diagonal is diagonal and commuting also with the shift makes it scalar. At $n=1$ use a minus sign on the first sector to distinguish it from the remainder. Add the inverses and identity to the sampling alphabet.

For qubits as the memory target, $\tau_2=6/[\lfloor D/2\rfloor(D^3-D)]$. At $D=4$ this is $1/20$. In the two four-level examples of the comparison of all word pairs, commuting independent sign flips give zero while a noncommuting qubit action with multiplicity two attains this minimum.

Write $M(X)=\mathbb E_g[gXg^\dagger]$ on the Hilbert space of matrices with Hilbert–Schmidt inner product. Symmetry makes $M$ self-adjoint. Laziness puts its spectrum in $[0,1]$ because $2M-I$ is an average of unitary conjugations. Its fixed space is the commutant $\mathcal B=\bigoplus_i I_{n_i}\otimes M_{m_i}$. Indeed the mean squared displacement of $X$ is $2\langle X,(I-M)X\rangle$. Write $P$ for the orthogonal projection onto $\mathcal B$ and $`\rho=\|M-P\|_{2\to2}<1`$. Then $`\|M^t-P\|_{2\to2}\le\rho^t`$, with $0^0=1$. This mixes the conjugation action. The distribution of words need never approach a continuous Haar measure in total variation.

## An alternating comparison

Define $A$ on $r$ slots, numbered $0$ through $r-1$, by the trace pairing
$$
 \mathrm{Tr}\big[A(X_0\otimes\cdots\otimes X_{r-1})\big]
 = \sum_{\pi\in S_{r-1}}\mathrm{sgn}(\pi)
    \mathrm{Tr}(X_0 X_{\pi(1)}\cdots X_{\pi(r-1)}).
$$
Equivalently take the corresponding signed sum of full permutation cycles with slot zero written first, using the convention that closes each cycle in the displayed order. Reversing every cycle only changes an overall sign. Because $r$ is odd, cyclic shifts are even permutations and the displayed form is alternating in **all** $r$ arguments. Inserting an identity gives zero, since the trace of a fully alternating product of even length cancels by cyclic shift. Transpose reverses the order of the $r-1$ moving labels, so $A^T=(-1)^{k-1} A$. At $k=2$ this is the difference of opposite three-cycles up to sign.

**Norm lemma.** In any positive dimension $d$,

```math
                          \|A_d\|_2^2=(r-1)!\,P_k(d).
```

Expanding the squared norm pairs full cycles. Each term is a sign times $d$ to the number of cycles of their relative permutation, by counting fixed index strings. The polynomial has degree $r$ and leading coefficient $(r-1)!$ from identical cycles. All powers are odd because the relative permutation is even.

For completeness, its roots $1,\ldots,k-1$ follow by the exterior algebra proof of the Amitsur–Levitzki identity. See [Procesi](https://arxiv.org/abs/1308.2421) for context. For arbitrary $d$-by-$`d`$ matrices $X_j$, let $Z=\sum_{j=1}^{r-1}\theta_j X_j$ with independent anticommuting exterior generators. Each trace $`\mathrm{Tr}\,Z^{2h}`$ for $h>0$ is zero since moving the first odd entry of each index cycle past the remaining odd number of entries changes the sign. The entries of $Z^2$ are in the commutative even subalgebra. Newton identities in characteristic zero now give characteristic polynomial $x^d$ for $Z^2$. Cayley–Hamilton yields $Z^{2d}=0$. For $`d<k`$ the coefficient of $\theta_1\cdots\theta_{r-1}$ in $Z^{r-1}$ vanishes. This coefficient is the alternating product in the display for $A$. Therefore $A_d=0$ by the nondegenerate trace pairing. Oddness supplies the negatives and zero, exhausting the roots. This proves the norm lemma.

## Why a finite reading is an upper bound

Apply $r$ independent words of length $t$, one per slot. The normalized correlation is

```math
 a_t=\frac{\langle A,(M^t)^{\otimes r} A\rangle}{\|A\|_2^2}.
```

It starts at one. In an orthonormal matrix eigenbasis of $M$ it is a sum of terms $w_\alpha x_\alpha^t$ with $x_\alpha$ products of $r$ eigenvalues, nonnegative weights summing to one. The mass at $x_\alpha=1$ is the squared norm fraction of $P^{\otimes r}A$.

To evaluate that mass, use orthonormal matrix units $I_{n_i}/\sqrt{n_i}\otimes E_{ab}$ in each block of the commutant. Mixed blocks have zero trace product. Within one block the alternating trace pairing is exactly the dimension-$`m_i`$ one multiplied by $n_i^{1-r/2}$. Squaring and using the norm lemma proves that the mass at one equals $`a_*`$. If all but one argument lie in $\mathcal B$, the trace pairing in the last variable is given by a matrix in $\mathcal B$, since this is a star algebra. It vanishes on $\mathcal B^\perp$. Thus any nonconstant mode of nonzero weight contains at least **two** decaying factors. In particular

```math
              0\le a_t-a_*\le(1-a_*)\rho^{2t},\qquad a_{t+1}\le a_t .
```

One may hold the pivot slot fixed and send just $r-1$ independent words. The same proof gives the same limit and the weaker error $`(1-a_*)\rho^t`$.

This is an observable in the local real swap model with temporary extra carriers. Use [the synthesis of real symmetric permutation combinations](../Draft-R483/Bundle.md) to prepare $A\otimes A$ in the signed sense, using two groups of $r$ carriers. Keep one group untouched. Use the same signed effect at the end and divide the resulting correlation by $`\|A\|_2^4`$, restoring the known preparation factors. The transpose signs cancel in the paired operator. A signed observable refers to a linear combination of physical branch records.

One conservative bound on the absolute score is

```math
 B_A=\left[D^{2u}2^{h-1}21^{h/2}\right]^2
       \frac{((r-1)!)^4 D^{2r}}{\|A\|_2^4},
 \qquad h=2(r-2),\quad u=2(r-3).
```

To see it, average over the two chosen cycles with sign and replace each product by its symmetric half-sum. This represents $A\otimes A$ divided by $((r-1)!)^2$. Form the two cycles using $h$ disjoint triples joined by $u$ swap contractions as in the synthesis proof. In the symmetric half-sum the surviving terms have an even number of skew triples. There are $2^{h-1}$ choices. Each symmetric triple has unit weight and each pair of skew triples $(Q/2)\otimes(Q/2)$ costs at most $84/4=21$ by [R483](../Draft-R483/Main.md). A preparation has mixed normalization $D^{-3h}$ before restoring $D^{2u}$ to get $D^{-2r}$. In a readout the reverse joins each add a mixed swap pair with factor $D^{-2}$, again restored by $D^{2u}$. These costs suffice by randomizing proportionally to absolute weights. The result guarantees access at finite cost. The size of the bound makes this a poor default implementation.

**Finite exact time without a mixing promise.** Alternation kills coefficients with any repeated eigenvector. Choose identity as one eigenvector, which also cannot occur in a surviving coefficient. Thus there are at most $L=\binom{D^2-1}{r}$ distinct products of eigenvalues carrying mass in the all-moving experiment. For exact means through time $2L$,

```math
 a_*=\min_{\sum_{j=0}^L c_j=1}\ \sum_{i,j=0}^L c_i c_j a_{i+j},
 \qquad c_j\in\mathbb R.
```

Every polynomial $p(x)=\sum c_jx^j$ with $p(1)=1$ leaves the mass at one intact when integrating $p^2$. A product of linear factors vanishing at every distinct other occupied point, rescaled to take value one at one, attains the bound. The coefficients can become arbitrarily large. Even a lower-degree trial polynomial gives an upper bound for exact data. With simultaneous time-reading errors at most $\eta$, add $\eta(\sum |c_j|)^2$ for a valid conservative upper bound.

**If a gap is known.** For $0<\rho<1$ take $b=\rho^2$ and let $T_s$ be the Chebyshev polynomial with $T_s(\cos\theta)=\cos(s\theta)$. Use a signed mixture of clock lengths $0$ through $s$ with coefficients of
$$
                 p_s(x)=\frac{T_s(2x/b-1)}{T_s(2/b-1)}.
$$
The filtered mean differs from $`a_*`$ by at most $1/T_s(2/b-1)$ since all decaying points lie in $[0,b]$. This can shorten the longest word since $`T_s(y)=\cosh(s\mathrm{arcosh}\, y)`$ for $y\ge1$. The price is multiplying $B_A$ by $T_s(2/b+1)/T_s(2/b-1)$. This is the absolute coefficient sum, obtained by evaluating at minus one in magnitude since all roots are positive. Each trial uses ordinary forward clock time.

## A cheaper implementation with two simultaneous carriers

In the [main paper](Main.md) write $F$ for the Haar mean of $`\overline{\mathrm{Tr}\,U}\,U`$ and $C$ for that of $UVU^\dagger V^\dagger$ with independent draws. On block $i$ these act by $m_i/n_i$ and $1/n_i^2$ respectively. Thus

```math
 a_*=\frac{\mathrm{Tr}\,\prod_{j=1}^{k-1}(F^2-j^2 C)}
                 {D\prod_{j=1}^{k-1}(D^2-j^2)}.
```

A block of type $F$ uses a fresh mixed second carrier, a swap sign, one random word applied to the first carrier and a second swap sign. Type $C$ adds another independent word and one more swap sign. Discard the second carrier after each block and retain the first. Multiply all signs. In the Haar experiment the expected reading from $p$ first-type and $q$ second-type blocks is $z_{pq}=\mathrm{Tr}(F^p C^q)/D^{1+p+q}$.

**Finite replacement bound.** Replace every word by an independent length-$`t`$ walk. If the modified mean is $z_{pq}(t)$, then
$$
                 |z_{pq}(t)-z_{pq}|\le(p+2q)\rho^t.
$$
Use the normalized Hilbert–Schmidt norm on each matrix space and represent states relative to the maximally mixed state, so initialization and reading the normalized trace both have norm one. Adding an identity is isometric, and discarding by normalized partial trace is its adjoint. The signed swap update $X\mapsto(SX+XS)/2$ is contractive by the triangle inequality. Conjugation averages, including those on a single factor, are contractive. Replacing one word average changes the operator by at most $\rho^t$, even tensored with identity on the other matrix space. Telescope over all word occurrences. No centrality of the actual intermediate signals is assumed.

For the displayed polynomial, independently at each $j$ choose two $F$ blocks with probability $D^2/(D^2+Dj^2)$ or one $C$ block otherwise. Apply a minus sign for the latter. Multiply the final sign by
$$
                 B_k=\prod_{j=1}^{k-1}\frac{D^2+Dj^2}{D^2-j^2}.
$$
Expanding gives the required expectation for Haar words. Every term uses $2k-2$ words. At finite time the bias is bounded by $(2k-2)B_k\rho^t$.

**Two-level memory has an extra guarantee.** At $k=2$ this two-carrier mixture has mean exactly the pivot-fixed alternating correlation even at finite $t$. For independent inversion-symmetric words $U,V$, the expectation of the two $F$ blocks is the mean of

```math
     \mathrm{Re}\big(\mathrm{Tr}\,U\,\mathrm{Tr}(U^\dagger V)
                       \overline{\mathrm{Tr}\,V}\big)/D^3 .
```

Indeed the first block leaves the relative operator $`(\overline{\mathrm{Tr}\,U}U+\mathrm{Tr}\,U\, U^\dagger)/(2D)`$ and the second block reads its normalized trace pairing with the same expression for $V^\dagger$. Conditional on the words this pairing contains two terms, the displayed term and its version with $V$ replaced by $V^\dagger$, each with weight one half. They agree in expectation by inversion symmetry. The $C$ block has the corresponding averaged reverse trace $`\mathbb E\mathrm{Re}\,\mathrm{Tr}(UV^\dagger U^\dagger V)/D^2`$ by expanding the three signed swaps and using the same symmetry. Combining the blocks gives [the R482 difference](../Draft-R482/Moving.md) for the triple $I,U,V$, divided by $D^3-D$. By the cycle contraction this is precisely the pivot-fixed reading. Thus $B_2=D/(D-1)$ suffices for the monotone upper test. No such identification at finite $t$ is needed for the higher thresholds.

## Statistical decision and its boundary

With known $\rho<1$ choose $t$ so $(2k-2)B_k\rho^t\le\tau_k/4$. For independent trials of the two-carrier mixture a sufficient number is
$$
          N=\left\lceil32 B_k^2\tau_k^{-2}\log(2/\delta)\right\rceil .
$$
The [bounded-score estimate](../Draft-R482/Cost.md) puts the sampling error below $\tau_k/4$ except with probability at most $\delta$. Comparing the estimate to $\tau_k/2$ then decides whether a $k$-memory exists, including under the worst nonzero sector allocation. At $D=4,k=2$ the sufficient upper budget at five percent failure is fewer than 84,000 trials. Sharper constants or different measurements may improve it. For either alternating experiment a one-sided test needs no gap promise. If the measured reading plus its valid sampling radius lies below $\tau_k$, a lasting $k$-memory is ruled out at that confidence level.

There is no uniform finite horizon and nonzero error tolerance sufficient for deciding both ways, even at $D=2$. Give identity probability $1/2$ and the two diagonal rotations $\mathrm{diag}(1,e^{\pm i\theta})$ probability $1/4$ each. At zero angle one qubit survives. At every sufficiently small nonzero angle the two characters are distinct, leaving only classical labels. The all-moving $k=2$ reading is $[(1+\cos\theta)/2]^{2t}$ since the alternating tensor on the three traceless directions uses two off-diagonal factors and one diagonal factor. It approaches one at any fixed time as $\theta\to0$. More generally every finite fixed experiment has continuous outcome probabilities in $\theta$, so even adaptive protocols of bounded size cannot uniformly resolve this jump with a fixed advantage. The exact-moment formula and the known-gap guarantee escape different sides of this limitation.

## Finite tests

The [script](clock.py) computes the cycle-norm polynomial through $k=5$, enumerates 14,943 sector and threshold cases through $D=12$, propagates the full alternating tensors through $k=3$ in small models and compares 600 two-carrier moments with their bounds. It checks the special two-carrier equality, 27 signed-clock budgets and the slow rotation example. [Output](clock.txt) is model evidence. General identities, limit arguments and sample bounds here are written proofs.

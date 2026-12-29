# One memory bit can test the whole finite generator

**Daniel John Murray · R396 · Mathematical draft · 29 December 2026**

[Guide](README.md) · [The finite contact bound](Contact.md) · [The earlier price theorem](../Draft-R394/Pairs.md) · [Previous memory read](../Draft-R395/Memory.md) · [Checks](return_test.py) · [Output](return_test.txt)

An observer must leave the system behind. Each recorder can touch only its own clock and the last inspection sees just one recorder. How much can that observer establish? In this model the full price curve survives. There is a second conclusion. With positive available polarization, at any fixed finite size the exact minimum of **one randomized return probability** selects the intended Hamiltonian up to its irrelevant energy origin. Its value to ordinary finite precision can still leave extensive ambiguity.

One probability here means a mean over preparations and contact settings. One launch produces one bit. Exact knowledge of the probability is an ideal limit. A central part of the calculation is how badly that distinction can matter.

## 1. What is supplied

There are $n$ source qubits $S_i$ and $n$ reader qubits $R_i$. Their preparations are the tracial source and an independent product of reader bits of Bloch length at most $p\in[0,1]$. Write $Z$ for a Pauli sign and $\omega_r=(I+rZ)/2$. With $G>0$ set
$$
 A_0=-G\sum Z_{S_i},\qquad B=-G\sum Z_{R_i}.
$$
The unknown generator $A$ is any Hermitian matrix on exactly the stated source space. No bandwidth, commutation or interaction order is required. Use the same $A$ at every setting. Each run uses one fixed generator $A+B+\sum K_i$, each contact supported only on $(S_i,R_i)$, with $\sum\mathrm{osc}(K_i)/2\le\eta$ for fixed $\eta>0$. Oscillation is spectral width. Use thermal units and natural logs.

Let $T>0$ be the inspection time. For the asymptotic result use deadlines $T_n$ with $\log(1+T_n)=o(n)$ and $\eta T_n/n\to a\in[0,\infty]$. Only one reader bit is measured at $T_n$. No interim intervention, shared contact, access to the source after the run or additional physical ancilla is needed. The test still presupposes reproducible launches, a calibrated reference phase at inspection and control over the matched contacts and their signs.

The price of the source is its initial excess free energy $C(A)=D(2^{-n}I\Vert\tau_A)$ with $`\tau_A=e^{-A}/\mathrm{Tr}\,e^{-A}`$. The reference price is $n\log\cosh G$. This question about a least compatible price makes no assumption that a world minimizes it.

## 2. The experiment

Choose $`0<r\le p`$ with $r<1$, $1\le k\le n$, an ordinary exchange angle $\theta>0$ and $0<\lambda\le1/8$. Require $k\theta\le\eta T$ and $(k-1)\theta+\lambda\le\eta T$. Use $W_i$ for the two-qubit SWAP, a Hermitian involution with half-width one. Swapping two states conserves their sum of signs.

1. Choose a uniform $k$-subset $X$ of the pairs, and a uniform marked pair $i\in X$.
2. Use $K_j=\theta W_j/T$ on $X$ except at $i$. Use zero elsewhere except at $i$. All unmarked reader bits start in $\omega_r$.
3. On the marked pair use $K_i=\pm\lambda W_i/T$ with equal probabilities. Independently choose one of the three Pauli axes uniformly and one of its two orientations uniformly. Give $R_i$ the chosen Bloch vector of length $r$.
4. At $T$ measure $R_i$ along that oriented axis advanced by its **known bare** rotation under $B$. Score one when the result is positive.

Thus the only special bit still has exactly one contact. When $p=\tanh G$, use $r=p$. Only this bit needs a change from its thermal preparation. The extra bare preparation cost is bounded by $2Gr$ because its entropy is unchanged. The interaction changes the joint preparation price by at most $2\eta$. Random choices, wiring, resets and the readout clock are additional resources.

**Finite theorem.** Write $P_A$ for the mean score. For every permitted generator,
$$
 \boxed{P_A\ge P_0=\tfrac12+\tfrac r2\cos^2\lambda,\qquad
 P_A=P_0\ \Longleftrightarrow\ A=A_0+cI.} \tag{1}
$$
The inequality points toward *more* memory of the input in the rival. The reference transfers the greatest amount allowed by this particular averaged test. Individual settings need not order the generators that way. To identify the law at finite size it suffices to take $k=1$. Larger $k$ will be essential for a useful large-system price at modest precision.

## 3. Why equality selects the generator

For fixed $X,i$ omit the marked contact, call the resulting generator $H_{-i}$, and set
$$
 W(v)=e^{ivT H_{-i}}W_i e^{-ivT H_{-i}},\qquad 0\le v\le1 .
$$
The reader $R_i$ now evolves freely and separately. In this interaction picture the physical measurement is simply along the initial axis. Purify the rest of the preparation and use a mathematical Bell pair for $R_i$ and a spectator, giving a unit vector $x$. It implements a tracial input at $R_i$ for the calculation. No Bell state is installed. Define

```math
 V_{Xi}=1-\left\|\int_0^1 W(v)x\,dv\right\|^2
 =\tfrac12\int_0^1\!\!\int_0^1 \|(W(v)-W(w))x\|^2\,dv\,dw .
```

Let $\bar V$ denote its uniform mean over $X,i$. The [contact lemma](Contact.md) proves
$$
 \boxed{\tfrac{r\lambda^2}{3}\bar V\le P_A-P_0
 \le r\lambda^2\bar V.} \tag{2}
$$
There is no limiting derivative in this estimate. Both signs of one nonzero angle suffice.

Every physical input used to compute $V_{Xi}$ is full rank, so a zero squared norm implies the operator itself vanishes. At equality each $W(v)$ is constant by continuity. Its derivative at zero implies $[H_{-i},W_i]=0$. The reference field sum and all other contacts commute with $W_i$, hence $[A-A_0,W_i]=0$. Conjugating by SWAP replaces the source site by its independent reader site. In the Pauli expansion of $A-A_0$, every nonidentity factor on $S_i$ must therefore vanish. Every site occurs with positive probability. Only the scalar remains. The converse is immediate.

This is an exposed extremum at a known reference. It does not recover an arbitrary generator from one real number. Missing sites, an unknown number of hidden degrees of freedom, drifting preparations or changing the law with the setting invalidate this identification argument.

## 4. From the observed weak contact to the ordinary exchange

The key issue is whether near equality controls a **different**, much stronger interaction. Fix the subset $X$ and imagine the ordinary run with $\theta W_j/T$ on *every* selected pair and every reader initialized in $\omega_r$. This is a comparison in the proof. It requires no additional measured outcomes. Denote its states at normalized time $v$ by $\rho_X(v)$ for the rival and $\sigma_X(v)$ for the reference.

For any $i\in X$ remove its ordinary contact and work again in the preceding interaction picture. The propagator $U(v)$ adding that contact solves $U'=-i\theta W(v)U$. Compare its action on $x$ with that of the constant matrix chosen at the **final** value $W(v)$ for this comparison. Variation of constants gives

```math
 e_i(v)=\|(U(v)-e^{-i\theta v W(v)})x\|
 \le\theta\int_0^v\|(W(s)-W(v))x\|\,ds. \tag{3}
```

For clarity the integrand before simplification contains $(W(s)-W(v))e^{-i\theta sW(v)}x$. The identity $(W(s)-W(v))W(v)=-W(s)(W(s)-W(v))$ moves the exponential to the left with opposite sign. It remains unitary. Cauchy–Schwarz and symmetry of the square give

```math
 \int_0^1 e_i(v)^2\,dv\le\theta^2 V_{Xi}.
```

In the original frame the comparison operation is exactly an ordinary partial swap **following** evolution with the marked contact absent. Undo that partial swap at time $v$ in the comparison of states. Its reference reader sign observable in the original frame is
$$
 L_i(v)=e^{-i\theta vW_i} Z_{R_i}e^{i\theta vW_i}.
$$
With the marked contact absent the reader's sign cannot change. Conditional on either initial reader sign, the probability of a wrong sign after the mathematical undo is bounded by the squared error of the two vectors in (3) on that input, by projecting orthogonally to its correct sign. The average of the two squared errors with equal weights is $e_i(v)^2$. Restoring the actual input weights multiplies this bound by at most $1+r$. Thus
$$
 |r-\langle L_i(v)\rangle_{\rho_X(v)}|
 \le 2(1+r)e_i(v)^2 .
$$
On idle sites set $L_i=Z_{R_i}$. There the difference is zero. None of these undo operations or joint observables is used at inspection.

The reference is product over pairs and its log density is a scalar plus $h_r\sum L_i(v)$ where $`h_r=\mathrm{atanh}\,r`$. Equal joint entropy by unitarity now gives the central stability conclusion

```math
 \boxed{\int_0^1 \frac{\mathbb E_X D(\rho_X(v)\Vert\sigma_X(v))}{n}\,dv
 \le 2h_r(1+r)\theta^2(k/n)\bar V =:D_*.} \tag{4}
```

The time integral is a proof device. The experiment reads only at $T$. No inference of uniform pointwise closeness from an integral has been made.

## 5. A finite price certificate

Write $I(q)=[(1+q)\log(1+q)+(1-q)\log(1-q)]/2$, $I(1)=\log2$ and
$$
 q(v)=r(k/n)\sin^2(\theta v).
$$
For $0<\delta\le1$ take $`d=D_*/\delta`$ or use the directly measurable upper bound
$$
 d=\frac{6h_r(1+r)\theta^2 k}{r\lambda^2 n\delta}(P_A-P_0).
$$
Then every rival obeys

```math
 \boxed{\displaystyle
 \frac{C(A)}n\ \ge\
 \frac1\delta\int_{1-\delta}^1 [Gq(v)-I(q(v))]\,dv
 -d-(G+h_r)\sqrt{2d}-\frac{\log(n+1)+2\eta}{n}.} \tag{5}
```

**Derivation.** Let $d_v=\mathbb E_X D(\rho_X(v)\Vert\sigma_X(v))/n$. For each subset the reference is product across pairs. The sum of the reduced pair divergences is bounded by the full divergence by subadditivity of entropy. Quantum Pinsker with natural logs and Cauchy–Schwarz thus bound the average trace norm of the pair marginal differences by $\sqrt{2d_v}$. This controls the mean source and reader signs separately. The reference source is $\omega_{r\sin^2(\theta v)}$ on active sites and tracial on others. Independence and commutation with the common field give the reference energy deposit $Gnq(v)$ in the reader. The rival source energy drop per site is at least $Gq(v)-G\sqrt{2d_v}-2\eta/n$ by conservation.

As in [R394, section 4](../Draft-R394/Pairs.md), the uniform average of the reference source outputs is bounded above by $(n+1)\omega_{q(v)}^{\otimes n}$ in positive order. To see this, include sites independently with probability $k/n$ and condition on the mode $k$. Its probability is at least $1/(n+1)$. By discarding the reader and setting label, the rival's average source output $\bar\rho_S$ therefore satisfies
$$
 D(\bar\rho_S\Vert\omega_{q(v)}^{\otimes n})\le nd_v+\log(n+1).
$$
Expand the logarithm and use the source sign estimate to bound $D(\bar\rho_S\Vert I/2^n)/n$ by $I(q(v))+d_v+h_r\sqrt{2d_v}+\log(n+1)/n$. Subtracting nonnegative $D(\bar\rho_S\Vert\tau_A)$ from $C(A)$ gives precisely the mean source drop minus that entropy deficit. Average over the terminal interval and use (4) and concavity of the square root to get (5). The same $A$ is required throughout.

## 6. The exact deadline curve

Let $`\theta_*\in(\pi/4,\pi/2)`$ solve $`\tan\theta_*=2\theta_*`$. Let $F$ be linear from $(0,0)$ to $`(\theta_*,\sin^2\theta_*)`$, then equal to $\sin^2 x$ up to $\pi/2$ and one thereafter. Set $`q_*=\min\{\tanh G,pF(a)\}`$.

A sequence passes when its maximum probability difference on the allowed reader-only tests tends to zero. Then

```math
 \boxed{\inf_{\rm passing}\liminf_n C(A_n)/n=Gq_*-I(q_*).} \tag{6}
```

The upper bound is attained even under arbitrary terminal measurements by the [R394 rare-sign construction](../Draft-R394/Pairs.md). That argument uses the product structure of the reference across pairs and a bound on the sign population transfer for any pair interaction. It applies without change to the present contacts.

For the lower bound choose $`0<r\le p`$, $r<1$. Take $x_n\le\min(\pi/2,\eta T_n/n)$ with $`rF(x_n)=\min\{\tanh G,rF(\eta T_n/n)\}`$. If $`x_n<\theta_*`$ put $`k=\lfloor nx_n/\theta_*\rfloor`$ and $`\theta=\theta_*`$. Otherwise put $k=n$, $\theta=x_n$. For $a,p>0$ these choices eventually have $k\ge1$, $`\theta\ge\theta_*`$ and allow $\lambda=1/8$ without any reserve. They give $q(1)$ within $O(1/n)$ of the desired value at $r$. As the single return probability approaches $P_0$, the error $d$ tends to zero for each fixed $\delta$. First take the lower limit in $n$, then let $\delta\downarrow0$ using uniform continuity in $v$. For $p=1$ let $r\uparrow1$ last. For $a=0$ or $p=0$ the lower bound is nonnegativity.

The result needs just one known inspection deadline, one choice of the small contact magnitude, a randomly selected preparation and an oriented binary read. The one probability for each size and chosen $r$ uses a large family of possible preparations. A statement about one launch or one fixed setting would be different.

## 7. Why exact identification and practical ambiguity coexist

For example take $G=1$, $p=\tanh1$ and $a=0.5$. In the large-system limit $`q_*\simeq0.27593`$ and (6) gives about $0.23736$ nats per site. The exact reference has about $0.43378$. For any fixed cut $q_c$ strictly between $`q_*`$ and $p$, the competitor

```math
 A_c=-G S+G(|S|-nq_c)_+,\qquad S=\sum_i Z_{S_i},
```

has strictly smaller limiting price than the reference. The gap in generators at full alignment is proportional to $n$. Its measured probability difference from the reference is strictly positive by (1) at each finite size where the change is nonscalar, yet exponentially small by the sign tail estimate. No size-independent lower bound on that probability difference is available.

With exact data, the test selects a calibrated finite generator. With realistic errors the meaningful deduction can instead be a sharp limit on a property shared by all surviving generators. The model prescribes the qubits, frequency, orientation, preparations, deadlines, reset supply and access to matched pairs. It does not derive those structures or explain the selection of the physical world.

[The one-contact variant](Rigidity.md) uses a different interaction and score. It gives exact identification with a single preparation axis and strong quantitative guarantees when interaction order is bounded. Its calculation assumes a tracial background. The argument here accommodates the polarized background needed to enforce the full deadline law.

The proofs are written arguments pending independent review. [The finite checks](return_test.txt) and [supporting formal statements](README.md) cover parts of the reasoning. No physical observations are claimed.

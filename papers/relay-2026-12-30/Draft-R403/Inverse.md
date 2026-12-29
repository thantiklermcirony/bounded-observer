# Can the record force the clock?

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written theorem**

[Forward history law](History.md) · [Network](Loops.md) · [Two-station reconstruction](../Draft-R402/Route.md) · [Checks](inverse.py) · [Results](inverse.txt)

Two observers record whether their signs change together. Suppose the current pair of answers and the waiting time suffice to predict the next pair, however the observers reached the current pair. Can the records tell them when one sign first begins to affect the other?

**Yes, under a specified physical model.** The first nonzero term in the covariance of their changes reveals the order and strength of the first nonzero commutator. A perfect joint parity at one delay, together with a zero individual return, then certifies full influence there. Counting frequencies in the records can establish the minimal motion of R402. This argument permits hidden dimensions and an arbitrary starting state. It depends on how the readings update that state.

## 1. Observations and assumptions

Use finite complex quantum mechanics, one time-independent Hermitian $H$, evolution $U(t)=e^{-itH}$ and $S(t)=U(t)^\dagger S U(t)$. Measure two fixed commuting Hermitian signs $A,B$ together. An answer $i=(r_i,s_i)$ has projector $P_i=(I+r_i A)(I+s_i B)/4$. Assume a **joint Lüders instrument**. Its unnormalized branch is $P_i\rho P_i$. In particular the measurement preserves the state inside the sector it reports. Between measurements the only operation is the specified free evolution, with no advance information about future waits.

Suppose the exact conditional probability of answer $j$ after a wait $t$ from answer $i$ is $K_t(i,j)$, the same after every possible history ending in $i$. This is a Markov condition *when a reading is made*. It imposes no equation $K_{t+s}=K_tK_s$. A reading can change later probabilities. Initially allow any state, with the same preparation rule across experiments. Section 5 gives a finite alternative with a stronger preparation assumption.

For each starting answer $i$, calculate the conditional means of the two change bits and their product,
$$
 a_i(t)=\sum_j K_t(i,j)r_i r_j,\quad
 b_i(t)=\sum_j K_t(i,j)s_i s_j,\quad
 p_i(t)=\sum_j K_t(i,j)r_i s_i r_j s_j .
$$
An unchanged sign has bit $+1$. Work within one connected component of the answers joined by nonzero transitions at any wait. Write a bar for the uniform average over its possible starting answers. Define
$$
 C_A=\overline a,\qquad C_B=\overline b,\qquad
 p=\overline{p_i},\qquad D=\overline{p_i-a_i b_i}.
$$
The subtraction is inside the average. Different initial answers may otherwise induce a false correlation. No form for the curves or choice of onset order has been imposed.

## 2. Why a Markov record forces a scalar in every accessible sector

Restrict to the span of supports of all possible states immediately after readings, including every history of positive probability. Each $P_j U(t)$ preserves this span. Summing over $j$ and taking $t=0$ when needed shows invariance under all the free unitaries and the $P_j$. Thus the span is reducing. On it, transitions of zero probability from a sector have zero amplitude from the entire sector, since the supports of the corresponding postmeasurement states span it. The same argument restricts to any connected component. Conclusions concern this accessible part only.

Fix a wait $t$ and a transition $i\to j$ of probability $a>0$. For a reachable state $\rho_i$ in the starting sector put
$$
 R=P_iU(t)^\dagger P_j U(t)P_i,\qquad \mathrm{Tr}(\rho_iR)=a.
$$
There are positive waits $s_n$ with $U(s_n)\to U(t)^\dagger$. Indeed compactness of the finite-dimensional unitary group gives arbitrarily large positive integer powers of $U(t)$ arbitrarily close to identity by taking differences of a convergent subsequence. Use one fewer power. At $t=0$ the claim is immediate.

The reverse transition probabilities $K_{s_n}(j,i)$ converge to some $b$, by evaluating them in a fixed reachable state in sector $j$. The Markov condition gives the same limit for every such state. For the path $i\to j\to i$ at waits $t,s_n$, the joint probability conditional on the starting state tends to
$$
 \mathrm{Tr}(\rho_i R^2)=ab.
$$
The operator square comes from the limiting branch amplitude $P_iU(t)^\dagger P_j U(t)P_i$. Nonnegative variance gives $b\ge a$. Starting in $j$ and taking waits $s_n,t$ gives the reverse inequality by the same argument, since $b>0$. Thus $a=b$ and $\mathrm{Tr}(\rho_i(R-aI)^2)=0$. This forces $R=aI$ on the support of each reachable $\rho_i$. Zero transitions give the same conclusion directly. We have proved
$$
 \boxed{P_i P_j(t)P_i=K_t(i,j)P_i.} \tag{1}
$$
Conversely (1) gives the Markov property after any reading that leaves the system in the reported sector on the accessible space. The inverse proof uses the stronger Lüders update.

For $a>0$ the matrix $P_j U(t)P_i$ has squared modulus $aP_i$ on the right and $aP_j$ on the left by the reverse argument. Hence all sectors in the component have equal rank. Consequently the uniform averages in section 1 compute normalized traces $\tau$ on this component,
$$
 C_A(t)=\tau(A A(t)),\qquad C_B(t)=\tau(B B(t)),\qquad
 p(t)=\tau(AB A(t)B(t)).
$$
These relations do not require the actual starting state to be tracial. Recurrence here establishes an exact implication using the full family of histories. It supplies no practical upper bound on the time needed to approximate the reverse wait.

## 3. A signed covariance measures the onset

Let $E_{\alpha\beta}$ be the simultaneous projections on matrices with conjugation signs $`\alpha,\beta\in\{+1,-1\}`$ under $A,B$ respectively. Explicitly,
$$
 E_{\alpha\beta}M=(M+\alpha AMA+\beta BMB+\alpha\beta ABMAB)/4.
$$
These are mutually orthogonal for the normalized trace inner product, and $E_{++}M=\sum_iP_iMP_i$. Write $X=A(t)A,\ Y=B(t)B$ and $`\langle X,Y\rangle=\mathrm{Re}\,\tau(X^\dagger Y)`$. Then $p=\langle X,Y\rangle$ by cyclicity. Equation (1) gives $E_{++}X=\sum_i a_i P_i$ and $E_{++}Y=\sum_i b_i P_i$. Also $X^\dagger=AXA$ and $Y^\dagger=BYB$. In a mixed parity sector one factor is Hermitian and the other skew-Hermitian, so their real inner product vanishes. We obtain
$$
 \boxed{D(t)=\langle E_{--}X,E_{--}Y\rangle.} \tag{2}
$$

Put $\mathcal D S=i[H,S]$ and let $r$ be the first order with $[\mathcal D^r A,B]\ne0$. The order is the same in reverse by
$$
 [A(t),B]=U(t)^\dagger[A,B(-t)]U(t).
$$
If no such order exists, analyticity gives $D\equiv0$. Otherwise $r\ge1$. Take $M_A$ to be the part of $\mathcal D^r A$ odd under $B$ and define $M_B$ symmetrically. In the order $r$ term of $A(t)^2=I$, all products of lower derivatives are even under $B$. Taking the odd part gives $`\{A,M_A\}=0`$. Thus $M_A$ and likewise $M_B$ are odd under both signs. Comparing terms of order $r$ in the translated commutator gives
$$
 2M_A B=(-1)^r(-2M_B A),\qquad
 M_A A=(-1)^{r+1}M_B B.
$$
Substituting into (2), with $`\|Z\|_2^2=\tau(Z^\dagger Z)`$, yields

```math
 \boxed{
 D(t)=(-1)^{r+1}\frac{\|M_A\|_2^2}{(r!)^2}\,t^{2r}+O(t^{2r+1}).
 } \tag{3}
```

The leading coefficient of $`q_{BA}(t)=\|[B,A(t)]\|_2^2/4`$ is the same in absolute value. Hence $D\equiv0$ exactly when the influence is absent. A positive leading covariance means odd onset order, a negative one even order. This is a statement near zero. Away from zero (2) gives $|D(t)|\le\sqrt{q_{BA}(t)q_{AB}(t)}$.

## 4. When the record fixes the minimal dynamics

Suppose at some $T>0$ we have $|p(T)|=1$ and every $a_i(T)=0$. By unit norm, $(AB)(T)=p(T)AB$. Hence $A(T)$ commutes with $AB$. Only the $++$ and $--$ parts are possible. The $++$ part vanishes by (1), so $A(T)$ anticommutes with both signs. Since $B(T)=A(T)(AB)(T)$, the same holds for $B(T)$. Full influence in both directions follows.

By (3) the number $`d=\tfrac12\mathrm{ord}_0 D`$ now exists. Count the distinct frequencies of $C_A,C_B$, including both signs and any zero. If both counts are $d+1$, the hypotheses of the [R402 reconstruction](../Draft-R402/Route.md) hold in both directions. Thus the two returns agree, the measured orbit is Clifford and
$$
 B(t)=B A(T)A(t+T),\qquad C_A=C_B=C,\qquad
 q_{BA}(t)=q_{AB}(t)=C(t-T)^2.
$$
The common return determines the tridiagonal derivative coefficients and the corresponding quadratic part of $H$ on the visible algebra. A generator commuting with that algebra and unobserved multiplicities remain free. By [History](History.md) the subsequent record has the complete change law

```math
 K_t(i,j)=\frac{1+(a+b)C(t)+ab\,[C(t)^2-C(t-T)C(t+T)]}{4},
 \qquad a=r_i r_j,\quad b=s_i s_j. \tag{4}
```

This also covers $d=1$, when both signs change together.

Conversely take the record (4) for a specified real even return $C$ of a symmetric finite probability measure with $N=d+1$ support points and a zero of order $d\ge1$ at $T$. Then $C(t+2T)=\sigma C(t)$ with $\sigma=(-1)^d$. Indeed the weights times $e^{i\omega T}$ annihilate powers of $\omega$ of degrees $0$ through $d-1$. The one-dimensional Vandermonde nullspace has entries proportional to $1/\prod_{\nu\ne\omega}(\omega-\nu)$, by interpolation of those powers. Thus the phases alternate between two opposite values. Reflection about zero makes the common squared phase $+1$ for odd $N$ and $-1$ for even $N$. In particular $p(T)=-\sigma$, $a_i(T)=0$ and $D(t)=-\sigma C(t-T)^2$ has order $2d$. Every reconstruction condition above follows from the record. The realization in [Loops](Loops.md) shows such records are attainable.

This equivalence concerns the given observed signs and the generator on their algebra. It presupposes finite quantum dynamics and calibrated waiting times. A classical device given the delay can sample (4) directly.

## 5. A finite list of exact probabilities suffices for a specified return

Now assume a **faithful** launch, so the state after the first reading is full rank on each nonempty sector. The following tests suffice even if Markov behavior for untested histories is unknown. Take the target $C,T,\sigma,N$ of (4), with frequency set $\Omega$. Define

```math
 \Lambda=\{\lambda\in\Omega+\Omega:\lambda\ge0,\ e^{i\lambda T}=-\sigma\},\quad
 M=|\Lambda|,\qquad L=\max(N,M-1).
```

Choose $\Delta>0$ with $\Delta/(2T)$ irrational and $L\Delta<2T$. For every possible starting outcome $i$, test the following probabilities conditional on that outcome.

1. At $2T$ the outcome is $\sigma i$ with certainty, where $\sigma i$ multiplies both labels by $\sigma$.
2. At $T$ the product of the two changes is $-\sigma$ with certainty.
3. At each $t=k\Delta$ for $1\le k\le L$, test the joint readings at $0,t,2T$. For each $j$ the probability of the first transition to $j$ is (4). The probability of going to $j$ and then to $\sigma i$ is its square. This square follows in the target model because $K_{2T-t}(j,\sigma i)=K_t(i,j)$.

By faithfulness the first test gives $P_{\sigma i}(2T)=P_i$. Indeed the former projector contains the latter for each $i$ and their ranks sum to the same dimension. The second test gives $(AB)(T)=-\sigma AB$. In the third test the limiting reverse wait from section 2 is unnecessary. The actual last projector in the initial frame is $P_i$, so the path probability is exactly $\mathrm{Tr}(\rho_i R^2)$ with $R=P_iP_j(t)P_i$. Equality to the squared first transition gives (1) at every tested lag.

For each sign $S=A,B$ the normalized trace return is now $C(k\Delta)$ at the sampled lags, since the block means all agree. Its actual frequency measure is positive, being formed from squared energy-basis entries of $S$ divided by dimension. The first test confines the frequencies to the lattice $e^{2i\omega T}=\sigma$. On that lattice $\omega\mapsto e^{i\omega\Delta}$ is injective. The actual spectral average of
$$
 \left|\prod_{\omega\in\Omega}(z-e^{i\omega\Delta})\right|^2,\qquad
 z=e^{i\omega_{\rm actual}\Delta},
$$
equals zero, since its Laurent coefficients use only moments of orders $-N$ through $N$ and the target average vanishes. Negative moments are conjugates of positive ones. Positivity confines the actual spectrum to $\Omega$. Vandermonde inversion then fixes its weights and extends $E_{++}S(t)=C(t)S$ to every real $t$ by applying the same inversion to matrix entries.

The product orbit $A(t)B(t)$ has frequencies in $\Omega+\Omega$. The second test restricts its nonnegative frequencies to $\Lambda$. Its normalized trace return is even. The predicted function $C(t)^2-C(t-T)C(t+T)$ is also even, lies in the same frequency set and changes by the factor $-\sigma$ under a shift by $T$. Both functions agree at $k=0,\ldots,M-1$ by the third test and normalization. The numbers $\cos(\lambda\Delta)$ for $\lambda\in\Lambda$ are distinct by irrationality, as the frequencies are integer multiples of $\pi/T$. The polynomials expressing $\cos(kx)$ in $\cos x$ have distinct degrees $k$, so these samples determine the entire cosine sum.

We have thus established the individual scalar compressions for all $t$ and the full trace product return. These alone suffice for (2) with $D=p-C^2$, since its derivation uses only the two individual compressions and the trace. Equations (3) and section 4 give the reconstructed motion. In turn [History](History.md) gives the complete joint transition rule at every delay for every preparation. No bound on hidden dimension or maximum frequency entered. The list uses exact probabilities and exact timing. It gives no uniform finite-precision certification.

## 6. A finite lower bound without an exact Markov law

For a separate check take a fresh maximally mixed state for every trial and retain the joint Lüders measurements. No spectral model, signed return, scalar sector compression or Markov property is needed. Choose a wait $t>0$.

* Read the pair at $0,t$ to obtain the mean product of both changes $p(t)$.
* Read at $0,2t$ to get the mean product $R_A$ of the two $A$ outcomes.
* Read at $0,t,2t$ to get the mean product $W_A$ of the outer $A$ outcomes, discarding both middle answers.

Define $k_A=2W_A-R_A$ and

```math
 u_A^*=\frac{1+R_A k_A+\sqrt{(1-R_A^2)(1-k_A^2)}}{2}.
```

Then

```math
 \boxed{q_{BA}(t)\ \ge\ p(t)^2-u_A^*.} \tag{5}
```

The same trials provide the reverse bound by exchanging the labels. For example $|p|=1$, $|R_A|=1$ and $W_A=0$ force full influence. Approximate values still give a quantitative lower bound. In applying it to finite data, one must take a lower bound over a simultaneous uncertainty region for the measured means.

To prove (5) work in the time frame of the middle read. Set $E=A(-t)$, $F=A(t)$ and $P=E_{++}$. The tracial first read weighted by its $A$ outcome leaves $A$ divided by dimension. The unread joint middle read acts by $P$. Hence
$$
 R_A=\langle E,F\rangle,\quad W_A=\langle E,PF\rangle,\quad
 k_A=\langle E,(2P-I)F\rangle .
$$
The reflection $2P-I$ preserves norm in operator space. Project the two unit vectors $F,(2P-I)F$ onto the unit vector $E$ and apply Cauchy–Schwarz to their residuals. This gives $`2\|PF\|_2^2-1\le R_A k_A+\sqrt{(1-R_A^2)(1-k_A^2)}`$, so $`\|PF\|_2^2\le u_A^*`$.

Now put $J=AB$. The squared norm of the part of $F$ odd under $J$ equals $`\|[J,F]\|_2^2/4`$, also the squared norm of the part of $J$ odd under $F$. Since $J(t)$ commutes with $F$, the latter is at most $`\|J-p(t)J(t)\|_2^2=1-p(t)^2`$. The part of $F$ even under $B$ consists of its $++$ and $-+$ parts. The latter is odd under $J$. Their total squared norm $1-q_{BA}(t)$ is therefore at most $`u_A^*+1-p(t)^2`$. This proves the bound.

## 7. Two ways the inference can fail

**A repeatable reading can change the hidden state.** Take two visible qubits with signs $Z_1,Z_2$ and a hidden bit with projectors $R_0,R_1$. Let
$$
 H=X_1 R_0+X_2 R_1 .
$$
At every joint read retain the indicated visible sector and replace the bit by its maximally mixed state. This is repeatable and its unread channel is unital. For all histories the next changes have probabilities
$$
 K_{++}=\cos^2 t,\qquad K_{+-}=K_{-+}=\tfrac12\sin^2t,\qquad K_{--}=0.
$$
These are exactly (4) for $C(t)=\cos^2 t$, $T=\pi/2$. But $[A(t),B]=0$ at every time. The bit chooses which sign can change. Resetting it destroys the information that would have survived a Lüders reading. With an initially mixed bit, the probability of the same specified single change twice at consecutive waits $T,T$ is $1/2$ under Lüders and $1/4$ under the reset. The branch-square step is the point of failure. This rival uses its own free evolution between readings.

**A small extra amplitude changes the exact onset.** On just two qubits use $A=Z_1,B=Z_2$ and

```math
 H_\epsilon=\frac{\cos\epsilon}{\sqrt{2}}(X_1+Z_1 X_2)
             +\sin\epsilon\,Y_1 X_2 .
```

The three Pauli words anticommute in pairs, so $H_\epsilon^2=I$ and the signed return at $2T=\pi$ is exact. From any joint outcome the probabilities are $\cos^2t$ for no change, $\cos^2\epsilon\sin^2t/2$ for each single change and $\sin^2\epsilon\sin^2t$ for the double change. The total variation distance from the ideal row is $\sin^2\epsilon\sin^2t$. Even under adaptive waits, the distance between the laws through $n$ transitions is at most $n\sin^2\epsilon$ by coupling equal histories until the first mismatch. At $\epsilon=0$ the covariance is $-\sin^4t$. For any nonzero $\sin\epsilon$ its leading term is $`4\sin^2\epsilon\,t^2`$. The onset falls from two to one at fixed dimension and fixed energy width.

The [calculations](inverse.py) check the parity argument, the onset coefficients, the finite menu and both failures in synthetic matrices. They are numerical tests of a written proof. No laboratory observation or identification of a unique microscopic world is claimed.

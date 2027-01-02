# What a homecoming can measure

R563 research note · Written arguments in the R562 model · No priority claim

## A sharp limit on how long the three journeys need to be

Use the two cyclic measurements in R562 Home, with $C(x,y,z)=(z,x,y)$ on tensor factors. Let the three labeled paths have unitaries $U,V,W$, allowing a zero-step identity. Assume the choice of paths is independent of the input, measurement outcomes and internal states. Write $Y=q-q^3\mathrm{Re}(st)$ for the measured score. Conditional on a fixed triple, put $D=U\otimes V\otimes W$. Then

```math
\begin{aligned}
q^3\,\mathbb E[st\mid U,V,W]
 &=\mathrm{tr}(CDCD^\dagger)
 =\mathrm{tr}(WV^\dagger UW^\dagger VU^\dagger),\\
\mathbb E[Y\mid U,V,W]
 &=\tfrac12\|WV^\dagger U-UV^\dagger W\|_F^2 .
\end{aligned}
```

The first line follows by cycling the factors and tracing against $C^2$. The second expands the squared norm. An individual reading can be negative. Every **conditional mean** is nonnegative, even for correlated routes. Consequently the zero test needs only enough joint support. To interpret the score as the Choi moment of the marginal channel still requires the product-channel argument or a separate justification.

**Sharp cutoff.** On an $n$-site connected undirected multigraph allowing self-loops, accept precisely triples of lazy first returns whose total step count $N$ is at most $4n-2$. Require positive weight for every accepted triple. Then $\mathbb E[1_{\rm accept}Y]=0$ exactly when the full untimed alphabet survives. An aborted trial scores zero. The same equivalence holds conditioning on acceptance.

Indeed a fundamental loop of a rooted spanning tree goes to one endpoint of a chord, traverses it, then returns along the tree. Its length is at most $2n-1$ and it is a first return. Take any two such loops and put the identity in the middle slot. The score then measures half the squared commutator norm. Zero forces all the fundamental holonomies to commute. In tree frames these generate all rooted transports, so their joint orthonormal eigenbasis supplies the alphabet. Conversely every rooted transport preserves those lines, giving zero on every triple. It even suffices to **hold the middle system fixed** and sample two excursions. This spends coherent storage at home and uses three systems.

Sharpness follows on an identity path rooted at one end with two self-loops $X,Z$ (qubit Pauli matrices) at the other. Each nonidentity return costs at least $2n-1$ steps. A triple containing at most one nonidentity has zero mean. At $4n-2$ the two shortest loops with the identity give a positive mean. This is a bound on path length for a population test. There is no uniform bound on trials to see an arbitrarily rare pair. Knowing an upper bound on $n$, counting steps and aborting safely are additional resources.

**A test of the apparatus.** The unnormalized signal $G(z)=\mathbb E[z^N Y]$ has nonnegative coefficients for any fixed route distribution satisfying the assumptions. Its leading nonzero power measures the shortest detectable obstruction in total steps. Under independent R562 lazy choices, writing $K_d$ for the probability-weighted channel of length-$`d`$ first returns, $K(z)=\sum_{d\ge1}z^dK_d$ and $f(z)=\mathbb E z^\tau$ for the nonlazy return time $\tau$,

```math
G(z)=\left(\frac{1+f(z)}{2}\right)^3
\Delta\!\left(\frac{I+K(z)}{1+f(z)}\right).
```

Indeed $z^N$ factors across journeys. A common hard deadline generally breaks that factorization. For serial journeys with ideal heralded erasures, survival factors $a$ per waiting system per step and $b$ per moving system per step give $z=a^2b$. This assumes two waiting systems throughout and perfect evolution conditional on survival. Unflagged dephasing does not obey this argument. Varying a calibrated survival probability while holding all else fixed predicts a nondecreasing unnormalized signal. A statistically significant decrease challenges that combined model.

## A reversible clock has fluctuations and no preferred reading direction

For a finite irreducible reversible discrete walk on at least two sites, write $p=\pi_r$, $a=P_{rr}$, $m=1/p$. With $O$ the sites away from home, $H=I-P_{OO}$ is positive definite in the stationary inner product. The mean time to hit home from equilibrium is $\langle 1,H^{-1}1\rangle_{\pi,O}$ by first-step conditioning. Cauchy–Schwarz bounds this below by $(1-p)^2/[p(1-a)]$ since $\langle 1,H1\rangle_{\pi,O}=p(1-a)$. The return variance identity in [Aldous and Fill, Eq. 2.22](https://www.stat.berkeley.edu/~aldous/RWG/book.pdf#page=43) therefore gives

```math
\mathrm{Var}_r(\tau)\ \ge\ \frac{2(m-1)^2}{1-a}-m(m-1).
```

Equality requires and suffices that every off-root state have the same one-step return probability. A two-state chain realizes all feasible $(p,a)$. For $a=0$ the lower bound is $(m-1)(m-2)$. A deterministic two-step tick can coexist with noncommuting parallel links. Moreover detailed balance gives equal probabilities for each first return and its reverse, even after any selection by length. A nondecreasing counter on every allowed transition of a reversible joint state graph is constant on each connected component, since the reverse transition is also allowed. A directed record needs further conditions such as a prepared register. Step order is already assumed. A physical second needs calibration. For a different setting see [Prech et al., continuous-time precision bounds](https://arxiv.org/abs/2406.19450).

## Closest precedent and remaining costs

* [Carteret, Figs. 5–7](https://arxiv.org/pdf/quant-ph/0309216#page=3) gives circuits for partial-transpose moments. [Fullwood and Li](https://arxiv.org/abs/2508.12256) connect partial transposition with sequential two-time correlations. The R562 construction combines a temporal comparison, a cyclic observable and random return times. Neither citation establishes priority for that combination.
* The classical strong Markov property supplies independent excursions when the root really resets all routing variables. Reusing one walker serially then realizes independent operations on tagged carriers, provided idle quantum storage is perfect. [Pollock et al.](https://arxiv.org/abs/1801.09811) address detecting hidden process memory. [Grünbaum, Lardizabal and Velázquez](https://arxiv.org/abs/1907.01310) develop first-return generating functions for monitored quantum channels. [Wang et al.](https://arxiv.org/abs/2402.15843) experimentally show the importance of the monitoring scheme. A coherent superposition of paths need not give the classical mixture here.
* The departure trit has probabilities $((1+2/q^2)/3,(1-1/q^2)/3,(1-1/q^2)/3)$ by tracing the cycle projectors. For resetting just that isolated record with degenerate memory, no side information and a bath at $T$, the ideal lower work bound is $k_BT H$ with entropy in nats. Retained correlations, the memory Hamiltonian and the reset protocol matter. See [Sagawa and Ueda](https://arxiv.org/abs/0809.4098). The bound does not price coherent storage or give a universal cost per tick. [Erker et al.](https://arxiv.org/abs/1609.06704) model an autonomous clock driven by two baths. [Wadhia et al.](https://arxiv.org/abs/2502.00096) measure sensor and device dissipation separately. [Gong](https://arxiv.org/abs/2605.21833) disputes a fundamental-cost interpretation.

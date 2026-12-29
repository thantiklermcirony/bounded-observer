# What two blank bits can certify about a world of clocks

**Daniel John Murray · R394 · Source theorem · Written proof, pending independent review**

[Earlier collective reader](../Draft-R393/Inside.md) · [Earlier local score](../Draft-R393/Local.md) · [Synthetic checks](source.py) · [Output](source.txt)

Give the reader two blank bits. Cancel the expected rotation at one clock. Wire the two opposite answers of a single question to different bits. If that answer stays fixed, the reader can never find both bits on. An interaction that changes the answer can light both. The reference therefore has *exactly zero* false alarms, even if the inspection time is uncertain.

The surprise concerns repetition. For fixed interaction order $k\ge2$, a deficit proportional to system size in the source's preparation price can be detected with $O(n^{k-1})$ fresh launches. There are legal sources with such a deficit that take $\Omega(n^{k-1})$ launches even for a much stronger reader. The two bits suffice **per launch**. The exponent depends on order, without a spatial dimension, metric, nearest neighbours or a fixed graph.

## 1. Assumptions and result

Use thermal units as in R393. The visible system consists of $n$ qubits with known Pauli axes. Take the independent reference $A_0=-G\sum_iY_i$ with $G>0$ and tracial input. Allow any finite number of hidden qubits. The competitor's dimensionless Hamiltonian $A$ has a Pauli expansion of order at most $k$. At each qubit, hidden ones included, the sum of absolute coefficients of all words touching it is at most $J>G$. Scalars are free. This permits unboundedly many weak neighbours. The launch state and price in nats are

```math
 \rho=2^{-n}I\otimes\sigma,\qquad
 C(A)=D(\rho\Vert e^{-A}/\mathrm{Tr}\,e^{-A}).
```

First take the whole source tracial. Section 5 extends the price guarantee to every stationary $\rho$ of the displayed form, including quantum hidden systems. Write $A-A_0=\sum_\alpha a_\alpha P_\alpha$ and let $m_\alpha$ count visible sites of a word. Define

$$
 S=\sum_\alpha m_\alpha a_\alpha^2,\qquad
 M_n=\sum_{j=1}^{\min(k,n)}\binom nj \frac{\tanh^{2j}G}{j}.
$$

Select uniformly a visible site $i$ and one of its three Pauli questions $P$. Add a fixed bias $+GY_i$ and the two-bit interaction

$$
 H=A+GY_i,\qquad
 K=u(P_+\otimes X_1+P_-\otimes X_2),\qquad P_\pm=(I\pm P)/2,\quad u>0.
$$

The initial two-bit state is $|00\rangle$. The total generator is $H\otimes I+K$. Each new term has order at most two and the combined incident strengths are at most $J+G+u$. All terms are present from assembly until a single inspection. The setting and the wait are selected independently of the unknown source. Calling $p$ the probability of $11$, let $\bar p$ denote its average over settings.

**Theorem.** There is a constant $T>0$ depending only on $J,G,k,u$ such that at any waits in $[T/2,T]$, even varying with setting,

$$
 cS/n\le\bar p\le c'S/n,\qquad
 C(A)\ge n\log\cosh G-\sqrt{M_n S}.
$$

Here $c=8u^4(T/2)^6/(3\cdot576)$ and $c'=8u^4 T^6/(3\cdot144)$ work. Thus darkness in every setting is equivalent to $A=A_0+I\otimes A_{\rm hidden}$, including an arbitrary scalar. Uniformly $\bar p=o(n^{1-k})$ forces the full independent price to leading order as a lower bound. Without hidden sites, the absolute difference from the independent price is then $o(n)$. Indeed the operator norm of the nonscalar perturbation is bounded by $\sqrt{S\sum_{j=1}^k 3^j\binom nj/j}=o(n)$ by Cauchy–Schwarz, and the logarithm of the partition function is Lipschitz in that norm.

The extra launch price of installing the tester is bounded. The uncoupled blank pair adds $2\log2$, and adding the bias and $K$ changes the energy mean and log partition function each by at most $G+u$. This prices a prepared joint state. The wiring, setting choice, inspection, independent replacements and storage of trial results remain resources. The bias presumes calibrated access to the reference field. R393's arbitrary interaction cap need not pay for this operation. Here the reader and source obey common order and bounded incident strength restrictions.

## 2. Why the coincidence measures a commutator

Use $`\|F\|_\rho^2=\mathrm{Tr}(\rho F^\dagger F)`$ and write $B(t)=e^{itH}Pe^{-itH}$. In the interaction picture the equal $X$-sign sectors of the bits evolve by phases $e^{\mp iut}$. The opposite sectors give $U_\pm'=\mp iuB(t)U_\pm$, $U_\pm(0)=I$. Set

$$
 D=(U_++U_-)/2-\cos(ut)I,\qquad
 R=(U_+-U_-)/2+i\sin(ut)B(t).
$$

The $00$ to $11$ block is $-D/2$, so $`p=\|D\|_\rho^2/4`$. Direct differentiation using $B^2=I$ gives zero initial data and

$$
 D'=-iuBR,\qquad R'=-iuBD+i\sin(ut)B',\qquad
 (BD')'+u^2BD=u\sin(ut)B'.
$$

For the reference $B'=0$. For a tracial source write $`h=\|B'(0)\|_\rho`$, $L=J+G$ and $b=2L\sqrt{k(2k-1)}$. Unitary conjugation preserves $h$. The homogeneous pair evolution is unitary under left multiplication on the pair space. Integrating the forcing bounds $`\|R(s)\|_\rho\le uh s^2/2`$, then $`\|D(t)\|_\rho\le u^2h t^3/6`$.

We also have $`\|B'(r)-B'(0)\|_\rho\le brh`$. To see this, $B'(0)$ has Pauli weight at most $k$. Restrict the matrix of $[H,\cdot]$ in the tracial orthonormal Pauli basis to input weight at most $k$. Each column has absolute sum at most $2kL$, since noncommuting words overlap. Output weight is at most $2k-1$, so self-adjointness of the unrestricted commutator gives row sums at most $2(2k-1)L$. Their geometric mean bounds the matrix norm. Apply this to $B'(0)$ and integrate the second derivative. Also $`\|B(s)-P\|_{\rm op}\le2Ls`$.

Integrating the pair equations,

```math
 D(t)=u\int_0^t ds\int_0^s dr\,B(s)
 \big[\sin(ur) B'(r)-uB(r)D(r)\big].
```

Replace $B(s)$ by $P$ in the first term, $B'(r)$ by $B'(0)$, and $\sin(ur)$ by $ur$. The preceding estimates, $|\sin x-x|\le |x|^3/6$ and the bound on $D(r)$ give

```math
 \left\|D(t)-\frac{u^2t^3}{6}P B'(0)\right\|_\rho
 \le \frac{u^2t^3h}{6}
 \left[(2L+b)t+\frac{u^2t^2}{3}\right].
```

Take $T=1/[4(2L+b+u)]$. The bracket is below $1/2$ for $0\le t\le T$. Consequently

$$
 \frac{u^4t^6 h^2}{576}\le p\le\frac{u^4t^6 h^2}{144}.
$$

The small-time estimate is relative to the unknown signal itself. This keeps even very weak interactions visible at a fixed wait. For each $P$, $[H,P]=[A-A_0,P]$. Multiplication by $P$ preserves Pauli orthogonality. Each word anticommutes with two questions at each site it touches. Thus $\sum_{i,P}h^2=8S$, proving the first bound.

## 3. From a dark record to a preparation price

Let $`\tau_0=e^{-A_0}/\mathrm{Tr}_{\rm vis} e^{-A_0}`$ on the visible sites. Subtract the nonnegative relative entropy of $\tau_0\otimes\sigma$ to the candidate Gibbs state from $C(A)$. Entropy and energy separate on the product trial state, and hidden-only contributions cancel. This gives

```math
 C(A)\ge n\log\cosh G
  -\sum_{I\ne\varnothing}(\tanh G)^{|I|}\,\tilde a_{Y_I},
 \qquad
 \widetilde A=\mathrm{Tr}_{\rm hid}[(I\otimes\sigma)(A-A_0)]
     =\sum_\alpha\tilde a_\alpha P_\alpha^{\rm vis}.
```

Only all-$`Y`$ visible words contribute. For tracial $\sigma$ these coefficients are just the corresponding purely visible $a_\alpha$. Cauchy–Schwarz with weights $|I|$ proves the price bound. With only $O(n)$ nonzero contributing words the same proof replaces $M_n$ by $O(n)$, so $\bar p=o(1)$ suffices in that class.

A source undercutting the price by at least $dn$, $d>0$, therefore satisfies $\bar p\ge cd^2 n/M_n$. The probability of missing it in $N$ independent launches is at most $\exp(-Ncd^2 n/M_n)$. The null never clicks twice in the ideal model. A dark finite sample gives a statistical exclusion at the chosen error level. A systematic false coincidence probability $\delta$ per trial can accumulate to $N\delta$, making calibration important.

## 4. A matching obstruction for any bounded local reader

For $0<\theta<\min(G,(J-G)/k)$ consider the hidden-free alternatives

$$
 A_\theta=A_0+\theta k! n^{1-k}\sum_{|I|=k}Y_I.
$$

At each site the extra incident strength is at most $k\theta$. On a sign word of magnetization $x=n^{-1}\sum_i y_i$, the perturbation differs from $n\theta x^k$ by $O_k(\theta)$ uniformly, since the omitted ordered tuples with repetitions number $O_k(n^{k-1})$. By binomial type counting,

```math
 \lim C(A_\theta)/n=\max_{|x|\le1}
 \{Gx-\theta x^k-I(x)\}<\log\cosh G,\qquad
 I(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)].
```

For $x\le0$ the expression is nonpositive even for odd $k$, and at every $x>0$ it is strictly below the independent maximum. Here $S/n=k\binom nk(\theta k! n^{1-k})^2/n=\Theta(n^{1-k})$. These worlds save a fixed price per site and give only rare coincidences.

**Lower bound on launches.** Permit any reader size, reader-only controls and ancillary memory independent of the new source, with final access to the reader alone. Give the experiment duration at most $T_0$ per launch. In addition to the free source and reader drifts allow any common interaction

```math
 \sum_a c_a(s) P_a\otimes V_a(s),\qquad
 |{\rm supp}\,P_a|\le r,\quad \|V_a(s)\|_{\rm op}\le1,\quad
 \sum_a|c_a(s)|\le F,
```

where $r,F,T_0$ are fixed and the $P_a$ are source Pauli words. Count added source fields here too. This includes a bounded number of reader qubits with bounded incident couplings, as well as a choice of many weak contacts. The two-bit design uses $r=1$ and $F=G+u$ after moving reader-only terms into its drift.

For either source use the interaction picture of its free drift and the common reader drift. The final free source unitary disappears under partial trace. In the Dyson expansions on the two sides of the state, the total integrated absolute coefficient weight at combined order $m$ is at most $(2FT_0)^m/m!$. Each reader factor on the initial state has trace norm at most one, also with an untouched ancilla. Its source multiplier is a normalized trace of a product of $m$ time-evolved Pauli words, by cyclicity and the tracial input.

In the $Y$ basis each word flips a subset of signs with a phase. An unclosed path has zero trace for both laws. For a closed path let $U$ be the union of supports, $|U|\le mr$. With fair independent signs $y$ the two multipliers are $\mathbb E z(y_U)$ and $\mathbb E z(y_U)e^{i\Phi(y)}$ where $|z|=1$ includes the independent drift. Writing $V=A_\theta-A_0$ as a sign polynomial, the extra phase is

$$
 \Phi=\sum_{j=1}^m t_j[V(y^{(j)})-V(y^{(j-1)})],
 \qquad 0\le t_j\le T_0,
$$

with $y^{(j)}$ obtained by the successive flips in product order. Every degree-$`k`$ coefficient of $\Phi$ has magnitude at most $q=2mT_0\theta k!n^{1-k}$ and vanishes unless its support meets $U$. Averaging the linear term against $z$ leaves only words wholly in $U$. Orthogonality of sign monomials controls the quadratic remainder. Hence

$$
 \left|\mathbb E z(e^{i\Phi}-1)\right|
 \le q\binom{mr}{k}
      +\tfrac12 q^2 mr\binom{n-1}{k-1}.
$$

This is bounded by $n^{1-k}$ times a fixed polynomial in $m$. Summing with the factorial weights bounds reader trace distance by $O(n^{1-k})$ uniformly in the strategy. Replacing one fresh launch at a time and using contractivity gives $O(N n^{1-k})$ for $N$ launches, including adaptive classical choices and coherent reader memory under the same per-launch bound. Thus constant discrimination advantage requires $\Omega(n^{k-1})$ launches. Together with section 3 this proves the sharp exponent for fixed positive deficits up to those realized by this family. It makes no assertion for increasing wait times, unrestricted collective couplings, access to the final source or repeated use of the same source.


## 5. Coupled hidden quantum systems

Now allow any $\sigma$ with $[\rho,A]=0$. The added field preserves stationarity. The visible reduction $\widetilde A$ in section 3 has order at most $k$. Replace $S$ in the price bound by $`\widetilde S=\sum_\alpha |{\rm supp}\,P_\alpha^{\rm vis}|\tilde a_\alpha^2`$. A lower bound on coincidence probability proportional to $\widetilde S/n$ suffices. Sample the inspection time uniformly on $[0,T]$ for any fixed $`0<T<\pi/u`$. This version does not require a lower bound on the eigenvalues of $\sigma$.

For a visible linear combination $W$ of Pauli words of weight at most $k$ with $`\|W\|_\rho=1`$, put $W(t)=e^{itH}We^{-itH}$. For $j=1,2$,

```math
 \|W^{(j)}(t)\|_\rho\le b_j,\qquad
 b_j^2=(2L)^{2j}\prod_{\ell=0}^{2j-1}[k+\ell(k-1)].
```

Indeed $\mathcal L=[H,\cdot]$ is self-adjoint for $\langle X,Y\rangle_\rho=\mathrm{Tr}(\rho X^\dagger Y)$ by stationarity, passing to the quotient by zero norm if needed. Compress $\mathcal L^{2j}$ to this visible subspace in its orthonormal Pauli basis. Each commutation increases weight by at most $k-1$ and multiplies absolute coefficient sums by at most $2L$ times the current maximum weight. Taking hidden expectation and discarding higher visible weights cannot increase those sums. The compression is Hermitian, hence both column and row bounds are $b_j^2$. This bounds the quadratic form giving the squared derivative norm.

Test the last differential equation in section 2 against $f(t)W(t)$ with $f=t^2(T-t)^2$. The product and its derivative vanish at both ends. Stationarity makes $\langle W(t),B'(t)\rangle_\rho$ constant. Two integrations by parts and self-adjointness of left multiplication by $B$ give

```math
 u\int_0^T f\sin(ut)\,dt\ \langle W,B'(0)\rangle_\rho
 =\int_0^T\left\langle (B(fW(t))')'+u^2BfW(t),D\right\rangle_\rho dt.
```

The first entry on the right has norm bounded by

```math
 K_f=\|f''\|_\infty+(2b_1+2L)\|f'\|_\infty
 +(b_2+2Lb_1+u^2)\|f\|_\infty,
```

using $`\|B'\|_{\rm op}\le 2L`$. Cauchy–Schwarz bounds the right side in magnitude by $2TK_f\sqrt{\mathbb E_t p}$. Maximizing the left over $W$ gives the norm of the visible projection $i[\widetilde A,P]$ times the positive integral factor. Thus

```math
 \mathbb E_{i,P,t} p\ge \frac{8\widetilde S}{3n}
 \left(\frac{u\int_0^T f\sin(ut)\,dt}{2TK_f}\right)^2.
```

This proves the same price and launch exponent for stationary hidden systems. The hidden-free hard pair already belongs to this class. Purely hidden energies need not be visible at any price.

## 6. What the calculation leaves open

The two bits detect a weighted sum of interactions. They do not reconstruct their signs. The upper guarantee gives a test family, with access to each labelled port and independent repetitions. A single permanently installed reader on one port can miss a change on an isolated distant port. No spatial geometry was used to install the couplings. The choice of qubits, their axes, the thermal price, bounded order and strength, and freely chosen preparations still enter as assumptions. The theorem gives a resource law under those conditions. It cannot select the microscopic law of nature on its own.

The [reproduction script](source.py) compares the analytic block with direct evolution of both bits, tests the weighted commutator sum, checks the weak identity with a nontracial hidden pair, enumerates dense examples by sign count and tests the path bound. For the dense family a fixed configuration of the other signs leaves detuning $d=\theta k!n^{1-k}\sum_{|I|=k-1}\prod_{j\in I}y_j$ on the selected site. For either transverse question with $v=\sqrt{u^2+d^2}$,

$$
 p=\tfrac14\left[(\cos(vt)-\cos(ut)\cos(dt))^2+
 ((d/v)\sin(vt)-\cos(ut)\sin(dt))^2\right].
$$

The longitudinal question is dark. The numerical waits in the dense example illustrate the exact formula beyond the conservative short-time guarantee. These are synthetic checks, with neither a physical measurement nor a machine formalization of the proof.

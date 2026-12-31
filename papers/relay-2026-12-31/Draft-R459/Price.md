# The exact price of imitating a smaller hidden system

**Daniel John Murray · Bounded Observer R459 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Physical test](Test.md) · [Hidden contacts](Boundary.md) · [Lean](Price.lean) · [Integer checks](grid.py)

## 1 · Question

One accessible qubit couples through a Pauli coefficient to an unknown number of hidden qubits. In a Hamiltonian made of one-site and pair terms, the coefficient has the form
$$
 A=cI+\sum_{i=1}^{k} a_i Z_i,\qquad a_i>0,
$$
in suitable individual hidden bases. Count only sites active in this coefficient. A zero coupling cannot be counted. The hidden state need not be diagonal or independent. Assume full support on the active signs, as follows in particular from a faithful initial density. [The probe argument](Probe.md) explains how to read the spectrum and its weights in the ideal model.

Suppose there are exactly $N=2^m$ **distinct**, equally spaced spectral points for an integer $m\ge2$. Label them $0,\ldots,N-1$ in order. Write $P_j$ for their probabilities, $M=N-1$ and assume
$$
 \frac{1-e}{N}\le P_j\le\frac{1+e}{N},\qquad 0\le e\le\tfrac12.
$$
Measure dependence among the active hidden qubits by total correlation in nats,
$$
 \mathcal I(\rho)=\sum_i S(\rho_i)-S(\rho)
 =D(\rho\Vert\bigotimes_i\rho_i).
$$
Here $\rho$ is their reduced launch state. This cost includes classical correlations. No entanglement is required.

**Theorem.** At least $m$ active sites are required. With exactly $m$, their absolute strengths must be proportional to $1,2,4,\ldots,2^{m-1}$, up to permutation. Among **all** models with more active sites whose probabilities satisfy the box, the exact minimum launch correlation is

```math
 \boxed{C_N(e)=\frac2N\left[(1-e)\log(2(1-e))+
 (1+e)\log\!\left(\frac{2(1+e)}3\right)\right].}
```

This minimum is attained by $m+1$ active sites. For an exactly uniform law it is $(2/N)\log(4/3)$. At $e=1/2$ it vanishes. A strict upper bound on the available correlation below $C_N(e)$ forces the binary list. The box alone cannot supply that independent upper bound.

This result prices a particular hidden explanation. It imposes no restriction on uncoupled spectators, and no cost for storing a physical clock has been included.

## 2 · The repeated sum that a larger model cannot avoid

Measure a sign flip from the bottom of the spectrum in units of one spectral spacing. Its cost $w_i$ is a positive integer, since flipping that one sign gives a point of the spectrum. All signs occur. The weights sum to $M$ and their subset sums fill the interval of integers from zero through $M$. Thus $2^k\ge N$. If equality holds each sum occurs once. In increasing order, the first weight is one. Whenever the first weights fill $0,\ldots,b$ uniquely, the next must equal $b+1$ to avoid a collision or a gap. This proves the binary claim.

If $k>m$, there are at least $2N$ subsets. Each endpoint occurs once. If every interior point had at most two preimages the total would be at most $2N-2$. Some interior $j$ therefore has at least three preimages. Its complement $l=M-j$ is distinct and has the same multiplicity.

Measure the active qubits in their coupling bases and add the weights. Apply that same operation to the product of the individual marginals and call the resulting law $Q$. By data processing $\mathcal I(\rho)\ge D(P\Vert Q)$. For any configuration and its complement, the product of their probabilities under the independent signs is $Q_0 Q_M$. Cauchy–Schwarz applied to the square roots in the two complementary bins gives
$$
 Q_j Q_l\ge 9 Q_0 Q_M.
$$
This is a restriction on the **product reference**, even when the actual signs are correlated. Full support ensures positive probabilities.

## 3 · Four bins suffice

Set $a=(1-e)/N$, $b=(1+e)/N$ and $t=(1/2-e)/N$. Form $R$ by moving mass $t$ from each endpoint of $P$ into one of $j,l$. It stays positive and normalized. Put $\phi(x)=x\log x$. Expanding the two relative entropies gives
$$
 D(P\Vert Q)=D(R\Vert Q)+\sum_s[\phi(P_s)-\phi(R_s)]
       +t\log\frac{Q_jQ_l}{Q_0Q_M}.
$$
The first term is nonnegative. For fixed $t\ge0$, $\phi(x)-\phi(x-t)$ increases with $x>t$, while $\phi(x)-\phi(x+t)$ decreases with $x>0$. This follows from convexity. The endpoint contributions are therefore smallest at $a$ and the two interior contributions smallest at $b$. Consequently
$$
 D(P\Vert Q)\ge2[\phi(a)-\phi(a-t)+\phi(b)-\phi(b+t)]+t\log9 .
$$
Since $a-t=1/(2N)$ and $b+t=3/(2N)$, this simplifies to the boxed price.

## 4 · An exact physical imitation

Put $h=N/2$. Keep the lower $m-1$ binary weights $1,2,\ldots,h/2$. Replace the last weight $h$ by $1$ and $h-1$. The first $m-1$ signs give every integer $0,\ldots,h-1$ once. The last two signs translate that interval by $0,1,h-1,h$, counting repeated translates separately. Multiplicities are one at the two ends, three at $h-1,h$, and two everywhere else.

Assign total probability $a$ to each endpoint, $b$ to each central point and $1/N$ elsewhere. Within a bin divide its probability equally among its configurations. The state diagonal in these signs is faithful. Complement symmetry makes every single-sign marginal fair. Under the product of the marginals each of the $2N$ configurations is equally likely. The two states agree conditionally within each bin. Hence the quantum total correlation equals the classical divergence of the bin laws, exactly $C_N(e)$.

For the $m$-site binary list each bin has one configuration. Giving that configuration its prescribed bin probability realizes exactly the same bin law. At $e=0$ this smaller source is an independent maximally mixed launch. Take $H=Z_{\rm visible}\otimes A$ with no other terms. The two systems then agree on **every** visible experiment consisting of waits and visible operations, including feedback, external references and comparisons of several successive records from the same launch. Conditional on a spectral point the entire visible evolution is the same in both models. Averaging over identical weights completes the argument. An observer might learn more by acting on a hidden site, changing the launch or imposing further drift constraints.

## 5 · If the actual law is known

A sharper bound for a specific positive $P$ is available. For each interior complementary pair use zero when $P_jP_l\ge9P_0P_M$. Otherwise increase the transfer $t$ from zero until $(P_j+t)(P_l+t)=9(P_0-t)(P_M-t)$. The solution is unique before either endpoint empties. The same identity now proves $D(P\Vert Q)\ge D(P\Vert R)$, with equality in the relaxation when $Q=R$. Take the minimum over candidate pairs. Actual product signs have extra restrictions, so this last bound need not be attainable for a specified $P$.

For $N=4$ the exactly uniform threshold is about 0.143841 nats. For $N=16$ it is about 0.035960 nats. With every doubling of the grid the exact-imitation cost halves. A small allowance for hidden correlations therefore matters more as the record grows.

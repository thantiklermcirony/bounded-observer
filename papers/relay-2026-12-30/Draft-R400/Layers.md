# How much of a route must the background cover?

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Written proof**

[Main argument](Main.md) · [Earlier message bound](../Draft-R399/Message.md) · [Matrix and support tests](layers.py) · [Results](layers.txt)

A receiver is $d$ contacts away. With the rest of the system maximally mixed, the first possible response is of order $t^{2d}$. An independently supplied pattern covering $r$ of the route's distance layers can bring that first power down to $2d-r$. Every intermediate power can actually occur. In the devices below, if the background is prepared in one joint block, **a single bit of entropy deficit can be enough for perfect delivery at any distance**. Preparing the necessary sites independently costs more when two or more of them are required.

## 1. The support count

Take a finite tensor product with a fixed Hermitian $H$. In a specified decomposition of $H$, sites in the same interaction term are adjacent, even for a many-body term. Units have $\hbar=1$. Let $A$ be the sender, $R$ the receiver and $E$ all nonsender sites, including $R$. Assume $R$ is at distance at least $d\ge1$ from $A$. Give each site height

```math
 \ell(v)=\min\{\mathrm{dist}(v,A),d\}.
```

Disconnected sites get height $d$. The same proof allows **any** integer heights between zero and $d$, zero on $A$ and $d$ on $R$, with a change of at most one along every edge. In formulas counting background layers, ignore height zero.

The two equally likely inputs are $(I_A\pm S)/D_A\otimes\sigma_E$, where $S$ is a traceless Hermitian sign on $A$, $D_A$ is its space's dimension and $\sigma_E$ is independent of the bit. Write $F=D_E\sigma_E$, $\tau$ for normalized trace, $\mathcal L X=[H,X]$ and $B$ for a Hermitian contraction read on $R$. The signed bias is

```math
 z_B(t)=\tau\!\left(B e^{-it\mathcal L}(S\otimes F)\right).
```

Success with the chosen convention is $(1+z_B(t))/2$. The receiver may optimize $B$. There are no intervening operations, supplied side information or other communication.

Use product words from an orthonormal operator basis at each site, with identity as one letter and all others traceless. A height is occupied if any nonidentity letter lies there. For a background word $Q$, let $h(Q)$ count its **distinct occupied heights in $1,\ldots,d$**. A word acting on $r$ sites has $h(Q)\le\min(r,d)$. For a mixed background, the relevant statement concerns each nonzero coefficient of $F$ in this basis. For example, a product of many weak polarizations may have a full-height term. Its amplitude can be very small.

**Theorem.** For every such word,

```math
 \tau\!\left(B\,\mathcal L^n(S\otimes Q)\right)=0
 \qquad\text{whenever } n<2d-h(Q). \tag{1}
```

This includes the identity word with $h=0$. Only terms of the background that survive the trace pairing can contribute. The count is a necessary condition.

**Proof.** Consider a nonzero matrix element between two product words of a single commutator with $H$. Choose one interaction term giving a nonzero contribution and expand it into products. All changed letters are within that term. There must be a site in the term occupied in **both** words. Otherwise, at each site in the term either the input letter or the test letter is identity. Cyclicity then gives the same local trace for the two multiplication orders. Their products cancel, contradicting nonzero contribution.

The heights touched by that term lie in $`\{j,j+1\}`$ for some $j$. One of those heights stays occupied because of the shared site. Thus at most one height can be added or removed, and both changes cannot occur together. When the minimum occupied height rises, its old value was removed. The surviving occupied site in the same term ensures the increase is at most one.

The initial word has minimum zero and $1+h(Q)$ occupied heights. The output paired with a receiver-only word has minimum $d$ and just one occupied height. The identity output cannot contribute because trace is zero. Here one expands $S$ into nonidentity product words using its zero trace. Every contributing history needs at least $d$ removals to raise the minimum. Since the net loss is $h(Q)$, it needs at least $d-h(Q)$ additions as well. This proves (1) by expanding the matrix power. In particular the result applies to arbitrary site dimensions and numbers of bodies per term.

## 2. Observable ceilings

For a receiver sign $B$, let $\mu_B$ be the probability measure of its **tracial** autocorrelation $C_B(t)=\tau(B e^{it\mathcal L}B)$. Define the projection error

```math
 R_j(B,t)=\min_{\deg p<j}
 \left(\int|e^{it\omega}-p(\omega)|^2\,d\mu_B(\omega)\right)^{1/2}.
```

This uses a separate tracial calibration. It depends on the read. The argument is the operator polynomial projection in [R399](../Draft-R399/Reach.md).

If all background terms have $h\le r$, put $k=2d-r$. By (1), subtracting $p(\mathcal L)B$ of degree less than $k$ from the backwards evolved read leaves its pairing unchanged. Cauchy–Schwarz gives $`|z_B(t)|\le\|F\|_2 R_k(B,t)`$, with $`\|X\|_2^2=\tau(X^\dagger X)`$. If the read has zero response for $F=I$ at that time, $`\|F-I\|_2`$ suffices. If $\mu_B$ has at most $k$ atoms, polynomial interpolation gives zero response for every wait and every background with that height limit. This is a **receiver** test. To exclude all possible reads one needs it for a spanning collection, or another control on the whole receiver algebra.

There is also a bound without exact support zeros. Split $F=F_{\le r}+F_{>r}$ by orthogonal projection onto word sectors. Then

```math
 |z_B(t)|\le\|F_{\le r}\|_2 R_{2d-r}(B,t)
       +\|F_{>r}\|_2 R_d(B,t). \tag{2}
```

An observed excess over the first term lower-bounds the size of the high-layer part when $R_d>0$. The two norms measure the root mean squares of components of the relative density operator. Neither is the entropy deficit.

## 3. An exact chain for every $1\le r\le d$

On qubits $0,\ldots,d$ let the sign of the source be $S=Y_0$. Define
$$
 \alpha_j=Z_0\cdots Z_{j-1}X_j,\qquad
 \gamma_j=Z_0\cdots Z_{j-1}Y_j .
$$
These Hermitian letters square to identity and anticommute at distinct positions in the combined list. At rate $b>0$ choose

```math
 H=\frac{ib}2\sum_{j=1}^d\sqrt{j(d+1-j)}\,\alpha_{j-1}\alpha_j
  +\frac{ib}2\sum_{j=r+1}^d\sqrt{(j-r)(d+1-j)}\,\gamma_{j-1}\gamma_j .
```

The Pauli forms of the displayed bonds, including the $i$, are $Y_{j-1}X_j$ and $-X_{j-1}Y_j$. This is a nearest-neighbour chain. For $r=d$ the second sum is absent. Strengths grow with $d$ at fixed $b$. Limits on physical couplings would require a change of time scale.

The two sums commute. The first rotates the $\alpha$ letters on $0,\ldots,d$ and the second the $\gamma$ letters on $r,\ldots,d$. In particular $Y_0=\gamma_0$ commutes with $H$. A tracial background gives **zero message at all times to any nonsender receiver**, since the perturbation remains at site zero.

Write the backwards evolutions of $\alpha_d,\gamma_d$ as $\sum_j a_j\alpha_j,\sum_{j\ge r} c_j\gamma_j$. The coefficients are real unit vectors. Direct commutation with one bond of strength $u$ in the convention $`iu\,\alpha_{j-1}\alpha_j/2`$ sends the right letter towards the left at initial rate $-u$ under backwards evolution, with opposite rate for the left letter. For a chain of $n$ links starting at the right end, the coefficient at $l$ links to its left is therefore

```math
 \sqrt{\binom nl}\,(-\sin bt)^l\cos^{n-l}(bt).
```

Differentiation gives the two neighbouring coefficients with factors $-b\sqrt{l(n+1-l)}$ and $b\sqrt{(l+1)(n-l)}$ respectively, and the initial vector is the right endpoint. Apply this with $n=d,d-r$, including $n=0$.

To include every possible single-qubit read at site $d$, put
$$
 Q_j=Z_1\cdots Z_{j-1}Y_j,\qquad L=Z_1\cdots Z_d,\qquad
 Q(t)=\sum_{j=r}^d c_j Q_j.
$$
Write $\langle V\rangle=\mathrm{Tr}(\sigma_E V)$. The three bias components at the receiver are
$$
 z_{X_d}=0,\qquad z_{Y_d}=a_0\langle L\rangle,\qquad
 z_{-Z_d}=a_0\langle Q(t)\rangle. \tag{3}
$$
Indeed, $P=Z_0L$ commutes with $H$, and the three observables are $iP\gamma_d,-iP\alpha_d,i\alpha_d\gamma_d$. To survive the sender trace a product must have letter $Y_0$ at zero. The first expression gives none. In the second only the term with $\alpha_0$ survives, giving $Y_0L$. In the last the surviving products are $i\alpha_0\gamma_j=Y_0 Q_j$. This proves (3). The best bias is the Euclidean norm of the three coefficients, since all Hermitian qubit contractions have Pauli vector of length at most one and any unit vector is allowed. In particular

```math
 \beta_*(t)=|\sin(bt)|^d
 \sqrt{\langle L\rangle^2+\langle Q(t)\rangle^2}.
```

Choose $F=I+qQ_r$ for $0\le q\le1$. Orthogonality kills the first two components, and the read $B=(-1)^k(-Z_d)$ gives

```math
 z_B(t)=q\sin^k(bt),\quad
 \beta_*(t)=q|\sin(bt)|^k,\quad
 C_B(t)=\cos^k(bt),\qquad k=2d-r. \tag{4}
```

The autocorrelation follows by retaining just $i\alpha_d\gamma_d$ in the backwards evolution of that product. These bilinears are orthonormal in normalized trace by the Pauli products. Thus the first possible power, the minimum $k+1$ frequencies and the single-sector projection bound are all attained. For the latter use $R_k(B,t)=|\sin(bt)|^k$ from [the binomial calculation](../Draft-R399/Reach.md). At $T=\pi/(2b)$ the bias is $q$. For $r=0$ the corresponding unassisted example uses a different launch, the [exchange chain with sign $`Z_0`$&#8203;](../Draft-R399/Message.md).

An apparent paradox is that the source sign itself never changes. It controls correlations in the motion of other degrees of freedom. The tracial autocorrelation used in (4) belongs to the receiver. It would be incorrect to substitute the constant source return into (4).

## 4. Exact entropy price with independent preparation blocks

Fix a partition of the nonsender qubits into blocks. Assume $\sigma_E=\bigotimes_j \sigma_j$ across those blocks, with arbitrary states allowed within each block. Write $p$ for the number of blocks meeting sites $1,\ldots,r$. An entropy deficit in bits is $J(\sigma)=\log_2 D_E-H_2(\sigma)$, with $H_2$ the von Neumann entropy in bits. Put $f(x)=1-h_2((1+x)/2)$ with $h_2$ binary entropy. Then, **for this chain, source and final qubit**, the smallest background deficit permitting bias at least $\beta$ at some wait is
$$
 \boxed{\ J_{\min}(\beta)=p f(\beta^{1/p}),\qquad 0\le\beta\le1.\ } \tag{5}
$$
Thus perfect delivery costs one bit in a joint background and $r$ bits if each site is prepared independently. The block partition is a genuine restriction. Randomizing a product preparation with a shared hidden variable can violate it.

**Lower bound.** For a block state $\sigma_j$ let $\lambda_j$ be the maximum absolute expectation of a traceless Hermitian contraction on that block. Its deficit is at least $f(\lambda_j)$. In the state's eigenbasis the diagonal of a maximizing contraction specifies a stochastic binary read by assigning probability $(1+A_{ii})/2$ to the first outcome. The uniform distribution goes to a fair coin. The block eigenvalue distribution goes to a coin of bias $\lambda_j$ up to sign. Applying the log-sum inequality to the two groups bounds the output relative entropy by the input deficit.

For any Hermitian contraction with zero partial trace over that block, taking the expectation in $\sigma_j$ leaves an operator of norm at most $\lambda_j$. Indeed compression against any unit vector of the remaining blocks gives a traceless Hermitian contraction on the chosen block. If more zero partial traces are required, these survive the contraction. Apply this reasoning to all $p$ blocks successively.

The letters $Q_j$ anticommute pairwise, and each anticommutes with $L$. Hence every real unit linear combination of $L$ and $Q(t)$ is a sign. Each term has a nonidentity letter at **every** site $1,\ldots,r$, so each sign has zero partial trace over every one of the $p$ blocks. Equation (3) therefore gives

```math
 \beta_*(t)\le|\sin(bt)|^d\prod_{j\ {\rm meeting}\ 1,\ldots,r}\lambda_j.
```

This works for all waits and reads. For nonzero bias, additivity of the deficit and convexity of $u\mapsto f(e^u)$ on $u\le0$ yield (5) as a lower bound. The convexity follows since $f$ is increasing and convex on $[0,1]$. Zero bias is immediate.

**Attainment.** Factor the word $Q_r$ across the $p$ relevant blocks as $\bigotimes_j V_j$, suppressing identities on other blocks. Give those blocks relative densities $I+\beta^{1/p} V_j$, and leave the rest maximally mixed. Each $V_j$ has equal positive and negative multiplicities, so the total deficit is exactly (5). At $T$ the $-Z_d$ read up to sign has bias $\beta$ by (3). If all sites comprise one block, the alternative $F=I+qL$ attains $`\beta_*(t)=q|\sin(bt)|^d`$ at **every** time for deficit $f(q)$. This latter state uses a term on all $d$ layers, so it can beat the earlier power $2d-r$ for $`r<d`$.

**A test of the mechanism.** Replace any one of the first $r$ background qubits by the maximally mixed state, discarding its correlations before launch. Every term in (3) then has zero expectation for every remaining background state. The read falls to chance at every wait. Unlike erasure of a record of the message, this intervention can occur before the bit is even chosen. The deficit counts the order supplied in the initial state. It does not measure work, time to prepare the state or expense of resetting the device.

## 5. A consequence for other devices

The price lower bound extends beyond this construction under a measurable spectral condition. Keep the setting of Section 1. Fix one receiver sign $B$ with at most $d+1$ frequency atoms in its tracial return, including any constant. Let the initial background be independent across a partition into blocks. Let $p\ge1$ be the number of blocks that each contain **at least one complete nonempty layer** among heights $1,\ldots,d$. Counting a mere intersection would be unjustified here, since a layer can have many sites.

For this read, a bias of magnitude $\beta$ at any wait requires
$$
                    J(\sigma_E)\ge p f(\beta^{1/p}). \tag{6}
$$
Indeed define the background operator

```math
 M=\mathrm{Tr}_A\!\left[(S\otimes I)e^{it\mathcal L}B\right]/D_A .
```

It is Hermitian by cyclicity on $A$ and contractive by compressing against any unit vector of $E$ and using a normalized trace on $A$. The signed bias is $\mathrm{Tr}(\sigma_E M)$. By (1) and interpolation every background word missing any height has zero overlap with $M$. Hence $M$ has zero partial trace over each complete layer, and therefore over each counted block. Apply the contraction and entropy argument of Section 4. The example with $r=d$ and the read (4) gives equality at $T$ for every partition.

**A version with errors.** Drop the frequency count assumption, and for each counted block $j$ let $\delta_j$ upper-bound the operator norm of the normalized partial trace of $M$ over that block. Then (6) holds with $\beta$ replaced by
$$
                   \max(0,\beta-2\textstyle\sum_j\delta_j).
$$
To prove this, suppose the current norm is bounded by $a$. First subtract the normalized partial trace tensored with identity on that block. The traceless remainder has norm at most $a+\delta_j$. Taking expectation in $\sigma_j$ leaves norm at most $\lambda_j(a+\delta_j)+\delta_j$. The other partial-trace bounds still hold after taking the original operator's expectation because this map is unital and positive. Starting with $a=1$ and iterating gives the stated allowance.

One conservative choice is $\delta_j=\min(1,\sqrt{D_{E\setminus j}}R_{d+1}(B,t))$, with $D_{E\setminus j}$ the dimension outside block $j$ in $E$. To see this, pair the normalized partial trace with any unit normalized-Hilbert–Schmidt test on the remaining factors. Every such test lifted by identity on $j$ misses at least one layer. The polynomial subtraction of Section 2 bounds the absolute pairing by $R_{d+1}(B,t)$. Duality bounds the normalized Hilbert–Schmidt norm, and conversion to operator norm gives the dimension factor. A large hidden dimension can make this estimate vacuous. The measured return would then require other evidence before it could constrain preparation costs.

## 6. What was checked

[The calculation](layers.py) tests the discrete support bound, direct spin evolutions, interpolation through intermediate $r$, erasure and the block construction. The calculations are synthetic. The general proofs are written arguments. The method uses established spin-chain and fermionic techniques. See [Cappellaro, Viola and Ramanathan on transfer through mixed chains](https://arxiv.org/abs/1011.0736) and [spin chains as mirrors](https://arxiv.org/abs/quant-ph/0501007). No priority or experimental claim is made.

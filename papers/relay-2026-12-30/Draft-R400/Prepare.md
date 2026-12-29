# How long does one bit of order take to distribute?

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Written proof**

[Research guide](README.md) · [Spin propagation in R399](../Draft-R399/Relay.md) · [Checks](prepare.py) · [Output](prepare.txt)

A register can hide one bit of order so thoroughly that every proper subset of its sites looks completely random. This is cheap in total entropy deficit and expensive in local preparation time. With a deadline, many local supplies can replace one concentrated supply. Here are exact prices for two circuit tasks and a sharp asymptotic time law for bounded interactions.

Place $d\ge2$ data qubits along a path, separate from any later sender. Write
$$
 P=\prod_{i=1}^d Z_i,\qquad
 \sigma_q=2^{-d}(I+qP),\qquad f(q)=1-h_2((1+q)/2),\qquad 0\le q\le1.
$$
Here $h_2$ is binary entropy in bits. The entropy deficit of a state on dimension $D$ is $\log_2 D-S(\rho)$, its relative entropy from the maximally mixed state. The two parity classes have equal size, so the deficit of $\sigma_q$ is $f(q)$. This price is in bits. Conversion to work or heat needs a physical model.

## 1. Two distinct circuit tasks

Initially the sites are independent. Each contains a data qubit and optional finite scratch space. Within a site the state is arbitrary. Charge the **sum** of the initial site deficits, including all scratch. A layer permits disjoint nearest-neighbour gates, with local operations on individual sites free. Use a fixed schedule of trace-preserving unital quantum channels, each on its own wires. They preserve fully random inputs. A local gate can toss a private coin. There is no uncharged common randomness between gates or remote controller carrying a signal. Tracial scratch may be added in advance and discarded at the end. This model includes all deterministic unitary circuits on these sites.

At depth $L\ge1$ put $k=\lceil d/(2L)\rceil$. There are two requirements.

* For **just the parity expectation** $|\langle P\rangle|\ge q$ the minimum input cost is exactly
$$
                       k f(q^{1/k}).
$$
* For **the complete state** $\sigma_1$ at depth $L\ge2$ the exact minimum is

```math
           K=\max\!\left(1,\left\lceil\frac{d-2}{2(L-1)}\right\rceil\right)
           \quad\text{bits}.
```

For $`0<q<1`$ the minimum cost of $\sigma_q$ lies between $`\max\{k f(q^{1/k}), K f(q)\}`$ and $K f(q^{1/K})$. These expressions agree when $K=k$. A gap remains in general. At depth one and $d>2$ a nonzero correlation in $\sigma_q$ across every cut is impossible since the output factors across some cut.

For example, with ten sites and two layers, parity one costs three clean bits if proper subsets may show structure. A parity-one distribution uniform over all even strings costs **four** clean bits. Its final deficit is still only one bit.

### Lower bound for the expectation

Select output sites $1,1+2L,1+4L,\ldots\le d$. Their backward cones of input sites are disjoint. A common ancestor would have to reach both sites in $L$ layers, whereas the first layer can reach at most two adjacent sites and each additional layer adds at most one at either end.

Replace the input state of a selected cone by its maximally mixed state. The selected output is then maximally mixed and independent of everything else. Indeed at each layer the wires still needed to feed that site have only maximally mixed inputs uncorrelated with their complement. Unitality propagates this property. Thus the parity expectation vanishes with any one such replacement, for arbitrary states on the other disjoint blocks.

For cone $i$ with state $\rho_i$, let $c_i$ be a median eigenvalue and $`a_i=\|\rho_i-c_iI\|_1`$. Its dimension is even. Ordering eigenvalues, $a_i$ equals the sum of the larger half minus the sum of the smaller half, so $0\le a_i\le1$. Coarse-graining to these two halves gives deficit at least $f(a_i)$, with equality for a flat spectrum inside each half. By multilinearity we can replace **every** $\rho_i$ by $\rho_i-c_iI$ without changing the parity expectation. Each omitted term vanishes by the cone argument. Trace norm contraction on Hermitian inputs and the product trace norm give
$$
              q\le\prod_i a_i,\qquad
              \text{input deficit}\ \ge\sum_i f(a_i)\ge k f(q^{1/k}).
$$
The last inequality uses convexity and monotonicity of $x\mapsto f(e^x)$ for $x\le0$, since $f$ is convex increasing on $[0,1]$. Zero bias follows separately.

Partition into $k$ consecutive blocks of length at most $2L$. In each put one central biased qubit of polarization $q^{1/k}$ with all other data tracial. Grow its $Z$ to the product of the block's $Z$ operators by CNOT gates with a fresh qubit as control and the boundary qubit as target. Start with the middle pair, then extend both ends in parallel as needed. This takes at most $L$ layers. The product of the resulting block parities has expectation $q$, attaining the price.

### An extra constraint for the whole distribution

Suppose $d>2$ and $L\ge2$. Take interior sites $2,2+2(L-1),2+4(L-1),\ldots\le d-1$ just **before** the final layer. Their $K$ backward cones through $L-1$ layers are disjoint. Replace one such cone by a tracial input. Up to that time the chosen site has stayed tracial and independent. Every gate touching it so far has had tracial inputs independent of the other wires, since that gate lies in its backward cone. Starting from product sites, the left and right sides therefore remain independent of each other as well. The last layer can couple this site to at most one side. The final state factors across at least one nonempty left-right cut through an incident edge.

The input relative entropy to this modified experiment is exactly that cone's deficit. By data processing it is at least the relative entropy of the actual output to the modified product output. This dominates the actual mutual information across that cut, since relative entropy to a product equals mutual information plus two marginal divergences. In $\sigma_q$ every proper marginal is tracial, giving mutual information $f(q)$ across every cut. Summing over the cones proves the $K f(q)$ bound. For $d=2$ use the entropy deficit bound directly.

There is a dimension-independent error version. If the final state has trace distance at most $\epsilon$ from $\sigma_q$, measure the two side parities. Each has absolute bias at most $u=\min(2\epsilon,1)$ and their product has expectation at least $q-2\epsilon$. With $v=\max(q-2\epsilon,0)$ the mutual information is at least $\max(0,f(v)-f(u))$. Indeed the first side has entropy at least $1-f(u)$, and for $q\ge2\epsilon$ the parity disagreement bit has entropy at most $1-f(v)$ and determines the first side given the second. Thus the lower bound survives with that substitution. Also replace $q$ by $v$ in the expectation bound.

### Exact construction with local randomness

When $K=1$ take one block as above. For $K>1$, reserve the first and last sites for the last layer. Split the interior into $K$ consecutive blocks of lengths between $2$ and $2(L-1)$. If $d-2=2K-1$, reserve only the last site instead and use $K$ pairs. These cases suffice by the formula for $K$. Use $L-1$ layers to prepare independent block parities of bias $q^{1/K}$.

In the last layer extend the outside block or blocks to the reserved sites. Simultaneously at each boundary between blocks, either flip the adjacent two qubits together by $X\otimes X$ or do nothing with equal chances, independently for each boundary. Every operation uses disjoint pairs. Each random gate may be implemented by a controlled double flip using one tracial local scratch bit, later ignored. A product of block parities survives the average only if it selects both or neither of the blocks at each boundary. Only the identity and full product survive. The complete data output is $\sigma_q$. At $q=1$ this attains the lower bound exactly. Scratch and correlations with discarded bits matter here. Closed unitary evolution on the data alone preserves its entropy and cannot turn $K>1$ bits of deficit into one.

A single localized biased seed of the correct strength and tracial surroundings needs exactly $\lceil d/2\rceil$ layers for $q>0$. Its forward cone must reach every site and the one-block circuit attains this. By contrast, if correlations already exist across the initial sites, the product-input lower bounds need not hold. Supplying $\sigma_q$ itself costs $f(q)$ bits and zero gate depth by convention. This explains why that convention alone cannot price its creation.

## 2. Bounded continuous interactions

Now start with one central seed $2^{-d}(I+qX_s)$, $`0<q\le1`$, and use unitary motion. Each adjacent bond term can be time dependent, with instantaneous spectral width at most $b>0$ for the entire term on that bond. Onsite rotations are free. Take $\hbar=1$. No extra clean systems, measurements or external communication occur during preparation. The schedule can be prescribed in advance. With $\ell=\lceil(d-1)/2\rceil$ the farthest endpoint distance for a central seed, the infimum time for **exact** preparation satisfies
$$
          \boxed{\displaystyle 2b T_{\min}=\ell+\Theta(\ell^{1/3}) .}
$$
Both the leading coefficient and the order of the positive correction are forced. The coefficient of the correction is not determined here. This statement concerns local, independently controllable bonds. It does not impose a time-independent Hamiltonian.

### Why there is a correction

Track $X_s$ by conjugation under the motion. End with $P$, as required by $q>0$. Orient the path toward the farther endpoint. Group traceless product words by their rightmost occupied site relative to $s$. Write $V_j$ for block $j$ of the evolving operator in this decomposition, $`u_j=\|V_j\|_2`$ in normalized Hilbert–Schmidt norm and $p_j=u_j^2$. Then $\sum p_j=1$, initially at $j=0$. Extend by zero outside the physical range.

The commutator generator is skew-adjoint and block tridiagonal. Only the bond between successive blocks connects them, with norm at most $b$ by subtracting the center of its spectrum. This is the support argument in [R399, Section 3](../Draft-R399/Relay.md). It applies at each instant, including for time-dependent controls. Use $r=2bt$ as time variable. For $m(r)=\sum j p_j$ and $E(r)=\sum_j(u_{j+1}-u_j)^2$, adjacent currents give
$$
 m'(r)\le\sum_j u_j u_{j+1}=1-E(r)/2.
$$
For $\lambda>0$ let $M=\sum_j e^{2\lambda j} p_j$. By the same current calculation,
$$
 M'\le\sum_j(e^{2\lambda(j+1)}-e^{2\lambda j})u_j u_{j+1}
       \le 2\sinh(\lambda)M.
$$
The second inequality pairs $e^{\lambda j}u_j$ with the next weighted amplitude and uses Cauchy–Schwarz. Onsite rotations preserve each block norm.

Fix $R=2bT\ge1$. Let $\delta=R-m(R)$ and $\lambda=R^{-1/3}$. For all $0\le r\le R$,
$$
 \mathbb E_r e^{2\lambda(j-r)}
 \le e^{2r(\sinh\lambda-\lambda)}<3 ,
$$
using $\sinh\lambda-\lambda\le\lambda^3/5$ for $0\le\lambda\le1$. Therefore $`\mathbb E_r(j-r)_+\le 3R^{1/3}/2`$. The lag $r-m(r)$ is nondecreasing, so
$$
              \mathbb E_r |j-r|\le3R^{1/3}+\delta .
$$
If $`\delta<R^{1/3}`$, at least half the probability lies within $8R^{1/3}$ of $r$. The largest $p_j$ is then at least $1/(34R^{1/3})$. Telescoping the differences of consecutive $u_j^2$ from the left and applying Cauchy–Schwarz gives $p_j\le 2\sqrt{E(r)}$. Integration of the drift bound now gives
$$
        R-m(R)\ge R^{1/3}/9248 .
$$
The same inequality holds immediately if $\delta\ge R^{1/3}$. Exact preparation gives $m(R)=\ell$ and $R\ge\ell$ by drift. This proves the lower bound. More generally trace distance $\epsilon$ from the target implies normalized overlap with $P$ at least $1-2\epsilon/q$. For $h=\max(0,1-2\epsilon/q)$, $m(R)\ge\ell-(d-1)(1-h^2)$ since at least $h^2$ of the squared norm is in the final block. This is one finite-error relaxation, weak at fixed nonzero error.

### A pulse that attains the order exactly

Use one central CNOT to replace $X_s$ by $X_s X_{s+1}$, choosing $s=\lceil d/2\rceil$. This takes at most $\pi/b$ since CNOT has eigenvalues $\pm1$. Work on the two resulting arms in parallel, indexing each from its central end. On an arm of $n$ sites put $c_j=Z_1\cdots Z_{j-1}X_j$ for $1\le j\le n$. Use the Hamiltonian
$$
             H=-\tfrac12\sum_{j=1}^{n-1} g_j(t) Y_j X_{j+1},
                    \qquad |g_j|\le b.
$$
As $ic_jc_{j+1}=Y_j X_{j+1}$ and the $c_j$ anticommute, the coefficients of the evolving $\sum_j u_j c_j$ obey
$$
          \dot u_j=g_{j-1}u_{j-1}-g_j u_{j+1}
$$
with missing terms zero. An isolated bond supplies a planar rotation of angular speed $b$. We will take the first coordinate exactly to the last. A final onsite rotation converts $c_n$ to the all-$`Z`$ product on that arm.

For an integer $w\ge8$ with $4w\le n$, use the compact profile

```math
 H_0(z)=
 \begin{cases}
 z^4 &0\le z\le1,\\
 1+4(z-1)-2(z-1)^2 &1\le z\le3,\\
 (4-z)^4 &3\le z\le4,\\
 0 &\text{otherwise}.
 \end{cases}
```

Put $\phi(x)=H_0(x/w)$ and $A=\int\phi$. Set the speed $v=2b\sqrt{1-24/w^2}$. For $0\le t\le(n-4w)/v$ prescribe

```math
 u_j(t)=\left(A^{-1}\int_{j-1-vt}^{j-vt}\phi(x)\,dx\right)^{1/2},
 \qquad g_j(t)=\frac{v\phi(j-vt)}{2A u_j(t)u_{j+1}(t)} .
```

Use zero for vanishing denominators. These are precomputed functions of time. Differentiating the integrated probabilities gives exactly the evolution equation. At a moving support edge a newly occupied amplitude grows as elapsed time to power $5/2$, so the equation continues there with zero derivative.

To check the bond cap, let $x=j-vt$, $L_x=\int_{x-1}^x\phi$ and $R_x=\int_x^{x+1}\phi$. We need
$$
          L_x R_x\ge(1-24/w^2)\phi(x)^2 .
$$
* On $0\le x\le w-1$ the stronger inequality with factor one follows by integrating $x^4$ and cancelling the common scale. For $x\ge1$ the difference after multiplying by $25w^8$ is $10x^4-5x^2+1>0$. For $0\le x\le1$ it is $x^5[1+5x+5x^2(2-x)(1-x)]\ge0$. Reflection covers the right edge.
* On $w-1\le x\le3w+1$, put $a=\phi(x)\ge(7/8)^4$. The derivative has magnitude at most $4/w$ and Lipschitz constant $12/w^2$. The two integrals are bounded below by the positive quantities $a\mp\phi'(x)/2-2/w^2$. Their product is at least $a^2-(4a+4)/w^2\ge a^2(1-24/w^2)$.

Prepare $u(0)$ from the first coordinate by at most $4w-1$ successive planar rotations on the first $4w$ sites. Rotate the translated profile into the last coordinate using the same count on the final sites. Each angle can have magnitude at most $\pi$. Thus the arm time is at most
$$
       2(4w-1)\pi/b+(n-4w)/v.
$$
Taking $w$ of order $n^{1/3}$ gives $2bT_{\rm arm}\le n+O(n^{1/3})$. The longer arm has length $\ell+O(1)$. Waiting with bonds off on the earlier arm completes the construction. Arbitrary finite short arms can instead use successive quarter turns. All rates here assume exact control. Pulse errors and the physical cost of the controller require separate treatment.

## 3. Consequence for transferring an unknown qubit

There is a second use for the same controlled pulse. Let the two physical endpoints now be $m$ links apart. Allow the same controls, with all intermediate qubits initially unknown. Demand exact delivery of an endpoint qubit including its entanglement with an arbitrary reference. Then
$$
                    2bT_{\min}^{\rm transfer}=m+\Theta(m^{1/3}).
$$

For the lower bound specialize to maximally mixed remaining qubits and the sender's two sign eigenstates. Exact delivery forces the evolved sign to be supported entirely at the far endpoint. Indeed its overlap with the receiver's corresponding sign is one and both have unit normalized Hilbert–Schmidt norm. The drift and concentration proof above applies with $m(R)=m$.

For the upper bound place **three** identical moving profiles successively along one path of $n=m+1$ sites, initially in three length-$`4w`$ windows. Touching profiles could meet in a lattice cell when their boundary falls inside it. To exclude that overlap, leave **two empty cells** between successive windows at the initial integer alignment, using offsets $0,4w+2,8w+4$ and total length $12w+4$. At every real time the occupied sites of the profiles are disjoint. Drive each active bond using its own profile, with all other bonds off. This is a single Hamiltonian, since the supports of the required bond controls do not intersect. Move the profiles by $n-(12w+4)$ sites. The common translation is exact for all three columns. Packing and unpacking the first and last three coordinate vectors takes $O(w)$ planar rotations each way. For example, successively eliminate the entries below each of three pivots with adjacent rotations, preserving columns already reduced to their pivots. The unused dimensions permit either orientation.

Thus conjugation sends $c_1,c_2,c_3$ exactly to $c_{n-2},c_{n-1},c_n$. While a single such string has a long prefix, the products $ic_1c_2,ic_2c_3$ give two anticommuting local signs carried to the corresponding pair at the receiving end. Each pair is an encoded Pauli algebra confined to three sites. A fixed local unitary on three qubits identifies it with the endpoint Pauli algebra. Choose a basis in the positive eigenspace of one sign and its image under the other as the negative basis. Such a fixed-size unitary takes $O(1/b)$ with adjacent two-site gates, here also obtainable by Pauli basis changes and CNOT gates. Composing these encodings with the transport proves the operator identity on the full endpoint algebra. This guarantees delivery on every background, with no initial purification of the other sites required. A single tracially initialized chain already suffices to prove the lower bound.

This consequence permits control on the entire path throughout transit. It does not prove the same time for a fixed Hamiltonian, or for two messages crossing under overlapping controls. In particular, arbitrary channel design is a different task from unlocking the specified silent channel by changing its background.

## 4. Relation to prior work and checks

For entropy deficit as a resource with degenerate energies see [Gour and colleagues](https://arxiv.org/abs/1309.6586). [Fang and colleagues](https://arxiv.org/abs/quant-ph/0312208) treat depth versus ancillas for parity and fanout gates. Here the task is preparing a mixed state or a particular expectation with an explicit budget of ordered inputs. [Chen and Lucas](https://arxiv.org/abs/2105.09960) give background on spatial propagation in normalized operator norm from the trace inner product. Compare [Osborne and Linden](https://arxiv.org/abs/quant-ph/0312141) for wave packets and [Acosta Coden and colleagues](https://arxiv.org/abs/2005.07819) for controlled fast transfer. The exact moving pulse here uses adjustable bonds throughout. No priority claim is made.

The [calculation](prepare.py) tests complete small-register output distributions and the parity-only alternative, checks the compact pulse rate and integrates the time-dependent rotation equations for both single and simultaneous columns. Its [log](prepare.txt) concerns synthetic calculations. The lower bounds and the asymptotic statements are written proofs.

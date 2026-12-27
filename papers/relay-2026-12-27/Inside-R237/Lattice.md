# How fast can one site collect a weak signal?

**Daniel John Murray · The Bounded Observer · R237 · Analytical draft for review**

[Guide](README.md) · [A sharp deadline](Deadline.md) · [Checks](lattice.py) · [Results](lattice.txt)

A lattice Hamiltonian can leave a tiny trace outside any proposed signal cone. Can a very large apparatus add those traces together and beat the time needed to read a bit at one site? **With bounded interactions between neighbours and polynomial growth of the available local resource, the tails leave the leading time exponent unchanged.** This holds even with initial entanglement across the apparatus.

For a continuously available signal of size $N^{-2}$ per unit resource under degree-$`d`$ polynomial growth, the shortest time in the class below grows as $N^{2/(d+1)}$. A signal available for only a bounded integrated time gives a different answer, $N^{2/d}$, attainable with prior entanglement. For a pulse fading as inverse time squared, Section 6 finds a logarithmic gain from combining scales when the probes start independently in two dimensions. These statements compare families with a fixed advantage over guessing.

## 1 · Experiment

Keep the degree cap and all resource and graph growth constants independent of the wave number. Matching upper constructions assume an integer dimension and a family admitting the indicated boxes, with degree cap at least twice the dimension and sufficiently large fixed growth constants. The lower bounds also apply to more restrictive families.

Take finite graphs of maximum degree at most $\Delta\ge1$. Each site has a finite-dimensional quantum system, possibly including both field and instrument. Write $B_r$ for the graph ball of radius $r$ around the receiver $o$. Between times $0$ and $T$ the comparison Hamiltonian has arbitrary on-site terms and one term $h_e(t)$ per edge with $`\|h_e(t)\|\le J`$. Take piecewise continuous coefficients and fix positive $J,\hbar,\kappa$ independently of $N$. The active Hamiltonian adds on-site self-adjoint terms obeying

$$
 -c(t)E_x(t)\le W_x(t)\le c(t)E_x(t),\qquad
 c(t)=\frac{\kappa g(t)}{N^2},\qquad E_x(t)\ge0,\quad g(t)\ge0.
$$

Here $E_x$ is a positive local resource. For a simple strength limit take $`E_x=E_* I`$. The dependence on $N$ abstracts the square-amplitude channel of R236, Section 1 of *The reference action needed to distinguish the two waves*. Treating that channel as a sum over local sites is an extra assumption. A single reduced gravitational mode does not supply this lattice.

The initial states for equally likely inputs $j=0,1$ may differ, with arbitrary entanglement, including external purifying systems. In the comparison evolution the allowed receiver has identical statistics for both inputs. Count all trials. A final effect $0\le F\le I$ at $o$ reports the guess 1. Any feedback or memory must use the same local interaction rules. Remote records are unavailable until communicated.

## 2 · How large is a propagation tail?

For the comparison evolution define $A_r(t)$ by evolving $F-I/2$ backwards from $T$ to $t$ using the Hamiltonian restricted to $B_r$, extending by identities. Write $A(t)$ for the full version and $D_r=A_r-A_{r-1}$ for $r\ge1$. Set

$$
 a=4\Delta J/\hbar,\qquad v=\mathrm e a,\qquad
 L_r(s)=\tfrac12\sum_{m\ge r}\frac{(as)^m}{m!}
 \le\tfrac12\exp(vs-r).
$$

The following deliberately loose Lieb–Robinson estimate holds separately for either Hamiltonian, even if on-site strengths grow with system size.

```math
 \|D_r(t)\|,\quad \|A(t)-A_{r-1}(t)\|\ \le\ \tfrac12 L_r(T-t).
```

**Proof.** Remove all on-site terms by the product interaction picture. This preserves edge supports and norms, and rotates the terminal observable by the same on-site unitary in each comparison of volumes. For the resulting Heisenberg transport $`\tau_{u,w}(P)=U(w,u)^*P U(w,u)`$ fix $Q$ supported on $Y$ and let $C(X,w)$ be the supremum of $`\|[\tau_{u,w}(P),Q]\|/(2\|P\|\|Q\|)`$ over nonzero observables on $X$, with $Q\ne0$. Differentiating in $w$ and using the Jacobi identity gives

```math
 C(X,w)\le {\bf1}_{X\cap Y\ne\varnothing}
 +\frac{2J}{\hbar}\sum_{e\cap X\ne\varnothing}\int_u^w C(e,z)\,dz .
```

Indeed the homogeneous commutator with the transported sum of edges meeting $X$ generates a norm-preserving unitary rotation. The remaining terms contain the commutator of each transported edge with $Q$.

Cut the edges leaving $B_{r-1}$. Interpolating in the time $u$ of switching from full to cut evolution gives an integral of the commutators of each cut edge with the observable evolved inside from $T$ to $u$, divided by $\hbar$. The exterior evolution cancels. Iterate the displayed inequality inside with $Q$ the cut edge at $u$. Each completed chain of $m$ edges starts at $o$, consecutive edges intersect, and its last edge crosses the cut. Hence $m\ge r$. There are at most $\Delta(2\Delta)^{m-1}$ such chains, allowing repeats. Time ordering contributes $(T-t)^m/m!$ and each edge a factor $2J/\hbar$. The factorial also sends the iteration remainder to zero since $C\le1$. Summing and using $`\|F-I/2\|\le1/2`$ proves both bounds by choosing the larger region to be $B_r$ or the full graph. The exponential estimate follows by multiplying each summand by $\exp(m-r)\ge1$.

The propagation method is standard. See [Nachtergaele, Sims and Young, 2019](https://arxiv.org/abs/1810.02428) for general quasi-locality bounds. The speed $v$ here is an upper estimate in graph steps per time.

## 3 · A budget in the active state alone

Write $E(B_r)=\sum_{x\in B_r}E_x$ and $`M_{j,r}(t)=\mathrm{Tr}[\rho^{\rm active}_j(t)E(B_r,t)]`$. Assume **neutrality** for the chosen reading, meaning $[A_r(t),E(B_r,t)]=0$ for every $r,t$. This holds for scalar strength limits. It also holds for time-independent charges conserved by every restricted comparison Hamiltonian and a receiver commuting with the charge. The active coupling can exchange charge. No variance bound is required.

For any measurable nonnegative integer radius $R=R(t)$,

$$
 P_{\rm succ}-\tfrac12\le
 \max_j\int_0^T\frac{c(t)}{\hbar}
 \left[M_{j,R}(t)+\sum_{r>R}L_r(T-t)M_{j,r}(t)\right]dt .
$$

Stop the sum when the ball covers the connected component. An entire observable shell with support missing every sensitive site may be dropped. Dropping selected charges within a retained ball would need a separate commutation argument.

**Proof.** Differentiate $`\mathrm{Tr}[\rho^{\rm active}_j(t)A(t)]`$. Its endpoint difference is the change of the event probability from comparison to active. The derivative is $i\langle[\sum_x W_x,A]\rangle/\hbar$. At each time expand $A=A_R+\sum_{r>R} D_r$. For either type of summand $B$ on $B_r$, only $W=\sum_{x\in B_r}W_x$ contributes. Both summands commute with $E=E(B_r)$ since the preceding ball's observable commutes with charges in the added layer.

The two form inequalities give $W=E^{1/2}K E^{1/2}$ with $`\|K\|\le c(t)`$, by inversion on the support and zero extension across the kernel. Commuting $B$ past $E^{1/2}$ gives $`|\langle WB\rangle|\le c(t)\|B\|\langle E\rangle`$ by Cauchy–Schwarz, also for mixed states. The commutator costs at most twice this. Apply Section 2 and $`\|A_R\|\le1/2`$. The two comparison probabilities agree, so the change in equal-prior success is at most the larger individual event change.

## 4 · Without neutrality

A weaker estimate uses mean resources in two **cut** evolutions. Delete all edges leaving a fixed ball $B_R$ in both experiments. Let $\overline M_{j,R}^{\rm cut}$ be the arithmetic mean of the active and comparison expectations of $E(B_R)$ under these cut dynamics. Then

```math
 P_{\rm succ}-\tfrac12\le L_{R+1}(T)+
 \max_j\sqrt{2\int_0^T c(t)\overline M_{j,R}^{\rm cut}(t)\,dt/\hbar}.
```

Each full event differs from its cut version by at most $L_{R+1}(T)/2$. Purify the common initial reduced state on the ball separately for each input. The overlap of its two evolutions starts at one. Its derivative has magnitude at most $c(t)/\hbar$ times the geometric mean of the two cut charges by the same factorization. Integrate using the arithmetic mean. The event change is at most the norm distance of the two vectors, giving the square root. This argument requires no assumption of identical comparison outputs after cutting. A charge bound measured only in the original uncut system need not survive cutting.

**Failure of the linear estimate.** In units with $\hbar=\kappa=g=1$ take a single site with hidden bit $j$ and receiver qubit initially $\sqrt{1-N^{-2}}|0\rangle+N^{-1}|1\rangle$ for $N\ge2$. Set $E=N^2 |1\rangle\langle1|$ on the qubit. The active term is the product of the two projectors onto 1 and the comparison Hamiltonian is zero. The mean charge stays one. After time $\pi$ an $X$ measurement gives advantage $\sqrt{1-N^{-2}}/N$. This exceeds $\pi/N^2$ for $N\ge4$. The measurement mixes charge sectors. A fixed mean alone permits a rare high-charge component to contribute through its amplitude.

## 5 · The time exponent and its attainment

Suppose $M_{j,r}(t)\le C(1+r)^d$ uniformly, $d\ge1$. Take $R(t)=\lceil v(T-t)\rceil$. Section 3 gives

```math
 P_{\rm succ}-\tfrac12\le
 \frac{\kappa C C_d}{\hbar N^2}\int_0^T g(t)[2+v(T-t)]^d\,dt,\qquad
 C_d=1+\tfrac12\sum_{k\ge1}\mathrm e^{-k}(1+k)^d.
```

For Section 4 assume the same growth bound on the cut means. For target advantage $\eta>0$ choose $R=\lceil vT+\log(1/\eta)\rceil$, leaving tail at most $\eta/2$. The same necessary powers follow in both cases, with constants depending on the target.

| Availability | Necessary time for fixed advantage |
|---|---|
| $0\le g\le1$ | $\Omega(N^{2/(d+1)})$ |
| $`\int_0^T g(t)\,dt`$ uniformly bounded | $\Omega(N^{2/d})$ |

Both powers can be attained in the class for integer $d$. Use an $m^d$ box, with local hidden bits all equal to $j$ and strength limits $`E_x=E_* I`$. Only the receiver qubit at a corner is measured. During sensing each site couples its hidden bit and probe by the product of their projectors onto 1 times $`\kappa E_* g(t)/N^2`$. The hidden registers are otherwise inaccessible. This example assumes the signal is present throughout the box.

* **Continuous availability.** Start the corner probe in $|+\rangle$ and all other probes in zero. Create a superposition of all zeros and all ones by spreading along one axis at a time in $d(m-1)$ parallel layers. A gate uses the edge Hamiltonian $J|1\rangle\langle1|\otimes X$ for time $\pi\hbar/(2J)$. It flips the target conditionally with phase $-i$. Sense with $g=1$ for $`\pi\hbar N^2/(\kappa E_*m^d)`$, switching the coupling off during gates. Reverse all layers by opposite Hamiltonians. The gate phases cancel and the receiver ends in $|+\rangle$ or $|-\rangle$. Total time is $`d(m-1)\pi\hbar/J+\pi\hbar N^2/(\kappa E_*m^d)`$. Take $m=\lceil N^{2/(d+1)}\rceil$.
* **Finite integrated availability.** Supply the entangled probe state in advance. For instance take $g(t)=(1+t)^{-2}$ and sense only for $0\le t\le1$. Choose $`m=\lceil(2\pi\hbar N^2/(\kappa E_*))^{1/d}\rceil`$ and reduce the sensitive strength by the factor $`2\pi\hbar N^2/(\kappa E_*m^d)\le1`$. The relative phase is again $\pi$. Reverse the layers to read at the corner. Decoding costs order $N^{2/d}$.

These are optimal powers over the specified class. The constructions assume coherent control and an extended input. They establish no corresponding construction in a quantized gravitational field. Long-range edges, growing edge strengths, different access channels or faster volume growth change the problem. Graph connectivity and resource growth enter separately. Euclidean embedding is unnecessary.

## 6 · Paying for entanglement after the clock starts

There is a sharper answer for the fading envelope $g(t)=(1+t)^{-2}$. Keep the scalar strength limit $`E_x=E_*I`$ and assume $|B_r(x)|\le C(1+r)^d$ around **every** site. Require the initial state conditioned on each input to be a product over sites, or a mixture of such products. Include field and memory in this requirement. The optimal time for any fixed target success strictly between one half and one in this class obeys

```math
 \boxed{\displaystyle
 T_{\rm product}=
 \begin{cases}
 \Theta(N^4) & d=1,\\
 \Theta(N^2/\log N) & d=2,\\
 \Theta(N^{2/(d-1)}) & d>2.
 \end{cases}}
```

The upper constructions use integer $d$. In two dimensions the logarithm comes from collecting a comparable increment at every doubling of length. The apparatus must preserve the direction of the accumulated phase through the mergers.

### Lower bound

Cut the ball as in Section 4 with $R=\lceil vT+\log(1/\eta)\rceil$ for target advantage $\eta$. It has $M=O((1+T)^d)$ sites. Interpolate the cut Hamiltonian by multiplying the sensitive terms by $\lambda\in[0,1]$. For a pure product input, the generator of variation of its final vector pulled back to time zero, up to sign and the factor $i/\hbar$, is

```math
 K_\lambda=\int_0^T\sum_x U_\lambda(t,0)^* W_x(t)U_\lambda(t,0)\,dt.
```

This follows by differentiating the propagator. The derivative of the final event probability has magnitude at most $\mathrm{sd}(K_\lambda)/\hbar$ by the commutator inequality $|\langle[K,F']\rangle|\le2\mathrm{sd}(K)\mathrm{sd}(F')$, since the pulled-back effect $F'$ has standard deviation at most $1/2$.

Write $Z_x$ for each transported summand at time $t$ divided by $`c(t)E_*`$, setting it to zero when the denominator vanishes. Its norm is at most one. If two sites are distance $\ell>0$ apart, replace both operators by transports inside their respective balls of radius $\lfloor \ell/3\rfloor$. The replacements have zero covariance in the initial product state. Section 2 with an observable of norm one bounds the original absolute covariance by $4L_{\lfloor \ell/3\rfloor+1}(t)$, since each replacement changes the product mean and product of means by at most its norm error each. Beyond $\ell>6vt$ this is at most $2\exp(-\ell/6)$. Inside that distance use the unit covariance bound. Summing first over neighbours and then over centres gives

$$
 \mathrm{Var}\left(\sum_x Z_x\right)\le C' M (1+t)^d .
$$

The far sum converges uniformly by polynomial ball growth. Use the triangle inequality for standard deviation under the time integral and integrate over $\lambda$. Convexity of the event change extends the estimate to mixtures. The full comparison probabilities agree, so for a constant $C''$ independent of $N,T$,

```math
 \eta/2\le \frac{C''(1+T)^{d/2}}{N^2}
 \int_0^T (1+t)^{d/2-2}\,dt .
```

This yields the three lower bounds. This variance argument uses the connection between propagation and metrological sensitivity studied in [Universal shot-noise limit for quantum metrology with local Hamiltonians](https://arxiv.org/abs/2308.03696). Here both the cut for final delivery and the time-dependent sensitivity matter.

### Attaining all three rates by repeated mergers

Use the box inputs from Section 5, now starting with product probes. At each scale $h=1,2,4,\ldots,m$ work simultaneously on disjoint cubes of side $h$. Keep the two possible probe states for each cube encoded in a corner qubit as equatorial states separated by angle $2x$ with overlap magnitude $\cos x$, $0\le x<\pi/2$. At scale one begin with $x=0$. The hidden bit controls the pulse only. All processing gates are independent of it.

1. At each larger scale move the $2^d$ smaller packets to neighbouring positions by swaps and merge them to one qubit. Their two possible product states have overlap magnitude $(\cos x)^{2^d}$. Two pairs of pure vectors with equal Gram matrices are related by an isometry. Adjust irrelevant phases, then implement each pairwise merger by a two-qubit unitary with one output reset to zero. This is the two-state instance of [coherent data gathering](https://arxiv.org/abs/1201.6625). A constant number of packets per cube takes $O(h)$ layers including transport. A two-site unitary can be implemented in time $\pi\hbar/J$ by choosing a Hermitian logarithm with angles in $[-\pi,\pi]$.
2. Fan out the retained qubit in the computational basis as in Section 5, using the cleared probes. Sense for time $h$ and undo the fanout. Orient the two incoming phases so that the pulse increases their separation. Since all earlier and current operations have taken at most $C_0h$ time by the geometric series, the available increment in $x$ is at least
   $$
   \delta_h=\frac{\kappa E_* h^d}{2\hbar N^2}\frac{h}{(1+C_0h)^2}
   \ \ge\ c_0 h^{d-1}/N^2 .
   $$
   Reduce the coupling when the target is reached. Remaining gates may be omitted.

The precise quantity to carry between levels is $u(x)=\sqrt{-2\log\cos x}$. Merging multiplies $u$ **exactly** by $2^{d/2}$. Sensing increases $u$ by at least the increment in $x$ because $u'(x)=\tan(x)/u(x)\ge1$, with limit one at zero. The inequality follows from $\log(1+\tan^2 x)\le\tan^2 x$. Thus unless the target has already been reached, at side $m$,

$$
 u_{\rm final}\ge\frac{c_0 m^{d/2}}{N^2}
 \sum_{h=1,2,4,\ldots,m} h^{d/2-1}.
$$

The sum is bounded above and below by positive constants in one dimension, grows as $\log m$ in two, and grows as $m^{d/2-1}$ above two. The optimal decision on the remaining qubit succeeds with probability $(1+\sin x)/2$, obtained by diagonalizing the difference of the two pure states. Any fixed target below one therefore needs only a constant $u$. Choose a sufficiently large power-of-two side on the stated scale. Total time is $O(m)$ including local delivery to the corner. The result uses exact programmable gates and a known pair of possible states. Noise and unknown continuous phases require separate analysis.

**Other fading laws.** The same proof for $g(t)=(1+t)^{-p}$ with fixed $p\ge0$ replaces the lower-bound integral by $`\int_0^T(1+t)^{d/2-p}\,dt`$ and each available increment by at least $c_p h^{d+1-p}/N^2$. Thus the size of the decisive quantity is

$$
 \frac{T^{d/2}}{N^2}\sum_{k=0}^{\lfloor\log_2 T\rfloor}2^{k(1+d/2-p)}
$$

up to fixed factors for large $T$, with the sum comparable to the integral by grouping times between successive powers of two. The optimal time scales as $N^{2/(d+1-p)}$ below $p=1+d/2$, as $(N^2/\log N)^{2/d}$ at equality, and as $N^{4/d}$ above it. This explains the special role of two dimensions in the inverse-square example.

## 7 · Finite checks

Run [lattice.py](lattice.py) using Python 3.10 or later with assertions enabled. The [transcript](lattice.txt) includes edge-chain counts, coherent transport with a moving excitation, phase decoding, multiscale mergers and the non-neutral example. In the path check the comparison Hamiltonian hops between neighbours with unit amplitude, $E_x$ counts excitations and the only sensitive term is $jE_{\rm last}/N^2$. A delocalized excitation starts at the two ends with relative phase $\pi/4$. The script compares the change in first-site population against its integrated commutator and checks the shell bounds. The two columns bound this event change by the last shell or by the total conserved charge. The fading-pulse check iterates the exact two-state overlap recurrence with three time units per unit length for preparation, one for sensing and two for cleanup, assuming sufficiently fast fixed gates. It verifies the merger overlap and lower sum without simulating the entire box. Numerical integration and finite gate checks are regression tests. The propagation and resource proofs above are analytical.

# A source made of neighboring sites

**Daniel John Murray · Bounded Observer R454 · Written construction for review**

[Finite source and cutoff](../Draft-R453/Cap.md) · [Matrix checks](source.py) · [Transcript](source.txt)

A stack of records seems to require an operation that can inspect every slot. In this realization a register at the port remembers which chain received the latest excitation. The interaction reads this register and touches the **first site only** of the selected chain. Motion elsewhere uses only neighboring pairs. The price of this implementation depends on whether one counts the occupied sector or the full physical spin space.

## 1 · Exact contract

Use the finite construction of R453 after the offset discretization. There are $A\ge1$ nonzero jumps $J_a$ on a fixed port, $S=\sum_a J_a^\dagger J_a\le RI$, a port Hamiltonian $H_0$, a supplied laboratory Hamiltonian $C$ and $B=C+H_0$. The $N_x$ possible offsets $x_l$ have probabilities $p_l$ and $|x_l|\le X$. The source starts in a pure state. Fix depth $k\ge1$ and integer $M\ge2$.

The construction implements the finite R453 Hamiltonian exactly on an invariant subspace. Hence its laboratory probabilities inherit the R453 error bound including the cutoff and discretization terms. In this article $W$ bounds the [contact speed parameter](Speed.md) $b_P(C)$, which suffices for the same construction. The locality assertion covers the source, its coupling and the extra port terms. If $C$ is local with the port at one vertex, attaching this source preserves that locality. An arbitrary supplied $C$ can itself be nonlocal.

## 2 · Put the coupling at the end of a chain

One spectral slot has $d=4M-3$ frequencies $D_j=\pi j/2$ for $|j|\le2(M-1)$. Write $D$ for their diagonal matrix and $\Omega=\pi(M-1)$ for its norm. For each label use the same real profile $g$ from [the finite construction](../Draft-R453/Cap.md). Explicitly, the coefficients $b_j$ are those of the Laurent polynomial
$$
 \left|M^{-1}\sum_{r=0}^{M-1}z^r\right|^4
 =\sum_j b_j z^j,\qquad |z|=1 .
$$
Then $g_j=b_j/(2b_0)$, where $b_0=(2M^2+1)/(3M^3)$. All $b_j$ are positive and symmetric. With $`\gamma=\|g\|`$, the integral of the squared polynomial over normalized angle is at most its mean $b_0$ because the polynomial takes values in $[0,1]$. Thus $\gamma^2\le1/(4b_0)\le3M/8$.

Orthogonalize $g,Dg,\ldots,D^{d-1}g$ in that order, starting with $g/\gamma$. They are independent by the Vandermonde determinant. Let $U$ have the resulting orthonormal vectors as columns, with signs chosen to make consecutive off-diagonal entries positive. The representation $T=U^\dagger D U$ is tridiagonal. Indeed multiplying a polynomial vector by $D$ increases its degree by at most one, and $D$ is Hermitian. The diagonal vanishes because the orthogonal polynomials have alternating parity under $j\mapsto-j$ for the symmetric weights $|g_j|^2$. Consequently
$$
 T=\sum_{i=1}^{d-1}\beta_i(|i+1\rangle\langle i|+|i\rangle\langle i+1|),
 \qquad 0<\beta_i\le\Omega,\qquad U^\dagger g=\gamma |1\rangle .
$$

## 3 · Neighboring interactions and a depth register

Use $k$ chains of length $d$. Each site has states $0$ for vacancy and $a=1,\ldots,A$ for a single excitation of that label. Only one label fits at any site. On bond $i,i+1$ of each chain put
$$
 h_i=\beta_i\sum_a
   \big(|0,a\rangle\langle a,0|+|a,0\rangle\langle0,a|\big).
$$
Its norm is $\beta_i$ because the exchanges act in orthogonal two-dimensional blocks. Denote the sum over all chains and bonds by $H_{\rm spin}$. The empty chain has energy zero. On a chain with exactly one excitation this is $I_A\otimes T$ in label and position coordinates.

Place the port, a depth register with basis $|0\rangle,\ldots,|k\rangle$ and the static offset register at the origin. Denote the offset operator by $X_0=\sum_l x_l|l\rangle\langle l|$. For the first site of chain $r$ set $E_{r,a}=|a\rangle\langle0|$. With identities on all spectators suppressed, take
$$
 V_r=\gamma\sum_a J_a\otimes |r\rangle\langle r-1|\otimes E_{r,a},
 \qquad
 H_{\rm loc}=B+H_{\rm spin}
 +\frac S2\otimes |k\rangle\langle k|\otimes X_0
 +\sum_{r=1}^k(V_r+V_r^\dagger).
$$
The launch has all sites vacant, depth zero and offset state $\sum_l\sqrt{p_l}|l\rangle$. It is stationary under the free source motion. No term tests a chain for global vacancy. The adjoint can remove an excitation only when it is physically back at the first site of the chain specified by the depth.

On the **whole** spin space the norm of $V_r+V_r^\dagger$ is $`\gamma\sqrt{\|S\|}`$. The initial and final depths are orthogonal and $E_{r,a}^\dagger E_{r,b}=\delta_{ab}|0\rangle\langle0|$. The different $V_r$ also have orthogonal input depths and orthogonal output depths. Hence

```math
 \left\|\sum_r(V_r+V_r^\dagger)\right\|\le2\gamma\sqrt R,\qquad
 \left\|\tfrac S2\otimes |k\rangle\langle k|\otimes X_0\right\|\le XR/2 .
```

The graph has $k$ arms of nearest-neighbor bonds. If desired, group all $k$ sites at distance $i$ as one site of dimension $(A+1)^k$. This gives a path with two-site interactions and bond norms at most $k\Omega$ away from the origin. The origin dimension including the port is $\dim(\mathrm{port})(k+1)N_x$. These dimensions remain bounded as $M$ grows at fixed $k,A,N_x$. The interaction strengths grow with $M$.

## 4 · Exact reduction

At depth $r$ take exactly one excitation on each of chains $1,\ldots,r$ and none on the others. Denote the direct sum of these subspaces, including the offset, by $\mathcal K$. Equivalently, for each chain $i$ the excitation count minus the depth indicator $`\mathbf1_{\{\mathrm{depth}\ge i\}}`$ is conserved and equals zero at launch. This is a proof of invariance. Those counts never enter the Hamiltonian.

Map an R453 string of length $r$ into $\mathcal K$ by placing its newest slot on chain $r$, the next on chain $r-1$ and so on. In each occupied chain apply $I_A\otimes U^\dagger$ to the slot. Set the depth to $r$, leave the offset alone and call the resulting isometry $\mathcal I$. Then $H_{\rm spin}$ intertwines with the sum of slot energies. Creation on the string prepends the slot $|a\rangle\otimes g$, which maps to $\gamma$ times a first-site excitation of label $a$ on the next empty chain. $V_{r+1}$ implements precisely that operation together with $J_a$ summed over labels. Its adjoint contracts only the newest slot. At depth $k$ the creation term stops and the offset term acts. Thus on the entire string space
$$
 H_{\rm loc}(I\otimes\mathcal I)=(I\otimes\mathcal I)H_{\rm stack}.
$$
Here $H_{\rm stack}$ includes the same laboratory and offset. Exponentiating proves equality for all times, including with a passive reference. At $k=0$ omit all chains and the depth register and retain $B+(S/2)\otimes X_0$ at launch.

The origin depth is a local count readout. Laboratory-only tests need no source inspection. Reading the position and label reports of R453 requires the corresponding measurement in the transformed chain basis. On $\mathcal K$ an effect $F$ maps to $\mathcal I F\mathcal I^\dagger$. Extend a full measurement by assigning the orthogonal complement to an unused outcome. Each chain can be decoded by an inverse basis change on its one-excitation sector, using adjacent two-mode rotations by ordinary elimination. The continuous position observable is the compressed Fourier measurement of R452. Finite bins can use a finite ancillary measurement. Decoding, measurement time and endpoint selection are supplied. The recorded time is not generally a local site position. No assertion about arbitrary intermediate monitoring or robustness to preparation outside $\mathcal K$ follows.

## 5 · Two different resource counts

The exact private dimensions are
$$
 \dim\mathcal K=N_x\sum_{r=0}^k(Ad)^r,\qquad
 \dim\mathcal H_{\rm physical}=N_x(k+1)(A+1)^{kd}.
$$
The first counts an invariant sector containing the launch. Some directions inside it might also be unused. The second counts the full tensor product before imposing the conserved charges.

The free source spectrum on $\mathcal K$ has endpoints $\pm k\Omega$. On the whole spin system, configurations in a chain with $n$ excitations split according to their left-to-right label sequence. Adjacent hops into vacancies preserve that sequence. Within each sequence the positions $`i_1<\cdots<i_n`$ evolve by the sum of $T$ on the $n$ factors of the antisymmetric power. Indeed a neighboring hop into a vacant site never reorders the factors, and a hop into an occupied site vanishes. Its energies are sums of $n$ distinct single-particle eigenvalues $D_j$. Every sequence has the same spectrum. Maximizing over $n$ fills all positive modes and minimizing fills all negative ones, independently in each chain. Thus

```math
 \boxed{
 \mathrm{width}(H_{\rm spin}|_{\mathcal K})=2k\pi(M-1),\qquad
 \mathrm{width}(H_{\rm spin})=k\pi(M-1)(2M-1).}
```

The empty launch lies halfway between the extrema in each convention. Its free energy above the global ground is therefore $k\pi(M-1)(2M-1)/2$. Extracting that much would require access outside the conserved sector.

These exact widths refer to the **free** source. For the full interacting Hamiltonian let $F$ denote the applicable free width and $b=2\gamma\sqrt R+XR/2$. On either space the width is between $\mathrm{width}(B)+F-2b$ and $\mathrm{width}(B)+F+2b$ by the variational principle. On the whole space with $k\ge1$ one may strengthen the lower bound to $\mathrm{width}(B)+F$ by using extremal free product states at depth zero. Both added interaction terms then have zero expectation. These states can have the wrong conserved charges for the launch.

For fixed positive depth, labels and accuracy slack, taking $M$ proportional to $1+W$ as allowed in R453 costs linearly many sites, polynomial invariant dimension of degree $k$, exponential microscopic dimension and quadratic global free width. This realization preserves the linear bandwidth statement **inside the invariant sector**. It supplies a specific local implementation, without an optimality claim for the unrestricted physical spin space.

## 6 · Can an arbitrary change outside this sector remove the cost?

For this particular encoding even changing the unused states has a limitation. Consider any Hamiltonian on the same path of grouped sites with only on-site and adjacent two-site terms. Retain its matrix elements on the embedded string space. Fix the origin at depth one, hold the other chains empty and choose one label on chain one. Between states with the excitation at $i$ and at $i+1$ the required matrix element is $\beta_i$. Only terms covering both sites can contribute, since the two states differ at both sites. Thus the same exchange matrix element applies on those two sites independently of the other positions on the chain.

Choose either the odd bonds or the even bonds, whichever has the larger sum of $\beta_i$. The chosen bonds are disjoint. Form two product states over these bonds, placing $(|a,0\rangle+|0,a\rangle)/\sqrt2$ on each for the first state and $(|a,0\rangle-|0,a\rangle)/\sqrt2$ for the second. Fix the remaining sites identically. These states can occupy many sites. Every term outside the selected bonds has identical expectation in the two states since the single-site reduced densities coincide. Each selected bond contributes a difference $2\beta_i$. The width on the full space is therefore at least
$$
 2\sum_{i\ \mathrm{selected}}\beta_i
 \ge\sum_i\beta_i
 \ge\frac{\mathrm{tr}(D^2)}{2\Omega}
 =\frac{\pi(2M-1)(4M-3)}{12}.
$$
Here $\mathrm{tr}(D^2)=2\sum_i\beta_i^2$ and $\beta_i\le\Omega$. Thus the quadratic order survives arbitrary nearest-neighbor extensions that preserve this embedding. Different encodings, additional constraints on the physical state space and changes to the interaction graph require separate arguments.

A sharper certificate is $\sum_i\beta_i\ge\mathrm{tr}|D|/2=\pi(M-1)(2M-1)/2$. Each hopping bond of the one-particle matrix has trace norm $2\beta_i$, so the triangle inequality gives the claim. [Digits](Digits.md) shows why even this bound cannot be applied across different encodings.

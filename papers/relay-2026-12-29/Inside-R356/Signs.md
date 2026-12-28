# How much of a quantum world can be recovered from one bit and sign switches?

**R356 · A sharp reconstruction theorem with a real control panel**

[Where the energy disappeared](Sector.md) · [Calculation](signs.py) · [Report](signs.txt) · [Older single-port problem](../Inside-R349/Port.md)

An observer sends out a signal at one address and asks only whether it returned there. There are independently labelled switches throughout the network. Each can reverse a sign. No switch supplies a quarter turn, no other detector can be read, and the observer initially knows neither the links nor the energies. Which possible systems remain indistinguishable?

## 1. Answer and assumptions

Let the closed, single-excitation space have one basis state at each of $n$ labelled addresses. Each is equipped with a coherent phase flip $I-2P_i$, where $P_i$ projects onto that address. Only $P_r$ is prepared and tested. Allow arbitrary products of the flips between flights under a fixed, finite Hermitian $H$. Assume no hidden degeneracies at the addresses, no clock drift, repeatable preparation and a common time parameter with access to arbitrarily short positive durations. Flipping every sign is a global phase, so one reference switch can be omitted. The dynamics is $U(t)=\exp(tK)$ with $K=-iH$ and $\hbar=1$.

**Theorem.** On a connected support graph with $n\ge2$, the exact short-time return data through total Taylor order $2n$ determine the entire Hamiltonian up to

$$
H\longmapsto D H D^\dagger+cI,\qquad
H\longmapsto -D\overline H D^\dagger+cI
$$

for a diagonal unitary $D$ and real $c$. Both transformations preserve all the records at all durations. The order $2n$ is necessary in the worst case, even on a path with known edges. A single site has no observable energy relative to another. On a disconnected graph only the component of the launch can be learned.

This includes the magnitudes of all links, the complete set of site energy differences up to a **single shared sign**, and the phases around loops up to the same remaining symmetry. There is no need to assume generic spectra, distinct transition frequencies or nonzero site detunings. Time units are given. Without a unit the energy scale is also relative. The proof uses ideal Taylor coefficients, not a finite shot guarantee.

In the [founding finite representation](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), a complete labelled family of rank-one tests and words representing the dynamics and flips gives these records via $\mathrm{tr}(P_r U P_r U^\dagger)$ with $U$ the whole instruction. Their availability and calibration are extra premises. A single aperture does not make these distributed controls free.

## 2. Computing with return probabilities

Work in the real space of Hermitian matrices with $\langle X,Y\rangle=\mathrm{tr}(XY)$. Put $A X=KX-XK$. This is skew-adjoint. Let $C_i$ conjugate by the sign flip at $i$. Then

$$
Q_{ij}=(I-C_i)(I-C_j)/4
$$

keeps just the two entries $ij,ji$ for distinct sites. The operators $Q$ are orthogonal projections. They are arithmetic combinations of experiments, not intermediate measurements. Write $B_{ij}(z)$ for the Hermitian matrix with entry $z$ at $ij$, its conjugate at $ji$, and zeros elsewhere. Then

$$
\langle B_{ij}(x),B_{ij}(y)\rangle=2\mathrm{Re}(\overline x y).
$$

A scalar $\langle P_r,Q A\cdots Q A P_r\rangle$ or any similar word with $m$ occurrences of $A$ is accessible at order $m$. Expand each $Q$ using the four settings and differentiate once in each of $m$ separate flight times at zero. One can instead insert $e^{tA}-I$ at each occurrence by inclusion and exclusion, omit zero-length flights and take the coefficient of $t^m$ at a **single** common duration. No negative time or inverse experiment is used. With $\ell$ projected gaps the latter version needs at most $2^m 4^\ell$ nominal words before combining repeats.

In particular if $X=L P_r$ and $Y=M P_r$ are formal instructions made from projections and derivatives, their inner product is a return word because $`L^*`$ reverses the instructions and adds a minus sign for each derivative. Its order is the sum of the two costs. A formal vector can be rescaled by a known nonzero number. No claim is made that an observer can physically prepare it.

## 3. Discover the links and choose a frame

The following three identities follow by evaluating just one matrix entry. Distinct symbols in a move designate distinct addresses.

$$
Q_{ir} A P_r=B_{ir}(K_{ir}),
$$

$$
Q_{jr} A B_{ir}(z)=B_{jr}(K_{ji}z),\qquad
Q_{ir} A B_{ir}(z)=B_{ir}((K_{ii}-K_{rr})z).
$$

The first norm squared divided by two gives $|K_{ir}|^2$. Starting from the root, discover all its neighbours. Choose phases on them so $K_{ir}>0$ and divide the formal vector by that measured magnitude. This gives a unit entry $R_i=B_{ir}(1)$. At a reached site $i$, the second identity with $z=1$ and a norm test gives every $|K_{ji}|^2$ for $j\ne i,r$. Whenever a new site is discovered, choose its phase to make the new tree edge positive in the outward direction. Divide by its magnitude to get $R_j$. A breadth-first search suffices. No unmeasured phase enters a control.

Write $d_i$ for the resulting tree depth. The formal cost of $R_i$ is $d_i$. All these tests have order at most $2n$. The real parts of every remaining $K_{ji}$ away from the root are found by pairing the second identity with $R_j$ and dividing by two. All root links are real in this frame since the search visits the entire first level together.

For every non-root $j$, the third identity now supplies the vector $B_{jr}(i b)$ with $b=H_{rr}-H_{jj}$. For each edge away from the root choose the endpoint of larger depth as $j$ (break ties deterministically). Subtract the known real part times $R_j$ from the second identity to obtain another such vector with $`b=\mathrm{Im}\, K_{ji}`$. Every hidden number at address $j$ is now represented by a formal vector at cost at most $d_j+1$. These numbers are the only remaining unknowns after setting the root energy to zero.

## 4. Compare the invisible numbers without a quarter turn

For $B_{ab}(z)$, moving the first index $a$ to an unoccupied $c$ by projection after $A$ multiplies $z$ by $K_{ca}$. Moving the second index $b$ to $c$ multiplies it by $-K_{bc}=\overline{K_{cb}}$. Keep track of the order of indices. A final swap conjugates the entry. Along a tree link the multiplier is a known signed real number. Divide by it after each step.

To compare numbers at $j,k$, keep the second index at $r$ and move $j$ to $k$ on the unique tree path if it avoids $r$. If the path goes through $r$, first move the **second** index from $r$ out to $k$. Then move $j$ to $r$. The result at ordered pair $(r,k)$ is conjugated when viewed at $(k,r)$. For a purely imaginary entry multiply by minus one to compensate. The two indices never collide. In either case the extra cost is the tree distance $d(j,k)$, including zero for a local comparison.

Pairing with the other vector and dividing by two now gives $b_j b_k$, with the indices here denoting any chosen entries stored at those sites. The total order is at most

$$
d_j+1+d(j,k)+d_k+1=2|E(T_{rjk})|+2\le 2n,
$$

because the closed walk through three marked vertices of a tree uses each link of their smallest connecting subtree twice. This also holds for repeated vertices.

The recovered product matrix is an outer product. If all its diagonal entries vanish all hidden numbers are zero. Otherwise choose the positive square root of one nonzero diagonal and divide that column by it. The only other choice negates every number at once. In the fixed frame and with the root energy removed the resulting generators are $K$ and $\bar K$. Going back to $H=iK$ gives the two possibilities of Section 1.

A scalar shift contributes only a common phase. The diagonal unitary commutes with all sign controls and endpoint projections. Complex conjugation of the full evolution with real controls conjugates each amplitude and leaves its probability intact. Thus even arbitrarily long return experiments of this kind cannot do better. The proof also gives an economical selection of comparisons. Compute the norms and, if needed, just the products with one nonzero reference.

## 5. A worst case that costs exactly two more orders than a round trip

Use a real skew-symmetric hopping generator $K_0$ on a simple path of length $d=n-1$, with nonzero bonds. Start at one end. At the other end $v$ put the only diagonal term, $-i b P_v$. Sign controls remain real. Every record is even in $b$ by complex conjugation. Each amplitude term involving $b$ must go to the far end and back. Its degree in flight times is at least $2d$ plus the number of factors of $b$. Thus all records through total order $2d+1$ are independent of $b$ for every sign sequence.

The [formal recurrence proof](Hidden.lean) checks invisibility for arbitrary real masks after each derivative. The analytic expansion and the leading coefficient are written arguments.

In the uninterrupted return probability the coefficient of $b^2 t^{2d+2}$ is

$$
\frac{2(-1)^{d+1}}{(2d+2)!}\prod_{e\text{ on path}} |K_e|^2 .
$$

The unique shortest closed walk with two diagonal visits traverses the path, waits twice at the far endpoint and returns. Its amplitude meets the constant term. A product of two amplitudes each visiting that endpoint costs at least $4d+2>2d+2$. This verifies nonvanishing and explains why a rigorous order bound can still be discouraging in an experiment. The factor shrinks factorially at fixed link strength. Even order-by-order uniqueness supplies no usable error bars by itself.

## 6. Relation to earlier results

The continuous-time model and access here differ from [R349](../Inside-R349/Port.md). That study uses one phase plate with an oriented quarter turn and a fixed unitary step. Its target is an abstract cyclic space. Here there are labelled switches throughout a network, but only real sign changes, and the desired output is the physical matrix in that basis. [R355](../Inside-R355/Local.md) exhibited two indistinguishable input packets for a fixed real bipartite hopping Hamiltonian. Here the input is fixed and the whole generator is unknown. The same obstacle survives as one global conjugation.

Related primary work includes [Burgarth and Yuasa on input-output identification](https://arxiv.org/abs/1104.0583) and [Burgarth and Maruyama on access through a small gateway](https://arxiv.org/abs/0903.0612). The proof above specifies its own data and symmetry class. No priority claim is made. Its $2n$ is a Taylor order. It is not a bound on elapsed time, the number of apparatus settings or the number of trials.

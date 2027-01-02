# What exact quantum shape matching buys, and what it costs

**R565 · Written results following the independent spin-network and gluing proposals**  
[Exact finite checks](shapes.py) · [Output](shapes.txt) · [Interior curvature test](Curvature.md) · [Erasure threshold](Threshold.md)

## 1. Entropy of a specified cut

Use base-two entropy. For a reduced state invariant under collective rotations, split the representation into spin $j$ and its multiplicity space. Invariance makes the state block diagonal, with the identity divided by $2j+1$ on the spin part. Its entropy is therefore

$$
S=H(p_j)+\sum_j p_j\log_2(2j+1)+\sum_j p_j S(\rho_{\mathrm{mult},j}).
$$

On two qubits there is no multiplicity contribution. The spin-label term has eigenvalues $0,\log_2 3$. Its expectation varies continuously as $p_1\log_2 3$. Orthogonal singlet and triplet sectors on the opposite side permit every probability by a superposition with amplitudes $\sqrt{1-p_1},\sqrt{p_1}$. Entropy differentiation at full rank gives $\delta S=-\mathrm{Tr}(\delta\rho\log_2\rho)$ for trace-preserving variations. A specified decomposition or derivative supplies no equation for the change of a physical metric. See [Donnelly](https://arxiv.org/abs/1109.0036) and [Harlow](https://arxiv.org/abs/1607.03901) for the separate gauge and code settings.

A single label for $m$ boundary spins contributes at most $\log_2(m+1)$. The total entropy can be $m$ even for a global singlet, by placing one partner of each of $m$ singlet pairs inside. If $k$ groups of sizes $m_i$ are independently resolved and the proposed area counts their log dimensions, then

$$
A\le\sum_i\log_2(m_i+1)\le k\log_2(1+m/k).
$$

The first inequality is attained by maximal spins paired with conjugate copies and the second at equal group sizes. Thus a fixed positive lower bound on $A/m$ requires linearly many resolved groups. This identifies a resource requirement under the proposed counting rule. It leaves the arrangement of the groups free.

## 2. Matching two tetrahedra with arbitrary equal spin

Take four identical spin-$`j`$ factors on each side and retain only their spin-zero subspace. Set $m=2j$. On this space use the three shape observables $C_{1i}=\mathbf J_1\cdot\mathbf J_i$ for $i=2,3,4$. Use matched **real orthonormal** frames. Define the positive mismatch operator as the sum of the squares of $C_{1i}\otimes I-I\otimes C_{1i}$. A common nonzero rescaling changes the gap. The reader's half-spin calculation uses $4C$ and the spin-one calculation uses $C$.

**Claim.** For every $j$, the kernel is a single maximally entangled ray of entropy $\log_2(2j+1)$. This extends the two sampled spins to all equal spins.

**Proof.** Use homogeneous polynomials of degree $m$ at each site in variables $x_i,y_i$, with generators $x_i\partial_{y_i},y_i\partial_{x_i},(x_i\partial_{x_i}-y_i\partial_{y_i})/2$. Set $[ab]=x_a y_b-y_a x_b$. A singlet basis is

$$
f_a=([12][34])^a([13][24])^{m-a},\qquad 0\le a\le m.
$$

Each factor is invariant. The ratio of the two bracket products ranges over infinitely many values, so the $m+1$ polynomials are independent. Coupling two spins gives one copy of each spin from zero to $m$, and coupling two such pairs to zero gives dimension $m+1$. Equivalently one can count the weight-zero minus weight-one multiplicities.

Direct expansion gives $`4C_{12}=m^2-2[12](\partial_{x_1}\partial_{y_2}-\partial_{y_1}\partial_{x_2})`$ on the specified degrees. Thus

$$
4C_{12} f_a=[m^2-2a(2m+1-a)] f_a -2(m-a)^2 f_{a+1}.
$$

The last term is absent at $a=m$. Interchanging 2 and 3 gives the opposite triangular action with $a$ replaced by $m-a$ and $a+1$ by $a-1$. Each triangular matrix has distinct diagonal entries, so every commuting matrix is a polynomial in it, by interpolation on the simple eigenvalues. Commuting with both requires a diagonal matrix in this basis. The nonzero adjacent coefficients force it to be scalar.

Now return to a real orthonormal basis. The operators are real symmetric, as can be seen from the spin ladder matrices and a real orthonormalization of the singlets. Vectorizing the two-copy state identifies each zero-difference equation with commutation of its coefficient matrix with the corresponding shape. The only normalized solution up to phase is the vectorized identity divided by $\sqrt{m+1}$. This proves the claim. The equality of this entropy with a log-dimension term uses equal spins and this cut. It does not identify the operator with a measured geometric area.

## 3. Exact cost for any number of competing matches

Use the half-spin Pauli convention $E_{1i}=4C_{1i}$. Each has eigenvalues $-3,1$, and they sum to $-3I$. In a real orthonormal frame their traceless parts are twice three unit vectors in the $X,Z$ plane summing to zero. The vectors have mutual dot product $-1/2$. For one pair the three squared differences sum to

$$
H=24I-12(X\otimes X+Z\otimes Z).
$$

The Bell basis gives energies $0,24,24,48$. The separable minimum is 12 by the unit Bloch ball and convexity. Thus an expectation below 12 witnesses entanglement, and a state of expectation $e$ has probability at least $1-e/24$ on the matching Bell vector. For two-shape costs as in the preliminary handoff, retaining only two of the three summands changes the coefficients to $16,-12,-4$ after rotating the axes. That convention has gap 8.

**Star theorem.** If the same central half-spin shape qubit must match $k$ different neighbors, the exact minimum of the sum of full three-shape penalties is

$$
24\left(k-\sqrt{\left\lfloor (k+1)^2/4\right\rfloor}\right).
$$

Rotate $Z$ to $Y$ on all factors. The subtracted sum divided by 24 is the excitation-exchange matrix. In a sector with $h$ total excitations its off-diagonal block is the incidence matrix between $h$-subsets and $(h-1)$-subsets of the neighbors. The row and column degrees are $h,k+1-h$. Cauchy–Schwarz gives operator norm at most $\sqrt{h(k+1-h)}$, and constant vectors attain it. The empty and full sectors give zero. Maximizing over $h$ proves the formula. It recovers $24(2-\sqrt2)$ at two neighbors. For the earlier two-summand convention the two-neighbor minimum is $32-8\sqrt{10}$, since the subtracted terms split into two commuting sums $12Z_1Z_2+4X_2X_3$ and $4X_1X_2+12Z_2Z_3$, each squaring to $160I$ and with both positive signs jointly attained by the trace of the joint projector.

## 4. Tests of the geometric interpretation

**Topology.** A penalty excluding triple use of one face variable cannot force manifold topology. Start with two copies of the boundary of a four-simplex, each a triangulated three-sphere. Connect them by their product cylinder. Triangulate the prism over each ordered tetrahedron $v_1,\dots,v_4$ by the four simplices with bottom vertices through $v_i$ and top vertices from $v_i$ onward. Cap the two ends by cones and identify just the two apices. The resulting 30 four-simplices have connected dual graph and all 75 tetrahedra occur twice. The common apex has link two disjoint three-spheres. It has no manifold neighborhood. Every face can nevertheless carry its own exactly matched pair. The [enumeration](shapes.txt) checks these incidences.

**Dynamics.** If each face has its own independent factors and the whole Hamiltonian is the sum of these pair penalties, the evolution factorizes across pairs. A local operator can acquire support on its partner and nowhere else, at any time. Each zero-cost pair has a pure marginal, so the exact matched sector factorizes into Bell pairs and any unused degrees of freedom. In particular compressing any new operator supported solely on the matched factors to the exact sector yields a scalar. The entropy of a cut counting split pairs can be extensive while the information transmitted over two edges is exactly zero. For a set of half-spin pairs of total expected cost $e$, their joint matched projector has expectation at least $1-e/24$ by the commuting projector union bound. Large systems require control of the total error on the tested set.

**Distance.** Contract spin-half singlets along a path using bivalent singlet intertwiners. The real singlet matrix $B$ has $B^2=-I/2$, so $B^{2r-1}=(-1/2)^{r-1}B$. Normalized endpoint states agree for all path lengths $r$ up to phase. Even full endpoint tomography can miss arbitrarily many subdivisions. Success probabilities or time-resolved dynamics could distinguish them.

**Next test.** Exhibit an interaction between different faces, retained degrees of freedom and a readout. Check a nonzero retarded response beyond one pair together with the energy cost of the necessary mismatch. A first-law entropy derivative and exact gluing alone do not specify this interaction.

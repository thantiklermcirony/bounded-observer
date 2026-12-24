[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Access/Records.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Which distinctions can leave a record without disturbing the signal?

**R118 · Exact records · 25 December 2026**

[Near and remote test](README.md) · [Graph and program checks](../../../../papers/records-2026-12-25/Inside-R118/Access/records.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Access/records.txt)

The time-translation argument gives a classification for a finite family of pure signals. Include every coherent resource of the apparatus, even one that can be spent. The output signal must be returned exactly, separately for each input. We allow arbitrary transformations within each energy sector and require an energy-preserving isometric dilation with an independent initial apparatus. If a free evolution is prescribed, work in its comparison frame. No probability rule beyond ordinary quantum mechanics is derived.

## 1. The largest exact record

For states $|G_i\rangle$ and spectral projections $\Pi_E$, draw an edge $i\sim j$ if
$$
                     \langle G_i|\Pi_E G_j\rangle\ne0
$$
for at least one energy. This tests the overlap within a sector. Occupying the same energy alone is insufficient if the vectors there are orthogonal.

**Theorem.** A reader required to return every input exactly can record the connected component, and no further distinction inside one component. This remains true if an independent clock can be completely consumed.

Purify the initial apparatus to $c$. Exact return forces the outputs to be $G_i\otimes u_i$ with $u_i$ containing the entire environment, including any recorded label. Inner-product preservation with translated inputs gives
$$
 p_{ij}(t)\chi(t)=p_{ij}(t)\langle u_i|V_t u_j\rangle,\quad
 p_{ij}(t)=\sum_E e^{-itE}\langle G_i|\Pi_E G_j\rangle .
$$
On an edge the finite exponential sum is not identically zero by independence of the frequencies. It is nonzero arbitrarily near zero. Cancel and take the limit to get $\langle u_i|u_j\rangle=1$. Thus even the full final environments are identical on each connected component. Discarding part of them cannot reveal a difference.

Conversely, at each energy the spans of the projections of different components are mutually orthogonal. Project onto their direct sums over energy and write the component into a blank degenerate register, coherently before making it classical. The projectors commute with energy and the signal stays unchanged. For a superposition within a component this still works. A superposition between components would be disturbed on reading, so include it in the original test family if required.

A pair of opposite phase states $(|0\rangle\pm|1\rangle)/\sqrt2$ on two distinct energies is orthogonal, yet has one component. They cannot leave a readable record and both return exactly under this contract. The same orthogonal pair within a single degenerate energy has two components and can be recorded exactly. This distinguishes global orthogonality from physically usable orthogonality under conservation and exact return.

## 2. Extra labels and a programmed reader

Now let the initial label be $\alpha_i$, the desired label $\beta_i$, both pure and energy degenerate. Require preservation of $G_i$ while changing the label. Supply a specified, possibly input-dependent, pure apparatus state $c_i$. This is an additional physical resource, and can already contain information about the input. Write $A,B$ for the two label Gram matrices and $C_E(i,j)=\langle c_i|P_E c_j\rangle$ for the apparatus sector Gram matrices.

In finite dimensions the transformation exists **if and only if** there are positive semidefinite matrices $D_E$ with
$$
                 A_{ij} C_E(i,j) = B_{ij} D_E(i,j)
$$
for the diagonal and every edge, at every apparatus energy. Nonedges impose no equations. Arbitrary extra degeneracy in the waste is allowed.

**Necessity.** The same translated inner-product identity has the label overlaps multiplying the input and output. Cancel $p_{ij}$ on its dense nonzero set for every edge. Extend by continuity and compare Fourier coefficients, taking $D_E$ to be the energy Gram matrices of the final waste vectors. Diagonal equations give their normalization and exclude new energies. A common energy offset has been removed.

**Sufficiency.** Realize each $D_E$ as a vector Gram matrix, using mutually orthogonal energy sectors, and assemble the resulting waste vectors. For each total energy, the two families of projected joint inputs and proposed outputs have identical Gram matrices. Indeed their entries are sums of the displayed equalities multiplied by signal-sector overlaps, and nonedges contribute zero. Mapping corresponding columns defines an isometry at each total energy, extendible using additional degeneracy. Summing proves sufficiency.

For two adjacent inputs with identical initial labels, put $\lambda=|\langle\beta_1|\beta_2\rangle|$. The condition is simply
$$
 |C_E(1,2)|\le\lambda\sqrt{C_E(1,1)C_E(2,2)}
$$
at every energy. For $\lambda=0$ take zero off-diagonal output entries. For nonzero overlap divide by it and use the two-by-two positivity test. Different readings of the same pure clock at different times **saturate** the unscaled overlap in each occupied sector. They cannot meet the bound for $\lambda<1$, even at times when the overall program states are orthogonal. A degenerate register containing two distinct orthogonal position labels can. For three or more inputs, sector positivity must hold simultaneously.

An explicit three-input example uses one degenerate program sector and identical initial labels. Take the target Gram matrix with diagonal one and all off-diagonal entries $1/2$. Take the program Gram matrix with diagonal one and all off-diagonal entries $-3/8$. Both are positive definite. With all packet pairs adjacent, the forced waste Gram matrix has diagonal one and off-diagonal entries $-3/4$. Each pair works, yet the all-ones vector has eigenvalue $-1/2$. The [matrix check](../../../../papers/records-2026-12-25/Inside-R118/Access/records.txt) includes this obstruction.

## 3. Beyond a finite spectrum

For Section 1 the needed cancellation still holds for a self-adjoint generator bounded below if the graph uses nonzero complex cross spectral measures. Subtract the common lower bound. The Fourier transform of the finite cross measure extends holomorphically into the lower half-plane by exponential damping, continuously up to the real line by dominated convergence. If it vanished on a real open interval, Schwarz reflection across that interval and the identity theorem would force it to vanish everywhere, contradicting uniqueness of the Fourier transform. The sufficiency construction extends for a finite input family by taking the closed subspace generated by all spectral projections of each component. These subspaces are orthogonal and reduce the spectral projections. This is a spectral statement with no assumption of strictly localized positive-energy particles.

Related tools are established. Characteristic functions in symmetry-constrained state transformations are developed by [Marvian and Spekkens](https://arxiv.org/abs/1105.1816). Gram conditions for converting pure state families are discussed by [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227). The positive-energy analyticity argument is related to the localization literature. [Hegerfeldt](https://arxiv.org/abs/quant-ph/9806036). The proposed synthesis here is the component test and its application to selective repair with explicit extra records. No claim of priority, experimental observation or superluminal signal is made.

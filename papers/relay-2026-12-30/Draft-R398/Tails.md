# Fixing the energy range and pricing the initial state select different clocks

**Daniel John Murray · Bounded Observer R398 · 30 December 2026**

[Width theorem and notation](Copies.md) · [One record](Price.md) · [Exact discrete constructions](copies.py) · [Log](copies.txt)

Consider (1) of Copies with $m\ge2$. Now require the additional cyclic condition $U^L P U^{-L}=P$. It is automatic on the minimum-width support, but is an extra premise in this optimization. Set $g=\beta\Delta$, with $\Delta=2\pi/(LT)$. Allow arbitrary finite dimension and finite energy width individually for each candidate. The initial state is supported on $P$.

The dimensionless initial Gibbs cost has the following sharp **infimum**, independent of how many steps are required beyond the first two.
$$
 \boxed{\inf D(\rho\Vert\gamma_H)
  =\log\sum_{k=0}^{L-1} e^{gk}
  = C_L(\beta/T)+\pi(\beta/T)(1-1/L).} \tag{1}
$$
No finite device attains (1). The approaching examples use very high energies with small weights. They require exact timing. The infimum is for the transition condition, allowing nested readings as on the line in Copies. The price with a prescribed layout of independent registers or a specified upper cutoff can be higher.

## 1. Lower bound

Compress $H$ to $P$. Since $U^L$ preserves $P$ and commutes with $H$, choose an orthonormal basis $v_i$ of $P$ simultaneously diagonalizing $PHP$ and the restriction of $U^L$. Write $\mu_i$ for the compressed energies. Entropy can only increase on dephasing the initial state in this basis, while its mean energy is unchanged. It suffices to use this diagonal mixture for a lower bound.

Work separately at each eigenphase of $U^L$. The compatible real energies lie on $`E_*+\Delta\mathbb Z`$. Split them into $L$ residues modulo $L\Delta$, with full spectral projections $D_j$. The Fourier sums of the compressed $D_j$ on this launch part vanish at nonzero residues by (1) of Copies with $r=0$. The same is true of the compressed $H D_j$ using $r=1$. Thus
$$
 \langle v_i,D_j v_l\rangle=\delta_{il}/L,\qquad
 \langle v_i,H D_j v_l\rangle=\mu_i\delta_{il}/L .
$$
Here $i,l$ are in the specified phase. The vectors $\sqrt L D_j v_i$ therefore compress the $`j`$th energy subspace to the diagonal list $\mu_i$. Order that list increasingly. By the min–max principle the $`i`$th lowest energy in the whole $`j`$th subspace is at most $\mu_i$. Indeed the first $i$ of these orthonormal vectors span a space of Rayleigh quotients at most $\mu_i$.

The largest energy allowed in residue $j$ at or below $\mu_i$ is the corresponding lattice point rounded down. As $j$ varies these $L$ roundings are $L$ consecutive points with the top one no greater than $\mu_i$. Thus
$$
 Z\ \ge\ \left(\sum_{k=0}^{L-1} e^{gk}\right)\sum_i e^{-\beta\mu_i}.
$$
Summing the phase classes does not count any energy eigenvector twice. The same classical relative entropy step as in [Price](Price.md) proves the lower bound. Equality would require exactly as many eigenvectors in each residue as in the launch part for that phase. Each compression would then be unitary and the same list $\mu_i$ would have to belong to every one of the disjoint residues. This is impossible.

## 2. Approaching the bound at any fixed distance

Use energy units $\Delta$ and a pure launch. We will give a spectral probability distribution on nonnegative integers. Assign probability $1/L$ to each residue $j=0,\ldots,L-1$. Within each residue choose its lowest node $j$ and further nodes $j+R_h$, where each $R_h$ is a large positive multiple of $L$. Arrange for the conditional moments of orders $0$ through $m-1$ to be identical across residues. Then their discrete Fourier sums vanish at every required nonzero phase, which is precisely (4) of Copies.

For the first two nodes in each residue take the common mean $\mu=L-1+\epsilon$ with $\epsilon>0$ small and choose $R_1>\mu$. The upper probability is $(\mu-j)/R_1$, strictly between zero and one. Suppose we already have $r$ nodes per residue with positive probabilities matching moments through order $r-1$, where $r\ge2$. Choose a desired common $`r`$th moment $A$ strictly above all current $`r`$th moments $a_j$. Add $y=j+R_r$ to each list. For its old nodes $x_i$ let $\ell_i$ be the Lagrange interpolation basis on that list. Add weight
$$
 w=\frac{A-a_j}{\prod_i(y-x_i)}
$$
at $y$ and subtract $w\ell_i(y)$ at each old node. This preserves all lower moments and raises the $`r`$th moment to $A$ by polynomial interpolation. For every fixed old list the corrections are $O(1/y)$, so sufficiently large $R_r$ preserves strict positivity in all residues. Continue until each has $m$ nodes. All added energies can be made arbitrarily high.

Realize this distribution by the nearest-neighbour construction of [Copies](Copies.md). Every chosen energy is an integer in the specified units, hence return occurs at $LT$. The launch energy in those units is $\mu$, and its cost is exactly
$$
 g(L-1+\epsilon)+\log\left[
   \left(\sum_{j=0}^{L-1}e^{-gj}\right)
   \left(1+\sum_{h=1}^{m-1}e^{-gR_h}\right)\right] .
$$
Sending $\epsilon$ to zero and all added energies to infinity gives (1). The spectral measure uses positive weights on all selected nodes. The partition function counts each node once irrespective of its launch weight.

## 3. Physical interpretation

The [minimum-width solution](Copies.md) pays for a short band containing many usable energies. With unrestricted width, the same exact task can place tiny fractions of its initial state at very high energies where the Gibbs state has negligible weight. They carry crucial high moments. Even for two required transitions the energy variance of these examples diverges as $R_1$ increases. An objective which charges only initial free energy can overlook that resource. The result is a reason to specify the physical constraint, not a prescription to use increasingly high energy in an actual observer. No bandwidth-free optimum for noncyclic devices is asserted here.

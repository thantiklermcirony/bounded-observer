# What two observers have actually agreed on

**R563 · Independent check of the subsequent two-observer and gravity proposal**  
[Integer checks](comparison.py) · [Output](comparison.txt) · [Transport test](Inside.md)

## 1. A quantitative version with errors

Suppose A chooses uniformly among $N_A(r)$ distinguishable messages accessible in r steps. After communication, B has density operators $\rho_i$ all supported in one subspace of dimension $D_B(R)$ available within R steps. Include **all** readable memory, timing information and side information in that space. For a measurement with effects $M_i$ summing to identity and support projector $\Pi$, success obeys

$$
 (1-e)N_A(r)=\sum_i\mathrm{tr}(M_i\rho_i)
 \le\sum_i\mathrm{tr}(M_i\Pi)=D_B(R).
$$

The same argument holds for classical storage with the number of accessible labels. Dimension of accessible support can exceed the size of a chosen list of perfectly distinguishable states. A bound on the latter alone is insufficient for this noisy version.

Assume on the tested range $r>1$ that $N_A(r)\ge c_A r^{d_A}$, $D_B(R)\le C_B R^{d_B}$ and $R\le\kappa r$. Then

$$
 d_A-d_B\le\frac{\log[C_B\kappa^{d_B}/(c_A(1-e))]}{\log r}.
$$

Use the reverse inequality with its own constants for the opposite direction. Equality of growth exponents follows in families with unbounded comparable scales and uniform constants. A rate of order $1/\log q$ requires a tested radius at least a positive power of the capacity q with uniform bounds. Every fixed finite reader saturates. Even for a family, fitting the same growth exponent is weaker than identifying the same neighbors.

## 2. Two counterexamples to the converse

Take two copies of a cycle on $2M+1$ sites, rooted at zero. Both have identical count $\min(2r+1,2M+1)$ at every radius. Let the communication map be $x\mapsto Mx$ modulo $2M+1$. This is a reversible permutation since the inverse multiplier is $-2$. Distance one from the root can become distance M. There is no common upper bound $c+r_0$ at one step as M varies. The readers have identical intrinsic graphs and growth, with a dictionary that does not preserve local steps. Testing the dictionary requires mapped pairs or paths. Rooted ball counts cannot establish it.

Even exact consistency of all phase differences supplies no dimension. Pick $x_a=(\theta_a,0,0,0)$ on a single circle in a four-torus. All differences satisfy $\Delta_{ac}=\Delta_{ab}+\Delta_{bc}$ modulo periods. The same holds when all phases coincide. It is a telescoping identity in any abelian group. Conversely a complete table satisfying that identity admits coordinates by choosing one reference point. Its occupied dimension and the cost of communicating a local step remain separate tests.

## 3. The scope of the gravity calculation

The five-door quadratic form on a color pair is the Gram form of the three-column minors in [R560](../Draft-R560/Microscopic.md). At distinct joint phases the two gauge columns span two complex dimensions, leaving three equal transverse eigenvalues. At a coincidence $z_i$ is constant, the columns are dependent and **all** minors vanish. In particular this includes a pair within a limiting doublet. A measured transverse multiplicity at regular phases does not by itself provide a rotation-group representation, a source coupling or a theorem excluding all collective modes.

For the specified two independent clock-and-shift pairs with common order n on $q=n^2$ colors, six triples pick up phase $\exp(\pm 2\pi i/n)$. The exact cost $6q(1-\cos(2\pi/n))$ is positive for $n\ge2$. This excludes concentration at those particular fixed backgrounds in the large-penalty, fixed-size models studied here.

For a scalar propagator taken to be exactly $1/[k^2(c_1+c_2k^2)]$ with positive constants, the massive pole does have negative residue. If only a low-momentum expansion has been supplied, that pole is an extrapolation. For example $e^{-c_2 k^2/c_1}/(c_1k^2)$ has the same first two terms at zero and no second pole. This example makes no positivity claim about the exponential. Likewise a single fixed axis produces an anisotropic pure fourth-order kernel proportional to $(e\cdot k)^2/|k|^4$. Summing over three orthonormal axes gives $1/|k|^2$ exactly. There is no derivation of that three-axis coupling here. With the mixed quadratic and quartic denominator the sum instead gives $1/(c_1+c_2 k^2)$.

These checks retain specific obstructions. A general gravitational exclusion and an objective four-dimensional space both require further hypotheses. Neither follows from the six finite checks in the proposal.

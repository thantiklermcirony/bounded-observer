# An event at which both inversions work

**Daniel John Murray · The Bounded Observer · R229 · Reproducible construction**

[Guide](README.md) · [Inverse action theorem](Action.md) · [Geometry calculation](law.py) · [Numerical certificate](law.txt) · [Variation](action.py)

This example is local. It gives an analytic gravitating solution and a check on its metric derivatives through order four. It does not require a homogeneous background, a boundary at infinity or an externally supplied spatial metric for the inverse.

## 1 · Waves, material and initial data

Take $g=dT^2-h_{ij}(T,\mathbf x)dx^idx^j$ in Gaussian normal coordinates near the origin. Use the curvature conventions of [Action](Action.md) and units $\kappa=m=\mu^2=\lambda=1$, $\Lambda=0$. Write $W=\sum\Phi_j^2$, $B=5n^{4/3}/4$. The prepared number-conserving perfect fluid and canonical scalar fields obey

```math
 \begin{aligned}
 \rho&=n+B+nW/2,\qquad p=B/3,\qquad
 T^f=(\rho+p)U^\flat\otimes U^\flat-pg,\\
 \Box\Phi_j+(1+n)\Phi_j&=0,\quad
 \nabla_a(nU^a)=0,\quad
 \nabla^a T^f_{ab}=n\sum_j\Phi_j\partial_b\Phi_j,\\
 T^w&=\sum_j d\Phi_j\otimes d\Phi_j
 -\tfrac12g\left(\sum_j |d\Phi_j|_g^2-W\right),\qquad G=T^w+T^f .
 \end{aligned}
```

The fluid gains the energy and momentum lost by the waves. Its internal Hamiltonian per particle has the term $\Phi_0^2(p_t^2+1/4)+\sum_{i>0}\Phi_i^2 q_i$ with canonical counter momentum $p_t=1/2$ and conserved excited populations $q_i=1/2$. Thus its contribution to the energy is $W/2$ and the Hamilton equations give $U(t)=\Phi_0^2$ and $U(\theta_i)=\Phi_i^2$. Initially equatorial two-level states retain a phase in a material basis. A partition of nonnegative counter windows over tags, with constant sum one including spare windows, leaves the mean force on the counter zero. Ideal histories mean a continuum limit of such phase data. No single inspection of a qubit yields a real number exactly.

On the initial hypersurface $T=0$ put $h=I$, $n=1$, $U=\partial_T$. With $K=h^{-1}\dot h/2$ set

```math
 K=
 \begin{pmatrix}
 1+2y-z&3z&2y\\
 3z&2-x+z&x\\
 2y&x&3+x-2y
 \end{pmatrix}.
```

Its trace is six and its column divergences vanish. Use two spatially constant initial scalar values $1,1/2$ with velocities $v(\mathbf x),0$, where

```math
 v=(23-\mathrm{tr}\,K^2)^{1/2}.
```

The root is positive near the origin. Add six pairs $\tfrac12(\cos\psi,\sin\psi)$ with $\psi=k\cdot\mathbf x+\phi$. The covectors are $e_1,e_2,e_3,e_1+e_2,e_1+e_3,e_2+e_3$ in this order. Their initial velocity vectors are zero for the first three pairs and equal to the corresponding initial fields for the last three. Choose each phase at the origin away from zeros of both components. These data prescribe fields only at preparation. The inhomogeneous evolution need not preserve the mode decomposition.

The momentum flux of each pair is zero by orthogonality of the phase tangent and radial velocity. The first two components have no initial gradient. The momentum constraints therefore hold throughout the initial patch. The scalar sums are $W=11/4$, $\sum|\nabla\Phi|^2=9/4$ in the initial spatial metric and $\sum\dot\Phi^2=v^2+3/4$. Total energy density is $`13/2+v^2/2=(36-\mathrm{tr}\,K^2)/2`$, the Hamiltonian constraint. At the origin this gives 11.

**Existence.** All data are analytic locally. In Gaussian gauge use the spatial trace-reversed Ricci equations for the six second time derivatives of $h$ and the scalar equations for the second time derivatives of the fields. Adjoin first spatial and time derivatives as variables with their differentiated defining equations. The remaining fluid system uses number conservation and the three spatial projections of the force equation. At the initial rest frame their time coefficients for density and spatial velocity are one and the nonzero enthalpy $\rho+p$, up to the choice of raised or lowered components. The energy projection follows by the equation of state and current conservation. This is an analytic first-order system solved for its time derivatives near preparation. The Cauchy–Kowalevski theorem gives a local solution. The defining derivative constraints propagate by differentiation. Conservation and the contracted Bianchi identity give the homogeneous constraint evolution. Explicitly, with $E=G-T$ the spatial trace-reversed equations imply $E_{ij}=h_{ij} E_{00}$, so $\nabla^a E_{ab}=0$ is a first-order system in the four remaining components with zero initial data. Analytic uniqueness keeps them zero. This local argument asserts neither global evolution nor stability.

**Rank of the wave inverse.** At the event rotate each pair in field space into its radial and tangent directions. Form fourteen rows of the fields using the columns value, time derivative, three spatial derivatives, three time-space derivatives and six spatial second derivatives. The two homogeneous rows separate the value and time columns. The six radial rows have independent spatial Hessian dyads. The six tangent rows have gradient and mixed columns proportional to $(k,0)$ for the first three and $(k,k)$ for the final three. Each triple spans. The varying reference velocity contributes extra mixed derivatives but leaves these pivots intact. [The calculation](law.txt) gives determinant $3/4096$ in its row order.

The full second derivative array with the additional time-time column has rank fourteen. Multiplying all functions by $1/\Phi_0$ and changing from Gaussian to material coordinates are invertible linear operations on full second derivatives with their lower orders included. The reference row becomes the constant function one. Removing it and the value column gives the thirteen independent rows required in [Action §2](Action.md). The argument also explains why initial Euclidean spatial data in this particular forward preparation give no spatial metric to the reader.

## 2 · Which derivatives are needed?

The action matrix requires the metric through order four. The spatial trace-reversed Einstein equation is

```math
 \mathrm{Ric}_{ij}=\sum_{\alpha}\partial_i\Phi_\alpha\,\partial_j\Phi_\alpha
                 +(\rho+p)U_i U_j+\tfrac12(\rho-p+W)h_{ij}.
```

Initially the spatial gradients of $p$ and $W$ vanish. The material acceleration and the first time derivatives of its spatial velocity vanish. Consequently $U_i=O(T^2)$ and $n=1/\sqrt{\det h}+O(T^3)$ by current conservation. The flow product does not contribute through degree two. The pair amplitudes initially obey $\ddot A=-6\dot A-(2+|k|^2)A$, with the same formula at $k=0$ for the two other fields. The initial fields are spatially constant in amplitude, and the first spatial derivative of the reference velocity must be kept. These facts determine the right side through total degree two. In particular the gradient stress of the reference contributes $`T^2\partial_i v\,\partial_j v`$.

Start at $h=I+2TK$. Recursively for $l=0,1,2$ compute the coefficient of $T^l$ in the right side minus the current Ricci tensor, retaining total degree at most two. Add that coefficient times $2 T^{l+2}/[(l+1)(l+2)]$ to $h$. This works because $`\mathrm{Ric}_{ij}`$ contains $\ddot h_{ij}/2$ as its leading normal derivative. The script stores $g_{ij}=-h_{ij}$ and so subtracts the update there. Every calculation uses rational Taylor coefficients. The final spatial residuals vanish through total degree two. Initial constraints are checked separately. No numerical integration step enters the determinant.

At the origin, in the order $T,x,y,z$,

```math
 \begin{aligned}
 R&=-3/8,& dR&=(-267/2,-2,8,-2),\\
 P&=48,& dP&=(-1184,-96,-384,-160).
 \end{aligned}
```

The $x,y$ minor of $dR,dP$ is 1536. Evaluating the response of [Action §3](Action.md) gives the [ten rows](law.txt). Solving with the measured wave kinetic tensor returns

$$
 (143/48,\ 1,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ -97/24).
$$

The first and last values contain the unknown pressure and flow contributions. The seven nonlinear derivative coefficients vanish. Removing all spatially varying parts of $K$ makes the determinant zero. Reversing their signs preserves nonzero rank.

## 3 · Two checks on the calculation

**A direct variational check.** [action.py](action.py) starts from the same fourth-order metric. It computes the all-lower curvature using metric second derivatives and products of first-kind Christoffel symbols. It then varies the volume and both scalars explicitly for each of the ten metric components and each of the fifteen coordinate monomials through degree two. For the test functions
$$
 -2,\ r,\ p,\ r^2/2,\ rp,\ p^2/2,\ r^3/6,\ r^2p/2,\ rp^2/2,\ p^3/6
$$
the shifts $`r=R-R_*`$ and $`p=P-P_*`$ use the fixed unvaried event values. Here $p$ denotes the shifted pseudoscalar only.

To see why these tests suffice, write the first variation in one component as the second-order scalar operator $\mathcal L(\phi)=A\phi+B^i\partial_i\phi+C^{ij}\partial_i\partial_j\phi$. Sum the coefficient of $x^\alpha$ in $\mathcal L(x^\alpha)$ over multi-indices of total degree $j$ and call this sum $S_j$. In four variables
$$
 S_0=A,\quad S_1=4A+\partial_iB^i,\quad
 S_2=10A+5\partial_iB^i+\partial_i\partial_j C^{ij}
$$
at the origin, by counting the ten quadratic monomials. The Euler coefficient is therefore $15S_0-6S_1+S_2$. Convert each covariant metric variation to the inverse-metric convention and divide off the doubled off-diagonal multiplicity. The $p$ test returns $`P_*g/2`$, since the $P$ density itself is topological. The other nine results agree exactly with slots zero through eight. The flow column is supplied by the measured velocity, independently of the metric action. These are two derivations of the response from the same metric, not two independent solutions of the matter problem.

**Sensitivity in matrix space.** Divide each response column by its largest absolute entry. Call the resulting matrix $Y$. Its inverse has maximum absolute row sum between 1856 and 1857. Thus a perturbation with maximum absolute row sum less than $1/1857$ in these fixed scaled coordinates leaves the matrix invertible. Indeed a unit maximum-norm null vector would imply $`1\le\|Y^{-1}\|_\infty\|\delta Y\|_\infty`$. This is a sufficient bound. It does not bound errors introduced by reconstructing fourth metric derivatives from finite pointer samples.

[certificate.py](certificate.py) clears rational row denominators and independently recomputes all combinations printed in [Record.lean](Record.lean). Lean checks these combinations over the reals. The numerical rank claim is also checked by rational elimination in [law.py](law.py).

## 4 · What if preparations can be varied?

There is a stronger conditional extension. Fix common units across runs, for example by holding the initial reference amplitude and counter coupling calibrated. Keep the above system but let the second homogeneous amplitude be $A>0$, let $v(0)=V>0$, multiply the varying part of $K$ by $s\in\mathbb R$ and replace its central diagonal by $(H-1,H,H+1)$. The changes here are in the forward data. The trace becomes $3H$. Take

```math
 3H^2-1=11+(A^2-1/4)+(V^2-9)/2,\qquad
 v(\mathbf x)^2=V^2+\mathrm{tr}\,K(0)^2-\mathrm{tr}\,K(\mathbf x)^2
```

with positive roots. The same constraints, local existence and wave rank hold. At the event the two invariants become
$$
 R=V^2-\tfrac52 A^2-\tfrac{35}4,\qquad P=48s.
$$

For the second identity, in the initial unit axes form the mixed curvature array by choosing the cyclic complement of the column index. Thus $B_{i1}=R_{0i23}$, $B_{i2}=R_{0i31}$ and $B_{i3}=R_{0i12}$. The array is

```math
 B=s\begin{pmatrix}-1&-1&-2\\-1&2&-1\\-2&-1&-1\end{pmatrix}.
```

In the contraction $P=-8\sum_{ij}B_{ij}C_{ij}$, $C$ is the time-space curvature block minus the complementary spatial block, in the same cyclic convention. The complementary block is diagonal. The off-diagonal entries of $C$ are $1/4$. Its diagonal differences $C_{11}-C_{22}$ and $C_{22}-C_{33}$ are $2(H+1)$ and $2(H-1)$ respectively. The diagonal sum contributes $-4s$ and the off-diagonal sum $-2s$. Thus the value is independent of the isotropic shift in $K$.

Both determinants, of the response and of the chosen two-coordinate curvature minor, are real analytic functions of $A,V,s$ on this connected parameter domain. This follows already from the finite recursion for the derivatives, with positive roots and denominators. Their product is nonzero at the worked example. Its nonzero set is open and dense. The map to $(R,P)$ above is continuous and onto the plane. Hence the images of regular preparations are dense in the plane. No analytic assumption on the candidate law is needed for this extension.

If a single smooth metric action fits all of these ideal records in a common curvature calibration, its Hessian vanishes on a dense subset of the tested open domain and thus everywhere there by continuity. It is affine on each connected component. This conclusion uses a continuum of preparations of unrestricted size. A finite range of accessible amplitudes, curvature cutoffs or independently refitted scales restrict what this argument covers. The local result in [Action](Action.md) needs only one regular solution and no repeated preparations.
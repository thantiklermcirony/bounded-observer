# An internal spectator in three spatial dimensions

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md)

Can three identical particles reveal the complex scattering amplitude of two of them, using only their outgoing momenta for the readout? The following route uses a scalar radial displacement, a kinematic test for which particle was the spectator and a large angular momentum reference. It also works when some two-particle probability escapes into other channels.

## 1 · Statement and assumptions

Use a Poincaré covariant local net of von Neumann algebras in three space dimensions, ordinary spacelike commutation, a unique invariant vacuum $\Omega$ cyclic for the global algebra and a strongly continuous vacuum representation of the connected Poincaré group. Assume the spectrum consists of the vacuum, one neutral, stable, multiplicity-one spinless shell of mass $m>0$ and the continuum at and above invariant mass $2m$. No preferred spatial direction is assumed. Spatial lengths in the proof are those of an inertial slice of the assumed relativistic spacetime. Set light speed and reduced Planck constant to one.

Use the massive Haag–Ruelle scattering isometries $W_{\pm,n}$ on the symmetric tensor powers of the single-particle space $\mathcal H_1$. The plus sign denotes outgoing. Assume the standard Poincaré intertwining of these isometries. Put

```math
 S_{22}=W_{+,2}^*W_{-,2},\qquad S_{33}=W_{+,3}^*W_{-,3}.
```

These are contractions. In the rest frame of a pair of invariant mass $w>2m$, $S_{22}$ acts on relative spherical harmonics of even degree $j$ as a scalar $S_j(w)$ of modulus at most one. Indeed at fixed total four-momentum the only internal variable is a direction, with opposite directions identified by Bose symmetry. The rotation action has each allowed angular momentum once. Translation invariance decomposes the operator over total momentum and Lorentz covariance identifies boosted copies.

**Result.** Given coherent preparation of the incoming three-particle packets below, a family of invariant, permutation-symmetric, binary momentum readouts determines every $S_j(w)$ almost everywhere in any open pair mass interval that the apparatus can cover with the indicated three-particle windows. The readouts may assign zero on the complement of the outgoing three-particle channel. Preparation and counting are operating assumptions. No assumption of a compact three-particle interaction kernel, pointwise angular analyticity, perfect elasticity or asymptotic completeness enters this route.

The proof has three parts.

1. Move a spectator away using only a scalar function of momenta. A weak matrix element of the true three-particle scattering operator approaches the appropriate two-particle amplitude.
2. Show that large even angular momenta have an approximately undisturbed incoming state, in a mass-averaged norm, directly from locality.
3. Interfere this reference with a target wave before scattering. A count of a function of the outgoing momenta recovers the complex amplitude. An energy window makes the spectator assignment unique without changing species.

For the scattering framework see [Dybalski and Gérard, §§2.1–2.2](https://arxiv.org/pdf/1308.5187#page=6), [Theorem 6.5 and Proposition 6.6](https://arxiv.org/pdf/1308.5187#page=19) and [Appendix B.3](https://arxiv.org/pdf/1308.5187#page=26). [Hepp's spatial cluster analysis](https://inspirehep.net/files/d93d4236515dfca640450b509a56dc21#page=2) treats a fixed translation. The displacement used here is momentum dependent. The separation and uniform estimates needed for it are supplied below.

## 2 · Tagging without a new particle species

Write $p_i$ for on-shell four-momenta, $P=\sum_i p_i$, $M=\sqrt{P^2}$ and $s_{ij}=(p_i+p_j)^2$. The metric convention is $(+---)$. On the channel with particle 3 assigned the spectator role, $w^2=s_{12}$. The magnitude of the spectator momentum in the total rest frame is the scalar

$$
 q=\sqrt{(P\cdot p_3/M)^2-m^2}.
$$

Use compact subwindows of

```math
 w>2m,\qquad w+m<M<\sqrt{2w^2+m^2}.
```

The upper and lower endpoints are strictly ordered for every $w>2m$. In such a window the desired pair has $s_{12}>(M^2-m^2)/2$. Two different pairs cannot both pass that cut, since

$$
 s_{12}+s_{23}+s_{31}=M^2+3m^2,\qquad s_{ij}\ge4m^2.
$$

Thus all orientations are retained and the tag can be read from unordered momenta. The spectator is the particle of lowest energy in the total rest frame. For comparison with standard three-body kinematics see [Particle Data Group, Kinematics, §49.4.3.1](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf#page=4).

Let $\mathcal K=\mathcal H_1^{\otimes_s2}\otimes\mathcal H_1$ with only the first two slots symmetrized, and let $\Pi_3$ project onto fully symmetric tensors. Use the map

```math
 C_L F=\sqrt3\,\Pi_3(e^{-iLq}F),\qquad L>0 .
```

Its norm is at most $\sqrt3$ everywhere. On the tagged support it is an exact isometry since the three spectator assignments have disjoint supports and identical norms. Both $q$ and the tag are Poincaré invariant. The three-body state is symmetric. Slot 3 is a calculation convention.

A symmetric momentum multiplier $D$ that evaluates a function $d$ on the tagged configuration satisfies $D C_L F=C_L(dF)$ on this support, including zero if the function fails the acceptance cut. Here $d$ is symmetric in the pair. This identity removes exchange terms from the readout for every finite $L$. It says nothing by itself about the interaction with the spectator.

## 3 · A radial cluster limit

The following limit holds for fixed normalizable channel packets $F,G$ of internal total spin zero in the tagged windows.

$$
 \lim_{L\to\infty}
 \langle C_L G,S_{33}C_L F\rangle
 =
 \langle G,(S_{22}\otimes I)F\rangle .
$$

This is a statement about the full three-particle amplitude. It does not require first subtracting singular contributions from a connected kernel.

### 3.1 · Geometry of separation

In the total rest frame let $e=p_3^0/M$ and $\mathbf n=\mathbf p_3/|\mathbf p_3|$. Then

$$
 e=\frac{M^2+m^2-w^2}{2M^2}<\frac12,\qquad
 \nabla_1 q=\nabla_2 q=-e\mathbf n,\qquad
 \nabla_3 q=(1-e)\mathbf n .
$$

The gradients vary the individual on-shell three-momenta **before** imposing the rest-frame condition. To check them, differentiate $P\cdot p_3/M$ at $\mathbf P=0$. The two terms containing $dP^0$ cancel, leaving $dp_3^0-\mathbf p_3\cdot d\mathbf P/M$. Multiplying by $p_3^0/q$ gives the stated formulas. The sign convention for the spatial Fourier integral is $e^{i\sum_j(\mathbf p_j\cdot\mathbf x_j-p_j^0 t)-iLq}$.

At time $t$ the joint stationary positions are

$$
 \mathbf X_j=t\mathbf v_j+L\nabla_j q,\qquad
 \mathbf v_j=\mathbf p_j/p_j^0 .
$$

First take compact sets of rest-frame configurations avoiding collinear momenta, zero spectator momentum and pair threshold. The two member velocities are distinct and neither $\mathbf v_3-\mathbf v_i$ for $i=1,2$ is parallel to $\mathbf n$. Thus for any fixed $\eta>0$, all three separations exceed $c(|t|+L)$ when $|t|\ge\eta L$, for some $c>0$ on the compact sets. For the pair the separation is $|t||\mathbf v_1-\mathbf v_2|$. For the other two it is $|t(\mathbf v_3-\mathbf v_i)+L\mathbf n|$. Divide by $|t|+L$ and use compactness, including the limit $|t|/L\to\infty$.

In addition choose $\eta$ small. Let $e_{\max}<1/2$ bound $e$ over both the bra and ket supports. When $t=\pm\eta L$ every spectator center has radius at least $(1-e_{\max}-\eta)L$ and every pair center radius at most $(e_{\max}+\eta)L$. For $4\eta<1-2e_{\max}$, each spectator insertion is spacelike separated from every pair insertion **even across the two times**. There is a positive margin proportional to $L$. This radial gap is why no fixed external axis is needed. Both separation estimates persist on sufficiently small open neighborhoods of zero total three-velocity by continuity.

### 3.2 · Joint packet estimate

Here are details of the uniformity needed when the displacement grows with the time used in the scattering approximation. Use the translations $\alpha_{(t,\mathbf x)}$ implemented by $\exp(iHt-i\mathbf P\cdot\mathbf x)$. Start with almost local creation operators $B_j$ obtained by smearing bounded local operators with Schwartz functions supported in Fourier space on compact positive-energy patches meeting the spectrum only on the isolated shell. Their spacetime derivatives are almost local. Equal-time commutators, also with adjoints or derivatives, are bounded by any inverse power of the spatial distance. At unequal times the same estimate holds with positive spacelike margin $|\Delta\mathbf x|-|\Delta t|$. In each case approximate both operators by local ones with radii less than a third of the margin and use locality. These properties also follow from the explicit smearing in [Dybalski and Gérard, Eq. 2.5](https://arxiv.org/pdf/1308.5187#page=7), with adjoints exchanged for creation.

For $a$ smooth and compactly supported on a product patch define the joint smearing

```math
 K_{t,L}(\mathbf x)=(2\pi)^{-3n}\int a(\mathbf p)
 e^{i\sum_j(\mathbf p_j\cdot\mathbf x_j-p_j^0t)-iLq}\,d^{3n}\mathbf p .
```

Smear the ordered product of $B_j(t,\mathbf x_j)=\alpha_{(t,\mathbf x_j)}B_j$ acting on the vacuum with this kernel. Write $\Psi(t,L)$ for the result. Single-particle shell amplitudes of $B_j\Omega$ multiply $a$ to give the incident wave function in the usual one-particle measure. In ordered notation, a two-slot wave function $a u_1 u_2$ generates $`\sqrt2\,\Pi_2(a u_1 u_2)`$, with $u_j=B_j\Omega$ in momentum coordinates. The three-slot convention is $`\sqrt6\,\Pi_3`$, precisely the extra factor $\sqrt3$ in $C_L$ after the pair normalization. The distinguished slot can be placed first in the product of operators.

For each **fixed** $L$ the time limits are the corresponding Haag–Ruelle scattering vectors. One way to see this for a joint kernel is to partition into finitely many rectangular patches with disjoint individual velocity supports within each product. On one rectangle expand its smooth amplitude, including the fixed phase, in a Fourier series on a larger box with product cutoffs. The coefficients decrease faster than every power and the individual factors have derivatives of at most polynomial growth in the indices. Product Haag–Ruelle limits therefore extend by summing the series. In detail, at bounded time the spatial kernel norm is bounded by a fixed finite collection of amplitude seminorms. At large time the integrable derivative estimate below, with $L$ held fixed, has the same finite-seminorm property, bounding the full time supremum. This justifies passage to the limits.

For $R=|t|+L\ge1$, $|t|\ge\eta L$, the vector derivative $\partial_t\Psi(t,L)$ is $O(R^{-N})$ for every $N$ on the separated patches of §3.1. To see this, differentiate the operator in each slot and include its term from differentiating the Fourier kernel with multiplier $-ip_j^0$. Commute that slot to the right. The terms with it at the right cancel after integration over $\mathbf x_j$ since the vacuum vector of the slot is exactly on shell. This cancellation holds also with all other momenta fixed. Only terms with a commutator remain.

On the region where all pair distances of positions are at least $cR/2$ the commutators give arbitrary powers of decay. In the remaining region some separation of stationary positions differs from the actual separation by at least $cR/2$. Thus the full momentum gradient of the phase has norm at least a constant times $R$ on the momentum support. All higher derivatives there are $O(R)$. Integration by parts using $\nabla\Phi\cdot\nabla/(i|\nabla\Phi|^2)$ for phase $\Phi$ gives any inverse power of $R$. This beats the $O(R^{3n})$ volume in a ball of radius $C R$ in joint position space. Outside a sufficiently large such ball the momentum gradient has size at least a constant times $|\mathbf x|$, giving an integrable tail with arbitrary power to spare. These estimates also apply to the differentiated kernels. They give rapid norm convergence from $t=\pm\eta L$ to the corresponding infinite-time limits. At those finite times one may discard everything outside a small fixed multiple of $L$ around the **joint** stationary set, with rapid error in spatial $L^1$, by the same argument.

### 3.3 · Contraction of the spectator

Use finite times $+\eta L$ in the bra and $-\eta L$ in the ket. With the spectator first in each operator product, move the two spectator insertions together to the far right of the vacuum expectation. This crosses only pair operators. Each commutator is rapidly small by the two-time radial gap of §3.1 and §3.2. The two kernels have at most polynomial $L^1$ growth in $L$, by the same ball-and-tail estimate. The uncut kernels can therefore be restored after this interchange with rapid error.

Choose the compact transfer patches for all spectator operators in a common small thickening $D$ of a compact subset of the same massive shell. They can be chosen so $`(D-D)\cap\mathrm{Sp}\,U\subseteq\{0\}`$. Indeed shell differences are spacelike or zero and this compact set misses the closed nonvacuum spectrum. By [the transfer rule, Eq. 2.4](https://arxiv.org/pdf/1308.5187#page=7) and uniqueness of the vacuum,

```math
 B_{3,\rm out}(x')^* B_{3,\rm in}(x)\Omega
 =\langle B_{3,\rm out}(x')\Omega,B_{3,\rm in}(x)\Omega\rangle\Omega.
```

The operator subscripts here denote the choices for the two packet lists. Fourier integration in the two spectator positions contracts their one-particle amplitudes at the same spectator momentum $\mathbf k$. Its on-shell time phases cancel. What remains is the integral in $\mathbf k$ of a matrix element of two **pair** approximants with conditional kernels at fixed $\mathbf k$, each still carrying its own displacement phase. Replace each by its pair Haag–Ruelle limit using §3.2 for the pair alone. The pair separation bound there is uniform on these compact sets in $\mathbf k$, because differentiation in the two pair momenta holds $\mathbf k$ fixed. The two spectator shell amplitudes are square integrable, so their product is integrable. All these operations are well defined using the uncut Schwartz kernels or first using finite Fourier sums as above.

The resulting expression is

$$
 \langle e^{-iLq}G,(S_{22}\otimes I)e^{-iLq}F\rangle .
$$

The phases cancel **at this stage**. At fixed spectator momentum $q$ depends only on the pair total four-momentum, which $S_{22}$ preserves. This proves the limit on separated patches near the total rest frame. No division by a small spectator overlap has been used.

### 3.4 · From patches to invariant packets

Here and in §4 one may arrange smooth shell amplitudes nonvanishing on a finite cover of a compact momentum support. Global vacuum cyclicity gives a bounded local operator with a nonzero shell projection. A smooth compactly supported Lorentz-group average of its translates gives a smooth shell vector, still nonzero for a sufficiently narrow approximate identity. To justify smoothness, in the spin-zero mass-shell representation Lorentz transformations act by pullback on the invariant measure. Derivatives along group generators transfer onto the averaging function. The generators span each shell tangent space by transitivity, so local derivatives of all orders are square integrable, giving smooth representatives by local Sobolev embedding. The weak operator average belongs to a single enlarged local von Neumann algebra by covariance and compact support. Lorentz translates of a nonvanishing patch cover the shell. Compact spectral smearings equal to one on the required smaller patches give the $B_j$ above. Divide a smooth joint target on each smaller patch by the product of these smooth nonzero shell amplitudes, inserting the normalization of §3.2. This realizes the needed packet amplitudes.

For the rotationally invariant internal states of interest, take smooth compact mass and angle packets and a common normalized envelope of total boost. Collinear triples and endpoints are null sets in the momentum measure. First cut away neighborhoods of these sets, using rest-frame invariants. This keeps internal spin zero. Narrow the total boost envelope around rest for the proof of the cut packet estimate. This step does not change the matrix elements for a given internal state. After writing the free tensor product in total mass, total four-velocity and internal variables, translations make all the compared operators decomposable over total four-momentum. In a rotationless boost convention the little group acts trivially on the internal spin-zero sector. Lorentz covariance then makes the internal operators independent of total four-velocity almost everywhere for each mass. Equivalently the matrix element is the integral over mass of the internal one times the common envelope norm squared at that mass. This uses $q$ as a Lorentz scalar. The argument does not require a normalized rest eigenvector.

Use a finite partition into separated patches to prove the claim for the cut states, then remove the cut by norm density. The uniform bounds $`\|C_L\|\le\sqrt3`$ and $`\|S_{nn}\|\le1`$ suffice here. Density extends the result to arbitrary square-integrable internal spin-zero packets. The limit is for fixed packets in the mass direct integral. It asserts neither a rate uniform at collinearity nor convergence at every distributional sharp mass.

In particular, if $`\|(S_{22}\otimes I)F\|=\|F\|`$, taking $G=(S_{22}\otimes I)F$ proves

```math
 \|W_{-,3}C_LF-W_{+,3}C_LG\|\longrightarrow0
```

by expanding the square. In the general case only the matrix limit is needed below.

## 4 · A high angular momentum reference from locality

For every compact interval $I\subset(2m,\infty)$ and every $N$,

```math
 \int_I (1-\mathrm{Re}\, S_\ell(w))\,dw=O_{I,N}(\ell^{-N})
 \quad\text{as even }\ell\to\infty .
```

Only this integrated bound will enter the experiment. In particular, $`|1-S_\ell|^2\le2(1-\mathrm{Re}\,S_\ell)`$ and no pointwise assumption in energy is needed.

To prove the bound, take a normalized two-particle packet $H_\ell$ with a smooth mass envelope supported away from threshold and bounded below on $I$, a smooth total-velocity envelope supported close to rest, and relative angular wave

$$
 Y_{\ell\ell}(\theta,\phi)=c_\ell(\sin\theta)^\ell e^{i\ell\phi}.
$$

Here $(\theta,\phi)$ describe the direction of the first momentum in the pair rest frame in a rotationless boost convention. Even $\ell$ gives the exchange symmetry. The spherical harmonic convention is immaterial up to phase and normalization, see [NIST DLMF §14.30](https://dlmf.nist.gov/14.30). The axis in this proof can be chosen arbitrarily since $S_\ell$ is scalar in the magnetic index. The measured three-body state of §5 uses no such axis.

Remove polar caps outside a belt around the equator by a smooth cutoff equal to one on a smaller belt. This changes the state by exponentially little in norm. The normalization $|c_\ell|=O(\ell^{1/4})$ follows by integrating over $|\theta-\pi/2|\le\ell^{-1/2}$. On the belt the amplitude after extracting the phase $e^{i\ell\phi}$ has derivatives of order $k$ bounded by $C_k\ell^{1/4+k/2}$. In fact, differentiating $e^{\ell\log\sin\theta}$ gives terms with $j$ factors of derivatives of $\log\sin\theta$ and a coefficient $O(\ell^j)$. At least $\max(0,2j-k)$ factors are first derivatives, each vanishing linearly at the equator. The Gaussian bound $e^{-c\ell(\theta-\pi/2)^2}$ absorbs these factors with gain $\ell^{-1/2}$ per factor. Smooth fixed patch cutoffs and the divisions in §3.4 preserve these estimates.

Use §3.2 for two slots with phase $+\ell\phi$ in place of $-Lq$, choosing finitely many local azimuth charts. The difference of the stationary positions is

$$
 t(\mathbf v_1-\mathbf v_2)-\ell(\nabla_1-\nabla_2)\phi .
$$

In the pair rest frame $(\nabla_1-\nabla_2)\phi$ is the azimuthal unit tangent divided by $k\sin\theta$, where $k=\sqrt{w^2/4-m^2}$. Varying the two spatial momenta oppositely keeps the total spatial momentum zero, proving this derivative formula without differentiating a moving frame. The tangent is perpendicular to $\mathbf v_1-\mathbf v_2$. On the compact belt and mass interval the separation therefore exceeds $c(|t|+\ell)$ **for all times**, including zero. A sufficiently small common boost neighborhood preserves that bound.

The commutator argument now gives a rapidly integrable derivative bound on the whole time axis. More explicitly, with $R=|t|+\ell$, each of $b$ integrations by parts in the nonstationary region costs at worst a factor $O(\ell^{1/2})$ from amplitude derivatives while gaining $O(R^{-1})$. Including the positional volume in six dimensions gives $O(R^{6+1/4-b/2})$. The large-position tail obeys this same bound after integration for $b>6$. Almost locality in the separated region beats any fixed polynomial growth. Increase $b$ as required and integrate from $-\infty$ to $+\infty$. Restoring the discarded caps by the wave isometries gives

```math
 \|(W_{-,2}-W_{+,2})H_\ell\|=O_N(\ell^{-N})
```

for every $N$. The squared norm is twice the integral of $`1-\mathrm{Re}\,S_\ell`$ against the packet mass density. That density is bounded below on $I$ since the mass Jacobian is smooth and positive away from threshold. This proves the assertion. In particular the estimate also controls the probability of leakage from the reference channel. A usable numerical cutoff would require additional estimates for a specified laboratory.

## 5 · Extracting complex amplitudes from momentum counts

Use the rest frame of the tagged pair to form $z$, the cosine of the angle between one pair member and the spectator. Interchanging the pair sends $z$ to $-z$. With fixed $M,w$, the angular measure after removing common rotations is $dz/2$ up to normalization. Indeed in the pair rest frame the pair direction is uniform on the sphere in the product mass-shell measure. Equivalently the other pair invariant is affine in $z$ with slope of magnitude $`2k|\mathbf p_3^*|`$, with $`\mathbf p_3^*`$ in that frame. Thus all the even functions below are measurable from the unordered invariant masses alone.

Use normalized real functions $f_j(z)=\sqrt{2j+1}P_j(z)$ with $j$ even. They have pair angular momentum $j$ for each fixed spectator and form total spin-zero states. Let $F_j$ have that angular function and the same normalized scalar mass and boost envelope for each $j$. Write $\rho(w)$ for its pair-mass probability density, smooth with compact support inside the tagged window projection. Any desired smooth squared test profile on a compact pair mass interval can be used by choosing a normalized smooth conditional total-mass envelope lying strictly between the endpoints in §2 and including the smooth measure factors. The operator $S_{22}\otimes I$ multiplies $F_j$ by $S_j(w)$.

Keep a fixed target $j$ and take $\ell>j$ even for the reference. Write

$$
 A=W_{-,3}C_L F_\ell,\qquad B=W_{-,3}C_L F_j,\qquad
 A'=W_{+,3}C_L F_\ell .
$$

The first two states are orthonormal. Use the binary readout

```math
 E=W_{+,3}D W_{+,3}^*,\qquad
 d(z)=\tfrac12(1+P_{\ell+j}(z)).
```

Here $D$ uses this multiplier on the uniquely tagged portion of the outgoing three-particle space, zero elsewhere. The bound $|P_n(z)|\le1$ follows from the [spherical harmonic addition theorem](https://dlmf.nist.gov/14.30#E9) and Cauchy–Schwarz. The accepted fraction can be computed by weighting momentum counts with $d$. Assign all outcomes outside this channel zero, without dividing by the number that passed the tag.

For $\lambda=1,-1,i,-i$ let $p_\lambda$ be the acceptance probability on the incident code $(A+\lambda B)/\sqrt2$. Direct expansion gives

$$
 R_{j\ell L}=p_1-p_{-1}+i(p_{-i}-p_i)=2\langle A,E B\rangle .
$$

Replacing $A$ by $A'$ changes $R$ by at most $`2\|A-A'\|`$. By §3 the limit of the square of that norm is

```math
 2\int \rho(w)(1-\mathrm{Re}\,S_\ell(w))\,dw .
```

For the term with $A'$ use $D C_L F_\ell=C_L(d F_\ell)$, then §3 again with $G=d F_\ell$. Its limiting contribution to $R$ is

```math
 c_{j\ell}\int\rho(w)S_j(w)\,dw,\qquad
 c_{j\ell}=\int_{-1}^1 P_{\ell+j}(z) f_\ell(z)f_j(z)\,\frac{dz}{2}.
```

The constant part of the detector vanishes by orthogonality. In particular no knowledge of the target leakage or of the target's squared amplitude is required.

The coefficient is positive and decays at most polynomially. Write $a_n=2^{-n}\binom{2n}{n}$ for the leading coefficient of $P_n$, as follows from [Rodrigues’ formula](https://dlmf.nist.gov/18.5#ii). Matching the highest term in $P_\ell P_j$ and using orthogonality gives

$$
 c_{j\ell}=\frac{\sqrt{(2j+1)(2\ell+1)}}{2j+2\ell+1}
 \frac{a_j a_\ell}{a_{j+\ell}} .
$$

Since $a_{n+1}/a_n=(2n+1)/(n+1)<2$, the last ratio is at least $a_j/2^j$. Hence $1/c_{j\ell}=O_j(\sqrt{\ell})$. The mass-averaged reference error from §4 beats this cost, yielding

```math
 \boxed{\displaystyle
 \lim_{\substack{\ell\to\infty\\\ell\ \mathrm{even}}}
 \limsup_{L\to\infty}
 \left|\frac{R_{j\ell L}}{c_{j\ell}}-\int\rho(w)S_j(w)\,dw\right|=0 .}
```

The order is important. Fix the mass envelope and angular indices, separate the spectator, then increase the reference index. Varying the squared mass test profiles determines the bounded complex function $S_j$ almost everywhere by polarization or approximate identities. At points of continuity one may then narrow the mass band. No claim of uniform point resolution follows.

### 5.1 · A detector whose angular gain stays positive uniformly

The increasing cost $1/c_{j\ell}$ above comes from the chosen readout. There is a bounded polynomial alternative with a uniform gain on **every** pair of distinct even indices. Put

$$
 h(z)=\frac{\pi}{4}(1-z^2)f_j(z)f_\ell(z),\qquad d(z)=\frac{1+h(z)}{2}.
$$

The Bernstein-type bound [DLMF 18.14.3](https://dlmf.nist.gov/18.14#E3) at both Jacobi parameters zero gives $(1-z^2)^{1/4}|f_n(z)|\le 2/\sqrt{\pi}$, so $|h|\le1$. The same argument now gives the gain

```math
 c'_{j\ell}=\frac{\pi}{4}\int(1-z^2)f_j^2 f_\ell^2\,\frac{dz}{2}
 \ \ge\ \frac{\pi}{4}\|(1-z^2)f_j f_\ell\|_2^2 ,
```

with norm for $dz/2$. Keep just the squared coefficient of degree $j+\ell+2$ in the last norm. The leading coefficient of $f_n$ is $`b_n=\sqrt{2n+1}\,a_n`$. Write $d_n=b_n/2^n$. Then $d_0=1$ and

$$
 \frac{d_n^2}{d_{n-1}^2}=1-\frac1{4n^2},\qquad
 d_n^2\ge1-\sum_{r=1}^n\frac1{4r^2}\ge\frac12 ,
$$

using $1/r^2\le1/(r(r-1))$ for $r\ge2$. As $d_n$ decreases, the magnitude of the highest coefficient in the orthonormal expansion is

$$
 \frac{b_j b_\ell}{b_{j+\ell+2}}=
 \frac{d_jd_\ell}{4d_{j+\ell+2}}\ge\frac1{4\sqrt2}.
$$

Consequently $`c'_{j\ell}\ge\pi/128`$. A binary mask using the sign of $f_j f_\ell$ also achieves at least that gain, since it maximizes this real cross integral pointwise. This uniform lower bound does not remove the need to resolve increasingly fine angular features. It bounds the amplification of errors in the four measured probabilities once the detector is calibrated.

### 5.2 · A finite error ledger

For the polynomial detector in §5.1 let $`r_\ell=\int \rho(1-\mathrm{Re}\,S_\ell)`$ and suppose two upper bounds are available at the chosen displacement. Let $\delta_1$ bound the absolute error of the §3 comparison with both packets $F_\ell$, and $\delta_2$ the error with $G=d F_\ell$ and $F=F_j$. If each of the four estimated probabilities is within $\varepsilon$ of its true value, the inferred complex mass average differs from the target by at most

```math
 \frac{2\sqrt{2(r_\ell+\delta_1)}+2\delta_2+2\sqrt2\,\varepsilon}{c'_{j\ell}} .
```

Indeed the tagged packets have norm one, giving $`\|A-A'\|^2\le2(r_\ell+\delta_1)`$. The real and imaginary probability differences each cost at most $2\varepsilon$. The errors from calibration of states and detector can also be charged to these four probability errors if bounded separately. This is a conditional certificate. The qualitative limit alone does not provide finite upper bounds for $\delta_1,\delta_2$ or $r_\ell$.

## 6 · What has been supplied

The spectator displacement, symmetrization and detector rule are identical for any two candidate theories sharing the calibrated free particle data. Only the proof uses local interpolating operators particular to each theory. This procedure compares a target to a physical large-angular-momentum reference made out of the same particles. The reference approaches the identity because the two members miss each other at every time, as quantified in §4.

A finite experiment still needs coherent control of the incoming angular states, the radial phase and an accurate measurement of outgoing momenta. The calculation uses a calibrated common phase convention for incoming and outgoing scattering states. It provides no construction of an autonomous controller, no dark-sector completeness claim and no numerical upper limit on how large the separation must be. The argument is restricted to an isolated massive Lorentz-covariant particle shell with local fields. It makes no extension to unscreened long-range forces or infrared-dressed massless quanta.

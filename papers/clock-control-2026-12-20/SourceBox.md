# Can one closed device prepare the matter tests for gravity?

[Work and wave tests](WorkAccess.md) · [Material sources](MatterInput.md) · [Joint law](JointLaw.md) · [Exact checks](SourceBox.py) · [Results](SourceBox.txt)

The [work argument](WorkAccess.md) needs changes in the density slopes of some moving populations while their central densities and velocities stay fixed. Can a single observer send the instructions, supply the energy, absorb the recoil and collect enough readings?

**[P] Finite preparation.** A reversible device with positive masses and fixed total four-momentum and charge can do this for the **finite differences** in a replacement catalogue of 25 streams. Those differences have exactly the ranks needed in the matter calculation. Every command starts at one site. Each copy of the apparatus starts with the same filled stores and blank detectors.

**[F] The sampled values determine the continuum slopes.** Even smooth positive beams coupled to the *linearized* Einstein and Maxwell equations can give identical point readings and cell averages of the lower fields and matter at the sampled times while their actual slopes differ. A compact change in the moving beam proves this. The two results concern different systems. The finite device moves on a supplied chart. The continuum calculation tests a law already specified.

## 1. A menu with small displacements

Assume the calibrated frame and signature $(+---)$ of the [joint law](JointLaw.md). Take one tick to last three units of time. An occupied forward mode moves by an integer spatial vector $b$ per tick. Its velocity is $b/3$. Form two lexicographically ordered lists with indices starting at zero.

* $V$ contains the 36 triples in $`\{-2,\ldots,2\}^3`$ with $b\cdot b=5$ or $8$.
* $D$ contains the 26 nonzero triples in $`\{-1,0,1\}^3`$.

For stream $i=0,\ldots,24$ take

$$
 b=V_{5i\bmod36},\quad d=D_{((i+1)^3+i)\bmod26},\quad
 r=\sqrt{9-b\cdot b},\quad U=(3,b)/r,\quad q=(-1)^i.
$$

The physical mass is one for every forward carrier. The integer $r$ is a denominator, either one or two. Thus $U$ is both the future unit four-velocity and the four-momentum in these units. The charge is $q$, with no factor of $r$. Each recoil partner has four-momentum $(3,-b)/r$ and charge $-q$. The common frame, spatial dot product, relation between displacement and momentum, and availability of these modes are physical inputs here.

## 2. Release and recoil

Use a periodic array of side 35 with coordinates from $-17$ to $17$ in each direction. Write $n$ for the tick and $t=3n$. In each stream take one freely selectable digit $\sigma_i$ from $`\{-1,0,1\}`$. For every $y$ in the integer cube $[-3,3]^3$ put 19 full neutral stores at site $y-3b$. Stores for different modes have distinct slots. At tick $-3$ release

$$
 C_i(y)=10+\sigma_i d\cdot y
$$

pairs from the first $C_i(y)$ slots. This is always between one and 19. A store carries energy $6/r$ at rest. Each enabled gate interchanges one full store with empty output slots and an empty store with both outputs occupied. Leave all other patterns unchanged. This swap conserves four-momentum and charge at the release site, including the companion that travels the other way. The enabled condition uses the stored digit and the slot address. Mode translation after the swaps is a permutation.

The odd part of $C_i$ sums to zero in the symmetric box. Each stream releases 3,430 pairs and retains 3,087 full stores. In all there are 162,925 initial stores with energy 723,387 in the chosen units, excluding the hardware. There are 85,750 forward particles and the same number of partners. All runs start with identical material labels, even site by site.

At tick $n$ the forward and recoil positions from $y$ are $y+nb$ and $y-(6+n)b$. At the three observation ticks $n=-1,0,1$ no occupied particle has wrapped. Every $b$ has a component of magnitude two. Hence all residual stores lie at maximum coordinate magnitude at least three and all partners at least seven. Throughout the observation cube $x\in[-1,1]^3$ the required source label $y=x-nb$ is available. The measured forward count is

$$
 c_i(x,n)=10+\sigma_i(d\cdot x-n b\cdot d).
$$

No particle was discarded at the boundary of the observer's region. The apparatus includes the whole periodic array. Gravity sourced by the stores or the recoil is absent from this finite transport calculation.

## 3. Sending the settings and reading the counts

All clocks, command memories and detector registers at a site are internal states of stationary hardware with a fixed positive rest energy. The communication lanes are permanently occupied, including for a blank message. A lane of displacement $`a\in\{-1,0,1\}^3`$ may use a neutral courier with four-momentum $(3,a)$ and positive mass $\sqrt{9-a\cdot a}$. Give each site the same set of lanes. Their stress is uniform and independent of message content. Copying a command or a count into a blank slot means reversible addition modulo three or twenty, keeping the original. Commands can be encoded as residues. No operation erases the input.

At tick $-30$ only the origin needs to know the 25 command digits. Send the string nine steps in the two directions of the first axis, copying at the sites visited. At $-21$ the 19 sites reached, including the origin, do the same along the second axis. At $-12$ the square does the same along the third. The last command copies arrive at $-3$ before release. All 6,859 addresses with coordinates bounded by nine now have the command. This includes every store.

At each of the three observation ticks, copy the local counts into a fresh group of detector registers. At tick one, after counting, each site $x$ of the observation cube adds its three snapshots into a separate outgoing lane of displacement $-x$. All 27 records are together at the origin at tick two. Separate the readout lanes from the command lanes. Blank internal slots, synchronized local counters modulo 37, and fixed route and slot instructions are prepared in advance. Copying, release, translation and advancing the counters form a fixed reversible update. Only 33 clock phases from $-30$ through two are needed. There is no reset claim.

Every change of message acts inside a sector of equal labels. This assumes a physical degeneracy for the register states. It does not construct a Hamiltonian with those energies as its generator. The control carriers and stationary hardware contribute the same background in every run. The only supplied choice that varies is the initial command.

## 4. What the observer has measured

For each occupied mode use its label per unit coordinate volume and its measured displacement per unit time to define the streaming flux. In these unit cells $c_i$ is a coordinate number density. Its proper density is $c_i/U^0$. With $T$ the matter stress and $j$ the current, this gives

$$
 T_i^{a\mu}=\frac{c_i}{U^0}U^aU^\mu,\qquad
 j_i^a=\frac{q c_i}{U^0}U^a .
$$

In particular $T_i^{0\mu}=c_iU^\mu$ and $T_i^{j\mu}=(b_j/3)T_i^{0\mu}$ for a spatial coordinate $j$, using the corresponding component of the displacement vector. These are the fluxes assigned to outgoing transport links. The exact discrete continuity equation in a free segment is $c_i(x+b,n+1)=c_i(x,n)$.

Compare $\sigma_i=1$ with zero, holding the other commands fixed. The count at the central event stays ten. Central differences use two spatial units between opposite neighbours and six time units between the outer ticks. Thus, with $w=(-b\cdot d,3d)$,

$$
 \Delta D c_i=w/3,\qquad w(U)=0,\qquad
 \Delta D T_i=\frac{w\otimes UU^t}{3U^0}.
$$

Here $D$ acting on a reading denotes the finite difference. The 25 indicated changes are linearly independent. If the observer can also select the three separate spatial axes for $d$ in each stream, the same capacity works. This last variant uses extra command digits for the axis selection. Its possible values of the stress and current at a point have **linear coefficient rank** 14 as functions of the densities. The central values in the slope experiments stay fixed. For separate value tests, command 9, 10 or 11 releases uniformly in any one stream. Varying the number of emitted pairs then changes the remaining stored energy by exactly the opposite amount. The simultaneous derivative rank is 51 and the stress derivative rank is 36 when all three axes are allowed per stream. These are spans, with no assertion that finitely many commands fill an open set.

**The matter test.** Suppose the gravitational wave argument of [WorkAccess](WorkAccess.md) has reduced the curvature derivative to $L E_R$ and suppose the actual derivative changes have the directions just calculated. The tensors $UU^t$ span the ten symmetric components, so $L$ is onto. For $N=L^{-1}$ the contracted Bianchi identity then imposes

$$
 w_a[N(UU^t)]^{a\nu}=0,\qquad \nu=0,1,2,3 .
$$

The [script](SourceBox.py) forms these rows directly from the records. It uses the ten upper triangular components of a symmetric tensor, with the entry indexed by an unordered pair placed in both symmetric positions. Each row applies the corresponding component of the measured slope to the unknown output entries. The 100 rows on 100 entries of $N$ have rank 99 modulo 1009. This gives a lower bound over the rationals since none of the denominators used vanishes there. The identity solves every row, giving the matching upper bound. Thus $N$ must be a nonzero scalar times the identity. The other rank bounds follow from the ten stress and four charge-current components, the four stress divergences and the one current divergence, and the number of rows or columns.

This is a different menu with the same selection property. The finite device provides the indicated count changes, with all costs above. Applying the differential Bianchi argument requires access to the actual continuum derivatives with the lower fields fixed.

## 5. A smooth source can hide the entire slope

**[P] An exact ambiguity at first order.** Work on continuous Minkowski space with the same frame. Assume the linearized Einstein and Maxwell equations, zero cosmological term and unit Maxwell normalization. Give the densities, currents and perturbation fields one common small amplitude about empty flat space. At first order the streams move freely. Field stress and the effects of the forces on the material stress are of second order. In harmonic gauge for the trace-reversed metric perturbation $\bar h$ and Lorenz gauge for the potential $A$ the equations used here are

$$
 -\tfrac12\Box\bar h_{ab}=\kappa T_{ab},\qquad
 \Box A^a=j^a,\qquad
 \Box=\partial_t^2-\nabla_x^2 .
$$

For the gravitational equation see [Tong, section 5, equations 5.226–5.228](https://www.davidtong.org/teaching/general-relativity/grhtml/S5), using the signature fixed here. The second equation follows by expanding $\partial_a F^{ab}$ for $F=dA$ and $\partial_a A^a=0$.

Take one of the streams. In its inertial rest frame let $z$ denote the spatial coordinates and write $w(X)=a\cdot z$ for a displacement $X$ from the event. This is possible because $w(U)=0$. Choose a smooth radial cutoff $\chi$ equal to one near zero and supported in $|z|<1/2$. Define

$$
 f=\frac{\lambda}{10}(a\cdot z)|z|^2\chi(z),\qquad
 \delta\rho=-\Box f,\qquad
 \delta\bar h_{ab}=2\kappa U_a U_b f,\qquad
 \delta A^a=-q U^a f .
$$

Since $U\cdot\partial f=0$, both gauge divergences vanish. The changes solve the field equations with $`\delta T=\delta\rho\,UU^t`$ in upper components and $`\delta j=q\delta\rho\,U`$. In the rest frame $-\Box f=\nabla_z^2 f$ and $\nabla_z^2[(a\cdot z)|z|^2]=10a\cdot z$. Thus the central density change is zero and its true derivative change is $\lambda w$. All metric and potential derivatives through order two agree at the centre because $f$ starts at cubic order. In particular $g,R,F,H$ agree there, with $H=\nabla F$.

The difference density has both zero integral and zero first moment in the rest frame by integration by parts. A smooth compact envelope positive on its support can dominate either sign of the change, giving two nonnegative beams strictly positive around the event. For example take the same broad envelope in both and add the difference to just one. The static rest-frame fields of the common profile can be obtained componentwise by the Poisson integral and boosted with it. Total charge and four-momentum agree through first order. Fields of the common envelope can extend to infinity. Only the difference fields have compact spatial support.

**Every sampled slice.** At $t=3n$ the beam centre is $nb$, an integer vector. In the measurement frame $|z|\ge |x-nb|$ by the longitudinal Lorentz contraction of the profile. Hence the entire difference is in a single unit cell centred on a grid point. At its centre all lower differences vanish, and every other grid point lies outside the support. The cell integral of $f$ vanishes by oddness about the centre. Integrals of its spatial derivatives vanish by compact support. Each time derivative equals $-(b/3)\cdot\nabla_x$ on this profile. Consequently the cell averages of the differences in $g,R,F,H,T,j$ also vanish at the sampled times, to the order used here.

Choose $\lambda=-1/(3U^0)$ to cancel the proper density slope of the affine example in section 4. The common reference density can be chosen affine near the event with that original slope and positive on the support. The correction can be made arbitrarily small in value at fixed central derivative by shrinking the cutoff radius. Indeed rescaling a fixed cutoff to radius $\ell$ gives $`\|\delta\rho\|_\infty=O(|\lambda|\,|a|\,\ell)`$. Higher derivatives need not remain bounded in this limit. The same construction works independently for all streams by linearity. This establishes an ambiguity in the sampled lower fields even within the linearized laws. It uses pre-existing moving profiles in open space and makes no claim about their preparation by the finite stores.

## 6. What would resolve the ambiguity?

Exact integer counts are recoverable by rounding if every absolute error is strictly below half a count. For smooth continuum **point** readings of a scalar with absolute error at most $\eta$ and directional third derivative bounded by $M_3$ on a segment with half-width $h$, a centred slope has error at most

$$
 \frac{\eta}{h}+\frac{M_3 h^2}{6}.
$$

This follows by subtracting Taylor expansions at the two endpoints. Add the two error bounds for a difference of runs. Cell averages require an additional estimate for their difference from point values. For example, with an absolute bound $M_2$ on each pure spatial second derivative in a cube of side $s$, successively averaging the three coordinates changes the central value by at most $3 M_2 s^2/24$. Insert this in the reading error. A uniform bound on derivatives or an independently tested restriction on short spatial scales would exclude some hidden profiles. Smoothness on each run separately supplies no common bound.

The matter preparation answers a conservation question. It leaves open the origin of the transport law, the passage from sampled differences to controlled continuum jets, the gravitational and optical wave tests, and access throughout an open set of backgrounds in a coupled nonlinear theory. The calculations are model checks. No experiment on gravitational sources was run.

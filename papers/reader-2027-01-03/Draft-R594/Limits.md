# Where the reconstruction stops

**R594 · Which information remains inaccessible after every ideal gravitational probe?**

[Construction](Velocity.md) · [Finite checks](invert.txt) · [Supporting lemmas](Species.lean) · [The finite quantum alternative](Quantum.md)

If we know the energy traveling at each velocity, have we identified the particles? In the collisionless continuum model the answer is **no**. No improvement to gravitational resolution alone removes this particular ambiguity.

## 1. A closed transport law for the observable distribution

Use synchronous coordinates, $L=h^{-1}$ and $E=(m^2+p^TLp)^{1/2}>0$. Define $w=p/E$ and
$$
 g(t,x,w)=\tfrac12w^T(\partial_t L)w .
$$
Here $w$ is a normalized spatial covector. Its coordinate velocity is $Lw$. Hamiltonian flow gives
$$
 \dot x=Lw,\qquad
 \dot E=gE,\qquad
 \dot w_i=-\tfrac12w^T(\partial_i L)w-gw_i .
$$
The total energy derivative along a ray is just the partial time derivative of its Hamiltonian, as the position and momentum terms cancel. Consequently the path of $(x,w)$ and the factor $E(t)/E(0)$ are independent of the original mass label. The velocity lies in $w^TLw\le1$, with equality for null particles.

Push the initial coordinate number measure, weighted by initial energy, to $(x,w)$ and call it $\nu_0$. Transport this measure along the first and third equations, multiplying its weight by $`\exp\int g\,dt`$. Equivalently, for smooth test functions along the flow,

```math
 \frac{d}{dt}\int F\,d\nu_t=\int(\partial_t F+\dot x\cdot\partial_xF+
        \dot w\cdot\partial_w F+gF)\,d\nu_t .
```

The gravitational sources are the spatial marginal moments of $1,w_i,w_iw_j$ against $\nu_t$, divided by the spatial volume factor. Here the momentum is in the positive spatial convention, so $T_{0i}$ carries the corresponding minus sign. This formula includes focusing and multistreaming via the pushforward.

**Equivalence.** For a common metric, any two particle assignments with the same $\nu_0$ generate the same stress wherever the transport is defined. A self-consistent metric for one assignment is therefore a solution for the other. On an interval of uniqueness and with the same frame preparation, their metric histories agree. Other fields or devices can be included provided their inputs from the gas are entirely gravitational and they have the same initial data and evolution laws. Any subsequent choice based only on earlier identical readings remains identical. The assertion is about matched initial stress-energy measures in a kinetic continuum. A smooth density and a granular sample from it need not have the same measure.

**Converse for the prepared class.** For homogeneous gas on the calibrated initial slice the [velocity inverse](Velocity.md) determines every moment. Distinct finite positive measures on the compact velocity ball differ on a polynomial. Some finite preparation and finite derivative order therefore separate them. Equality of the energy measure is both sufficient for gravitational equivalence and necessary for equivalence across this class of preparations. The absolute amount of resting matter must be accounted for separately to distinguish it from stationary gas. An observer denied those preparations can have a larger equivalence class.

**Example.** Double every rest mass and momentum and halve each number density. Then $E$ doubles, $w$ stays fixed, and all the sources agree. The same is true for arbitrary repartition among streams with identical velocities and unchanged total energy on each. For massless matter the spectrum within a direction is lost as well. [Lean](Species.lean) checks mass rescaling, normalized differentiation and regrouping finite weighted sums. It does not check the field equations or well-posedness.

A detector that absorbs individual quanta, measures a rest mass in a collision, or exploits a charge has added a physical channel. Even in the continuum, a calibrated current of **particle number** could distinguish the doubling example. It scales by one half. In a mixture the total number and total energy alone still need not determine all species. A claim that the programme selects the particle spectrum must explain which additional interactions and records supply that information.

## 2. A sharp finite moment test

Suppose the true energy measure occupies exactly $s$ different velocities $v_i$. A positive competitor can have arbitrary support. Moments through order $2s$ suffice. The polynomial
$$
 P(v)=\prod_{i=1}^s |v-v_i|^2
$$
has zero integral and vanishes precisely on the support. Any positive competitor matching those moments is supported there. Products omitting one factor determine the individual masses of the measure. To locate the support before knowing it, use the matrix of integrals of products of monomials through degree $s$. Its kernel consists of polynomials vanishing on the support. Every other point is excluded by the product of one separating affine linear factor per support point.

The order is worst-case sharp for these **moments**, even with zero total momentum. Take points $v_j=((j-s)/(s+1),0,0)$ for $j=0,\ldots,2s$. Split the binomial weights $\binom{2s}j$ into odd and even indices. The odd side occupies $s$ points, the even side $s+1$. Symmetry gives zero first moment on each side. The difference is a finite difference of order $2s$ and kills every polynomial through degree $2s-1$. The next gap in the axial moment is $(2s)!/(s+1)^{2s}$. Each such energy measure can be realized with a common positive mass by dividing weights by the individual relativistic energies. The [three-point versus four-point test](invert.txt) gives exactly $45/256$. It defeats the degree-five decoder even with no noise. This is no lower bound on every possible physical experiment.

## 3. A finite accuracy statement

Suppose a competitor matches every coordinate moment through order $2s$ to absolute error at most $\delta$. Expand $P$ as above. Each factor has coefficient sum in absolute value at most $3+2\sqrt3+1<8$, so the integral against the competitor is at most $8^s\delta$. At distance at least $r>0$ from every support velocity the polynomial is at least $r^{2s}$. Thus

```math
 \nu_{\rm other}\{\mathrm{dist}(v,\{v_i\})\ge r\}
 \le \frac{8^s\delta}{r^{2s}}.
```

The bound can be weak. It does not convert finite data into an exact velocity list. It bounds energy outside neighborhoods of a proposed support using a specified moment accuracy. Higher derivatives of curvature, weak shear and almost coincident velocities can make that accuracy expensive. The separate [five-state clock experiment](Signal.md) avoids this reconstruction by using a finite calibrated menu.

## 4. Consequence for the programme

The logical steps are distinct. The matter distribution here evolves by a specified relativistic transport law. The allowed records constrain how much can be inferred about it. Even perfect gravitational data can force one description while leaving incompatible particle assignments indistinguishable. Deriving the missing microscopic content requires a principle beyond this measurement class. Finding it would change the scope of the construction. Adding further moment identities within the same class cannot accomplish that.

# Can an energy measurement determine a common spacetime geometry?

**R169 · From two averages to a common quadratic law, with gaps and mixing**

[Overview](README.md) · [Lean on the averages](Scatter.lean) · [Lean on the full law](Shell.lean) · [Replay](spread.py) · [Output](spread.txt)

Suppose a packet can carry several kinds of excitation. We want to know whether all of them obey one relation between energy and momentum, even when they have different rest energies. Flight times of the fastest pulse can miss slower modes. A thermal preparation can populate both but obscure their histories. Here is a test that can be performed in either description under explicit access assumptions.

The diagnostic is the association between **squared energy** and **energy transport** at the same momentum. The two measurements can fluctuate strongly while their covariance is zero. Combining opposite directions and two scales turns that cancellation into a sum of squares.

## 1. Setup and statement

Use a common finite internal space of dimension $N$ and additive momentum coordinates $p$ in a real vector space of dimension $d$. The hypothesis to be tested lives inside the family

$$
H(p)=B+A(p),\qquad A(p)=\sum_{i=1}^d p_i A_i,
$$

with Hermitian coefficients. These are signed phase generators in units with $\hbar=1$. Distinct particle types may occupy different blocks. The basis fixes settings, with no choice of lengths or angles. Require $A$ injective for a nondegenerate geometry. Finite linearization of a real system restricts conclusions to that order. A general frequency-dependent medium can fail this setup.

Write $\tau=\mathrm{Tr}/N$, $`[X]_0=X-\tau(X)I`$ and $\langle X,Y\rangle=\tau(XY)$ for Hermitian observables. These use equal weight on the complete internal space. Subtracting the trace of the Hamiltonian itself is a separate convention. Fix that convention before fitting. A common scalar offset or drift disappears from return probabilities. Section 5 states exactly what can then be concluded.

Use the axes and their pair sums as a list $\mathcal L$ of $d(d+1)/2$ directions. Each setting $rn$ can be read with its own waiting duration $t>0$. Define

```math
J_n(p)=\tfrac12\{H(p),A(n)\},\qquad
Y_n(p,t)=\frac1t\int_0^t e^{isH(p)} J_n(p)e^{-isH(p)}\,ds.
```

Measure the covariance $`k_n(r)=\langle[H(rn)^2]_0,Y_n(rn,t)\rangle`$. Form just two totals

$$
g(r)=\sum_{n\in\mathcal L}(k_n(r)-k_n(-r)),\qquad r=1,2 .
$$

**Theorem.** The following are equivalent.

1. Both totals vanish.
2. The centered squared generator $`[H(p)^2]_0`$ is independent of momentum.
3. With the momentum origin moved to a common rest point $z$, the full operator satisfies

$$
\boxed{H(z+p)^2=M^2+G(p,p)I,\qquad
M^2=H(z)^2,\quad G(p,q)=\tau(A(p)A(q)).}
$$

For injective $A$ the Gram form $G$ is positive definite. Its entries come from the experiment. The rest point minimizes $\tau(H^2)$ and may differ from the starting origin. Without injectivity the law holds on the quotient by $\ker A$.

This test requires 24 signed settings in three momentum dimensions. Two totals are computed from those settings over repeated preparations. They are not two experimental shots. The mass matrix and the number of fields remain inputs from measurement.

## 2. Why a duration can disappear

For a translation-invariant continuum packet in this family use the canonical position component $X_n=i\partial_n$ in momentum representation. Define its energy moment $`D_n=\{X_n,H\}/2`$. On smooth compactly supported momentum wave functions, direct differentiation gives

$$
i[H,X_n]=A(n),\qquad i[H,D_n]=J_n,\qquad
(D_n(t)-D_n)/t=Y_n.
$$

Thus $Y_n$ is a time-averaged energy current under this choice of energy density. This is a net displacement of an energy moment. Treating it as two sequential projective readings would generally disturb the state. For context on the role and limitations of the anticommutator in a more general current calculation see [the heat current derivation in Appendix A of this transport study](https://arxiv.org/pdf/2204.09180#page=23).

The centered square commutes with the evolution. Cyclicity of trace gives

```math
k_n(r)=\langle [H(rn)^2]_0,J_n(rn)\rangle
       =\frac14\frac{d}{dr}\|[H(rn)^2]_0\|^2.
```

The first equality holds at every time and hence under averaging with any normalized weights. Phase cancellation during flight cannot hide this statistic. To infer it from displacements one still needs a duration normalization or a comparison that supplies the same scale. In a degenerate energy subspace sum all diagonal contributions. One implementation samples energy eigenstates uniformly, multiplies the centered squared energy by the expected current in that state and averages. Full state control is expensive. The static alternative below avoids a displacement reading.

**A tempting shortcut fails.** Measuring whether $Y_n$ itself is scalar at a few settings at one duration can be fooled. In one dimension let $H(r)=(r+b)I+X+rZ$ with Pauli matrices $X,Z$. Take $c^2=(3+\sqrt{13})/2$ and $b=2(c+1/(2c))$. The splitting is $2\sqrt{1+r^2}$. At $r=-c,-1/(2c)$ the diagonal traceless current in the energy basis vanishes because $2r^2+br+1=0$. The gaps have ratio two. At $t=\pi/\sqrt{1+1/(4c^2)}$ both oscillatory parts average to zero. Yet $(I+Z)^2$ is nonscalar. [The replay](spread.txt) also checks that changing the duration exposes the failure. This example uses the stated energy origin.

## 3. The two positive sums

Let $`Q(U,V)=[(UV+VU)/2]_0`$, a symmetric real bilinear map. Write $S=Q(B,B)$, $T_n=Q(B,A(n))$ and $`D'_n=Q(A(n),A(n))`$. A prime here distinguishes a coefficient from the position operator. Then

```math
[H(rn)^2]_0=S+2rT_n+r^2D'_n,\qquad
[J_n(rn)]_0=T_n+rD'_n .
```

The odd difference of their inner product is $`2r(2\|T_n\|^2+\langle S,D'_n\rangle+r^2\|D'_n\|^2)`$. Hence

```math
g(2)-2g(1)=12\sum_n\|D'_n\|^2 .
```

When the totals vanish, every $`D'_n`$ vanishes. Now $`g(1)=4\sum_n\|T_n\|^2`$, so all $T_n$ vanish. The converse is immediate. [Scatter.certify](Scatter.lean) checks this implication in both directions.

The axes give $Q(B,A_i)=0$ and $Q(A_i,A_i)=0$. The pair sums then give $Q(A_i,A_j)=0$ by bilinearity. All momenta follow by linearity. This proves the equivalence of 1 and 2. The normal equations for a minimum of the trace square give

$$
G(z,q)=-\tau(BA(q)),\qquad \tau(H(z)A(q))=0
$$

for every $q$. An orthogonal projection onto the span of the slopes provides such a $z$. Trace subtraction and the Pythagorean identity now give 3. Conversely, taking the centered part in 3 gives 2. [Shell.square_law](Shell.lean) composes the two sums, the interpolation and the shift into one theorem over a real inner product space with a supplied centered bilinear product and rest orthogonality. The matrix realization, its access and existence of the rest point are the explicit steps above.

## 4. Why this is a spacetime statement in the specified family

Expanding the identity at the rest point yields

```math
A(p)^2=G(p,p)I,\quad \{A(p),A(q)\}=2G(p,q)I,\quad
\{H(z),A(p)\}=0 .
```

Consequently $M^2$ commutes with every generator. On its spectral spaces the dispersion obeys $E^2=m^2+G(p,p)$. The eigenvalues of $A(n)$ have magnitude $\sqrt{G(n,n)}$. For $d\ge2$, invertibility in any $G$-orthogonal direction pairs their signs. In one dimension a chiral sector can have only one sign and the identity alone need not supply both directions.

The same equation now fixes the entire energy moment, $J_n(z+p)=G(n,p)I$. In the continuum, $(i\partial_t-H)\psi=0$ squares, after the momentum shift, to a wave equation with the same principal part in every sector. Its characteristic cone has dual spatial form $G^{-1}$. This is a characteristic statement. Actual preparation, detection at a given confidence and a finite aperture impose separate restrictions as in R168.

For positive energies $v=\partial_p E=Gp/E$. Along uniform motion $E-p(v)=m^2/E=m\sqrt{1-G^{-1}(v,v)}$. Two compatible massive phases moving at the same velocity therefore beat at their rest gap times that factor, if an apparatus can maintain and compare their phases. This identifies a possible clock mechanism. The conservation and accessibility of the required superposition are additional physics.

The same law links the energy and propagation cones under the assumption that arbitrarily large momenta in the continuum family are physical transfers. Nonnegative $E-p(v)$ for all positive branches is equivalent to $G^{-1}(v,v)\le1$ when the full positive shell exists in all directions. Sufficiency is Cauchy–Schwarz and necessity follows by scaling $p$ along $G^{-1}v$. A finite momentum cutoff or unavailable charges can break necessity. No extension from a fitted finite band to arbitrary energy is automatic.

## 5. Three ways to use a localized preparation

**Full packet.** Let $`F(p)=\|[H(p)^2]_0\|^2`$. For each component take the mean square, in the normalized trace and in a normalized packet with momentum density positive on some open set, of $`[Y_i(p,t)]_0`$. Require a finite second moment of momentum. If their sum vanishes, each trace norm vanishes almost everywhere there. Thus $`\partial_i F=4\langle[H^2]_0,Y_i\rangle=0`$ throughout the open set by polynomial continuity. As a polynomial $F$ is constant everywhere. The coefficient of $r^4$ along every line is $`\|D'_n\|^2`$, forcing it to vanish, and then so does the coefficient $`4\|T_n\|^2`$ at order two. Conversely the common law makes the centered current identically zero. This argument can use one wave packet shape with many trials, even at one finite duration. It needs an operator second moment, not the square of its average. A spatially localized preparation does not imply a spatially local detector.

**Static populations.** Suppose individual equilibrium probabilities are $p_j\propto\exp(-\beta E_j)$ with the same nonzero $\beta$ at all settings and correct multiplicities. Equal-weight moments of centered log probabilities are the centered spectral moments up to a common scale and sign. In this version work with $\widetilde H=H-\tau(H)I$, still affine. Compute $F$ for that generator as the fourth centered spectral moment minus the square of the second. With

$$
f(r)=\sum_n(F(rn)+F(-rn)-2F(0)),
$$

one gets $`f(2)-4f(1)=24\sum_n\|D'_n\|^2`$, followed by $`f(1)=8\sum_n\|T_n\|^2`$ once the quadratic defects are zero. Thus no clock or current is needed for the same algebraic test on these supplied populations. The thermal weights themselves must not be used a second time as the trace weights. Multiple temperatures, unresolved degeneracies, chemical potentials, hidden charges or probabilities for a different generator can invalidate the test.

**A return comparison.** If $P(t)=|\tau(e^{-itH})|^2$, independent copies of a uniform energy label give $P''(0)=-2\mu_2$ and $P^{(4)}(0)=2\mu_4+6\mu_2^2$ for centered moments. Thus $F=\tfrac12 P^{(4)}(0)-P''(0)^2$ for $\widetilde H$. The derivatives are ideal limits. If $|\lambda_i-\lambda_j|\le L$, the central second difference at spacing $h$ errs by at most $L^4 h^2/12$. The central fourth difference with coefficients $(1,-4,6,-4,1)$ errs by at most $L^6 h^2/6$, using $0\le1-\mathrm{sinc}^4(x/2)\le x^2/6$ for $\mathrm{sinc}(y)=\sin(y)/y$. For the latter inequality use $1-\mathrm{sinc}(y)\le y^2/6$ from the integral of the cosine and $1-a^4\le4(1-a)$ on $[-1,1]$. If each probability has error at most $\delta$, add $4\delta/h^2$ and $16\delta/h^4$, respectively. Taking a smaller step eventually magnifies noise.

For all three versions state the energy convention. Centering removes a scalar affine function of momentum, a choice of common frequency origin and drift. A common quadratic law for the centered generator need not hold for an uncentered energy used in a gravitational or thermodynamic claim. The two experiments have the same content only after that issue is settled.

## 6. What finite precision can buy

If $|g(1)|,|g(2)|\le\epsilon$, let $L$ be the number of tested directions. Then

```math
\sum_n\|D'_n\|^2\le\epsilon/4,\qquad
\sum_n\|T_n\|^2\le(\epsilon+\sqrt{L\epsilon}\|S\|)/4 .
```

The second inequality follows by Cauchy–Schwarz in $g(1)$. These are trace-averaged errors. An operator norm bound can cost another factor $\sqrt N$. A very rare polarization can be expensive to see. To bound a specific linear combination use $`2Q(A_i,A_j)=D'_{i+j}-D'_i-D'_j`$ and the triangle inequality with its actual coefficients.

The fourth-root dependence for the norm of $T$ is real. In one dimension use two Pauli blocks with slopes $`\sqrt{1\pm u}\,X`$, rest squares 1 and 3, and choose the components of $B$ along $X$ so their products with the corresponding slopes are $\pm\sqrt{u/2}$. Fill out the remaining rest norm along $Z$. For $`0<u\le1/4`$, one has $`\|D'\|^2=u^2`$, $`\|T\|^2=u/2`$ and $\langle S,D'\rangle=-u$. The two totals are $2u^2,16u^2$. The trace of each generator is zero. No common shift in momentum removes the opposite offsets.

## 7. Failure controls

* A single scale can cancel completely. For $H(r)=\mathrm{diag}(r,-r,1,-1)$, $k(r)=r(r^2-1)/4$. Even three zero readings at $-1,0,1$ miss the split.
* Coordinate directions alone need not suffice. $I\otimes X,Z\otimes X,I\otimes Y$ all square to identity. The first two commute and their sum has nonscalar square. To require injectivity of the symbol at nonzero momentum as well, replace the second by $(Z\otimes X+I\otimes Z)/\sqrt2$. The mixed defect remains.
* The [single spin multiplet](Hybrid.md) has axial slopes $-6,-2,2,6$. Its normalized squared-speed variance is $256/400=0.64$. Neither the ability to convert pulses nor their interference removes it.
* Higher momentum terms can vanish on every tested point. Adding an extra Hermitian term times a scalar polynomial that vanishes to second order on that finite set preserves even the measured derivatives. The affine assumption is doing work.

[The numerical replay](spread.py) includes randomly timed averages, a common geometry with an oblique metric and two masses, and the explicit failures above. No result here selects the interaction Hamiltonian or the gravitational response to energy.

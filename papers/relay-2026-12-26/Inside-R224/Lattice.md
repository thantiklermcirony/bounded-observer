# How many local modes can imitate the product shell?

**Daniel John Murray · The Bounded Observer · R224 · Analytical draft for independent review**

[Guide](README.md) · [Numerical checks](lattice.py)

## The finding

R223 *Exchange* and *Product* left an alternative to the massive hyperboloid when part of the observer comparison test is dropped. Could a stable local lattice support that alternative?

**There is a sharp cost in the number of modes.** On a fixed bounded open momentum patch, a Hermitian lattice generator or unitary walk with the uniform range, weighted hopping and step bounds of section 1 needs at least order $\log(1/\varepsilon)$ modes in a **fixed frequency window** to fit the product shell to absolute error $\varepsilon$. Even arbitrarily many modes outside that window cannot substitute for them. Two chains of local internal levels attain that logarithmic order, including in a strictly finite-step unitary walk. Their target band can stay isolated throughout the patch. The crowding occurs elsewhere in the spectrum.

This gives both a reason to test the alternative and a way that test could fail. A uniform bound on the mode count in that window excludes convergence to the product. An isolated observed line alone does not establish such a bound. The argument concerns linear translation-invariant lattice dynamics. It makes no inference from the size of an observer's memory to the number of physical modes in a cell.

## 1 · What counts as a local model?

Use the representative in R223 *Product*. In energy and momentum units with the product scale one, put

```math
 U=\begin{pmatrix}
 1&1&1\\1&-1&-1\\-1&1&-1\\-1&-1&1
 \end{pmatrix},\qquad
 Y_i=e+u_i\cdot p,\qquad
 \prod_i Y_i=1,\qquad Y_i>0 ,
```

where $u_i$ are the rows of $U$. The physical root is called $E(p)$. It is real analytic, strictly convex and of bounded gradient. Indeed the product increases from zero to infinity above $e_0(p)=\max_i(-u_i\cdot p)$. Implicit differentiation of the log product makes the gradient a convex average of the $-u_i$. The Hessian times $\sum Y_i^{-1}$ is the sum of $(\nabla E+u_i)(\nabla E+u_i)^T/Y_i^2$, which is positive definite by affine independence. The inverse coordinates are $e=\sum Y_i/4$ and $p=U^T Y/4$. The other roots of the polynomial are **not** assumed to be physical states.

Use a Bravais lattice with a finite number of modes per cell for each experiment. In physical momenta its Hermitian symbol or one-step unitary symbol is

$$
 H(p)=\sum_x H_x e^{ip\cdot x},\qquad
 W(p)=\sum_x W_x e^{ip\cdot x}.
$$

Here $x$ ranges over finitely many physical lattice displacements. Sites in a cell are indexed in a common cell convention. Require Hermiticity or unitarity for real momenta. A target value $e$ is fitted within $\varepsilon$ if some eigenvalue lies within $\varepsilon$ of $e$ for $H$, or if some eigenvalue of $W$ is $e^{-i\tau\lambda}$ with $|\lambda-e|\le\varepsilon$. The walk step is $\tau>0$. Quasienergies are taken modulo $2\pi/\tau$. Fits can use different eigenvalues at different points. No tracking of a smooth eigenvector, and no spectral gap, is required.

For the quantitative theorem assume support $|x|\le\rho$, $`\tau\le\tau_*`$ for walks, and one of

```math
 \sum_x |x|\,\|H_x\|\le V,\qquad
 \sum_x |x|\,\|W_x\|/\tau\le V . \tag{1}
```

Use operator norms. The coordinate norm fixes units for bounds, not a physical metric. These are sufficient controls on the spatial variation of the symbol. On-site terms in $H$ can be arbitrarily large. A finite-range continuous-time generator generally has small tails at arbitrarily large distances at positive times. A finite-step walk has an exact step cone. Neither is identified here with a continuum field equation.

**Coordinate scope.** The obstruction arguments also apply to any four independent linear forms $Y_i=a_i e+b_i\cdot p$ with $a_i>0$, as required for an interior energy axis. Divide each by $a_i$ and choose energy units to make the new product one. The resulting four row vectors are affinely independent. Use the actual inverse linear map from the four normalized coordinates to $(e,p)$ wherever the special formulas with $U$ occur. Four entries equal to $i$ still map to $(i,0)$. Sections 5 and 6 use the displayed representative to give explicit coupling constants. For arbitrary rows the same chains give bounded coefficient matrices with row-dependent norms. To implement contractions in the walk divide those matrices and the constant block by a common bound $D\ge1$, then use $\tau=4a/D$ to restore the physical energy units.

## 2 · Why periodicity alone is the wrong discriminator

A fixed finite table cannot have the exact product band on even one open patch. The determinant evaluated at $E(p)$ or $e^{-i\tau E(p)}$ is real analytic and would vanish on all real momenta. At $p+nG$, for a nonzero reciprocal period $G$ and positive integers $n$, this would require infinitely many values drawn from the same finite spectrum. To see the contradiction even after phase wrapping, the successive increments of $E(p+nG)$ are strictly increasing and bounded by strict convexity and bounded speed. Their exponentials would range over only finitely many phase ratios. A bounded interval contains only finitely many lifts of those ratios.

The identical argument excludes a massive square-root band on a fixed lattice. A comparison that can distinguish the two possibilities must examine what happens as the lattice changes. The next two arguments do so. Section 3 gives the quantitative one. Section 4 removes the hopping bound at fixed microscopic complexity.

## 3 · A finite frequency window and a quantitative obstruction

Choose any point $`p_*`$ of the tested patch. Set $`Y_i^*=E(p_*)+u_i\cdot p_*`$ and $\sigma=(-3,1,1,1)$. The following complex parameter is a proof device. It requires measurements only at real momenta.

```math
 Y_i(z)=\exp\left[(1+4z^2/\pi^2)\log Y_i^*+\sigma_i z\right],
 \qquad e(z)=\tfrac14\sum_iY_i(z),\qquad p(z)=\tfrac14 U^T Y(z).
```

The product is one identically. For $z$ on a sufficiently small real interval $[-b,b]$ the curve lies in the physical patch. At $`z_*=i\pi/2`$ all four entries are $i$, so $`p(z_*)=0`$ and $`e(z_*)=i`$. This explicit continuation to a nonreal energy at real momentum is the decisive property. A massive hyperboloid cannot do this since both roots there are real at every real momentum.

In the closed rectangle $\mathcal R=[-b,b]+i[0,\pi]$ set

```math
 C=\max_{\mathcal R}\Big(
 |e(z)|\exp(\tau_*|\mathrm{Im}\,e(z)|)+
 V |p(z)|\exp(\rho|\mathrm{Im}\,p(z)|)\Big),
 \qquad \omega=\frac1{2\cosh(\pi^2/(4b))}.
```

For $H$ take $`\tau_*=0`$. Any known larger $C$ works. In particular $C\ge1$. At momentum zero count, **with multiplicity**, the modes $M$ satisfying respectively

$$
 |\lambda(H(0))|\le4C,\qquad
 |1-\lambda(W(0))|/\tau\le4C .
$$

For a walk these are distances from phase one, divided by step duration. In principal quasienergy units every counted mode lies within $2\pi C$ of zero by the chord bound. The window is independent of the number of cells, lattice spacing, on-site energy offsets and requested precision.

**Theorem.** If every point of the real arc is fitted to $0<\varepsilon\le C$, then

```math
 \boxed{ M\ \ge\ \frac{\omega}{\log(6C)}
                    \log\!\left(\frac{3C}{\varepsilon}\right). } \tag{2}
```

The constant can be very small for short arcs. This bound supplies an asymptotic resource law and can be conservative for finite exclusion. At a nonzero patch centre the frequency count can also be made at $`p_*`$ after expanding the window by $`V|p_*|`$ in the original singular-value units. Indeed the symbols differ by at most this much after the same time normalization. Use the variational characterization of singular values on the counted subspace.

### Proof

Use the matrix and its fixed reference

$$
 F(z)=H(p(z))-e(z)I,\quad F_0=H(0),
 \qquad\text{or}\qquad
 F(z)=\frac{W(p(z))-e^{-i\tau e(z)}I}{\tau},
 \quad F_0=\frac{W(0)-I}{\tau}.
$$

These matrices have a holomorphic dependence on $z$ without choosing complex branches of any eigenvalue. Integrating the exponentials along a straight segment and using (1) gives $`\|F(z)-F_0\|\le C`$ on $\mathcal R$. The reference $F_0$ is normal. Split it into the counted and remaining spectral subspaces, with projections $P,Q$. In this decomposition write

```math
 F=\begin{pmatrix}A&B\\D&J\end{pmatrix},\qquad
 S=A-BJ^{-1}D .
```

The high block has smallest singular value at least $3C$ since its reference singular values exceed $4C$. Thus $S$ is holomorphic on a neighbourhood of the rectangle and $`\|S\|\le 5C+C/3<6C`$. An empty high block simply gives $S=F$.

At a real fitted point a unit vector $x$ has $`\|Fx\|\le\varepsilon`$, by the chord upper bound in the walk case. Hence $`\|Qx\|\le(C+\varepsilon)/(4C)\le1/2`$, which also shows $M\ge1$. Writing $r=Fx$, elimination gives

```math
 S Px=Pr-BJ^{-1}Qr,\qquad
 \|S Px\|\le4\varepsilon/3 .
```

As $`\|Px\|\ge\sqrt3/2`$, one singular value of $S$ is at most $2\varepsilon$. All remaining singular values are at most $6C$. Put $f(z)=\det S(z)/(6C)^M$. Then $|f|\le1$ in the rectangle and $|f|\le\varepsilon/(3C)$ on its lower side. At $`z_*`$ both off-diagonal blocks vanish. The low block is the restriction of $H(0)-iI$, or of $(W(0)-e^\tau I)/\tau$. Every singular value there is at least one by reality or by $(e^\tau-1)/\tau\ge1$. Thus $`|f(z_*)|\ge(6C)^{-M}`$.

For $z=x+iy$ use the harmonic function

```math
 h(x,y)=
 \cos\!\left(\frac{\pi x}{2b}\right)
 \frac{\sinh\!\left(\pi(\pi-y)/(2b)\right)}
      {\sinh\!\left(\pi^2/(2b)\right)} .
```

It vanishes on the other three sides, lies between zero and one on the bottom and equals $\omega$ at $`z_*`$. By the maximum principle,
$\log|f|\le h\log(\varepsilon/(3C))$. One can apply the ordinary maximum modulus principle to $f$ multiplied by the exponential of a holomorphic function with real part $-h\log(\varepsilon/(3C))$, avoiding logarithms of zeros. Combining the two bounds at $`z_*`$ proves (2).

### Finite sampling

A grid on the real arc with covering radius $h_0$ in $z$ and fitted error $\varepsilon_0$ suffices if one replaces $\varepsilon$ in (2) by

$$
 \varepsilon_0+h_0 \sup_{[-b,b]}\big(|e'(z)|+V|p'(z)|\big).
$$

Indeed move the sampled trial vector to any adjacent point and bound $`\|F x\|`$ by this expression. The proof uses only this residual, even for a walk. The grid spacing and the bound on $V$ must be known. Spectral crowding is a necessary condition. Appending decoupled spectator modes may satisfy the count without improving any fit. If a reducing sector alone supplies the band and satisfies the same bounds, the argument applies there.

## 4 · Even exploding couplings cannot rescue fixed cell size and stencil

Here take lattice spacings $a\to0$ in a fixed crystal basis and keep both the number of modes and the maximal displacement in **lattice steps** bounded. The couplings may depend arbitrarily on $a$. Allow Hermitian generators, positive Hermitian stiffness matrices $K$ with frequencies solving $\det(e^2I-K)=0$, or unitary walks with bounded step times. No assumption (1) is needed in this section.

**Claim.** Even pointwise spectral distance to the product cannot tend to zero on a nonempty open patch.

Use coordinates $x_j=(2/a)\tan(a p_j/2)$ in reciprocal crystal axes. A step exponential is the rational function $(1+iax_j/2)/(1-iax_j/2)$. Clear spatial denominators of the characteristic determinant, obtaining a nonzero polynomial $Q_a(x,w)$ of bounded degree in all variables. Spatial denominators have no real zero. For a generator or stiffness take $w=e$. For walks pass to a subsequence $\tau\to\tau_0$. If $\tau_0=0$, use $w=(2/\tau)\tan(\tau e/2)$ and replace the fitted phase by $(1-i\tau w/2)/(1+i\tau w/2)$, clearing this denominator too. For every real $x$ all finite energy-coordinate roots are real, by Hermiticity, stiffness positivity or unitarity. A phase $-1$ can lower the degree in $w$ without adding nonreal roots. If $\tau_0>0$, instead take $w$ to be the phase itself. Then all roots lie on the unit circle.

Normalize the polynomial coefficient vector to norm one and take a converging subsequence. Its limit $Q$ is nonzero. For real $x$, the one-variable polynomial $Q(x,\cdot)$ either vanishes identically or has roots only in the same allowed set. Indeed a small circle isolating any forbidden root off that set would force a nearby root in the approximants by uniform convergence on the circle and the argument principle.

At each tested $p$, $x\to p$ in the chosen axes. Pointwise fitting implies $Q(p,E(p))=0$ in the real-root case, or $Q(p,e^{-i\tau_0 E(p)})=0$ for the phase case. Substitute the positive product coordinates with $Y_4=(Y_1Y_2Y_3)^{-1}$. The relation is holomorphic on $`(\mathbb C\setminus\{0\})^3`$ and holds on a real open box there because the shell parametrization is invertible. Apply the identity theorem successively in the three coordinates to extend it everywhere.

Near $p=0$ the product equation has a branch near $e=i$, since the root of $e^4=1$ there is simple. For every small real $p$ on this branch the energy is nonreal and its phase for $\tau_0>0$ has modulus greater than one. Thus $Q(p,\cdot)$ must be the zero polynomial for a real open set of $p$. All its coefficients vanish, contradicting normalization. This proves the claim. Fixed affine changes of crystal axes only replace $p$ in the inverse coordinates by a linear expression.

The role of stability is essential. A determinant with the required factor and the two imaginary roots at the origin would pass the algebraic identity while failing the real-frequency test. A scalar positive lattice wave with stiffness $1+\sum_j(\sin(a p_j)/a)^2$ already approximates the ordinary massive shell with a fixed stencil. The obstruction is therefore selective in the scaling limit.

## 5 · The matching construction

The quartic is the product of two pairs. Generate the square root of each pair by eliminating a chain of internal modes. Join the ends of the two chains by a single coupling. The two effective entries then need only have product one. The hidden part of the spectrum can carry the cost in (2).

### One chain

Take $m$ sites within a cell, indexed $0,\ldots,m-1$. Define $X_m$ real symmetric tridiagonal with zero diagonal, first link $1/\sqrt2$ and all further links $1/2$. For $m=1$ take $X_1=0$. Its norm is at most one. To see this, take the average of the forward and backward unit shifts on the infinite integer line and compress to the orthonormal vectors $\delta_0$ and $(\delta_j+\delta_{-j})/\sqrt2$ for $`1\le j<m`$.

For positive $a_1,a_2$ write

$$
 c=(a_1+a_2)/2,\quad d=(a_1-a_2)/2,\quad
 g=\sqrt{a_1a_2},\quad
 q=\frac{c-g}{c+g}
   =\left(\frac{\sqrt{a_1}-\sqrt{a_2}}
                 {\sqrt{a_1}+\sqrt{a_2}}\right)^2 .
$$

The matrix $cI+dX_m$ is positive definite. Eliminate all but its first site. Its Schur complement is exactly

$$
 s_m(a_1,a_2)=g\frac{1+q^m}{1-q^m}. \tag{3}
$$

For $m=1$ this is $c$. For larger $m$ let $\Delta_n$ denote the determinant of the $n$-site uniform tail with diagonal $c$ and links $d/2$. With $r_\pm=(c\pm g)/2$ the determinant recursion
$\Delta_n=c\Delta_{n-1}-(d^2/4)\Delta_{n-2}$, $\Delta_0=1,\Delta_1=c$, gives $\Delta_n=(r_+^{n+1}-r_-^{n+1})/(r_+-r_-)$. Substitution into $c-(d^2/2)\Delta_{m-2}/\Delta_{m-1}$ yields (3). This is a finite continued fraction calculation.

### Two chains

Insert $(a_1,a_2)=(Y_1,Y_2)$ in one chain and $(Y_3,Y_4)$ in the other. Join their two first sites by a matrix entry $-1$ and its transpose. The resulting matrix has the form

$$
 eI-H_m(p),\qquad H_m(p)=B+\sum_{j=1}^3 p_j A_j .
$$

The constant $B$ has a single link $+1$ between the starts. Each $A_j$ is a direct sum of the negative half-sum of two row entries times $I$ and their negative half-difference times $X_m$, combined on the corresponding chain. In particular $`\|A_j\|\le1`$ for the displayed tetrahedron. At $p=0$ the spectrum is $+1,-1$ and $2m-2$ zeros.

At $e=E(p)$ put $g_1=\sqrt{Y_1Y_2}$ and $g_2=\sqrt{Y_3Y_4}$. The matrix with these two diagonal entries and off-diagonals $-1$ is positive semidefinite with a zero eigenvalue because $g_1g_2=1$. The eliminated two-site matrix adds the nonnegative corrections $s_m-g_i$. Since the tails are positive, $E(p)I-H_m(p)\ge0$. Conversely take a unit null vector of the ideal two-site matrix and extend it to the minimizing interior entries for the quadratic form, by solving the two tail systems. Its norm is at least one. Its quadratic form is at most the largest diagonal correction. The variational principle proves

$$
 0\le E(p)-\lambda_{\max}(H_m(p))
 \le \max_{i=1,2}\frac{2g_i q_i^m}{1-q_i^m}. \tag{4}
$$

Here $q_i$ is from the corresponding pair in (3). On every fixed compact momentum set $`q_i\le q_*<1`$. Thus the error decreases geometrically with $m$. Deleting one chain's start removes the joining link. Each remaining block at energy $e_0(p)$ is positive semidefinite since its two arguments are nonnegative. Interlacing gives $\lambda_2(H_m(p))\le e_0(p)$ for the second highest eigenvalue. The fitted top band is uniformly isolated for large $m$ on the compact set because the positive difference $E(p)-e_0(p)$ has a positive minimum there.

The corresponding infinite internal chains have the exact limiting Schur complement $g_i$ on the physical sheet. To justify passage to the limit for a fixed $p$, the tail resolvent has a norm-convergent geometric expansion since $|d|/c<1$. Each fixed power in the boundary matrix element stabilizes under finite truncation and the series tails are uniformly small. The zero of the resulting two-site matrix gives an actual square-summable eigenvector by solving with those bounded inverse tails. This statement is about the linear pencil at fixed momentum. It does not make a finite lattice exactly equal to the product.

## 6 · Three physically different realizations

### Hermitian hopping

Use $H_{a,m}(p)=B+\sum_j A_j\sin(a p_j)/a$. This is nearest-neighbour, has $2m$ modes and satisfies (1) with $V\le3$, independently of $a,m$. By the variational principle its top eigenvalue differs from that of $H_m(p)$ by at most $a^2\sum_j |p_j|^3/6$. Equations (2) and (4) now match in order. On a compact patch take $a=O(\sqrt\varepsilon)$ sufficiently small and $m=O(1+\log(1/\varepsilon))$ sufficiently large. The top band fits, separated from the remaining bands. The full motion is norm-preserving. The lower edge of the generator, however, can diverge to negative infinity in these fixed energy units.

### Stable positive wave lattice

Let $K_{a,m}=H_{a,m}^2+\eta^2 I$, $\eta>0$. The lattice equation $\ddot q=-K_{a,m}q$ has range two lattice steps and a positive conserved energy $`(\|\dot q\|^2+\|H_{a,m}q\|^2+\eta^2\|q\|^2)/2`$. All frequencies are real. The positive frequency associated with the preceding top eigenvalue $\lambda$ is $\sqrt{\lambda^2+\eta^2}$. On the patch $\lambda\ge1/2$ for a sufficiently good fit, so its additional error is at most $\eta^2$. Choose $\eta^2\le\varepsilon$ as a further error budget. Other frequencies may coincide after squaring. We claim no gap between all positive frequencies in this version.

In energy variables put $Qq=(H_{a,m}q,\eta q)$ and $\Psi=(\dot q,Qq)$. Then $i\dot\Psi=\mathcal H\Psi$ with

```math
 \mathcal H=\begin{pmatrix}0&-iQ^\dagger\\ iQ&0\end{pmatrix}.
```

This Hermitian first-order representation has uniformly bounded cost (1) and $6m$ components. The enlarged representation includes a redundant zero subspace. The solution with the stated initialization stays in the energy variables. This distinguishes a positive quadratic **wave energy** from a first-order generator with only positive eigenvalues. Complex coordinates can be represented as pairs of real ones by separating real and imaginary parts. The stabilizing floor $\eta$ may shrink in the limit.

### Strictly finite-step walk

Here is an exact unitary with a fixed step radius. For each $A_j$ form two self-adjoint involutions on a doubled space,

```math
 J_{j,\pm}=\begin{pmatrix}
 A_j&\pm\sqrt{I-A_j^2}\\
 \pm\sqrt{I-A_j^2}&-A_j
 \end{pmatrix}.
```

The square roots commute with $A_j$. The factors $e^{-ia p_j J_{j,\pm}}$ are literal one-site shifts of the two orthogonal eigenspaces in opposite directions. Fix $b_1>1+\sup_{p\text{ on patch}}\sum_j|p_j|$ on the compact patch. In a fixed order use all six shifts and the on-site unitary $`e^{-2ia\,\mathrm{diag}(B,-b_1 I)}`$. Append the same factors in reverse order. This palindrome $W$ has step $\tau=4a$, spatial radius at most $12a$ and $4m$ components. Each coefficient of its finite Fourier expansion has norm at most one by Fourier averaging of a unitary. There are at most $2^{12}$ distinct displacements, so (1) holds with an absolute bound. Signals are strictly confined to twelve lattice edges per full step.

The linear term in $a$ is $`-4ia\,\mathrm{diag}(H_m(p),-b_1 I-\sum_j p_j A_j)`$. All factors are exponentials with generators bounded independently of $m$ on a compact patch. Symmetry gives $W(-a)=W(a)^{-1}$, fixing the quadratic coefficient to half the square of the linear coefficient. The norm difference from the exponential of that linear term is $O(a^3)$ by the exponential series and a fixed number of factors. For a unit eigenvector of $H_m$ in the first block the residual under $W$ at the corresponding phase is therefore $O(a^3)$. The spectral theorem for a unitary and the chord bound give a quasienergy error $O(a^2)$ after division by $\tau$. The auxiliary block stays below $-1$ on this patch, and for sufficiently small steps the bounded patch energies do not wrap. The gap also persists uniformly. On the compact patch $W$ approaches the identity in norm uniformly in $m$. The series for the principal logarithm and the cubic error give $(i/\tau)\log W=\mathrm{diag}(H_m(p),-b_1 I-\sum_j p_j A_j)+O(a^2)$ in operator norm. Each ordered eigenvalue of this Hermitian generator shifts by at most that error. Apply the uniform upper gap in section 5. The step is exactly unitary at all momenta. Only its fit to the target has a discretization error.

## 7 · What if every first-order energy must be positive?

There is a stronger and **nonselective** obstruction if one requires a common lower floor $H(p)\ge b_0 I$ over the entire Brillouin zone, with $b_0$ fixed in the same physical units as the fit. Let $\rho$ now be the actual physical hopping radius. From (1) every second directional derivative along a unit vector has norm at most $L=\rho V$. For any unit vector $x$ let $f(p)=\langle x,(H(p)-b_0I)x\rangle$. A nonnegative function on a whole line with second derivative bounded above by $L$ satisfies $|f'|^2\le 2Lf$. Indeed its upper tangent parabola is nonnegative at every displacement, including its minimum. For $L=0$ the function is constant.

Taylor's upper bound therefore gives
$`\sqrt{f(q)}\le \sqrt{f(p)}+\sqrt{L/2}\,|q-p|`$.
Take the maximum over each trial subspace and then the minimum over subspaces of a fixed dimension. By the min-max characterization, for every ordered eigenvalue

```math
 \left|\sqrt{\lambda_j(q)-b_0}-\sqrt{\lambda_j(p)-b_0}\right|
 \le\sqrt{\rho V/2}\,|q-p| . \tag{5}
```

The same inequality holds for a continuous selection that changes indices at crossings. Along a segment, at any point only the branches coinciding with the selected value there can be selected sufficiently nearby, since the set is finite. The one-sided increments from that point obey the common bound. This implies the bound on the entire segment by extending to the supremum of the initial subinterval on which it holds from the first endpoint, using continuity and then the one-sided estimate. Reverse the segment for the other sign.

Thus as $\rho\to0$ at bounded $V$ **any single bounded continuous band becomes flat on a fixed compact patch**. For a fit with a fixed nonzero change in square-root energy, the required $V$ is at least a constant times $1/\rho$. This also applies to an ordinary massive band. A diverging negative floor, a wave energy with both frequency signs or a walk quasienergy changes the premise.

The constant in (5) is sharp already for $H(p)=(1-\cos(a p))/a$ in one direction. Its hopping bound is $V=1$, radius $\rho=a$, and $`\sqrt{H}=\sqrt{2/a}\,|\sin(ap/2)|`$ attains the one-sided slope $\sqrt{a/2}$ at zero.

What if one may switch arbitrarily among unrelated levels? On a compact segment of length $D$ where $E$ ranges over $[E_-,E_+]$, put $h=D\sqrt{\rho V/2}$ and $F_+=E_++\varepsilon-b_0$. Every fitting branch at any point has energy at the first endpoint within
$r=\varepsilon+2h\sqrt{F_+}+h^2$
of that point's target. Hence the endpoint table needs at least $(E_+-E_-)/(2r)$ levels in $[E_--r,E_++r]$, by covering an interval with intervals of radius $r$. A static grid of unrelated levels of spacing $2\varepsilon$ attains the order for $h=0$. It supplies no transport of a particle along a dispersing band.

## 8 · Two ways to pay a different price

**Large hopping coefficients.** On a sufficiently small compact patch around $`p_*`$ the real analytic function $\sqrt{E}$ has degree-$`n`$ Taylor polynomials $P_n$ with error $O(\gamma^n)$, $\gamma<1$. This follows from absolute convergence on a slightly larger polydisc. Use the scalar nonnegative symbol

```math
 H_{a,n}(p)=P_n\left(p_*+\frac{\sin(a(p-p_*))}{a}\right)^2
```

with componentwise sine. It has hopping radius at most $2n$ lattice steps, and error $O(\gamma^n+a^2)$ by bounded derivatives of the target and uniform approximation on that larger real patch. Taking $n$ logarithmic and $a$ of order $\sqrt\varepsilon$ makes the physical radius shrink. There is only one mode. Inequality (5) forces its weighted hopping cost to diverge. Small physical support alone is not a speed bound.

**Longer physical couplings.** The proof of (2) used finite range through the bound on the complex symbol throughout $\mathcal R$. The same proof works for an infinite hopping sum if it is holomorphic on a neighbourhood of the required complex momenta and the increment from zero has the stated uniform bound there. Decay on the real lattice that fails to give this continuation leaves an opening. Conversely a finite-range symbol with growing range or $V$ can make $C$ itself large. For example with at most $M_0$ modes in total, (2) requires $(6C)^{M_0}\ge(3C/\varepsilon)^\omega$.

## 9 · Could the extra modes be invisible?

### A limitation on any one fixed local input

Take a unit cell vector $u$ independent of momentum. At each of three momenta $p,p\pm h n$ with $|n|=1$, suppose at least $1-\xi$ of its squared projection lies in the target spectral window of half-width $\varepsilon$. Here $0\le\xi<1$. For a generator put $A=H$ and $f=E$. For a walk put $A=(W-I)/\tau$ and $f=(e^{-i\tau E}-1)/\tau$. Define $L_f$ to bound the two absolute first increments of $f$ from the centre divided by $h$. Then

$$
 \left| f(p+hn)+f(p-hn)-2f(p)\right|
 \le \rho V h^2+4\varepsilon+4\sqrt{2\xi}(V+L_f)h . \tag{6}
$$

Indeed normalize the projected vector at each setting $q$ to $x_q$. It is within $\sqrt{2\xi}$ of $u$ and has residual at most $\varepsilon$ under $A(q)-f(q)I$ and its adjoint, by normality and the phase chord bound. The matrix element of $A(q)-A(p)-(f(q)-f(p))I$ between $x_q$ on the left and $x_p$ on the right has magnitude at most $2\varepsilon$. Replacing both by $u$ costs at most $2\sqrt{2\xi}(V+L_f)h$. Add the estimates for the two neighbours and use $`\|\partial_n^2 A\|\le\rho V`$.

This is another nonselective cost. For a curved band, a fixed single-cell preparation cannot concentrate arbitrarily well on that band at all three momenta if $V$ is bounded and the physical range and resolution shrink. For a walk take also $\tau\to0$ to read the energy curvature directly. The statement does not restrict a separately engineered momentum-dependent preparation. Nor does (6) say which other frequencies carry the missing weight.

### A measurable background for the two chains

For the construction of section 5 the other frequencies can be located. Take $p=(0,r,0)$ with $r>0$ and the fixed input $u$ equally and positively superposing the two starts. The chains have identical arguments $(e+r,e-r)$. On their symmetric sector the generator is

$$
 H_+=|0\rangle\langle0|-r X_m .
$$

Here $|0\rangle$ is the first site within that sector. Its return resolvent at $z>r$ off the eigenvalues is

$$
 \langle0|(zI-H_+)^{-1}|0\rangle
 =\frac{1}{s_m(z+r,z-r)-1}.
$$

The highest eigenvalue tends to $`e_*=\sqrt{1+r^2}>r`$ by (4). Its weight is the residue at the corresponding simple pole. Formula (3) and its first derivative converge uniformly in a small interval about $`e_*`$, since differentiating $q^m$ costs at most a constant times $`m q_*^{m-1}`$ there. The denominator thus tends with its derivative to $\sqrt{z^2-r^2}-1$. The limiting weight in the isolated peak is $`1/e_*`$. The other eigenvalues are in $[-r,r]$ by the positive rank-one perturbation and interlacing. None is dark to this input in the symmetric sector for finite $m$, since the nonzero tridiagonal links propagate a zero first component to every component.

At $r=1$ the background carries about $`29.29\%`$ of the norm. It cannot all approach the cone boundary. For $m\ge2$ the total second moment is $`\|H_+|0\rangle\|^2=1+r^2/2`$. Subtract the high line, whose second moment tends to $`e_*`$. Therefore at least

$$
 1-\frac1{\sqrt2}-\frac{3/2-\sqrt2}{0.8^2}>0.158
$$

of the input weight in the limit inferior lies at $|\lambda|\le0.8$. The same estimate survives the hopping replacement $r\mapsto\sin(a r)/a$ as $a\to0$. The positive wave version carries those components to frequencies $\sqrt{\lambda^2+\eta^2}<0.81$ for small $\eta$. These are squared mode projections, equivalently the weights in the displacement return for initial displacement $u$ and zero velocity. They are not a universal cross section.

This explains an important difference from [Matter](Matter.md). At the tested momentum the product's all-motion lower energy bound is $e_0(p)=1$. The positive wave realization contains visible frequencies **below** that bound. Finite interaction range, positive conserved wave energy and even an accurately placed isolated line do not enforce the moving-observer spectral assumption. The weight estimate concerns this realization. It is not claimed for every approximation.

## 10 · Interpretation and checks

The argument singles out a specific additional premise that can separate R223's two candidate shells. Within a stable lattice approximation with the bounds of section 3, does a fixed low-frequency window contain uniformly finitely many modes in the relevant sector? If yes, the product is excluded even locally. If no, the two-chain example supplies an explicit escape, with a separated top line and logarithmic growth in the number of internal modes. The extra modes at zero momentum in the basic construction accumulate at energy zero. A detector with selection rules or only one access port might miss many of them. This calculation counts spectral multiplicities, not distinct spectral lines or guaranteed visible residues.

The obstruction is conditional on a linear cell description in the measured momentum chart, a stability condition, and the stated uniform bounds. A nonlinear readout of momentum can change it. The construction fits the **dispersion relation**. It does not supply the interaction channels, comparison symmetries or equilibrium measurements in R223. Nor does it show that a material implementing those reactions realizes either model.

[The checks](lattice.py) test the continuation, the two Schur complements, the isolated eigenvalue estimate, the lattice replacements, the strictly unitary shifts and the visible background. At $p=(1,0,1)$ the absolute error of the continuous pencil drops from about $9.88\times10^{-4}$ at eight sites per chain to $7.98\times10^{-11}$ at 32. These are errors at one momentum. At the central arc with $b=1/2$, $V=3$ and $\rho=1/8$, the concrete bound (2) evaluated with a safe $C$ guarantees only one mode even at error $10^{-9}$. The proof of the growth rate is stronger than its practical numerical constants. The continued-fraction, Schur-complement, variational and symmetric-product arguments above are elementary tools. No priority claim is made for those techniques. The numerical results are model tests, without observational data.

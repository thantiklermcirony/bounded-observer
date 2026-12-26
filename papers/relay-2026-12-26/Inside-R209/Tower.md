# A scale can hide in internal symmetries

**Daniel John Murray · The Bounded Observer · R209 · 26 December 2026 · Research draft**

[Guide](README.md) · [Internal channels](Channels.md) · [Comparing whole rooms](Profile.md)

A gapless theory may have the whole future cone as its momentum support. Suppose some internal transformation still has no effect below a positive mass. Can a change of laboratory rescale every length while relabelling these transformations?

**Yes, even with compact local phase space, exact spacelike commutation and additivity under open covers.** The example below uses infinitely many copies of a generalized free field. Its short-distance behavior is unusual and essential to this construction.

**There is a physical way to exclude this possibility.** It suffices that one fixed range of internal symmetry thresholds remain detectable in shrinking rooms at an energy cost proportional to inverse room size. This test needs no Lie group assumption and allows arbitrarily many internal symmetries. A sufficient condition uses two-point spectral growth and a bound on a normalized fourth moment.

## 1 · What is being tested

Use a separable vacuum representation with strongly continuous translations $T(x)$, future spectrum, invariant vacuum $\Omega$ and a covariant isotone net of bounded-room algebras $\mathcal A(O)$. Local vacuum vectors have dense span. Assume inner continuity, so rooms compactly contained in $O$ generate its algebra. Work in the Lorentz coordinates recovered in R208. Fix a time generator $H$ and write $E_L=\mathbf 1_{[0,L]}(H)$, $M=\sqrt{H^2-|\mathbf P|^2}$. Require the Haag–Swieca compactness used in R204 *Lift* §5. For every bounded $O$ and finite $L$ the following set is norm precompact,

```math
 \mathcal C(O,L)=\{E_L A\Omega:A\in\mathcal A(O),\ \|A\|\le1\}.
```

Let $K$ be the full group of unitaries fixing the vacuum, commuting with translations and preserving every room algebra as a set. It is compact in the strong topology by that same argument. For $s>0$ put

```math
 K_s=\{k\in K:k|_{\mathbf 1_{[0,s)}(M)\mathcal H}=I\},\qquad
 Q_s=\text{orthogonal projection onto }\mathrm{Fix}(K_s).
```

The $K_s$ decrease and are closed normal subgroups. The $Q_s$ increase, commute with translations and tend strongly to $I$, since they include the mass subspaces below $s$. If $K_a$ is nontrivial, $Q_a\ne I$ and for some finite $b>a$ the projection

$$
 B_{a,b}=Q_b-Q_a
$$

is nonzero. It selects vectors fixed by $K_b$ orthogonal to the vectors fixed by $K_a$. Its mass is at least $a$. **It need not be bounded above by $b$.** The interval labels when transformations lose the ability to act, rather than directly cutting off the masses of the vectors studied.

Assume the connected Lorentz group is implemented, or the dense implemented subgroup from the saturated frame comparison in R208. In the latter case R204 *Lift* §5 supplies all missing individual Lorentz maps. Briefly, for implementing matrices approaching a Lorentz matrix, the energy after their unitaries or inverses is bounded as a quadratic form by $cH$ with common $c$. The spectral generators here commute. Thus the high-energy tails of transformed local vacuum vectors are uniformly small, and their energy projections are precompact inside a common room. Extract strong limits on a countable dense set for unitaries and adjoints. The limits are inverse, and inner continuity transports the net by inclusions in both directions. No choice of continuous lifts is needed.

Consequently even one implemented frame change $x\mapsto\lambda Lx$ with $L$ a proper connected Lorentz map and $\lambda\ne1$ supplies an implemented pure dilation, by composing with an implementation of $L^{-1}$. Use the inverse if necessary so $\lambda>1$. Its unitary $D$ obeys

```math
 D T(x)D^*=T(\lambda x),\qquad
 D\mathcal A(O)D^*=\mathcal A(\lambda O),\qquad
 D K_s D^*=K_{s/\lambda},\qquad D Q_sD^*=Q_{s/\lambda}.
```

Indeed $`DMD^*=\lambda M`$, so $D$ carries states below mass $s$ to states below $s/\lambda$. Conjugation preserves the full internal group. A proper subgroup chosen by hand would require a separate normalization hypothesis.

## 2 · A test without a finite-dimensional group

Write $`O=\{(t,x):|t|+|x|<R\}`$ for a fixed double cone and $rO$ for its contraction by $r>0$. If there exist $`0<a<b<\infty`$, $O$ and finite $E$ with

```math
 \limsup_{r\downarrow0}
 \sup_{\substack{A\in\mathcal A(rO)\\\|A\|\le1}}
 \|B_{a,b} E_{E/r}A\Omega\|>0,
```

then **every implemented frame similitude has scale one**.

Suppose $D$ exists. For each small $r$ choose $n$ with $1\le\lambda^n r<\lambda$. Applying $D^n$ maps the tested vectors before the $B$ projection into $\mathcal C(\lambda O,E)$. It changes the projection to

$$
 Q_{b/\lambda^n}-Q_{a/\lambda^n}\ \longrightarrow\ 0
$$

strongly, since both decreasing sequences tend to the projection onto $\bigcap_{s>0}\mathrm{Fix}(K_s)$. Uniformly bounded operators converging strongly to zero converge uniformly on precompact sets by finite nets. Hence the displayed supremum must tend to zero along **all** shrinking scales. This proves the claim.

**One symmetry type also suffices.** On the full space carrying copies of one irreducible representation of $K$, each $Q_s$ acts as zero or identity by normality. Thus any nonempty band contains at least one such type with positive lower mass edge, by compact group decomposition. The converse may fail because a type can have positive mass even when every $K_s$ acts trivially on it. For any single type with positive lower mass edge, replace $B_{a,b}$ in the test by its isotypic projection. Conjugation by a dilation permutes the types. Its powers send this projection to types with strictly decreasing positive lower mass edges, hence mutually orthogonal projections tending strongly to zero. The same uniform argument applies.

Even without the test, one positive type limits the ambiguity to **discrete** scales. Distinct dilation factors send the type to orthogonal types by their distinct lower edges. Separability rules out uncountably many. The implemented pure scales form a closed subgroup, by the implementation compactness proof of §1 on any compact subinterval of positive scales. For a convergent sequence there the transformed rooms stay bounded and both energy rescalings are uniformly bounded. Taking logarithms, a countable closed subgroup of the line is either zero or generated by one nonzero step. Otherwise arbitrarily small positive steps give density and closure would give the whole line.

The conclusion fixes relative scales under the comparisons. Selecting a numerical unit and physically realizing the tested projections remain additional tasks.

## 3 · A sufficient field criterion

Suppose a real local field $\phi$ has a nonzero tempered positive two-point measure $\mu$ on the future cone. Use a real smooth test function $f$ supported in $O$ with nonzero integral and $f_r(x)=r^{-d}f(x/r)$. Suppose $X_r=\phi(f_r)$ is self-adjoint with bounded spectral functions in $\mathcal A(rO)$, $X_r\Omega$ belongs to one fixed tested band, and for small $r$

```math
 \|X_r^2\Omega\|\le C\|X_r\Omega\|^2,\qquad
 \|X_r\Omega\|^2=\int|\widehat f(rp)|^2d\mu(p).
```

Use the same spectral formula with restrictions for spectral projections. The fourth-moment bound is extra information about the field. Gaussian vacuum variables have $C=\sqrt3$.

Here is why no uniform scaling law for the two-point function is needed. Choose $c>0$ with $|\widehat f|\ge c_0>0$ on the ball of radius $c$. Put $`N_j=\mu(\{|p|\le c2^j\})`$ using an auxiliary Euclidean norm in the recovered coordinates. Temperedness gives $N_j=O(2^{mj})$ for some $m$. For $\sigma>m$ there are arbitrarily large indices $n$ such that $N_{n+j}\le2^{\sigma j}N_n$ for all $j\ge0$. Take maxima of $2^{-\sigma n}N_n$ over successive tails.

At $r=2^{-n}$ the squared norm is at least $c_0^2 N_n$. The portion with $|p|>c2^J/r$ is bounded by

$$
 N_n\sum_{j\ge J}2^{\sigma(j+1)}
 \sup_{|u|\ge c2^j}|\widehat f(u)|^2 .
$$

Rapid decay makes the sum arbitrarily small for fixed large $J$. Thus a fixed fraction of the normalized vector survives the energy cutoff $E/r$ with $E=c2^J$. For small fixed $\eta>0$, the local contraction $`\sin(\eta X_r/\|X_r\Omega\|)`$ applied to vacuum differs from $`\eta X_r\Omega/\|X_r\Omega\|`$ by at most $C\eta^2$ by spectral calculus. This proves the positive limsup test. A nonzero response at each separate radius, with no quantitative control, would be insufficient.

## 4 · A simple tower and its defect

Use independent real free scalar fields of masses $2^j$ for all $j\in\mathbb Z$. In a bounded room $O$ allow the ordinary local algebra of copy $j$ only if $O$ contains a compactly embedded double cone of invariant radius greater than $2^{-j}$. The radius is half the proper time between the tips. Otherwise use only scalars in that factor.

This is isotone, inner continuous, local and Lorentz covariant. Every copy appears in sufficiently large rooms. At fixed room and finite energy only finitely many copies can contribute nonvacuum states, so free-field compactness gives compactness of the product after taking vacuum matrix elements on the other factors. For the same proof as §§5.2–5.4, omit the extra momentum $q$ and the exponential weight. In a fixed room the ordinary massive Cauchy data have bounded $H^{-1/2}$ norms and compact support for unit one-particle norm, giving bounded Fourier evaluations on each finite energy ball. Dilation by two sends copy $j$ to $j-1$, including the room criterion. Each field parity belongs to $K_{2^j}$ and acts nontrivially at higher mass. The full spectrum has no mass gap.

The price is evident. Cover a large room by small rooms that cannot see a selected copy. Their algebras cannot generate that copy. The next construction removes this defect.

## 5 · A tower additive under open covers

Here is a more singular example in four spacetime dimensions. The spectral weight grows faster than any power of the mass. We construct the local algebras using compactly supported tests and verify compactness on their **whole operator unit balls**.

### 5.1 · One copy

Take the one-particle space of even-in-$`q`$ functions in $`L^2(\mathbb R^3_p\times\mathbb R_q,dp\,dq)`$ and form the symmetric Fock space. Write

$$
 k=(p,q),\qquad \omega(k)=\sqrt{1+|k|^2},\qquad
 h_f(k)=\frac{e^{\sqrt{|q|}}}{\sqrt{2\omega(k)}}\widehat f(\omega(k),p).
$$

Here $q$ resolves a continuum of four-dimensional masses $\sqrt{1+q^2}$. It is not an extra physical translation label. Translations multiply by $e^{i(\omega t-p\cdot x)}$ before second quantization. Use real compactly supported smooth spacetime tests with $|\widehat f(u)|\le C_f e^{-c_f |u|^{2/3}}$ for real $u$ and positive constants. Define $\mathcal F(O)$ as the von Neumann algebra of the Weyl operators $\exp(i\Phi(h_f))$ for $`\mathrm{supp}\,f\subset O`$, with $`\Phi(h)=a^*(h)+a(h)`$.

These tests give additivity. For example convolve normalized one-dimensional interval densities of half-widths $n^{-3/2}$ for $n=1,2,\ldots$. The sum of the widths is finite. The Fourier product has at least $\lfloor(|u|/2)^{2/3}\rfloor$ factors of magnitude at most $1/2$ for large $|u|$, by the sinc formula. Its compactly supported probability measure therefore has a smooth density of the required decay. Take tensor products and rescale. Convolving indicators of bounded neighborhoods with such bumps gives cutoffs equal to one on smaller compact sets. Products preserve the decay with smaller constants by convolution and subadditivity of $|u|^{2/3}$. On any finite cover of a compact support, choose cutoffs $\chi_i$ inside the cover members with their unit regions covering that support. Decompose $f$ into $`f\chi_i\prod_{j<i}(1-\chi_j)`$. The Weyl relations give the claimed generation. Inner continuity follows as well.

The test class is preserved by Lorentz transformations. Each $q$ contributes the ordinary invariant positive-frequency scalar measure $dp/(2\omega)$ times a positive weight, so the net is Lorentz covariant. The symplectic pairing vanishes for spacelike separated tests by the scalar Klein–Gordon commutator at each mass, integrated with these weights. The fast test decay makes the integrals finite.

For any nonzero test the vector $h_f$ is nonzero almost everywhere. The Fourier transform is real analytic on real momentum space, and $(p,q)\mapsto(\omega,p)$ has full rank away from $q=0$. The even restriction removes the double counting. All translates of $h_f$ span densely over the complex numbers by Fourier uniqueness. Small translates suffice by positive-energy continuation along a basis of timelike directions, as in R208 *Cone* §4. Thus every nonempty room is vacuum cyclic by the Fock exponential-vector formula. Indeed orthogonality to the coherent vectors for a real linear subspace kills all its symmetric products by differentiation and polarization. Globally even the real span of translates is dense, since a purely imaginary Fourier transform of a measure supported strictly in the future would require reflected support in the past. This gives irreducibility by the Fock Weyl representation.

### 5.2 · Why low energies see very little of a small room

Let $S_r$ be the closed **real** span of these $h_f$ in the double cone $`|t|+|x|<r`$. Let $P_L$ now denote the **one-particle** projection onto $\omega\le L$. For each fixed $E>0$ there are constants $C,c>0$ such that for $`0<r\le1`$

```math
 \|P_{E/r}|_{S_r}\|_{\mathrm{HS},\mathbb R}^2
 \le C r^{-2} e^{-c/\sqrt r}.
```

The Hilbert–Schmidt norm uses real Hilbert spaces. We give the details since a bound on single normalized wave packets alone would miss infinitely many weak modes.

Separate the unweighted test data as
$$
 \widehat f(\omega,p)=\widehat a(k)+i\omega\widehat b(k)
$$
by integrating the spatial Fourier transform of $f(t,\cdot)$ against $\cos(t\omega)$ and $\sin(t\omega)/\omega$ respectively. The inverse spatial transforms $a,b$ are real and supported in the four-dimensional spatial ball of radius $r$. This is finite propagation for the auxiliary Klein–Gordon equation in four spatial dimensions, acting on $f(t,x)\delta(y)$ for time $t$, where $y$ is conjugate to $q$. It can also be obtained by smooth approximation of the delta distribution. The data are smooth by Fourier decay at both signs of $\omega$. Reality cancels the integrated cross term, giving

```math
 2\|h_f\|^2=\int e^{2\sqrt{|q|}}
 \left(\frac{|\widehat a|^2}{\omega}+\omega|\widehat b|^2\right)dk .
```

We need an elementary concentration bound. Write $\langle v\rangle=(1+|v|^2)^{1/2}$. For a distribution $u$ supported in $[-1,1]$ of finite $H^{-1/2}$ norm and fixed $L>0$,

```math
 \int_{\mathbb R}\frac{|\widehat u(q)|^2}{\langle q\rangle}\,dq
 \le C_L\int_{|q|\ge L}\frac{|\widehat u(q)|^2}{\langle q\rangle}\,dq .
```

Indeed the restriction to $[-L,L]$ is compact on the supported unit ball. Pair with a smooth cutoff equal to one near the support times a plane wave or its frequency derivative. Their $H^{1/2}$ norms are uniformly bounded there, so the transforms are uniformly bounded and equicontinuous. If the inequality failed, a sequence of unit vectors with vanishing tails would have a subsequence converging in the full weighted norm. Its limit would have both compact support and compact Fourier support, impossible by analytic uniqueness.

Put $\widehat a_r(k')=\widehat a(k'/r)$ and likewise for $b$. The corresponding data are supported in the unit ball. Define

```math
 \|u\|_-^2=\int\frac{|\widehat u(p',q')|^2}{\langle p'\rangle\langle q'\rangle}\,dp'\,dq'.
```

Apply the concentration bound in $q'$ at each $p'$, choosing $L>E$. On $|q'|\ge L$ the squared exponential weight is at least $e^{2\sqrt{L/r}}$, while $\omega(k'/r)^{-1}\ge r/(\langle p'\rangle\langle q'\rangle)$ and the volume factor is $r^{-4}$. Therefore

```math
 \|a_r\|_-+\|b_r\|_-\le C_L r^{3/2}e^{-\sqrt{L/r}}\|h_f\|.
```

On $|k'|\le E$, evaluation of the Fourier transform of either supported datum costs a bounded multiple of this norm, by pairing with a cutoff plane wave in the dual norm. Thus for $\omega(k)\le E/r$,

```math
 |h_f(k)|\le C_{E,L} r\exp\!\left(-\frac{\sqrt L-\sqrt E}{\sqrt r}\right)\|h_f\|.
```

Apply this evaluation estimate to any finite real orthonormal system from the test span. The sum of squared values at a point is bounded by twice the squared functional bound, accounting for the real and imaginary parts. Integrate over a volume $O_E(r^{-4})$ and pass to the closure to prove the Hilbert–Schmidt estimate. For any fixed larger room and finite energy the same rescaling gives finiteness, with constants allowed to depend on that room.

### 5.3 · From one-particle estimates to arbitrary bounded operations

The following argument also works with spectator factors. For a real localization subspace $S$, let $A$ be a contraction in the associated Weyl algebra, possibly tensored and entangled with arbitrary spectator operations. Let $\Pi_S$ denote real orthogonal projection. A field $\Phi(v)$ with $v\perp_{\mathbb R} iS$ commutes strongly with $A$, by the Weyl relations. Split $u,iu$ into their real projections on $iS$ and its orthogonal complement. Since $a(u)=(\Phi(u)+i\Phi(iu))/2$ kills the vacuum, taking matrix elements of its commutator with $A$ gives

```math
 |\langle a^*(u)\psi,A\Omega\rangle|
 \le C\sqrt{N+1}\,\|\psi\|\,
 \big(\|\Pi_{iS}u\|+\|\Pi_{iS}(iu)\|\big)
```

for vectors $\psi$ with $N-1$ particles in the selected factor. Indeed only the projected fields contribute. Acting on $\psi$ or on $\Omega$ each field costs at most $2\sqrt{N+1}$ times the one-particle norm. This is a weak matrix-element calculation, requiring no domain assumption on $A\Omega$ for those projected fields.

Let $P$ be a complex one-particle energy projection and $F\le P$ a finite-rank complex projection, possibly zero. In the $N$-particle component with all particles in $P$, the squared norm of the part having at least one particle outside $F$ is bounded by

```math
 C'(N+1)\,\|(P-F)|_S\|_{\mathrm{HS},\mathbb R}^2 .
```

To see this, bound that probability by the expected number outside $F$ in the projected vector. Sum the squared annihilation norms over a complex orthonormal basis $u_j$ of $(P-F)\mathcal H_1$. Test the remaining $N-1$ particles in $P$ with arbitrary spectator states. Then $`a^*(u_j)\psi`$ already lies in the projected space, so the preceding bound applies. The two sums over $u_j,iu_j$ give the real Hilbert–Schmidt norm by taking adjoints and using complex linearity of $P-F$. This avoids commuting a general annihilator through a total-energy projection.

### 5.4 · Assemble and test the tower

Take countably many independent copies on the vacuum tensor product with

$$
 T_j(x)=T_0(2^j x),\qquad \mathcal A_j(O)=\mathcal F(2^j O),\qquad j\in\mathbb Z.
$$

The total translations are strongly continuous by density of finite tensor vectors. The vacuum is unique by positivity and the strictly positive energy of each occupied factor. Lorentz covariance, spacelike commutation, cyclicity in each nonempty room, inner continuity and cover additivity pass to the generated tensor net. Copy $j$ has masses from $2^j$ upwards. The joint support is the closed future cone. The unitary shifting factor $j$ to $j-1$ implements dilation by two. Each independent number parity preserves every local algebra. It fixes all states of mass below $2^j$ since future momenta add with invariant mass at least the sum of the individual masses. It acts nontrivially on the one-particle continuum of that copy. Hence $K_s$ is nontrivial at every finite $s$, even for the **full** internal group. The closed product of all these signs is a compact non-Lie subgroup.

For compactness enclose the room in a double cone of radius $R$ at the origin and fix total energy at most $L$. Only copies with $2^j\le L$ can be occupied. In such a copy there are at most $N_j=\lfloor L2^{-j}\rfloor$ particles and each has base energy at most $L2^{-j}$. These constraints commute with the total-energy projection. In §5.2 use $r=2^j R$ and $E=LR$. Section 5.3 with $F=0$ bounds the squared norm with that copy occupied after total-energy projection, uniformly over all local contractions, by

$$
 C(N_j+1)^2 r^{-2}e^{-c/\sqrt r}
$$

for $r\le1$. This is summable as $j\to-\infty$. A union bound for commuting number projections lets us erase all but finitely many factors to any prescribed error. On those remaining factors, approximate each one-particle energy space by increasing finite-rank subspaces. The Hilbert–Schmidt tails in §5.3 go to zero and there are finitely many particle counts. Apply these approximations **before** the total-energy projection, after restricting each retained particle to its individual cutoff. The resulting vectors before the final projection range in a bounded finite-dimensional set. Their projected images are precompact. This proves Haag–Swieca compactness on every room as claimed.

## 6 · Physical scope

Compactness prevents infinitely many distinguishable excitations at fixed energy, fixed preparation norm and fixed room size. The soft copies in §5 become extraordinarily difficult to excite in a bounded room. Every nonempty room is still cyclic. Density of local vacuum vectors says nothing about the operator norm needed to approximate a particular state. Thus even **cover additivity and cyclicity together** leave room for a discrete dilation that relabels thresholds.

The construction uses a continuum mass weight growing as an exponential of a fractional power. Its generating point field lacks a tempered two-point measure. No claim of a time-slice axiom, Haag duality, stress tensor or construction from a finite set of ordinary Lagrangian fields is made. The example addresses the stated net assumptions. The test in §2 excludes this mechanism if a fixed band remains detectable. It does not assert that every theory without dilation passes the test.

Relevant precedents include [Jaffe on localization beyond polynomial growth](https://doi.org/10.1103/PhysRev.158.1454), [Buchholz on phase space and scaling limits](https://arxiv.org/abs/hep-th/9505130), [D’Antoni, Morsella and Verch on preservation of charges](https://arxiv.org/pdf/math-ph/0307048#page=3) and [D’Antoni and Morsella on models with disappearing sectors](https://arxiv.org/pdf/math-ph/0511072#page=16). The last paper reviews a construction of Lutz using a region-dependent order of differentiation. The test space in §5 is the same for every region. [Doplicher and Piacitelli](https://arxiv.org/abs/hep-th/0204230) construct models realizing compact metrizable gauge groups. Here $K$ refers directly to the vacuum translation-preserving symmetries of the measured net. No identification with a superselection gauge group is assumed.

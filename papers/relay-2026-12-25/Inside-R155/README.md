# Can the ability to shed a pair select a common geometry?

**Daniel John Murray · The Bounded Observer · R155 · 25 December 2026 · Research draft**

[Try two failures](index.html) · [The 19-setting test](Finite.md) · [Detectors](Local.md) · [Transition rates](Rate.md) · [Astronomical check](Sky.md) · [Lean](Triples.lean) · [Reproduce](Checks.md)

Give a fast particle three shares of momentum. Could it keep one and spend the other two creating a particle and a hole in another system? A persistent energy surplus would let it do so in the kinematic model below. Require that the surplus disappear at high momentum. Make the comparisons in a network in which every system leads back to every other.

**The consequence is a common quadratic geometry and a relativistic energy law for every band, up to offsets and masses.** No spatial distance or preferred angle enters as an input. The price is a finite matrix law valid over the whole range, access to the specified channels and a strong condition on their energies. Bounded observation by itself supplies none of those guarantees.

There is a way to check the result at **19 finite settings per system** in three dimensions. Even complete spectra at 18 of those settings can be fooled. [The finite test](Finite.md) gives the proof and a counterexample.

## 1. Precise equivalence

Use additive energy and momentum in a finite-dimensional real momentum space of dimension $d\ge1$. A finite nonempty directed graph specifies comparisons. Every vertex has an incoming edge and there is a directed path between any two vertices. A single vertex with a loop works. Each system has a finite Hermitian generator

$$
H_i(p)=B_i+A_i(p)
$$

with real-linear $A_i$. Assume $A_i(p)$ nonscalar whenever $p\ne0$. This excludes directions to which the internal spectrum is completely blind. Eigenvalues $\lambda_1\le\cdots\le\lambda_N$ count multiplicities and are ordered anew at each momentum. Suppress the system index when possible. Assume a fixed $`0<k<N`$ with $\lambda_k(p)\le0\le\lambda_{k+1}(p)$ everywhere. Define

$$
U(p)=\lambda_N(p),\qquad L(p)=\lambda_{k+1}(p),\qquad V(p)=-\lambda_k(-p).
$$

With lower bands filled these are a highest particle energy, lowest particle energy and lowest hole energy. Removing a state of momentum $-p$ gives the hole momentum $p$. More generally the theorem uses these three signed spectral readings. Identifying them with physical channels requires a model of the medium. A bosonic field need not have a literal filled sea. The tag $U$ follows the highest ordered energy even when its eigenvector changes.

Choose a basis and its pairwise sums. Test both signs of each of these vectors $n$. For an edge $i\to j$ define

$$
D_{ij}(p)=U_i(3p)-U_i(p)-L_j(p)-V_j(p).
$$

**A.** For each prescribed edge and oriented ray there exist $r_s\to+\infty$ and $\epsilon_s\to0$ with $D_{ij}(r_s n)\le\epsilon_s$. Sequences can differ. The error is in absolute energy. Fixed relative accuracy cannot detect the second step of the proof.

**B.** All systems have $N=2k$ and the following representation. The linear drift $\ell$ and positive definite symmetric bilinear form $G$ are common. The energy offset $\mu_i$, momentum offset $z_i$, linear Hermitian matrices $C_i$ and Hermitian mass matrix $M_i$ can differ.

$$
\boxed{H_i(p)=(\ell(p)+\mu_i)I+C_i(p+z_i)+M_i}
$$

```math
\{C_i(p),C_i(q)\}=2G(p,q)I,\qquad \{M_i,C_i(p)\}=0,\qquad \mathrm{tr}\,C_i(p)=0 .
```

Braces denote $XY+YX$. Write $c(p)=\sqrt{G(p,p)}$. On the eigenspaces of $M_i^2$ the energies, with multiplicities pooled at zero mass, are

$$
\ell(p)+\mu_i\ \pm\sqrt{c(p+z_i)^2+m_{i,s}^2}.
$$

**C.** The finite moment comparisons of [Finite.md](Finite.md) hold, including agreement of the measured drifts and forms between systems.

**Theorem.** Under the common starting conditions A, B and C are equivalent. B prevents a positive surplus for *any* split of the emitted pair and *any* momentum transfer while the tag stays on the same ordered branch. A transition to a lighter branch is different. Numerical masses, dimensions, couplings and rates remain free.

## 2. Why this inequality?

If $D_{ij}(p)>0$, fix the hole at $p$. Give the carrier $p+t n$ and the new particle $p-t n$, keeping total momentum $3p$. Choose the sign of $n$ so the carrier's largest slope is positive. One sign works since $A_i(n)$ is nonscalar. The other energies are nonnegative. The outgoing energy starts below the incoming energy and eventually exceeds it. Continuity gives a finite positive $t$ with exact matching. The two outgoing particle momenta then differ.

A conserved label, a vanishing matrix element, an inaccessible tag or a short flight can hide the crossing. Absence of registered decay alone cannot give A. The [finite-time calculation](Rate.md) treats an explicit one-wave to one-pair conversion model. It illustrates the measurement issue for a related channel. It does not supply the interactions for this three-body theorem.

One route to the affine assumption in R101 starts from a translation invariant, strongly continuous unitary group on a continuum with finitely many components and a convolution kernel supported within $|t|K$ for fixed compact $K$. A smooth cutoff on the support gives first and second momentum derivative bounds of orders $|t|$ and $t^2$ on the unitary multiplier. The second momentum differences of its infinitesimal generator vanish. A local Taylor fit or a lattice with approximate propagation bounds need not qualify.

## 3. The leading term forces a common speed structure

Fix an oriented $n$. Let $a_1\le\cdots\le a_N$ be the eigenvalues of $A(n)$ and $a=a_N$. Put $`b=\|B\|_{\rm op}`$. Min–max gives $|\lambda_j(rn)-ra_j|\le b$ for $r>0$. For $V$ use the reversed ordering of $-A(n)$. Thus

$$
D_{ij}(rn)\ge r(2a_i^{\rm top}-a_{j,k_j+1}-a_{j,N_j-k_j+1})-2b_i-2b_j .
$$

A implies the coefficient of $r$ is nonpositive. Each of the last two slopes is at most the top slope at $j$, so $a_i^{\rm top}\le a_j^{\rm top}$. Follow a path back. All top slopes coincide. Every vertex has an incoming edge so both cheaper slopes equal the top at that vertex.

The top eigenspace therefore has dimension at least $\max(k,N-k)$. Reversing the ray gives the same bound for the bottom eigenspace. These spaces are disjoint. Hence $N=2k$ and there are exactly two slopes, each repeated $k$ times. Both slopes agree between systems.

Write $\tau=\mathrm{tr}/N$, $\ell(p)=\tau A(p)$ and $C(p)=A(p)-\ell(p)I$. The means agree on a basis. On tested vectors $C(n)^2=c(n)^2 I$, with $c(n)$ half the slope difference. Subtract the two axis squares from each sum square. This gives the scalar anticommutator for every pair of basis elements. Linearity gives it for every pair of momenta with

$$
G(p,q)=\tau(C(p)C(q)).
$$

The form is real, symmetric and common by the axis and sum data. Nonscalarity gives strict positivity away from zero.

## 4. The constant term rules out hidden splittings

Let $P_+,P_-$ project onto the two eigenspaces for a tested ray. In the top space let $\beta^-,\beta^+$ be the smallest and largest eigenvalues of $P_+BP_+$ restricted to that space. For $rc>b$ put

$$
\eta(r)=\frac{b^2}{2(rc-b)}.
$$

Every ordered upper eigenvalue at $rn$ is its top-block eigenvalue $ra+\beta$ plus an error in $[0,\eta(r)]$. The lower estimate is interlacing. For the upper estimate bound the off-diagonal quadratic form on $x\oplus y$ by $`\eta\|x\|^2+2(rc-b)\|y\|^2`$. The resulting lower block is at most $(ra-b)I$, at or below the original upper block. Min–max gives the bound. If $b=0$ it holds directly. Apply the estimate to $-H(-rn)$ to get $V(rn)=ra-\beta^++e$ with $0\le e\le\eta(r)$.

In $U_i(3rn)-U_i(rn)$ the intercept cancels. In $L_j(rn)+V_j(rn)$ the smallest and largest intercepts are subtracted. Consequently

$$
\beta_j^+-\beta_j^- -\eta_i(r)-2\eta_j(r)
\ \le\ D_{ij}(rn)\ \le\
\beta_j^+-\beta_j^-+\eta_i(3r).
$$

A forces zero spread at each destination. Reverse the direction for the lower space. Both diagonal compressions of $B$ are scalar. Put $\mu=\tau B$ and $b_0(p)=\tau(C(p)B)$. Direct block multiplication gives

```math
\{C(n),B-\mu I\}=2b_0(n)I .
```

Only the axes are needed here. Extend by linearity and choose the unique $z$ satisfying $G(p,z)=b_0(p)$ for every $p$. Then $M=B-\mu I-C(z)$ anticommutes with every $C(p)$. This proves the matrix assertion of B.

## 5. From individual energies back to the threshold

The matrix $M^2$ commutes with every $C(p)$. On a block with eigenvalue $m_s^2>0$, $M$ exchanges the two signs of $C(n)$ bijectively and $C(n)$ does the same for $M$. Thus the sum $C(p+z)+M$ is traceless there and squares to $(c(p+z)^2+m_s^2)I$. On the kernel of $M$ both signs still balance by subtracting the positive-mass contributions from the full trace. At $p=-z$ this last block is zero. This proves the spectral formula, including degeneracies.

Let $m$ be the smallest mass of the receiving system and $f(x)=\sqrt{m^2+c(x)^2}$. Then the free pair threshold at total momentum $K$ is

$$
F(K)=\min_p[L(p)+V(K-p)]
=\ell(K)+\min_p[f(p+z)+f(K-p-z)]
=\ell(K)+\sqrt{4m^2+c(K)^2}.
$$

Convexity gives the last equality at $p=K/2-z$. For $m>0$ the minimizer is unique. Both offsets cancel. Conversely Weyl's bound for every tagged ordered branch gives

$$
\lambda_{i,a}(P+K)-\lambda_{i,a}(P)\le\ell(K)+c(K)\le F_j(K).
$$

Taking $P=p$ and $K=2p$ proves A at all scales with zero slack.

Suppose one system has $\lambda_k(0)=\lambda_{k+1}(0)=0$. Then $z=0,\mu=0,m=0$ there. Its **lowest** particle and hole readings are both $W(p)=\ell(p)+c(p)$. Higher masses can coexist. The sign split implies $|\ell|\le c$. For the positive wave assumption of R154 additionally exclude zero-energy motion at nonzero momentum, so $`|\ell|<c`$ there.

For a massive target choose $p,q$ with $W(p)+W(q)=F(p+q)$. Write $K_h=(1+h)p+(1-h)q$. Subtracting the common drift and expanding gives

$$
[F(K_h)-\ell(K_h)]^2 -
[(1+h)c(p)+(1-h)c(q)]^2=4m^2 h^2 .
$$

Thus the R154 exchange leaves no positive surplus for $|h|\le1$, including its proposed range. The square-root formula holds separately for each constituent. R154's ambiguity in splitting a combined threshold has disappeared within this class, leaving the offsets. For an actual optical interpretation, the identification of a double touching with an accessible mode of light and the appropriate production channel require independent evidence.

## 6. What would break it?

* **Drop the return path.** A slow system feeding a faster one can pass every comparison in that direction. Use ordinary two-band massive matrices in one dimension at speeds one and two. A slow tag gains at most $|K|$ and the fast pair costs at least $2|K|$. A comparison back fails at large momentum.
* **Protect only the slowest accessible particles.** A local field can have a faster signal front than the velocity range of its protected detectors. [Local.md](Local.md) constructs the obstruction and shows how measuring only sector minima risks circular reasoning.
* **Keep only leading slopes.** The [irreducible example](Finite.md) has one leading cone yet opens at finite momentum. Conversely, a bounded set of momenta with no opening cannot certify A by itself.
* **Hide a band or change the generator above the measured range.** The finite certificate then loses its premise. Neither finite data nor the formal identities guarantee completeness in nature.

Emission as a constraint on relative speeds is established physics. [Cohen and Glashow](https://arxiv.org/abs/1109.6562) used electron–positron emission to test fast neutrinos. [Schreck](https://arxiv.org/abs/1702.03171) studied radiation including spin-dependent effects. [Bros and Epstein](https://arxiv.org/abs/hep-th/0204118) derive relativistic dispersion in quantum field theory from microcausality and positivity in every Lorentz frame. Our narrower question asks how far a network of particular energy comparisons goes under finite affine dynamics. No priority claim is made.

The [sky comparison](Sky.md) checks the scale of a constant relative speed difference using published observations. It cannot verify the universal premises. A decisive next step would give an independent criterion for **which** bands a bounded device can prepare, exchange and detect. In particular, a successful record carried by one slow sector cannot certify the highest tag of every fast sector.

[Scope of the proofs](Checks.md) · [Exact examples](check.py) · [Transcript](check.txt)

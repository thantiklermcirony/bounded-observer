# Counting copies of a massive particle with bounded records

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026**

[Guide](README.md) · [Finite frame settings](Finite.md) · [Proven rank bound](Rank.md) · [Example](index.html)

Consider one free neutral scalar field, then two independent copies of that field at the same mass. Their sets of possible energies and momenta are identical. Even a perfect map of the allowed frequencies misses the extra copy. Conversely a coarse bin can give two independent signals from **one** field. Two different wave packets can have disjoint supports inside that very bin.

The way out is to use correlations **between** frames. Select the same normalized velocity profile for every record. Select one component of the intrinsic spin in the corresponding rest frames. Count independent responses only after these two selections.

## 1 · Claim and assumptions

Suppose the vacuum representation admits four continuous translations and the strongly continuous action of the connected Poincaré cover with a common vacuum. Use its future convention. A route from distinguishability of randomized preparations to this action is given in R204, subject to the local quantum assumptions, actual frame matches, geometric tests and compactness stated there. We use the resulting action here. Boundedness on its own does not supply that premise.

Take a bounded open mass interval $I$ with closure in $(0,\infty)$ and a spin $s=0,\tfrac12,1,\ldots$. Assume access to the ordered numbers

$$
 C_{ij}(x,g)=\langle A_i\Omega,T(x)V(g) A_j\Omega\rangle,
 \qquad g\in {\rm SL}(2,\mathbb C),
$$

for Hermitian contractions in one bounded room with cyclic vacuum. The scalar product is antilinear in the first slot. These numbers are two-point vacuum correlations with the second apparatus carried by the specified symmetry. Only sectors reached by these observations enter. In a vacuum observable theory a charged particle or half-integer spin sector may be absent. Nothing here produces such a sector by fiat.

**Multiplicity theorem.** There is a positive contraction obtained by integrating frame changes and translations whose range dimension, with closure understood, counts the entire spin-$`s`$ multiplicity in $I$ after removing velocity and spin component. If the band contains just one mass in this spin sector, this is exactly the number of irreducible copies at that mass. If several sharp masses occur, their copy numbers add. Continuous mass in the band gives infinite dimension. No spin cutoff is required.

For each finite $n$ the statement that this dimension is at least $n$ has a positive witness with finitely many local probes and finitely many frame settings, given sufficiently accurate access to $C$. [The approximation theorem](Finite.md) makes the settings independent of the unknown representation for a prescribed filter error. [The rank test](Rank.md) gives a robust implication for any reported table. There is no universal lower bound on the signal or promised number of trials independent of the world.

## 2 · The filtering formula

Let $G={\rm SL}(2,\mathbb C)$, $K={\rm SU}(2)$ and $H$ the future unit mass hyperboloid. Write a future timelike momentum as $p=m u$, where $u\in H$. Use the invariant measure $du=d^3\mathbf u/u^0$. Normalize Haar measure on $K$ to one. Choose the smooth positive boost $B_u$ taking rest to $u$, for example the positive square root of $u^0 I+\mathbf u\cdot\boldsymbol\sigma$ with Pauli matrices. Write $g u$ for the Lorentz action. Set

$$
 v=g^{-1}u,\qquad k(u,g)=B_u^{-1}gB_v\in K .
$$

For fixed $u$ use Haar measure $`dg=dv\,dk`$ in $g=B_u k B_v^{-1}$. Indeed the product measure is invariant under right translation by invariance of $dv$ and the resulting right multiplication of $k$ by a rotation depending on $v$. Left translation by $B_u$ preserves it since $G$ is unimodular.

Let $D^s$ be the unitary spin matrix of dimension $d_s=2s+1$. For two smooth compactly supported functions $a,b$ on $H$, two spin components $i,j$ and a bounded Borel mass weight $h$, define on the future timelike region

```math
 F(p,g)=h(m)\,a(u)\overline{b(v)}\,d_s\,\overline{D^s_{ij}(k(u,g))}.
```

Define $F$ to vanish elsewhere. With $E$ the joint momentum projection measure the operator is

```math
 Q_{s,ij}(a,b;h)=\int_G F(P,g)V(g)\,dg,\qquad F(P,g)=\int F(p,g)E(dp).
```

The integral is taken strongly on vectors. The support in $g$ is compact since $u,v$ range over compact sets and $K$ is compact. The integrand is bounded, with measurable dependence. **The order matters.** The spectral variable in the multiplier is the output momentum.

On a massive representation of spin $t$ the action of $V(g)$ on a wave function is $D^t(k(u,g))\psi(v)$ in these coordinates. See [Mund, Schroer and Yngvason, equations 18–19](https://arxiv.org/pdf/math-ph/0511042#page=14) for the standard Wigner formula. With the double cover we use $K$ and its spin matrices. The orthogonality relation

```math
 d_s\int_K\overline{D^s_{ij}(k)}D^t_{\alpha\beta}(k)\,dk
 =\mathbf1_{s=t}\delta_{i\alpha}\delta_{j\beta}
```

follows by averaging a matrix unit between the representations. The average intertwines, hence vanishes for inequivalent irreducibles and is scalar in equal ones, with scalar fixed by the trace. Consequently, on a spin-$`s`$ copy of mass $m$,

```math
 (Q\psi)(u)=h(m)\,a(u)e_i\int_H\overline{b(v)}\psi_j(v)\,dv .
```

Every other spin is annihilated. In particular $a=b=w$, $`\|w\|_2=1`$ and $i=j$ retain just one wave packet with one component. The same operation acts on **every copy**, independently of its unknown name or coupling.

## 3 · Why this exhausts the timelike sector

Here is a direct argument in case the whole representation has not been presented as a list of particles. The identities are the matrix-unit form of the induced representation construction. They need only spectral covariance and the given group action.

Work on the timelike subspace. Without mass weights, kernels $F$ of the form above multiply under

```math
 (F*L)(u,g)=\int_G F(u,z)L(z^{-1}u,z^{-1}g)\,dz .
```

This follows by moving a multiplier through $V(z)$ with spectral covariance. Use $z=B_u k B_y^{-1}$ and $g=B_u l B_v^{-1}$. The two rotation arguments are $k$ and $k^{-1}l$. Expand the latter matrix product and use orthogonality. The resulting identities, writing $Q^s_{ij}(a,b)$ for unit mass weight on this subspace, are

```math
 Q^s_{ij}(a,b)Q^t_{kl}(c,d)
 =\mathbf1_{s=t}\delta_{jk}\langle b,c\rangle Q^s_{il}(a,d),
 \qquad Q^s_{ij}(a,b)^*=Q^s_{ji}(b,a).
```

In the zero case the right side means the zero operator. The adjoint uses inversion of $g$ and exchange of $u,v$. All these operators commute with bounded functions of invariant mass.

The closed span of their ranges is the entire timelike subspace. Indeed the change of variables $(u,g)\leftrightarrow(u,v,k)$ is a homeomorphism. Continuous kernels with compact support are uniformly approximable on a common compact support by sums of the displayed separated kernels. Use compact cutoffs on $u,v$, approximation by smooth functions and the matrix coefficients on $K$. The latter span a conjugation-closed algebra by tensor decomposition and separate points by the defining representation. Uniform approximation with common compact support gives operator norm approximation by the integral bound. Such kernels include $\chi(u)\eta(g)$ for compactly supported cutoffs $\chi$ and continuous approximate identities $\eta$. Taking the group support to the identity, then the velocity cutoffs to one, gives the identity strongly.

Fix a unit $w$ and component $i_0$ for each spin. Set $`Y_s=\mathrm{ran}\,Q^s_{i_0 i_0}(w,w)`$. The maps

$$
 (a\otimes e_j)\otimes y\longmapsto Q^s_{j i_0}(a,w)y,\qquad y\in Y_s,
$$

are jointly isometric on the Hilbert direct sum over spins, by the product relations, with dense range by the preceding paragraph. Thus in this identification the full space of timelike states is

$$
 \bigoplus_s L^2(H,du)\otimes\mathbb C^{d_s}\otimes Y_s .
$$

Velocity multipliers act on the first coordinate, by left multiplication of the kernel. Left translation by $V(l)$ substitutes $(l^{-1}u,l^{-1}g)$ for $(u,g)$ in its kernel and multiplies the output column by $D^s(k(u,l))$, by the rotation cocycle. This is exactly the Wigner action on the first two coordinates. Invariant mass acts on $Y_s$ alone, by commutation with the matrix units. Thus translations act by the spectral calculus of $p=m u$. This also explains the count. At a single mass any operator commuting with this group action commutes with velocity multipliers and all the displayed matrix units, so only the copy space is left free. A single copy is irreducible.

## 4 · From an interval to a count

Choose $h$ smooth, zero outside $I$, strictly positive throughout $I$ and at most one. A smooth bump flat at both endpoints suffices. With $a=b=w$ and $i=j=i_0$, the resulting $Q$ is positive and contractive. Its range closure is one copy of the mass spectral subspace $Y_s(I)$. This conclusion does not require a spectral gap. An isolated mass can instead use a smooth plateau equal to one at that mass, with its transition entirely in a gap. In that case $Q$ is an orthogonal projection in the given representation.

The entries $G_{ij}=\langle A_i\Omega,Q A_j\Omega\rangle$ are the Gram matrix of $Q^{1/2}A_j\Omega$. The complex span of the room's Hermitian contraction vectors is dense by cyclicity and decomposition into real and imaginary parts. Their images therefore span densely in the range closure. If $\dim Y_s(I)\ge n$, some finite $n$ of those images are linearly independent. Conversely any such Gram matrix with rank $n$ forces the dimension bound.

With exact data every independent choice passes [the preconditioned rank test](Rank.md) for some matrix of row operations. Its inequalities are strict, so the same choice passes for sufficiently small positive error. A failed test gives no upper bound. Exact finite dimension over **all** choices has a further consequence. The restriction of the mass operator to a finite-dimensional $Y_s(I)$ is an ordinary Hermitian matrix, so there are only finitely many sharp masses in that band. No continuous component is possible there.

When the dimension is known to be finite and the chosen images span it, first restrict to a basis of projected images by choosing a maximal nonsingular principal Gram submatrix. Use these same independent columns throughout. Then obtain a second table with weight $m h(m)$, rescaling to a contraction if needed. The generalized eigenvalues of this table against $G$ are precisely all masses with their multiplicities. Indeed the tables are $`X^* M X`$ and $`X^*X`$ for the same invertible column map $X$ and the restricted mass operator $M$. For independent columns without spanning, they give the compression of $M$ to the detected subspace and can yield values between true masses. [The example](index.html) illustrates the distinction.

## 5 · Reading the filter with bounded apparatus

Extend $F$ by zero in the full four-dimensional momentum space. It is smooth with compact support for the choices in §4, since the mass support stays away from zero and the velocity and rotation supports are compact. In dual coordinates set

```math
 f(x,g)=(2\pi)^{-4}\int e^{-ip(x)}F(p,g)\,d^4p .
```

Integration by parts gives rapid decay in $x$ uniformly over a compact set of $g$, so $f$ is integrable. Fourier inversion and the spectral theorem give $`Q=\int f(x,g) T(x)V(g)\,dx\,dg`$. The [finite approximation](Finite.md) replaces this integral by an operator sum with a prescribed norm tolerance for **every** strongly continuous unitary representation. Thus the same coefficients and group elements work for all the probes, all spins and all energy scales on the assumed group. This is a mathematical existence and error result. No hardware is certified here.

For one setting write $A=A_i$ and $`B=T(x)V(g) A_j V(g)^*T(x)^*`$. Then $C=\omega(AB)$. To estimate $\mathrm{Re}(\bar z C)$ for $|z|=1$, choose a fair sign $r=\pm1$ and try the filter $(1+r z A)/2$. On success read $B$ by the binary effect $(1+B)/2$ with output $b=\pm1$. Use $2rb$ on success and zero on failure. Expanding the two signs gives exactly the claimed mean. With $z=1,i$ these are the two parts of $C$. If the other instrument acts first, use the conjugate correlation and corresponding phase. This needs controllable order or another way of reading these matrix elements, particularly when the spacetime regions overlap. The comparison symmetry must act on the apparatus coherently, without unknown rotations of the internal labels. Merely estimating a change of coordinate axes is insufficient.

For a finite sum $\sum c_l U_l$ write $W=\sum |c_l|>0$. Sample one term with probability $|c_l|/W$ and absorb its coefficient phase in the filter. Multiply the result by $W$. For either part the output lies in $[-2W,2W]$. With $N$ independent fresh trials per part and entry, a simultaneous complex error allowance for $n^2$ entries at failure probability $\alpha$ is

$$
 4W\sqrt{\log(4n^2/\alpha)/N}.
$$

Indeed the two-sided Hoeffding bound per real part at error $t$ is $2\exp(-Nt^2/(8W^2))$. Take a union bound and multiply $t$ by $\sqrt2$ to cover complex error. Add the operator approximation error and any certified systematic reading bias. This formula uses ideal random choices and resets. It gives no useful universal trial count for arbitrarily weak couplings.

## 6 · What this decides

* A positive lower bound in an isolated massive spin sector counts independent copies after wave packet and polarization freedom have been removed. It need not identify names, charges or different fundamental species.
* Without mass isolation, the same argument counts independent directions **in the band**. A continuum, an unresolved multiplet and coincident masses have to be distinguished by additional evidence. See [the explicit ambiguity](Resolution.md).
* With the exact action, changing the boost section gives another valid choice of polarization convention and packet subspace with the same rank. A finite probe menu can couple to the new choice differently.
* The argument does not cover a massless little group, gravity without global translations, or an arbitrary charged representation. In particular the calculation does not select a preferred mass spectrum for nature.

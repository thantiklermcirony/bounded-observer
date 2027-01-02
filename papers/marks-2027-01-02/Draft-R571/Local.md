# What a fixed site count can tell the scalar stack

**R571 · Conditional finite theorem with an exact computer-assisted sign check**  
[Transfer](../../relay-2027-01-02/Draft-R566/Fock.md) · [Starting ambiguity](../../relay-2027-01-02/Draft-R570/Clock.md) · [Spin source](../../relay-2027-01-02/Draft-R560/reference/spin_holds_it.py) · [Independent check](local.py) · [Output](local.txt)

The five labelled spin tables carry a choice of orientation. Either choice gives **identical open weights and ordinary ring traces**, even when the doors vary from layer to layer. A single fixed site occupation at the midpoint of two equal layers can distinguish them. It preserves total particle number. A witness works for every color size $q\ge2$ and every $b>0$, including the original range $[1/2,3/4]$.

Both choices have the original Gaussian form, local five-door couplings, positive transfer and identical boundary ray. They are related by a particle-hole unitary on the full exterior space. A physical distinction therefore requires a fixed meaning for the mark, including which sign of the occupation is being read.

## 1. Which choices are at stake

Use Pauli matrices in the order $X,Y,Z$. For real $g=(a,x,y,z)$ write $Q(g)=aI+i(xX+yY+zZ)$. Take $G_j=Q(g_j)$ for five labelled unit vectors with pairwise dot product $-1/4$. Their only linear dependence is the vanishing sum. We compare this convention against $`G'_j=G_j^\dagger`$. This changes the sign of the determinant of the first four rows.

All such simplex tables differ by orthogonal transformations in four real dimensions. A proper transformation acts as $G_j\mapsto L G_j R^\dagger$ with $L,R\in SU(2)$. Indeed first move the image of the unit quaternion to the unit quaternion by left multiplication. What remains is a rotation of its three imaginary directions, implemented by conjugation by a unit quaternion. These are independent changes of spin frame on the two hands. They leave a spin-summed count unchanged. The improper transformations are these composed with dagger. The same two classes suffice for unitary two-by-two tables with the exact **complex** overlaps $\mathrm{tr}(G_i G_j^\dagger)/2=-1/4$ for $i\ne j$. Factoring each into a phase and an $SU(2)$ matrix leaves real nonzero overlaps, so the phases agree modulo signs. Absorb the signs into the quaternions and the common phase into one hand. A condition on real parts alone would require another argument.

In the source, `corners(5)` takes an orthonormal frame of the eigenvalue-one space of $I-\mathbf1\mathbf1^\top/5$. Its dimension is four. Negating one column preserves that eigenproblem and reverses orientation. Reproducing a signed marked response across software therefore calls for an explicit convention. Pinning all the numerical spin tables already picks one. The ambiguity concerns inference from the simplex relations and unmarked data. There is no extra variable in a run with the tables explicitly fixed.

## 2. Every ordered scalar experiment of this form agrees

Use the order hand, spin, site, paired color. Put $N=q^2$, $n=4N$, $V_j=U_j\otimes\overline U_j$, and

```math
 X_j=\begin{pmatrix}0&V_j\\-V_j^\dagger&0\end{pmatrix},\qquad
 Y_j=\begin{pmatrix}0&V_j\\ V_j^\dagger&0\end{pmatrix},
 \qquad B=I_2\otimes\left((5+b)I-\sum_jY_j\right),\qquad
 C=\sum_j G_j\otimes X_j.
```

Here $B\ge bI$. In the notation of R566 the positive determinant-one transfer and its reflection obey

```math
 T=\begin{pmatrix}B^{-1}&-B^{-1}C\\
 -C^\dagger B^{-1}& B+C^\dagger B^{-1}C\end{pmatrix},
 \qquad C'=-C^\dagger,\qquad T'=S T^{-1} S ,
```

where $S$ exchanges hands. This follows by block triangular factorization. For any ordered product $M=T_m\cdots T_1$ of these layers, allow a different tuple and positive $b$ at every step, using the same spin orientation throughout. Then $M'=S M^{-\dagger} S$ since each factor is self-adjoint. In the full-lower boundary block, complementary minors give

```math
 \det M'_{--}=\overline{\det M_{--}},\qquad
 \det(I+z M')=z^{2n}\overline{\det(I+z^{-1}M)}\qquad(z>0).
```

Both conjugations are harmless. On each hand the antiunitary $\mathcal J$ given by complex conjugation followed by $iY$ on spin and exchange of the two color factors squares to $-I$. It commutes with every transfer and the hand projections. Thus the two determinants on the right are real and nonnegative. Nonreal eigenvalues pair with their conjugates and each real generalized eigenspace has even dimension. The common factor $\prod_t\det B_t$ is unchanged. This proves equality for the open stack and the ring at $z=1$ for every tuple sequence. The ordered-product statement extends the transfer rule. The original homogeneous source uses the same tuple on each layer.

There is also one fixed intertwiner. Let $\star$ be the anti-linear Hodge map for a normalized exterior volume and $\Gamma$ the exterior lift. Complementary minors give $`\star\Gamma(M)\star^{-1}=\overline{\det M}\,\Gamma(M^{-\dagger})`$. Hence

$$
 \mathcal W=\Gamma(S)\star\Gamma(\mathcal J)
$$

is unitary, fixes the full-lower ray and conjugates every transfer lift to its reflected lift. It sends degree $k$ to $2n-k$. If preparations, operations and readers all transform with it, the descriptions agree. In particular this ambiguity cannot create an interaction or supply a logical program.

## 3. Two marks

First, the coefficient of $z$ in the two-layer ring determinant after removing the common factor gives $`\mathrm{Tr}\,T^2`$. One layer gives the same trace for either orientation by the simplex overlaps. For two layers define

```math
 \Delta_2=\mathrm{Tr}\,T^2-\mathrm{Tr}\,(T')^2,\qquad
 R=\left((5+b)I-\sum_j Y_j\right)^{-1}.
```

Expanding the square, terms of degree zero or two in $C$ agree after the spin trace. The difference of the quartic terms is

```math
 \Delta_2=4\sum_{i,j,k,l}
 \det[g_i,g_j,g_k,g_l]\,
 \mathrm{Tr}(R X_i X_j R X_k X_l).
```

The four vectors are rows in the displayed order. The spin trace difference for $G_iG_j^\dagger G_kG_l^\dagger$ and its reflected product is an alternating four-form by the quaternion anticommutator relations. On $I,iX,iY,iZ$ it is $4$. A nonzero $\Delta_2$ excludes conjugacy by any one-particle unitary or antiunitary for the same labelled tuple.

Second, use only the original $n$-particle boundary sector. Let $P_A$ project onto site A including both hands and spins, and $N_A=d\Gamma(P_A)$. Its rank on the one-particle space is $n$. At the midpoint of two identical layers the occupied subspace has columns $Z=T E_-$ for lower-hand inclusion $E_-$. Its projector and mean are

$$
 \Pi=Z(Z^\dagger Z)^{-1} Z^\dagger,\qquad
 \langle N_A\rangle=\mathrm{Tr}(P_A\Pi).
$$

Indeed orthonormalizing the propagated wedge gives the same normalized Slater state up to phase. The reflected subspace is $S$ times the orthogonal complement since $(T E_-)^\dagger T^{-1}E_+=0$. Thus $\Pi'=I-S\Pi S$ and

$$
 \Delta_A=\langle N_A\rangle-\langle N_A\rangle'
 =2\mathrm{Tr}(P_A\Pi)-n=\mathrm{Tr}((P_A-P_B)\Pi).
$$

This is the difference of two site means at fixed total number. It needs no individual color or spin selection. It does need a calibrated reader since $\mathcal W N_A\mathcal W^{-1}=nI-N_A$. Odd permutations of the five labels also exchange the two orientations up to a proper spin rotation. Averaging over exchangeable doors without a correlated label-sensitive readout erases the sign.

## 4. One witness for all ranks

Take the following rows, with $u_j$ defining the two-dimensional doors $U_j=Q(u_j)$.

```math
 g=\tfrac14\begin{pmatrix}
 1&r&r&r\\1&r&-r&-r\\1&-r&r&-r\\1&-r&-r&r\\-4&0&0&0
 \end{pmatrix},
 \qquad r=\sqrt5,\qquad
 u=\tfrac13\begin{pmatrix}
 -2&2&0&1\\-2&-1&2&0\\2&0&-1&-2\\-1&2&-2&0\\3&0&0&0
 \end{pmatrix}.
```

The volume of the first four spin rows is $-5\sqrt5/16$. At $b=3/4$ the differences are approximately $+2.4970333099$ and $-0.0121534850$ respectively. Exact reduction at $i\mapsto12$, $\sqrt5\mapsto11$ modulo $29$ gives $(9,8)$, with every inverse checked. At $b=1/2$ the residues are $(9,24)$. Section 5 verifies **$\Delta_2>0$ and $\Delta_A<0$ for every $b>0$**.

For $q>2$ use $U_j\oplus s_j I_{q-2}$ with $s=(1,-1,1,1,1)$. The paired-color action splits into the original block, cross blocks $s_jU_j$ and $s_j\overline U_j$ with multiplicities, and identity blocks. Both differences add across the direct sum. Identity blocks have $C=0$. In either cross block the relation

$$
 \sum_j \ell_j V_j=0,\qquad \ell=(-4,-6,-2,7,5),\qquad \sum_j\ell_j=0
$$

holds by substitution. It implies $\sum_j\ell_j X_j=0$. Set $d=\sum_j\ell_jg_j$. The simplex Gram gives $d\cdot g_j=5\ell_j/4$, so $d\ne0$. Reflecting the spin rows in the hyperplane normal to $d$ leaves the entire cross-block $C$ unchanged. Composing that reflection with quaternion dagger is proper and realizes $C'$ on the block by independent spin rotations. Neither difference receives any cross-block contribution. The same two nonzero values persist for all $q\ge2$. For $q=1$ all paired actions are identity and the two marks agree.

For a fixed $q\ge2$ and $b>0$ both differences are real analytic on the connected space of labelled unitary tuples. Since their product is nonzero here, simultaneous distinction holds on an open dense set. This statement puts no lower bound on the typical size of a signal under any physical ensemble.

## 5. Verifying the signs over the whole interval

The exact calculation uses only the traceless part of the $q=2$ paired block. The scalar identity mode drops out. In the Pauli basis the three-dimensional rotation for $u=(a,v)$ is $`(a^2-v^\top v)I+2vv^\top-2a[v]_\times`$, where $`[v]_\times x=v\times x`$. This follows by multiplying $Q(u)\sigma_j Q(u)^\dagger$. For this section $B,C$ refer to the reduced spin-and-site matrices of size $m=12$. Write $t=4b$ and set

$$
 H=36\left((5+b)I_6-\sum_j Y_j\right),\qquad
 D_0=I_2\otimes H=36B,\qquad J=36C,\qquad
 A=I_2\otimes\mathrm{adj}(H).
$$

All entries are polynomials over $\mathbb Z[i,\sqrt5]$. Adjoint means conjugation and transposition of coefficients, fixing the formal variable. The quartic expansion of Section 3 gives the polynomial

$$
 f(t)=\frac{36^2\det(H)^2}{\sqrt5}\Delta_2
 =\frac{\mathrm{Tr}((A J J^\dagger)^2-(A J^\dagger J)^2)}{\sqrt5}.
$$

Its degree is at most ten. For the site count put $W=P_A-P_B$ on the reduced one-particle space and form

```math
 F=\begin{pmatrix}36I&0\\-J^\dagger&D_0\end{pmatrix},
 \qquad D=(D_0,J),\qquad
 K(z)=\begin{pmatrix}F^\dagger(I+zW)F&D^\dagger\\D&0\end{pmatrix}.
```

Use the determinant-one triangular change $(x,y)\mapsto(x-B^{-1}Cy,y)$ on the first two blocks by congruence. Then $D$ becomes $(D_0,0)$ and the last $m$ columns of the transformed $F$ become $36 Z$. Expansion along the constraints gives

$$
 \det K(z)=(-1)^m\det(D_0)^2\det(36^2 Z^\dagger(I+zW) Z).
$$

Since $m=12$, $\det K(0)>0$. The logarithmic derivative at zero is $\Delta_A$. Thus the second polynomial is

```math
 a(t)=\frac{\partial_z\det K(z)|_{z=0}}{\sqrt5}
      =\frac{\det K(0)}{\sqrt5}\Delta_A .
```

Its degree in $t$ is at most $48$. Assign weights $0,1,1$ to the three groups of $m$ rows and columns. Each entry has degree at most its row weight plus its column weight. The bound follows by summing in any determinant term.

**Integer coefficients.** Both numerators before division by $\sqrt5$ are real on real $t$, so their coefficients are in $\mathbb Z[\sqrt5]$. The involution $\sqrt5\mapsto-\sqrt5$ takes $G_j$ to $G_j^\dagger$ and reverses both differences. It fixes $\det K(0)$ by the two-layer open identity since $`Z^\dagger Z=(T^2)_{--}`$. Thus each numerator is an integer polynomial times $\sqrt5$.

**Reconstruction bound.** For complex $|t|=|z|=1$, operator norms obey $`\|H\|\le369`$, $`\|J\|\le180`$, $`\|F\|,\|D\|\le549`$, with the same bounds on the coefficient adjoints. The adjugate norm is at most $369^5$ by singular values. Consequently the numerator defining $f$ has magnitude at most $24\cdot369^{10}\cdot180^4<2^{130}$. Also $`\|K(z)\|\le2\cdot549^2+549<2^{20}`$, so $|\det K(z)|<2^{720}$. Coefficient bounds on the unit circles give $2^{800}$ as a common strict upper bound on the absolute integer coefficients.

**Replay.** Run `python -B local.py` with NumPy and assertions enabled. The script evaluates the two polynomials at $t=0,\ldots,48$ modulo split primes, skipping any prime with an unavailable pivot. It computes the site derivative by $`\det K(0)\,\mathrm{Tr}(K(0)^{-1}K'(0))`$, interpolates by forward differences, then reconstructs signed coefficients once the product exceeds $2^{801}$. Roots of $-1$ and $5$ are checked at each prime. Every modular matrix product uses bounded integer arithmetic with primes below two million. The running reconstruction uses Python integers. A separate full paired calculation checks the reduced formula at both endpoints modulo $661$.

The 41 retained primes give an 818-bit modulus. The nonzero coefficients of $f$ are positive in every degree from zero to eight. Those of $a$ are negative in every degree from zero to 42. This proves the signs for all positive $b$. The modular argument is a computer-assisted proof in this finite model. The check of ordered products on random tuples is a numerical cross-check of Section 2. Neither result determines which orientation, if either, is realized by a physical measuring apparatus.

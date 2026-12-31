# What a reversible interaction forces on the span of independent preparations

**Daniel John Murray · Bounded Observer R512 · Written argument for review**

[Guide](README.md) · [Proof scope](Kernels.md) · [Local preparation](Faces.md) · [Sign experiment](Spectator.md) · [Clock tests](Clocks.md)

Two observers can each control an entire local Jordan sector. Suppose they can also implement one continuous joint interaction. Could all the resulting records still be described in the linear span of separate preparations? For two simple sectors, the answer below is yes only for complex quantum theory, up to a choice of local transpose. The conclusion concerns the part of the apparatus reached by the stated operations. An undisturbed extra system can remain invisible.

## 1. Statement

Let $A,B$ be simple, finite-dimensional Euclidean Jordan algebras of rank at least two, with spectral traces assigning each primitive idempotent weight one. Use their trace inner products. Put $V=A\otimes_{\mathbb R} B$, the real span of independently prepared records. This vector tensor product carries no assumed joint Jordan product, positive cone or Hilbert-space tensor rule. A frame means a set of mutually orthogonal primitive idempotents summing to the unit.

Assume the following.

1. All primitive products $p\otimes q$ are available in closure. For every pair of local frames the product tests read the corresponding trace pairings on $V$. The independent preparation and probe tables identify this span by their factorized overlaps.
2. The joint controls act linearly and reversibly, continuously from the identity, and preserve the product span. They include all independent actions of $K_A=\mathrm{Aut}(A)^0$ and $K_B=\mathrm{Aut}(B)^0$, the connected Jordan automorphism groups. Products of controls and their inverses are allowed.
3. For every such control $g$, every primitive product input $p\otimes q$ and every product frame, the numbers
$$
\langle r\otimes s,g(p\otimes q)\rangle
$$
are nonnegative and sum to one over the frame. This is stronger than mere nonnegativity of a binary plus probability with an offset.

**Theorem.** If the connected control group on $V$ is larger than the local group, then $A=H_m(\mathbb C)$ and $B=H_n(\mathbb C)$ up to Jordan isomorphism. In one of two coordinates, the ordinary complex tensor coordinates or those obtained by transposing one local factor, the closure of the control group is exactly the full group of conjugations by $SU(mn)$. In those coordinates the closed convex hull of controlled product preparations is the full density-matrix set. Every additional state in $V$ giving normalized nonnegative product probabilities after all the same controls lies in this set.

No joint simplicity, joint Jordan structure, multiplicative maximum or invariance of the joint trace pairing under the controls is used in this theorem. The assumptions about **all** connected local rotations and primitive product tests carry substantial force. A finite-dimensional record cap by itself does not give them.

**Relation to R510.** In a simple R510 sector write $`t_A=c_A\mathrm{Tr}_A`$. A primitive normalized preparation is $p/c_A$, and similarly for $B$. If one such record is reachable, full connected local rotations supply the rest. For rank at least three the [face argument](Faces.md) below gives the full cone. At rank two, choose a nonscalar available record and take its top projection by the same argument. Identify $p\otimes q$ in the coordinates above with the physical product of $p/c_A,q/c_B$. Product overlap factorization makes the physical pairing on this span equal to the spectral tensor pairing divided by $c_Ac_B$. Gram positivity makes this an isometric identification up to scale, even if the ambient joint space is larger. For example, expand any independent input in local basis coordinates and subtract the resulting product expansion. Factorization makes the difference have zero squared norm. The weight on the span is the ordinary tensor trace by linearity. If R510 also holds jointly, physical records lie in its Jordan square cone and have nonnegative mutual pairing. Multiplying joint sign means against the primitive products by $c_Ac_B$ therefore gives nonnegative numbers summing to one on each product frame while the output stays in the span. This supplies assumption 3 without needing these frame probabilities as the raw readings of a new instrument.

## 2. First derivatives determine the possible generator spaces

The product probabilities bound every matrix entry in dual coordinates from a fixed primitive product basis. The group and its inverses are bounded. Its matrix closure is therefore a compact connected group of invertible matrices. Work with this closed Lie group and Lie algebra $\mathfrak g$. A generator $X$ satisfies
$$
\langle r\otimes s,X(p\otimes q)\rangle=0
\quad\text{if}\quad r\perp p\text{ or }s\perp q
$$
because the corresponding probability is nonnegative in both time directions and vanishes initially.

For one factor let $L_a x=a\circ x$ and $`\mathfrak d_A=\mathrm{Der}\, A`$. Suppose $M$ is linear with $\langle r,Mp\rangle=0$ for all orthogonal primitive pairs. Put $`a=M^*e_A`$ and $D=M-L_a$. Then $`D^*e_A=0`$ and the off-diagonal pairings still vanish, because orthogonal primitives multiply to zero. Completing each $p$ to a frame shows $\langle p,Dp\rangle=0$. Diagonalizing an arbitrary $x$ in a frame now gives $\langle x,Dx\rangle=\langle x^2,Dx\rangle=0$. The first identity makes $D$ skew-adjoint. Polarizing the second yields
$$
\langle x\circ y,Dz\rangle+\langle y\circ z,Dx\rangle+\langle z\circ x,Dy\rangle=0.
$$
Invariance of the trace form and skewness give the derivation rule. Conversely derivations are skew because their flows preserve spectral trace and product. Hence each one-factor slice lies in $L_A\oplus\mathfrak d_A$, where $`L_A=\{L_a:a\in A\}`$. Slicing against arbitrary primitive pairs on the other side suffices since primitive vectors span. Intersecting the two slice constraints in the full endomorphism tensor product gives
$$
X\in (L_A\oplus\mathfrak d_A)\otimes(L_B\oplus\mathfrak d_B).
$$

Normalization gives $`X^*(e_A\otimes e_B)=0`$. Only the $L_A\otimes L_B$ term can contribute, and the evaluation of its adjoint on this vector is injective. Thus that term vanishes. Write $X=K+P$ with $K$ the two mixed terms, skew-adjoint, and $P\in\mathfrak d_A\otimes\mathfrak d_B$, self-adjoint. To remove $P$, average the inner product over the compact group, giving an invariant positive definite matrix $H$. Because the local rotations are orthogonal, $H$ commutes with $D\otimes I$ and $I\otimes E$ for all local derivations, hence with $P$. Multiply $`X^*H+HX=0`$ by $P$ and take its operator trace. The terms containing $K$ cancel by cyclicity and $HP=PH$, leaving $2\mathrm{tr}(HP^2)=0$. Thus $P=0$. Orthogonality of the connected action follows.

## 3. An interaction has to work in both directions

Write $A_0=e_A^\perp$, $B_0=e_B^\perp$. Removing the available local generators leaves an invariant subspace
$$
W\subset U\oplus Z,\qquad
U=\mathfrak d_A\otimes L_{B_0},\qquad Z=L_{A_0}\otimes\mathfrak d_B.
$$
Here $W$ is the intersection of $\mathfrak g$ with the displayed sum. Local and nonlocal terms split since the local terms already belong to $\mathfrak g$.

**Both coordinate projections of $W$ are injective.** Suppose $X=\sum_i D_i\otimes L_{b_i}$ lies in $W\cap U$, with the $D_i$ linearly independent and $b_i$ traceless. For primitive $p,q$, the probability tested against $p\otimes(e_B-q)$ has a minimum at time zero. Skewness gives

```math
0\le-\langle X(p\otimes(e_B-q)),X(p\otimes q)\rangle
=-\left\|\sum_i D_i p\otimes(L_q-L_q^2)^{1/2} b_i\right\|^2 .
```

The Peirce eigenvalues of $L_q$ are among $0,1/2,1$, so the square root is defined. As the $p$ span, linear independence forces every $b_i$ to have zero Peirce half-component relative to every $q$. Such an element is central. Indeed, in any frame all its off-diagonal Peirce components vanish. For an arbitrary $x$ diagonal in that frame, $L_x$ and $L_{b_i}$ are simultaneously diagonal on the Peirce spaces. Thus $L_{b_i}$ commutes with all $L_x$. Its eigenspaces are ideals, so simplicity forces it scalar. Tracelessness gives $b_i=0$. Interchanging factors proves $W\cap Z=0$.

Consequently a nonzero interaction gives a nonzero equivariant map $U\to Z$. Take the graph on the first projection of $W$ and extend by zero on its invariant orthogonal complement. Taking matrix coefficients on one factor at a time, and adjoints when needed, implies each side admits a nonzero equivariant linear map
$$
\Phi:A_0\longrightarrow\mathfrak d_A
$$
under its connected local automorphisms, and likewise for $B$. This conclusion uses independent local rotations. With correlated rotations only, the representation argument changes.

## 4. Which simple factors admit that map?

Use the real Jordan classification. The following argument avoids dimension coincidences and covers the exceptional algebra.

* For a spin factor with traceless ball dimension $d\ge2$, the map is $SO(d)$-equivariant from $\mathbb R^d$ to $\mathfrak{so}(d)$. At $d=2$ rotation by $\pi$ negates the argument and fixes the target. For $d\ge4$ the stabilizer $SO(d-1)$ of one unit vector has no fixed vector in the perpendicular space and no invariant skew operator there. The latter follows from the zero center of $\mathfrak{so}(d-1)$. Splitting the skew matrices relative to this axis proves vanishing. The surviving $d=3$ is $H_2(\mathbb C)$.
* For $H_m(\mathbb F)$ with $m\ge3$ and $\mathbb F=\mathbb R,\mathbb H$, or $m=3$ and $\mathbb F=\mathbb O$, take traceless real diagonal $a$ and set $D=\Phi(a)$. The determinant-positive real diagonal sign conjugations belong to the connected local group through real plane rotations and fix $a$. Their joint fixed space consists of diagonal matrices, since any off-diagonal slot changes sign under some such transformation. Thus $D$ preserves the diagonal subspace and kills its primitive idempotents by the derivation rule. It commutes with their multipliers, hence preserves each individual off-diagonal slot.
* On each real slot a skew operator vanishes. For quaternionic and octonionic slots use entrywise algebra automorphisms fixing the real diagonal. Quaternionic conjugations by the unit imaginary basis elements are connected to identity and separate the four coordinate lines by their signs. In $\mathbb O=\mathbb H\oplus\mathbb H\ell$ extend them simultaneously to both copies and include the sign flip of the second copy. The latter lies on a path of automorphisms $(a,b)\mapsto(a,u b)$ for unit quaternion $u$ from $1$ to $-1$. Direct substitution in $(a,b)(c,d)=(ac-\bar d b,d a+b\bar c)$ verifies this formula. Their joint characters separate all eight coordinate lines. A skew operator commuting with these signs is zero on each line. Thus $D=0$ for every traceless diagonal $a$ in every listed case.
* This suffices on the whole traceless space. For an off-diagonal vector $w$ in a slot incident on diagonal idempotent $p_i$, the inner derivation $[L_w,L_{p_i}]$ applied to $p_i-e/m$ gives $w/4$. Differentiate equivariance on this diagonal argument to conclude $\Phi(w)=0$.

This leaves only complex Hermitian factors. For those the standard identification of derivations is $a\mapsto D_a$, $D_a x=i[a,x]$ on traceless Hermitian $a$. It follows also from innerness of Jordan derivations and $[L_a,L_b]x=[[a,b],x]/4$, with traceless skew matrices spanned by commutators. The adjoint representation is absolutely irreducible since its complexification is the adjoint of the simple algebra $`\mathfrak{sl}_m(\mathbb C)`$. Consequently $U,Z$ are two equivalent absolutely irreducible modules for the product of the local groups. The two injective projections and Schur's lemma give a single real constant $\lambda\ne0$ such that $W$ is spanned by
$$
D_a\otimes L_b+\lambda L_a\otimes D_b
$$
for arbitrary traceless Hermitian $a,b$.

## 5. A pair of two-level tests fixes the last coefficient

Choose $a,b$ to be Pauli $X$ in two-dimensional corners and zero elsewhere. Take $p,q$ the first coordinate projectors and $p',q'$ the second. On those corners $D_a p=Y$, $D_a p'=-Y$, $L_a p=L_a p'=X/2$, and likewise on the other side. For the displayed generator the second derivatives of the probabilities from $p\otimes q$ to $p'\otimes q$ and $p\otimes q'$ are $1-\lambda^2$ and $\lambda^2-1$, respectively. Both probabilities vanish at zero, so $\lambda=\pm1$.

The positive choice gives $i[a\otimes b,\cdot]$ exactly. Transposing the second factor reverses the sign of its commutator and preserves its Jordan multiplication, converting the negative choice to the positive one. Together with local terms these generators span all traceless joint Hamiltonians. The closed connected group is therefore the full unitary conjugation group in the indicated coordinates. Its orbit of one pure product consists of all pure states. Convexity gives every density matrix. Conversely a trace-one Hermitian matrix with a negative eigenvalue fails the product probability test after rotating its negative eigenvector onto a product vector. This proves the theorem. Transpose here is a coordinate convention for a two-party description. It is not a gate asserted to be available on entangled inputs.

## 6. Which parts can actually be tested?

* For a finite product basis with Gram matrix $H$, let $c$ be the pairings of a moved record $v$ against it. R511 gives the exact leakage $\delta(v)=G(v,v)-c^{\mathsf T}H^{-1}c$. Each value uses a fresh independent repeat of the same preparation. Zero for every basis image under a gate gives span invariance for the gate and its inverse by finite dimension. If acted-on probes are represented by the inverse gate this also covers those. If the apparatus has distinct probe dynamics, test them separately or assume the appropriate adjoint relation. In a larger non-isometric ambient representation invariance of $S$ need not imply invariance under the ambient adjoint.
* For an exact continuous one-parameter group, two times with irrational ratio suffice. Their integer combinations are dense and the span is closed. A single sampled revival does not suffice. This is an exact identifiability statement. Finite laboratory precision cannot establish exact irrationality or exact zero.
* If $G$ is invariant on the ambient space, the leakage amplitude of a gate on any unit input in $S$ is at most $\sqrt{\sum_i\delta(gv_i)/\lambda_{\min}(H)}$ for basis vectors $v_i$. This follows by Cauchy–Schwarz on their expansion coefficients. Amplitudes accumulate at most additively along a sequence of such gates by orthogonal projection and the triangle inequality. This gives a finite-sequence estimate, without certifying unrestricted continuous-time closure.
* For finite direct sums of local Jordan factors with every primitive product accessible and the same calibrated frame test in each block, the first derivative constraint alone preserves every pair of sector labels. Primitive products in different blocks are initially orthogonal, so all cross-block generator entries vanish. Connectedness gives block preservation. With independent full rotations available on each factor, the theorem applies to the projected group in each block with both ranks at least two. A block with a rank-one factor reduces to a single system. Its normalized generator is a derivation by section 2, so there is no interaction in that block. Genuine interaction inside a fixed block forces complex factors there. Sector-conditioned local rotations can look globally nonlocal while being local on each block. The argument imposes no requirement that unrelated blocks interact or can be controlled independently.

## 7. What can a comparison add after the interaction theorem?

Suppose joint R510 also holds. Its algebra $D$ can have any finite number of ideals. Write $J$ for its product, $G=tJ$ for its pairing, $L$ for its multipliers, and $a^r$ for Jordan powers. Put $N=mn$, $\kappa=c_Ac_B$. Write $F:H_N(\mathbb C)\to D$ for the linear identification in the coordinates selected by the interaction theorem and $`S=\mathrm{im}\,F`$. The only facts now needed from dynamics and calibration are

```math
F(X)\in D_+\ \text{for } X\ge0,\qquad t(FX)=\mathrm{Tr}\,X,\qquad G(FX,FY)=\mathrm{Tr}(XY)/\kappa .
```

Here $D_+$ is the full Jordan cone of squares. The actual operational cone may be smaller. Denote the ordinary complex Hermitian Jordan product by $X\circ Y=(XY+YX)/2$. Define $M=F(I)$ and the neutral record of the visible span $w=M/N$. Prepare it by mixing one product frame uniformly. Set $b=G(w,w)=1/(\kappa N)$. This need not be the ambient minimum.

### 7.1. A single multiplier accounts for all deviations

For an arbitrary quantum frame $(P_i)$ of rank-one projections, let $A_i=F(P_i)$. They are pairwise orthogonal positive elements in $D$. Orthogonality gives $J(A_i,A_j)=0$ for $i\ne j$. Indeed, diagonalize $A_i$ and write $A_j=z^2$. The pairing is a positive linear combination over the support of $A_i$ of quantities $\langle L_p z,z\rangle_G$ for primitive idempotents $p$. Each $L_p$ is positive semidefinite. If the sum vanishes, $L_pz=0$ for each such $p$, and the Peirce zero subalgebra also contains $z^2$. The support of $A_j$, obtained by spectral interpolation with zero constant term, is in that subalgebra too. Thus their supports are disjoint and the $A_i$ can be simultaneously diagonalized by joining their spectral frames on those supports.

Since $\sum_i A_i=M$, diagonalizing any Hermitian $X$ in such a frame gives
$$
J(FX,FX)=J(M,F(X^2)),\qquad
J(FX,FY)=J(M,F(X\circ Y)).
$$
The second equality is polarization of the first. This is true even when returns escape $S$.

### 7.2. One neutral triple is an exact closure test

The following are equivalent.

1. $J(S,S)\subseteq S$.
2. $t(w^3)=b^2$.
3. $w^2=bw$.
4. $J(FX,FY)=F(X\circ Y)/\kappa$ for every Hermitian $X,Y$.

Indeed $`G(w,s)=b\,t(s)`$ for all $s\in S$, so 1 implies 2 by applying this to $w^2$. Diagonalize $w=\sum_j\lambda_j p_j$ in $D$. Its spectrum is nonnegative and $t(p_j)>0$ by positive definiteness, so
$$
t(w^3)-b^2=\sum_jt(p_j)\lambda_j(\lambda_j-b)^2\ge0 .
$$
Zero holds exactly at 3. Since $M^2=M/\kappa$, the disjoint supports of the $A_i$ then give $A_i^2=A_i/\kappa$. Spectral expansion followed by polarization proves 4, and 4 implies 1. Experimentally $t(w^3)$ is the mean product of two signs on a three-input comparison tree. An exact positive excess witnesses a hidden direction. Under these stronger hypotheses one neutral preparation replaces the full list of R511 comparisons for signed-return closure.

If the average return is arithmetic, signed closure gives both branches. If gates, comparisons and mixtures generate the entire joint record system in closure, this proves the full R510 span condition there. If the global physical maximum equals $1/\kappa$, each $A_i$ is extreme by strict convexity. R510's face condition gives $A_i^2=A_i/\kappa$ and hence automatic closure, including perfect sharpness. The neutral triple avoids needing that global maximum.

### 7.3. If the triple fails, count exactly what comparison generates

Let $M=\sum_{s=1}^k\alpha_s e_s$ be its decomposition into distinct positive eigenvalues and their spectral idempotents, omitting the zero eigenspace. Every $FX$ is simultaneously diagonalizable with $M$ by the frame argument of section 7.1. It has zero component on the zero eigenspace, since $M$ is a sum of the positive $A_i$. Thus $FX=\sum_s L_{e_s}FX$ in the mutually annihilating Peirce-one subalgebras. Put
$$
\phi_s(X)=L_{e_s}FX/\alpha_s .
$$
Then $\phi_s(I)=e_s$. Projecting the identity in section 7.1 to each corner and dividing by $\alpha_s^2$ gives $J(\phi_s X,\phi_s Y)=\phi_s(X\circ Y)$. Each map is injective because its kernel is an ideal of the simple complex Hermitian algebra and its unit image is nonzero.

Each $e_s$ is a polynomial in $M$ vanishing at zero by interpolation. It therefore belongs to the Jordan subalgebra generated by $S$ without adjoining any external unit. This yields every $\phi_s(X)$ by multiplication and scaling. Conversely their direct sum is already a Jordan subalgebra containing $S$. Hence
$$
\mathrm{Jord}(S)=\bigoplus_{s=1}^k\phi_s(H_N(\mathbb C)),\qquad
\dim_{\mathbb R}\mathrm{Jord}(S)=kN^2 .
$$
This counts the **linear span** obtained by comparison alone. Signed words are linear combinations of branch histories, and with arithmetic forgetting those branches also stay in the displayed sum. Polynomial interpolation need not be a physical preparation. If gates also act on escaped directions a separate invariance check is needed for arbitrary alternation. For example, ambient Jordan automorphisms preserving $S$ automatically preserve its generated algebra.

The pulled-back trace on each copy has the form $`t(\phi_s X)=d_s\mathrm{Tr}\,X`$ with $d_s>0$, since an invariant positive definite form relative to the standard trace pairing has a positive self-adjoint intertwiner whose eigenspaces are ideals. Define $\pi_s=\alpha_sd_s$. Then $\sum_s\pi_s=1$, and for $r\ge1$,
$$
\mu_r=N^{r-1}t(w^r)=\sum_s d_s\alpha_s^r=\sum_s\pi_s\alpha_s^{r-1}.
$$
For $l\ge1$ the Hankel table $`(\mu_{i+j+1})_{0\le i,j<l}`$ has rank $\min(l,k)$ by its Vandermonde factorization with positive weights. In exact arithmetic the first rank plateau gives $k$. The scaled triple excess $\mu_3-\mu_2^2$ is the variance of this scalar distribution. Tiny spectral differences make this rank test poorly conditioned. Distinct sectors with identical $M$ eigenvalues count only once, as expected for this generated algebra.

### 7.4. Exact projection and residual on every input

For $Z=X\circ Y$ write $Q=J(FX,FY)=\sum_s\alpha_s^2\phi_s(Z)$. Orthogonality of the copies and the trace formula give
$$
G(FU,FV)=\mu_2\mathrm{Tr}(UV),\quad
G(Q,FV)=\mu_3\mathrm{Tr}(ZV),\quad
G(Q,Q)=\mu_4\mathrm{Tr}(Z^2).
$$
Hence the full visible prediction and R511 excess are
$$
\Pi_S Q=\frac{\mu_3}{\mu_2}F(Z),\qquad
\delta(Q)=\left(\mu_4-\frac{\mu_3^2}{\mu_2}\right)\mathrm{Tr}(Z^2).
$$
The total squared discrepancy from a hypothetical sharp closure at the calibrated scale is

```math
\|Q-\mu_2F(Z)\|_G^2=(\mu_4-2\mu_2\mu_3+\mu_2^3)\mathrm{Tr}(Z^2).
```

These three coefficients come from two, three and four copies of one neutral source. They control the entire signed-return table before conditioning under the exact theorem hypotheses. Rare branch selection may amplify errors. The scalar excess vanishes precisely for a single copy, by strict Cauchy–Schwarz for distinct positive $\alpha_s$.

**A counterexample when the maximum condition is missing.** Use ordinary complex local matrices with Jordan product and $t=2\mathrm{Tr}$, hence normalized records $\rho/2$. Jointly set $t=(5/2)\mathrm{Tr}$ and adjoin a spectator with fixed density $\sigma=\mathrm{diag}(3/4,1/4)$. Take the physical product of $\rho/2,\tau/2$ to be $(\rho\otimes\tau\otimes\sigma)/(5/2)$. Since $`\mathrm{Tr}\,\sigma^2=5/8`$, joint comparison factorizes exactly. Every joint unitary on the first two factors, with the spectator untouched, preserves the product span in both directions. All these comparison models permit arithmetic forgetting with attenuated swap signs. Yet on the equal input $v=P\otimes\sigma/(5/2)$ for a pure product projector $P$, the signed return $v^2$ has R511 residual

```math
\frac{\mathrm{Tr}\,\sigma^4-(\mathrm{Tr}\,\sigma^3)^2/\mathrm{Tr}\,\sigma^2}{(5/2)^3}
=\frac{9}{10000}.
```

The global maximum $2/5$ exceeds the product maximum $1/4$. The two positive eigenvalues of $M$ are $3/10,1/10$ and their weights are $3/4,1/4$. Thus $\mu_2=1/4$, $\mu_3=7/100$, $\mu_4=41/2000$, the neutral triple excess is $3/(400N^2)$ and comparison generates exactly two copies. On equal pure products the projected return is $(7/25)F(P)$ and the predicted residual $41/2000-4(7/100)^2=9/10000$ agrees with the direct calculation. The reversible controls alone are silent about this extra direction. Even at perfect sharpness an untouched pure spectator with all initializations fixed still allows a larger ambient space, so a declaration of global completeness remains unwarranted.

**A counterexample when only offset binary probabilities are checked.** Take noncomplex local factors, and let all joint orthogonal transformations fixing the unit act on the real tensor span. An orthogonal map can mix local and correlation coordinates continuously. On the convex hull of its orbit the absolute value of every overlap against a unit-norm product probe is at most one. The binary reading $(1+\langle\cdot,\cdot\rangle)/2$ is always legitimate and its mean factorizes on products. Some transformed overlaps are negative, violating assumption 3. This abstract sign model does not obey the full R510 joint cone conditions.

## 8. Relation to existing work

There are important precedents. [De la Torre, Masanes, Short and Müller](https://arxiv.org/abs/1110.5482) recover quantum dynamics from interacting qubits. [Masanes, Müller, Pérez-García and Augusiak](https://arxiv.org/abs/1111.4060) address ball state spaces. [Barnum and Wilce](https://arxiv.org/abs/1202.4513) use Jordan composition and a qubit. [Barnum, Graydon and Wilce](https://arxiv.org/abs/1606.09331) treat Jordan composites and review spectral theory, classification, automorphism groups and inner derivations. [Barnum, Müller and Ududec](https://arxiv.org/abs/1403.4147) relate observables to generators by a separate energy assumption. [Hance](https://arxiv.org/abs/2609.10078) studies the obstruction to interaction in a four-dimensional ball model. [Zhou](https://arxiv.org/abs/2612.32878) uses static probabilistic and compositional postulates to select complex sectors. The proof above treats arbitrary simple local Jordan sectors and begins on an invariant product span without assuming a Jordan composite there. Priority and correctness deserve independent checks.

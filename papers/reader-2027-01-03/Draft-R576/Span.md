# Can a conserved qubit replace a spanning assumption?

**Result.** A conserved qubit and a cyclic launch suffice with two more observations. All modes must have the same speed, and three ordered pulses must have nonzero signed response averaged over the whole slow sector. Then there are exactly three independent directions, a single Pauli sector with a spectator qubit, and a maximally entangled launch. A single launch can report maximal handedness in four and five dimensions. An average over the whole sector has different content.

These are conditional finite-matrix arguments on paper. [Checks](span.py) and [output](span.txt) exercise examples. No physical measurement, continuum limit or Lean certificate is supplied here.

## 1. What one launch sees

Work in a finite complex slow sector. The Hermitian pencil $L(u)$ is real-linear on a real space of dimension $d$. Use coordinates whitening the positive pilot quadratic form. The assumed unit launch $g$ obeys

$$
L(u)^2g=|u|^2g,\qquad \langle g,L(u)g\rangle=0.
$$

**Cyclic** means that words of arbitrary length in the $L_i$ applied to $g$ span the sector over the complex numbers. The original stronger requirement keeps only the empty word and the letters. **Conserved qubit** means a unital copy of $M_2(\mathbb C)$ in the commutant. In a suitable basis $L_i=K_i\otimes I_2$ on $\mathbb C^m\otimes\mathbb C^2$. For example, the two diagonal matrix units split the space into equally sized parts, and the off-diagonal units identify their actions. Cyclicity forces a rank-two Schmidt decomposition of $g$ because every word acts trivially on the last factor.

## 2. A replacement using the signed response

**Theorem.** Suppose $L(u)^2=|u|^2 I$ on the entire slow sector. If for some three pulses the imaginary part of the normalized trace of $L(u)L(v)L(w)$ is nonzero, then $d=3$. Under cyclicity and a conserved qubit, $m=2$ and the launch is maximally entangled.

**Proof.** Polarization gives $L_iL_j+L_jL_i=2\delta_{ij}I$. The imaginary part of the trace of a triple is alternating by cyclicity and adjunction. Nonzero response requires three independent pulses. Use an orthonormal triple in their span. Any fourth orthogonal unit direction conjugates the ordered product to its negative. Trace invariance excludes it.

In three dimensions $\chi=-iL_1L_2L_3$ is a central Hermitian involution. On each eigenspace of $\chi$, all words reduce to the span of $I,L_1,L_2,L_3$, since each pair is proportional to the third letter. The projected launch is cyclic there, so each nonempty eigenspace has dimension at most four. In the first factor of the qubit representation, the first two generators anticommute and are invertible, so the positive and negative eigenspaces of the first generator are equally large within each chirality. The conserved qubit doubles these dimensions. Each nonempty chirality therefore has exactly four dimensions. If both signs occurred, they would cancel in the trace. Consequently only one occurs.

Now $m=2$. Diagonalize $K_1$ and rephase the two eigenvectors to put $K_2$ in exchange form. The sign of $\chi$ fixes $K_3$. These three Pauli axes span the traceless Hermitian matrices. The zero means force the first reduced state of $g$ to be $I_2/2$. This also recovers the original spanning condition as a consequence. ∎

The normalized trace requires a uniform mixture on the entire sector or equivalent access to all modes. Neither an averaged return at one port nor a trace restricted to visible states supplies it. The distinction can be tested. Under the full speed identity the triple on an orthonormal frame changes sign upon conjugation by any extra orthogonal letter. More generally

$$
\frac{1}{d}\sum_{j=1}^{d}\langle L_jg,\chi L_jg\rangle
=\left(\frac{6}{d}-1\right)\langle g,\chi g\rangle .
$$

The first three letters preserve the sign and all others reverse it. A nonzero unchanged response after these equally weighted launches forces $d=3$. Recovering a *single* chirality also needs the trace test or further information.

### A counterexample with no dark states under arbitrary words

Use Pauli matrices $X,Y,Z$. Take four or five matrices from the start of the list

$$
Z\otimes X,\quad Z\otimes Y,\quad Z\otimes Z,\quad
X\otimes I,\quad Y\otimes I
$$

as the $K_i$, tensor with the conserved bit, and launch $|0\rangle$ on the first factor times a Bell state on the last two. The first three operators together with the identity already span the four launch states with first factor zero. The fourth transfers them to the remaining four. This is a cyclic launch, all speeds agree and all means vanish. The pilot chirality for the first triple is $+1$, whereas the average chirality is zero. The example even has the smallest possible first factor for $d=4,5$ under the pilot and cyclic qubit conditions, by section 4.

## 3. An alternative using the conserved bit as an instrument

Let $\psi,\phi$ be Schmidt partners in the first factor, let $S$ be their span and $D=\mathrm{diag}(\sqrt p,\sqrt{1-p})$. Write $`Q(u)=P_S K(u)|_S`$ and $`C(u)=P_{S^\perp}K(u)|_S`$. For a unit direction the two waves $(g\pm L(u)g)/\sqrt2$ are orthogonal unit eigenvectors with signs $\pm1$. Tracing out the first factor leaves bit states

$$
 \rho_\pm(u)=D^2\pm DQ(u)^{\mathsf T}D .
$$

The transpose is in the Schmidt basis. The formula follows from $`K(u)^2|_S=I|_S`$. This is a joint measurement of wave sign and bit. The unconditional bit never changes under the motion.

* If the two bit states differ for every ray, $u\mapsto DQ(u)^{\mathsf T}D$ is an injective real-linear map to traceless Hermitian two-by-two matrices. Hence $d\le3$.
* A nonzero pilot triple $\langle g,L(u)L(v)L(w)g\rangle$ forces $d\ge3$. It is alternating because each adjacent repeat vanishes by the pilot equations. Reversing the order shows it is imaginary.
* Together these observations force $d=3$ with no all-mode speed condition and no spanning condition. If the bit distinguishes the two branches *perfectly* for every ray, its conditional states must be orthogonal pure states. Their equal mixture gives $D^2=I_2/2$, then $Q(u)^2=I_2$ on every unit ray. The equation $Q(u)^2+C(u)^\dagger C(u)=I_2$ forces $C(u)=0$. Thus cyclicity gives $m=2$.

Imperfect readout can leave extra sectors. Take $K_i=Z\otimes\sigma_i$ for three Pauli axes and a launch $(\sqrt p|0\rangle+\sqrt{1-p}|1\rangle)$ times a Bell pair. For $`0<p<1`$, the two chirality projections separate the sectors and the launch is cyclic. Both the signed pilot response and the minimum bit trace distance have magnitude $|2p-1|$. They can approach one while $m=4$ and the full trace response remains zero.

## 4. How far can spanning be relaxed by counting?

Let $c$ denote the complex codimension of $`\mathrm{span}_{\mathbb C}\{g,L_ig\}`$ in the full $2m$-dimensional sector.

**Sharp bound.** Under the pilot equations, cyclicity and a conserved qubit, $c\le2$ forces $m=2$ and $d=2$ or $3$. To distinguish the two a nonzero pilot triple suffices. Already $c=3$ allows arbitrarily large $d$.

**Proof.** The pilot equations on both Schmidt vectors imply

$$
 Q(u)^2+C(u)^\dagger C(u)=|u|^2I_2,\qquad
 pQ_{11}(u)+(1-p)Q_{22}(u)=0.
$$

Choose $p\ge1/2$ and write $t=\dim_{\mathbb R}\ker C$. If $C=0$ identically, cyclicity gives $m=2$. Each unit $Q$ is a Hermitian involution different from $\pm I_2$ by the mean condition. The map is an isometry into the three-dimensional Pauli space. One generator alone can produce at most two independent launch vectors, so $2\le d\le3$.

Suppose now $C$ is nonzero. There are three cases.

1. For $t=0$ the squared column norms of $C$ differ by

```math
 \|C\psi\|^2-\|C\phi\|^2=
 \big((p/(1-p))^2-1\big)Q_{11}^2\ge0 .
```

Thus the first column is injective over the reals, giving $d\le2(m-2)$. Since $c\ge 2m-1-d$, it follows that $c\ge3$.

2. For $t\ge1$ choose a unit $\nu\in\ker C$. The diagonal blocks of $K(\nu)$ are $Q(\nu)$ and $B_\nu$ on $S^\perp$, and $Q(\nu)$ has eigenvalues $\pm1$. For $u\perp\nu$, polarization on $S$ gives

```math
 \{Q(\nu),Q(u)\}=0,\qquad B_\nu C(u)=-C(u) Q(\nu).
```

In an eigenbasis of $Q(\nu)$, $Q(u)$ is off diagonal, so $C(u)^\dagger C(u)$ is scalar. The columns of $C(u)$ land in the two opposite eigenspaces of $B_\nu$. Each column is injective on $(\ker C)^\perp$, because they have equal norm there. Therefore
$$
 d-t\le2\lfloor(m-2)/2\rfloor .
$$
On $\ker C$ the map $Q$ is an isometry into the Pauli space, so $t\le3$. With $C\ne0$ we must have $m\ge4$. When $t=1$ the bound gives $c\ge m$.

3. For $t\ge2$, take orthonormal $\nu,\mu$ in the kernel. Every matrix $F$ in the complex span of the $C(u)$ intertwines both Pauli involutions with the negatives of $B_\nu,B_\mu$. This follows for all $u$ by subtracting its component on the chosen kernel direction. Hence $F^\dagger G$ commutes with both Pauli involutions for every pair $F,G$ in that span. It is scalar since the two involutions anticommute. An orthogonal basis for this matrix space therefore consists of scalar multiples of isometries with mutually orthogonal ranges. Its dimension is at most $\lfloor(m-2)/2\rfloor$. The launch and first derivatives lie in the four-dimensional $S\otimes\mathbb C^2$ plus at most that many lower components. Thus
$$
 c\ge 2m-4-\lfloor(m-2)/2\rfloor\ge3.
$$
This finishes the proof. ∎

At $m=2$, two axes $X,Z$ and the Bell launch give $c=1$. The two-axis model remains cyclic with any full-rank first reduced state polarized along $Y$. Minimum sector dimension alone does not pick three axes. At $m=3$ the same bounds give $d\le2$ whenever $C\ne0$. This verifies the minimality statement about the four- and five-axis examples.

For sharpness at unbounded $d$, choose even $m\ge4$ and identify the direction space with $\mathbb C^{m-2}$ regarded as real. Choose an antiunitary $J$ with $J^2=-I$ by pairing coordinates. Put

```math
 C(v)=[v,Jv],\qquad K(v)=
 \begin{pmatrix}0&C(v)^\dagger\\ C(v)&0\end{pmatrix}.
```

Launch a Bell pair on the upper two rows and the conserved bit. The two columns are orthogonal and of equal length, so the pilot equations hold. Combining $v$ and $iv$ over complex coefficients separates both lower columns and spans the entire lower sector. Applying one fixed nonzero $K(v)$ to that sector fills the upper four dimensions. Thus the model is cyclic, $d=2m-4$ and $c=3$. For $m>4$ there are zero-speed modes.

## 5. A test stable under small perturbations

Suppose $L(u)$ is nonsingular for every $u\ne0$. Let $P(u)$ project onto all positive eigenvalues. Choose any three-dimensional slice and its oriented unit sphere. Its first Chern number is

```math
 C_1=\frac{1}{2\pi i}\int_{S^2}\mathrm{tr}(P\,dP\wedge dP).
```

**If $C_1\ne0$, then $d=3$.** A fourth independent direction supplies a hemisphere in a three-sphere bounding the chosen sphere. The projection extends smoothly by the gap. Its integrand is closed since $dP$ is off diagonal for $P\oplus(I-P)$ and consequently $\mathrm{tr}(dP\wedge dP\wedge dP)$ is zero. Stokes' theorem gives the contradiction. Applying the same argument to a cylinder proves stability under deformations preserving the gap on the sphere. The sphere merely parametrizes rays.

On a three-plane with the all-mode speed identity, substitution of $P=(I+\sum n_jL_j)/2$ gives $C_1=\mathrm{tr}(L_1L_2L_3)/(2i)$. Thus section 2 only needs the common speed on that plane together with nonsingularity elsewhere. The sign convention gives $+1$ for the positive band of $X,Y,Z$. Tensoring a spectator bit doubles the flux.

This is an application of the established geometry of Weyl points. See [Elbistan on the unit Weyl charge](https://arxiv.org/abs/1605.00759) and [Fukui, Hatsugai and Suzuki on discrete Berry flux](https://arxiv.org/abs/cond-mat/0503172). The finite mesh check uses determinant phases of overlapping positive-energy frames. The proof uses the smooth projection.

### Why the gap on one slice is insufficient

An explicit four-direction counterexample even preserves the pilot conditions, a conserved qubit and cyclicity. Work before tensoring the conserved bit with five rows $0,1,2,3,4$, each carrying a two-component spin. Set $V=(X,Y,Z,I_2)$ and $\epsilon_{1234}=1$. Use Hermitian blocks

```math
 (K_a)_{00}=0,\qquad (K_a)_{0b}=(K_a)_{b0}=\delta_{ab}I_2,\qquad
 (K_a)_{bc}=i\sum_{\ell=1}^4\epsilon_{abc\ell} V_\ell,
```

for $a,b,c=1,\ldots,4$. The pilot is a Bell state on row zero and the conserved bit. Antisymmetry gives the pilot equations. With $B=\sum_a K_a^2$, direct block multiplication gives the row-zero projection $(B-5I)(B-13I)/9$. Compressing three-letter products to this row supplies all the $V_\ell$ up to signs and factors of $i$. Single letters then move the full row-zero span to all other rows. Hence the pilot is cyclic.

On the first three axes simultaneous rotations of the three vector rows and spin conjugate the pencils into one another, by the rotation covariance of $\epsilon$ and the Pauli matrices. At the north pole $A=K_3$ obeys $(A^2-I)(A^2-4I)=0$, so this sphere is gapped. Its positive projector is $P_N=I/2+(7A-A^3)/12$. Write $J_z$ for $Y$ acting on rows 1 and 2, zero on other rows, plus $Z/2$ on spin. Then $\partial_\varphi P=-i[J_z,P]$. Substitution gives $\mathrm{tr}(P[\partial_\theta P,\partial_\varphi P])=-i\partial_\theta\mathrm{tr}(P J_z)$, and hence

$$
 C_1=\mathrm{tr}((2P_N-I)J_z)=-3
$$

before tensoring the conserved bit. The last equality follows from $\mathrm{tr}((7A-A^3)J_z)=-18$, checked by block multiplication. Nevertheless $K_1+K_4$ kills $(|2\rangle+i|3\rangle)\otimes(1,1)^{\mathsf T}$. A missed direction closes the gap. This example also has a nonzero mixed triple, so a raw triple trace without the full speed identity cannot replace the flux test.

## What is left to explain?

The dimension selected here is the number of independent directions in a real-linear slow pencil. Equating it with the number of spatial directions of the world requires an independent account of that pencil and access to the complete sector. A dark branch-sign direction, a cancelling chirality or an unobserved zero-speed mode each defeats a different inference.

# Which four-state wave can carry a rest mass?

**A conditional classification and an interference test.** Two waves can agree on every unperturbed pilot speed yet respond differently when three pulses are ordered. In the four-state model below, that response decides whether a Hermitian rest term can open the same symmetric gap in every direction. A further two-pulse experiment distinguishes a genuine gap of this kind from a convincing imitation on a single launch.

The dimension count uses the hypotheses of the Lean theorem `Direction.two_records`. The classification and tests here are proofs on paper, with [numerical examples](hand.py) and [output](hand.txt). The Clifford mass criterion is established mathematics. See [Boettcher, supplemental discussion of Dirac, Majorana and Weyl masses](https://arxiv.org/pdf/1907.05354#page=4). Here we connect that criterion to a specified launch, accessible ordered amplitudes and a record that is supposed to survive.

## 1. What is assumed

Let $L(u)$ be a real-linear Hermitian pencil in $d\ge2$ real directions. Every $L(u)$ with $u\ne0$ is invertible. One fixed binary record splits the slow space into two nonempty orthogonal sectors that all $L(u)$ preserve. Both components of a unit launch $g$ are nonzero. The total complex dimension is at most $d+1$. Assume

$$
 L(u)^2g=q(u)g,\qquad \langle g,L(u)g\rangle=0.
$$

Thus $`q(u)=\|L(u)g\|^2`$ is positive definite. The metric used below is its polarization. No coordinates were needed to define it.

The dimension theorem gives $d=3$ and two complex dimensions in each sector. Here is a short account of that step. In a sector of dimension $r$, take its nonzero pilot component $p$ and write $K$ for the restricted pencil. The map $(u,t)\mapsto K(u)p+itp$ is injective over the reals by Hermiticity and invertibility. Hence $d+1\le2r$. The total budget forces equality in each sector. Since $2d>2r$, there are $u\ne0,w$ with $D=K(u)+iK(w)$ killing $p$. Polarization of the pilot equation shows that $D K(v)p$ always lies on the complex line of $p$. The first map is onto, so $D$ has rank at most one. Then $2K(u)=D+D^\dagger$ has rank at most two, giving $r\le2$ and the stated dimensions.

In either two-dimensional sector, the Cayley–Hamilton identity implies

```math
 (\mathrm{tr}\,K(u))K(u)p=(q(u)+\det K(u))p .
```

If $p$ were an eigenvector for every $u$, its eigenvalue would be real-linear and vanish in a nonzero direction. Thus some open set has $K(u)p$ independent of $p$. The trace vanishes there and therefore everywhere. It follows that $K(u)^2=q(u)I$ **on the whole sector**.

Choose oriented orthonormal coordinates for $q$. Write $\sigma=(X,Y,Z)$ for the Pauli matrices. Each traceless block is an orthogonal image of $u\cdot\sigma$, since squaring gives $|u|^2 I$. A unitary spin basis change implements any proper rotation, as follows by multiplying out $\exp(-i\theta n\cdot\sigma/2)$. Consequently the two blocks can be put simultaneously in the form

```math
 L_i=\Gamma\otimes\sigma_i,\qquad
 \Gamma=\mathrm{diag}(\eta_1,\eta_2),\qquad \eta_a\in\{+1,-1\}.
```

The two orientation signs are invariant under changes of spin basis. Reversing the common orientation changes both signs.

## 2. The pilot and the spin

Write $`g=\sqrt w\,|1\rangle p+\sqrt{1-w}\,|2\rangle r`$ in the aligned basis, with unit spinors $p,r$. Their real Bloch vectors $n_1,n_2$ have length one. The mean condition becomes $w\eta_1 n_1+(1-w)\eta_2 n_2=0$. Necessarily

$$
 w=\tfrac12,\qquad n_2=-\eta_1\eta_2 n_1.
$$

Equal signs give orthogonal spinors and a maximally entangled pilot. Opposite signs give proportional spinors and a product pilot in this aligned basis. Conversely, these forms give all allowable launches.

For cyclic $(i,j,k)$ define the canonical rotation generators

$$
 S_i=\frac{[L_j,L_k]}{4i}=\tfrac12 I\otimes\sigma_i .
$$

They obey $[S_i,S_j]=iS_k$, $[S_i,L_j]=iL_k$ and $\sum S_i^2=3I/4$. A full turn gives $-I$. In sector $a$, a mode of $L(n)$ of sign $e=\pm1$ for a unit $n$ has $S\cdot n=e\eta_a/2$. Thus the two positive-frequency branches have equal or opposite helicities in this canonical rotation action. This statement concerns spinor transformations. Identifying actual spatial rotations of a physical system, its particles and its statistics needs more input. Extra rotations of a commuting internal label are possible unless separately constrained.

## 3. Which case is observed?

Measure the imaginary ordered amplitudes

```math
 A_i=\mathrm{Im}\,\langle g,L_jL_k g\rangle
 \quad ((i,j,k)\ \text{cyclic}),\qquad
 B=\mathrm{Im}\,\langle g,L_1L_2L_3g\rangle.
```

Since $L_jL_k=i I\otimes\sigma_i$ and $-iL_1L_2L_3=\Gamma\otimes I$,

$$
 A=\tfrac12(1-\eta_1\eta_2)n_1,\qquad
 B=\tfrac12(\eta_1+\eta_2),\qquad |A|^2+B^2=1.
$$

| Signs | Length of pair response | Triple response | Symmetric positive rest gap possible |
|---|---:|---:|---|
| $+,+$ | 0 | $+1$ | No |
| $-,-$ | 0 | $-1$ | No |
| $+,-$ or $-,+$ | 1 | 0 | Yes |

Averaging the triple over a maximally mixed sector gives the same $B$ here because the pilot weights are equal. The mixed pair averages always vanish. The pair test needs the pilot.

**Pulse convention.** Use a unit pulse $U_i=\exp(-i\pi L_i/2)=-iL_i$. For a word of length $\ell$ let $W=i^\ell U_{i_1}\cdots U_{i_\ell}$, rightmost first. A balanced coherent comparison of rest with $-iW$ gives probability $`\|g-iWg\|^2/4=(1+\mathrm{Im}\,\langle g,Wg\rangle)/2`$. The order, phase reference and access to the generators matter. The unreferenced probability of a unitary output cannot supply this sign.

## 4. When the gap exists and which record is lost

Let $H(u)=L(u)+M$ with a fixed complex-linear Hermitian $M$. Require a symmetric dispersion at every momentum, in units with $\hbar=1$,

$$
 H(u)^2=(q(u)+m^2)I,\qquad m>0 .
$$

Taking $u=0$ and then the linear term gives $M^2=m^2I$ and $`\{L_i,M\}=0`$. Hence $M$ commutes with every pair product, so $M=D\otimes I_2$ for a Hermitian two-by-two matrix $D$ satisfying $`\{\Gamma,D\}=0`$. Equal handedness makes this impossible. For opposite handedness the complete family in the original sector basis is

```math
 D=m\begin{pmatrix}0&e^{-i\alpha}\\e^{i\alpha}&0\end{pmatrix}.
```

Both energy signs occur twice. The phase depends on the phase conventions for the two sectors. No value of $m$ has been selected. This classification concerns a constant additive Hermitian term and the stated dispersion. More general couplings, antilinear equations and additional fields are outside it.

**The old label changes coherently.** For opposite signs, $\Gamma\otimes I$ is the binary record up to sign. Its commutator with $M$ has norm $2m$. For an initial state in either record sector, put $E=\sqrt{q(u)+m^2}$. From $\exp(-itH)=\cos(Et)I-iH\sin(Et)/E$ the probability of reading the other sector is

$$
 P_{\rm flip}(t,u)=\frac{m^2}{E^2}\sin^2(Et).
$$

At rest it reaches one at $t=\pi/(2m)$. The evolution is reversible. What fails is conservation of that fixed record. In fact, any operator commuting with all $H(u)$ must commute with all $L_i$ and with $M$. The pair products leave only the first factor free. Commutation with $\Gamma$ forces that factor to be diagonal, and commutation with $D$ forces it to be scalar. A label conserved at a single momentum is a weaker requirement.

**Minimum cost of a separate conserved bit.** For any finite enlargement satisfying the same all-mode dispersion, each conserved sector must itself carry three anticommuting Hermitian involutions $L_i$ and a fourth $M/m$. The chirality involution $-iL_1L_2L_3$ commutes with all $L_i$. The mass swaps its two eigenspaces bijectively. Each eigenspace has even dimension because $L_2$ exchanges the two eigenspaces of $L_1$ there. Each conserved sector therefore costs at least four complex states. Two sectors cost at least eight. Doubling one four-state massive solution with a spectator qubit attains the bound. To retain the old labels on the original massless inputs, give each label its own opposite-handed partner. The conserved label identifies the copy. Chirality still flips inside each copy. Eight states exceed the original four-state budget.

## 5. One extra launch tests the whole dispersion

A pilot can give the right frequency on every ray and still miss an error in the rest term. The following test classifies those errors.

**Theorem.** For a candidate $M$ and $m>0$, suppose only that

$$
 H(u)^2g=(q(u)+m^2)g.
$$

Testing this vector equation at zero and on three axes suffices. The residual on $g$ is affine in $u$ because $L(u)^2=q(u)I$. Choose $n=A$ when $|A|=1$, and any unit $n$ otherwise. Choose unit $v\perp n$. Prepare $k=L(v)L(n)g$ using the two massless pulses. Put

$$
 \delta=\langle k,Mk\rangle-\langle g,Mg\rangle .
$$

Then $`\delta=\mathrm{tr}\,M`$ with the **unnormalized** trace, and

$$
 \delta=0 \quad\Longleftrightarrow\quad
 H(u)^2=(q(u)+m^2)I\ \text{for every }u .
$$

The mean rest shift of a state $f$ is $`-\partial_t\mathrm{Im}\,\langle f,e^{-itM}f\rangle`$ at zero. The test requires access to this phase sensitivity, to the massless pulse sequence and to the pilot vector condition. For example the latter follows from measuring zero squared residual $`\|(H^2-E^2)g\|^2`$, which involves the fourth moment. A mean energy estimate alone is insufficient.

### Proof for equal signs

Set $h=Mg$. The pilot equations give $M^2g=m^2g$ and $M L_i g=-L_i h$. Now $g,L_1g,L_2g,L_3g$ are orthonormal by the pair response and the zero means. Expand $h=ag+\sum z_i L_i g$ with $a$ real. Hermiticity in the entries between the pilot and each letter gives $\bar z_i=-z_i$. For cyclic $(i,j,k)$ the entry between letters $i,j$ is $-i\eta_1 z_k$ and the reversed entry is $i\eta_1 z_k$. Hermiticity therefore also gives $\bar z_k=z_k$. All $z_i$ vanish, leaving precisely

$$
 M=a(2|g\rangle\langle g|-I),\qquad a=\pm m .
$$

This reflection passes the pilot equation. Every perpendicular pair launch is orthogonal to $g$, so $`\delta=-2a=\mathrm{tr}\,M\ne0`$. Section 4 excludes a full symmetric gap.

### Proof for opposite signs

Now $g=d_0\otimes p$ for a unit record vector $d_0$ with equal weights. Put $d_1=\Gamma d_0$. In this record basis $\Gamma=X$. The spinor $p$ is positive along $n=A$. Put $p_\perp=(v\cdot\sigma)p$. The four orthogonal unit states are

$$
 g=d_0p,\quad f=d_1p,\quad j=d_1p_\perp,\quad k=d_0p_\perp ,
$$

with tensor signs suppressed. Indeed $L(n)g=f$, $L(v)g=j$ and $L(v)L(n)g=k$.

The operator $L(v)+iL(n\times v)$ kills $g$ and has kernel precisely $`\mathrm{span}\{g,f\}`$. Since $ML_i g=-L_iMg$, it also kills $Mg$. Thus $Mg=ag+ib f$ with $a,b$ real, where the coefficient of $f$ is purely imaginary by Hermiticity and $Mf=-L(n)Mg$. Also $a^2+b^2=m^2$. The same relations give

$$
 Mf=-ibg-af,\qquad Mj=-ibk-aj .
$$

Hermiticity fixes the last column except its real diagonal. Consequently **every** candidate passing the pilot test is

$$
 M=(aZ+bY)\otimes I+\lambda |k\rangle\langle k|,
 \qquad \lambda\in\mathbb R
$$

in the $d_0,d_1$ basis, and every such candidate passes. The shift $`\delta=\lambda=\mathrm{tr}\,M`$ measures the only free error. Its absolute value is the operator norm of the difference from the displayed symmetric solution with $\lambda=0$. This proves the theorem. ∎

Two practical consequences follow.

* On a fixed ray the entire evolved pilot $\cos(Et)g-i\sin(Et)H(u)g/E$ is independent of $\lambda$. Waiting longer or changing the ray between separate fresh trials cannot expose this error. Two pulses within the same trial can.
* A fixed measurement schedule also works. Average the rest-shift difference from $g$ over $L_2L_3g,L_3L_1g,L_1L_2g$. In the equal case every difference is $\delta$. In the opposite case the squared overlaps with $k$ are $1-n_i^2$ for the three respective axes. The average is $(2+B^2)\delta/3$ in both cases. It vanishes exactly when the full dispersion holds.

The [example calculation](hand.txt) includes a hidden rest shift of $0.37$. All fixed-ray pilot checks pass while the squared-dispersion error on the full sector has operator norm about $0.56$ at the stated momentum. The second launch measures the missing $0.37$ directly. These are model calculations. Testing nature requires physical identification and calibration of the modes, record, pulse controls and phase reference.

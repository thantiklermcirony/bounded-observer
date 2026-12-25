# Can a balance at rest select the Dirac matrices?

**R174 · Free quantum matter** · [Guide](README.md) · [Exact matrix checks and lattice calculation](spin.py) · [Transcript](spin.txt)

Imagine a laboratory that can prepare matter and a missing particle in a filled band. The two can carry opposite momenta, yet the quantity weighed by the support might still move. Suppose the laboratory sees no such movement, even when it changes the spin components and relative phases. How much does this constrain the wave equation?

**In a specified class, a balance of unknown composition forces the Dirac anticommutators.** A divergence added to the density changes its first moment. Even this freedom cannot repair a wrong propagation matrix in that class. Each irreducible block acquires a quadratic dispersion, an undetermined gap and a possible constant energy offset. Separate blocks can retain different speeds unless their weights are tied together.

There is a second route. If the weighed quantity is independently calibrated as energy, ordinary measurements within each band suffice. Then even the first spatial derivative in the wave equation can be deduced within a finite differential class. Both routes require extensive preparation and readout assumptions. The familiar anticommuting matrices go back to [Dirac's wave equation](https://doi.org/10.1098/rspa.1928.0023). The question here is what other inputs can imply their algebra.

## 1. The model and the precise claim

Use translation coordinates, set $\hbar=1$ and take finitely many complex internal components. The internal scalar product is positive. Momentum $p$ is a covector and $X^i=i\partial_{p_i}$. We supply no spatial inner product. Begin with a translation-invariant free generator and a candidate balance,

$$
 H(p)=M+A(p),\qquad Q(p)=Q_0+C(p),\qquad
 A(p)=p_i A^i,\qquad C(p)=p_i C^i.
$$

All coefficient matrices are Hermitian. Require $A(p)\ne0$ for every nonzero direction $p$. This means each spatial direction occurs somewhere in the generator. Invertibility of $A(p)$ will follow. The density and its first moment have the forms

```math
 \rho=\mathrm{Re}\big[\psi^\dagger Q(-i\partial_x)\psi\big]
            +\partial_i(\psi^\dagger D^i\psi),\qquad
 R^i=\tfrac12\{X^i,Q\}-D^i.
```

Here $D^i$ are arbitrary constant Hermitian matrices. This allows every real translation-invariant sesquilinear density with at most **one spatial derivative in total**. Splitting the coefficient of $\psi^\dagger\partial_i\psi$ into Hermitian and anti-Hermitian parts gives the divergence and the symmetrized derivative, respectively. Products of two differentiated fields, pairing terms and nonlocal readouts lie outside this class.

Use the following test. The initial rate of the first moment vanishes on all tested preparations of **zero mean momentum**. Rates and momenta are expectation values. The test needs access to translated preparations and compensating momenta. Section 2 specifies two sufficient versions, including one entirely within the neutral fermionic sector. Require a nonzero response to moving preparations, denoted by $B\ne0$ below. Zero drift on complete mechanical returns alone supplies no such dipole measurement. A return calibration or a direct reading at intermediate times is necessary.

**Conclusion.** In the neutral version there can be a fixed momentum origin $p_c$ invisible to the test. Put $k=p-p_c$. The full one-body test has $p_c=0$. After one overall choice of sign for the balance, there is a symmetric positive definite map $B$ from covectors to vectors and constant Hermitian matrices $W>0,N,F$ such that

```math
 \begin{aligned}
 H(p)&=N+F+A(k), & Q(p)&=W(F+A(k)),\\
 \{A(u),A(v)\}&=2(u_iB^{ij}v_j)W^{-1},&
 \{A(u),F\}&=0 .
 \end{aligned} \tag{1}
```

The matrices $W,N$ commute with each other, $F$ and every $A^i$. Every $D^i$ commutes with $H(p)$ for all momenta. Consequently $F^2$ also commutes with the generator. On a joint block with $W=wI$, $N=nI$, $F^2=m^2I$,

$$
 \boxed{\ (E-n)^2=m^2+k_iG^{ij}k_j,\qquad G=B/w.\ } \tag{2}
$$

For an irreducible family $M,A^1,\ldots,A^d$ these three scalar labels are common throughout, since their spectral subspaces are invariant. Conversely (1) and the stated commutations give conservation and first-moment rate $Bk$ on one-body amplitudes. A constant offset in that rate cancels on neutral states. This is a classification in the given class.

### An alternative starting point for the generator

There is a way to replace the affine ansatz for $H$ by a strict signal condition. It applies to the **full** free field propagator, before projecting onto a positive band. Suppose $U(t)$ is the Fourier multiplier $e^{-itH(p)}$ with continuous Hermitian $H$ of at most polynomial growth. For every compact input supported in $S$ suppose its output at sufficiently small $t>0$ is supported in $S+tK$, for one bounded closed set $K$ of velocities and a common short time range. Its shape is arbitrary.

First the distribution kernel of the generator is supported at zero. Indeed pair $U(t)$ with a smooth detector supported away from the origin and take the input to be a smooth approximate delta with sufficiently small compact support. The pairing is zero for all sufficiently small positive times. Differentiating at zero and then shrinking the input to a delta gives the claim. Polynomial growth and rapid decay of the detector's Fourier transform justify both limits.

For completeness the kernel depends on only finitely many derivatives of a detector at zero. On any fixed compact detector region the pairing is bounded by a constant times the supremum of derivatives up to some finite order $r$, by Fourier integration by parts enough times to dominate the growth of $H$. If those derivatives all vanish at the origin, multiply the detector by a cutoff equal to one near zero and supported in a ball of radius $\epsilon$. The pairing is unchanged by the support statement. Taylor's formula and the cutoff derivative bounds $O(\epsilon^{-j})$ make every derivative through order $r$ tend uniformly to zero. Hence the pairing vanishes. A linear function of finitely many derivatives at one point has polynomial Fourier symbol. The balls here serve only to shrink test functions in a chart.

Now let $u$ be a spatial covector, $c(u)=\sup_{v\in K}u_i v^i$ and $Y=u_i X^i$. For a normalized compact packet the probability past $Y>s$ after time $t$ is at most the initial probability past $Y>s-tc(u)$. Split the input at this latter plane. The part behind it cannot reach the detector, and unitarity bounds the contribution of the remaining part. This tail inequality implies $\langle Y\rangle_t-\langle Y\rangle_0\le t c(u)$ by integrating the cumulative probabilities. The opposite direction gives the lower bound. Differentiating at zero yields

$$
 -c(-u)I\ \le\ \partial_u H(p)\ \le\ c(u)I .
$$

To pass from expectations to this matrix inequality use arbitrarily wide compact envelopes modulated at any momentum, in any internal direction. The derivative is a polynomial, and the Fourier envelopes concentrate with rapidly decaying tails. A bounded polynomial is constant. Thus $H$ is affine as required.

For affine $H$ the norm density obeys $\partial_t(\psi^\dagger\psi)+\partial_i(\psi^\dagger A^i\psi)=0$. Integrating over a moving half-space shows no leakage through its forward plane at speed $\lambda_{\max}(A(u))$ in direction $u$. After (1) the maximum absolute characteristic speed in direction $u$ on a block is $\sqrt{u_iG^{ij}u_j}$. The finite propagation premise supplies no spherical cone. An approximate speed limit with small tails would require another argument.

## 2. How a rest test becomes a matrix identity

The desired identity, initially on a momentum patch, is

```math
 [H,Q]=0,\qquad
 J^i=\tfrac12\{A^i,Q\}-i[H,D^i]=(B^{ij}p_j+h^i)I. \tag{3}
```

The constant vector $h$ vanishes in the first version below. Indeed $i[H,X^i]=A^i$ and before conservation the rate $i[H,R^i]$ also contains $`\{X^i,i[H,Q]\}/2`$. Translation by $a$ adds $a^i Q$ to the dipole, so translating a preparation without changing its rate gives conservation of the integrated balance.

### Full one-body amplitudes

One mathematical test allows arbitrary smooth compact initial spinors in position, scaled to any norm. Equivalently use normalized spinors and multiply expectation values by squared norm. Both momentum and the instantaneous rate add on disjoint supports by locality. A real envelope times a plane wave and a fixed unit spinor gives any prescribed mean momentum. Add a disjoint opposite packet, translate the first packet alone, then compare the two zero-momentum readings. This gives conservation on each packet. A common compensator shows that rate depends only on momentum. Disjoint sums give additivity and scaling gives real homogeneity. Thus rate equals $BP$. Polarization of the quadratic forms gives (3) with $h=0$. Constant-coefficient differential identities on compact tests are identities of their polynomial symbols.

The signed generator generally extends to negative energies. Arbitrary spinors in this test cannot simply be declared positive-energy one-particle preparations. The next version addresses that distinction.

### Neutral fermions with a filled reference

Assume free fermionic statistics. On a small open momentum ball let $H$ have both positive and negative spectral subspaces separated from zero. Use the reference with negative modes occupied and positive modes empty. Work with vacuum-subtracted matrix elements of quadratic observables on finite smooth particle and hole packets supported inside the ball. Elsewhere a stationary filling can be fixed and left untested. For a one-body form $T$, write its normal-ordered version as $\widehat T$. In an orbital basis this is the quadratic expression $\sum T_{ij}a_i^\dagger a_j$ with the reference contraction removed. The following arguments involve finite transition matrix elements. They require no finite value for the energy or position of an infinite filled sea.

A particle in a positive mode contributes its one-body value. A hole subtracts the value of the removed negative mode. The vacuum-to-pair transition samples the positive-to-negative block, up to a sign fixed by ordering the two operators. These statements follow by moving the annihilation operators through the occupied orbitals. Free evolution preserves the reference splitting and transforms one-body forms by $e^{itH}T e^{-itH}$, so the rate form is $\widehat{i[H,R^i]}$. Particle and hole energies above the reference are positive. Pointwise positivity of $\rho$ is unnecessary.

Here is one sufficient access condition **using pure states only**.

1. Allow arbitrary superpositions of the vacuum and one particle-hole pair, including finite sums of smooth pair packets, and their small spatial translations. Allow an additional two-pair state as a coherent momentum compensator with either relative sign. All these states have charge zero and even parity. This does require coherence between different numbers of pairs. The distinction from superpositions across parity sectors matters in [fermionic state models](https://arxiv.org/abs/2201.04553).
2. For a normalized vacuum-plus-pair state $s$ with mean momentum $P$, take a normalized two-pair state $t$ of mean momentum $-\lambda P$ for some small $\lambda>0$. The two sectors are orthogonal and momentum has no cross term. Both $(\sqrt{\lambda}s\pm t)/\sqrt{1+\lambda}$ have zero mean momentum. Average their zero rates. With $j$ denoting the expectation of the dipole rate this gives $\lambda j(s)+j(t)=0$. Thus $j(s)$ depends only on $P$. Small arbitrary compensators exist under the packet hypothesis. Choose two distinct packet centers in the ball, one particle and one hole around each. Move one particle center slightly. Use symmetric envelopes, smooth normalized band frames and disjoint momentum supports within each species.
3. The dependence is linear near zero. For any two small momenta choose one-pair states with those means on disjoint momentum supports, so their overlap and momentum cross terms vanish. Superpose them with amplitudes $\sqrt{r},\pm\sqrt{1-r}$ and average the two readings. This proves preservation of every convex combination of the two means. The function vanishes at the origin, hence equals $BP$ locally. For any one-pair state of momentum mean $P$, add vacuum with either relative sign and small pair probability $s$. The mean is $sP$ and the sign average of the rates is $s$ times the original rate. This extends $BP$ to larger allowed one-pair momenta. Every mean of a vacuum-plus-pair state lies in the difference of the open momentum ball with itself and is realizable by a pure pair. The common compensator then covers those superpositions too.
4. Translation now gives $\langle\widehat{i[H,Q]}\rangle=0$ throughout this family. A bare Hermitian form $T$ invisible on the vacuum-plus-pair states must be $cI$ on the tested ball. Vacuum-pair interference kills the off-diagonal blocks. For every normalized positive packet $u$ and negative packet $v$ the remaining condition is $\langle u,Tu\rangle-\langle v,Tv\rangle=0$. Independent variation and polarization make both blocks the same scalar. The finite-dimensional trace of $i[H(p),Q(p)]$ vanishes pointwise, forcing that scalar to vanish. Applying the same argument to $J^i-B^{ij}p_j I$ leaves $h^iI$.

The scalar $h^iI$ counts net charge after vacuum subtraction. It vanishes from every neutral reading. One appropriately calibrated nonzero-charge comparison can determine it. Equations (3) are polynomial identities, so exact agreement on the open ball suffices. Neither arbitrary coherent control nor zero **mean** momentum follows from a protocol restricted to sharp total momentum, incoherent populations or individual classical returns.

## 3. Proof for an unknown local density

Write $qBp=q_iB^{ij}p_j$, $b(p)=pBp$ and $D(p)=p_iD^i$. First keep only the highest degrees in (3). They give

$$
 [A(p),C(p)]=0,\qquad
 A(p)C(p)-i[A(p),D(p)]=b(p)I .
$$

In a joint eigenbasis the commutator has zero diagonal. Therefore $A(p)C(p)=b(p)I$ and $[A(p),D(p)]=0$. If $b$ vanished identically, a nonzero eigenvector of $A(p)$ with nonzero eigenvalue would be killed by $C(p)$. Evaluating the linear part of $J^i$ on this vector gives $Bp=0$ for every $p\ne0$, contradicting the response. Thus there is an open set where $b(p)\ne0$.

**Removing the divergence at leading order.** On that set $C(p)=b(p)A(p)^{-1}$. Polarizing $[A(p),D(p)]=0$ rewrites the linear part of (3) as

```math
 \tfrac12\{A(q),C(p)\}+i[A(q),D(p)]=(qBp)I .
```

Diagonalize $A(p),C(p),D(p)$ together, with entries $a_s,c_s,d_s$. Each off-diagonal entry of $A(q)$ is multiplied by

$$
 (c_s+c_t)/2+i(d_t-d_s).
$$

A nonzero entry requires both real coefficients to vanish separately. Consequently $[A(q),D(p)]=0$ for all $p,q$ by linearity. Multiply the remaining identity on both sides by $A(p)$ to obtain

```math
 \tfrac12\{A(q),A(p)\}=(qBp)\frac{A(p)^2}{b(p)}. \tag{4}
```

**Recovering the spatial form.** Define $g(q,p)=\mathrm{tr}(A(q)A(p))$. This is positive definite by the directional hypothesis and Hermiticity. Tracing (4) gives $`Bp=g p\, b(p)/g(p,p)`$ on the open set. A linear map $g^{-1}B$ that sends each vector in an open set into its own span is scalar. Indeed the two-by-two minors expressing collinearity vanish polynomially everywhere, and addition of independent vectors equates the eigenvalues. Thus $B$ is a nonzero multiple of $g$. Choose the overall sign of $Q,D,B,h$ so that $B>0$.

Exchange $q,p$ in (4). For $qBp\ne0$ their matrices $A(p)^2/b(p)$ agree. Any two nonzero directions admit a third nonorthogonal to both. Hence one constant positive matrix $W^{-1}=A(p)^2/b(p)$ works for all directions. It commutes with all $A(p)$ and $D^i$, and $C(p)=W A(p)$.

**Removing the constant term and finding the mass.** Since $B$ is invertible put $p_c=-B^{-1}h$. Use $k=p-p_c$ and, in the rest of this proof, denote the recentered constants $H(p_c),Q(p_c)$ by $M,T$. Fix a nonzero $k$ and abbreviate $A=A(k),C=C(k),D=D(k),b=b(k)$. The remaining equations are

```math
 [M,T]=0,\qquad [M,C]+[A,T]=0,\qquad
 \tfrac12\{A,T\}=i[M,D].
```

In the eigenspaces of $A$, with distinct nonzero eigenvalues $a,r$, the middle equation gives

$$
 T_{ar}=-\frac{b}{ar}M_{ar}\quad (a\ne r).
$$

Hence every off-block contribution to the $aa$ block of $[M,T]$ cancels, giving $[M_{aa},T_{aa}]=0$. The last equation within this block reads $aT_{aa}=i[M_{aa},D_{aa}]$. Multiply by $T_{aa}$ and take a trace. Cyclicity yields $`a\mathrm{tr}\,T_{aa}^2=0`$, so $T_{aa}=0$.

Diagonalize $D$ within the $A$ blocks. Between distinct blocks each entry of $M$ must obey

$$
 \left(-\frac{(a+r)b}{2ar}-i(d_t-d_s)\right)M_{st}=0.
$$

Thus only opposite eigenvalues can be connected across blocks, and their connected entries have equal $D$ eigenvalues. Combined with the diagonal-block result this gives $[M,D]=0$, $`\{A,T\}=0`$ and $[M,A^2]=0$. The argument holds in every direction. Now $W$ commutes with $M,T$, and setting $F=W^{-1}T$, $N=M-F$ gives $[N,A(k)]=0$ by the middle equation. Also $[N,F]=0$. This proves (1). It explains why freedom to improve the density cannot rescue the wrong matrices.

In the centered test a useful way to certify nonzero response is to see nonzero integrated weight on a dispersing band. On a smooth isolated band of eigenvalue $e$ and spectral projection $\Pi$, differentiating $H\Pi=e\Pi$ gives $\Pi A^i\Pi=(\partial_i e)\Pi$. Equation (3) then gives $\Pi J^i\Pi=(\partial_i e)\Pi Q\Pi$. If this is nonzero and $h=0$, then $B\ne0$. In the neutral test one needs a response varying with momentum, since a pure charge current can be invisible.

## 4. Energy calibration allows a weaker coherence test

Here is a separate implication. Assume an independently calibrated energy dipole with symbol $`\{X^i,H\}/2-D^i(p)`$ for any smooth Hermitian improvement. Let $H(p)$ be any finite-dimensional Hermitian **polynomial** in momenta. This is the translation-invariant finite spatial differential class. Use one common centered rate law on every regular band on the same open patch, including every occupied band via its holes. The hypothesis concerns diagonal measurements only. For example it follows if all convex mixtures of independently resolved excitations with zero mean momentum have zero mean rate, with mean momenta spanning a neighborhood of zero. Pairing with a common compensating mixture gives dependence only on the mean, and mixing gives linearity. This version expressly tests mixtures. An individual zero-momentum eigenstate would give far less information.

For an eigenvalue $e(p)$ the particle rate is $`e\,\partial_i e`$, since the projected commutator with $D^i(p)$ vanishes. For a removed occupied mode both this rate and its momentum change sign. The resulting equation in either case is

$$
 \partial_i(e^2/2)=B^{ij}p_j .
$$

This makes $B$ symmetric. Work on a connected open subpatch of constant spectral multiplicities. Such a subpatch exists by taking a point with the largest number of distinct eigenvalues and keeping its separated clusters apart. There each eigenvalue is smooth, for instance by tracing $H$ against its cluster projection obtained by a resolvent contour. Each $e^2-b(p)$ is constant. Hence

$$
 \mathrm{tr}\big(H(p)^2-b(p)I\big)^2=\mathrm{constant}.
$$

The left side is a polynomial identity on an open set, hence everywhere. It is the sum of squared absolute values of entries of a Hermitian polynomial matrix. Every entry is bounded over real momentum space and therefore constant. Thus $H^2=H(0)^2+b(p)I$. If the degree of $H$ exceeded one, its top Hermitian part would have identically zero square and itself vanish. This proves affineness. Comparing coefficients gives

```math
 \{A^i,A^j\}=2B^{ij}I,\qquad \{A^i,M\}=0.
```

Positivity of $B$ holds in every active direction. All blocks share the same spatial form **even if the pencil is reducible**. If the only available diagonal law contains a common neutral charge intercept, the same argument works in recentered momenta for invertible $B$.

The polynomial restriction matters. The single positive branch $H=\sqrt{m^2+b(p)}$ passes the centered energy-rate test and carries no spin matrices. A nonlocal momentum-dependent unitary rotation of a Dirac Hamiltonian can also preserve all the slopes. An unmeasured direct summand may have an arbitrary generator. A finite patch of data with errors requires independent degree and error control before the polynomial argument gives a useful bound.

## 5. Spin, signs and interactions

**Spin in three active directions.** Choose an orthonormal covector frame for the *derived* $G$ on one block. Write $\alpha_j=A(e_j)$ in that frame. For cyclic $i,j,k$ take $S_i=-i\alpha_j\alpha_k/2$. Moving the anticommuting matrices past one another gives

$$
 S_i^2=I/4,\quad [S_i,S_j]=iS_k,\quad
 [S_i,\alpha_j]=i\alpha_k,\quad [S_i,F]=0.
$$

Also $[S_i,\alpha_i]=0$ and $\exp(-2\pi i S_i)=-I$. This gives an internal spin-half rotation action compatible with propagation. Additional spectator representations may change the total physical angular momentum. The spatial dimension, the fermionic statistics used in Section 2, the particle inventory and the identification of laboratory rotations remain inputs or separate questions.

**Sign and stability.** A nonzero Hermitian first-order symbol cannot be positive for every real momentum on arbitrary spinors. Pick a vector with nonzero expectation of one $A^i$ and reverse a large momentum in that direction. The filled reference in Section 2 supplies positive excitation energies. For (2), $`|n|<m`$ suffices to align the signs of $Q$ with those of $H$ everywhere on a gapped block, so particle and hole weights above that reference are positive. A chemical offset that moves a band through the filling level needs a new occupation analysis. An offset $n$ in energy and an origin $p_c$ in momentum are distinct ambiguities.

**Different speeds can really pass.** In two spatial coordinates write $X,Y,Z$ for Pauli matrices. Let $H_1=p_1 X+p_2Y+3Z$ and $H_2=2H_1$. Choose $Q=4H_1\oplus H_2$ and $D=0$. The two squared speeds are one and four. Both blocks give $B=4I$. For opposite unit momenta the weighted rate cancels while the energy rate is $-3$ along the first momentum. Both excitations may have positive energy. The unknown balance alone cannot exclude this world.

**What mixing tests.** In this example the principal coefficients already fix $W$ up to scale with ratio $4:1$. Even a single off-diagonal constant mixing term between the blocks violates $[M,W]=0$. A quadratic hybridization can therefore rule out a candidate balance. It leaves the many-body interaction problem open. For asymptotically separated free packets the additional requirement is that the same balance extend through a collision with no hidden residue. Suppose for simplicity each sector's net charge is conserved, its weight is $w_a$ and its free integrated balance is $`w_a(E_a-n_a\,\mathcal Q_a)`$ with $\mathcal Q_a$ its charge. A nonzero transfer $\Delta E$ between two sectors, leaving every other contribution unchanged, requires $(w_a-w_b)\Delta E=0$. A connected family of such transfers would tie all weights. Charge conversion, unmeasured radiation, bound remnants or simultaneous transfers among several sectors require independent accounting. The free theorem supplies neither those collisions nor a local interacting gauge theory.

## 6. A finite observation that can fail

A finite-range translation-invariant lattice with finitely many orbitals per cell has periodic trigonometric-polynomial $H(p)$ in lattice coordinates. If the exact calibrated law of Section 4 held on every band in an open patch, the trace of $H^2$ would equal a constant plus the number of orbitals times $b(p)$ there. Real analyticity extends that identity, and periodicity forces $B=0$. A nonzero exact law therefore excludes this microscopic class under the specified readout. A lattice can agree to leading order around a special momentum.

For an explicit one-dimensional failure use lattice spacing one and

$$
 H(p)=X\sin p+mZ,\qquad m>0,\qquad
 J(p)=\sin p\cos p.
$$

The centered rate for a positive excitation of momentum $p$ is $J(p)$. A hole of momentum $p$ removes a negative mode at $-p$ and has the same rate. Make a neutral Slater state with particle momenta centered at $k,-2k$ and hole momenta centered at $k,0$. Total mean momentum vanishes in the chosen chart. The rate in the narrow-packet limit is

$$
 2J(k)-J(2k)=2\sin(2k)\sin^2 k=4k^3+O(k^5).
$$

A symmetric counterpropagating pair would miss this departure entirely. For a finite-width check use the same normalized envelope $\cos(\pi\delta/(2w))/\sqrt{w}$ on $|\delta|\le w$ and zero elsewhere. Choose $k=\pi/4,w=\pi/16$. Supports within each species are disjoint. The envelope has a square-integrable weak derivative. Its squared modulus averages the odd sine term to zero, multiplying the entire rate by

```math
 \eta=\int_{-w}^w\frac{\cos^2(\pi\delta/(2w))}{w}\cos(2\delta)\,d\delta
 =\frac{\sin(2w)}{2w}\frac{\pi^2}{\pi^2-4w^2}.
```

The balance rate is **0.9899635387** in these units. A common quadratic dispersion gives exactly zero. At least one of the four individual packet rates therefore differs from any common centered linear fit by at least $\eta/4>0.2474$, since the four fitted rates sum to zero. This prediction distinguishes two specified free models. The lattice example uses a local chart of crystal momenta and zero expectation, with no transfer by a reciprocal lattice vector. It makes no claim that the universe realizes such a lattice or that the laboratory has measured this effect.

## 7. Reproduction and scope

**How much matrix data would decide (3)?** Given the affine ansatz, the conservation polynomial has degree at most two and the current polynomial degree at most one. Take an interior momentum and small independent increments $v_i$. Sample the base point and the offsets $v_i,2v_i,v_i+v_j$ for $`i<j`$ in the last group. First and second finite differences recover all matrix coefficients. In three directions this takes ten symbol evaluations. For each Hermitian matrix of size $n$, diagonal expectations in the coordinate states and in the normalized sums $e_s+e_t$ and $e_s+i e_t$ for $`s<t`$ suffice, a total of $n^2$ real readings. Use $i[H,Q]$ for the conservation matrix. This count presumes direct symbol access, for example from an independently reconstructed generator and balance. Converting finite packets into those samples and controlling measurement errors are further tasks.

Run `python -B spin.py` from the directory containing this note. The [calculation](spin.py) uses integer realifications of complex matrices and rational elimination for the algebra, then a floating-point quadrature for the last integral. The [output](spin.txt) includes the following checks.

* The coefficient solver varies every Hermitian $Q_0,C^i,D^i$ and every real entry of $B$, with $h$ allowed in one row. It imposes all polynomial coefficients of (3). The reported kernel contains pure improvements. The dimension of the image in $B$ is the full nullity minus the nullity at $B=0$.
* The oblique four-component example uses $A(p)=X\otimes[(p_1+p_2)X+2p_2Y+p_3 Z]$, $M=3Z\otimes I+I$. Of 121 real variables, four degrees survive, three of them pure improvements. One overall balance remains. The squared frequencies after removing offset and mass contributions differ by direction, giving eight and four at $(1,\pm1,0)$. The code checks the spin commutators. Adding $p_1 I$ to the generator or $I\otimes Z$ to the mass destroys every nonzero response. Shifting the momentum origin by $(1,0,0)$ in the zero-offset model requires the neutral intercept.
* The two-speed example admits a response. Adding $X\otimes I$ between its two sectors removes it. Four-orbital fermion tomography independently counts nine invisible real matrix directions without vacuum-pair coherence, one with it, and zero after one charged reading. This finite illustration checks the charge ambiguity.
* A 4,096-point quadrature reproduces the finite-width lattice calculation.

The matrix and fermion arguments here are written proofs. The calculations test examples. The main missing physical step is to derive or measure the same balance for an interacting system, its preparation and readout devices, and every excitation they exchange.

# What the fastest parts of a wave remember

**R579 · Propagation, phase and the rest generator**  
[Neutral transitions and countermodel](Neutral.md) · [Lean steps](Edges.lean) · [Compiler log](Edges-log.txt) · [Calculation](edgecheck.py) · [Results](edgecheck.txt)

Two waves can have the same leading speed, the same frequency lists in opposite directions and a perfectly round dispersion diagram, yet fail to obey the relativistic mass law. What would an observer have to read in addition? Here are three answers with different experimental costs. The first uses two singular arrivals of a pulse, the second uses neutral excitation energies, and the third uses interference at one finite momentum per direction.

## 1. The setting and the offsets that cannot be wished away

Take a homogeneous first-order Hermitian wave system on $n$ complex amplitudes,

$$
 H(p)=M+L(p),\qquad B(p)=L(p)-\ell(p) I,\qquad
 \ell(p)=\tau L(p),\qquad \tau=\mathrm{tr}/n .
$$

Here $p$ ranges over a finite real vector space and $L$ is real linear. Identify labels differing by an element of the kernel of $B$. Work with representatives of an independent basis $e_i$ of the quotient. Define

$$
 q(u,v)=\tau(B(u)B(v)).
$$

This is a positive definite real inner product on the quotient, by Hermiticity. There is no input length. These assumptions supply the translation labels, finite internal space, common drift convention, smooth homogeneous medium and first-order dependence. The conclusions below apply only to such a system.

Our target is the existence of an energy origin $\alpha$ and momentum offset $z$ such that

```math
 B(p)^2=q(p,p)I,\qquad A=M-\alpha I-B(z),\qquad
 \{A,B(p)\}=0 .
```

The central square law then reads

$$
 (H(p)-(\alpha+\ell(p))I)^2=A^2+q(p+z,p+z)I .
$$

There is a unique candidate for the offsets once the kinetic square is scalar. It is

$$
 \alpha=\tau M,\qquad q(z,u)=\tau(M B(u)).
$$

Indeed, anticommuting with one invertible $B(u)$ forces $\tau A=0$ by similarity to $-A$, and taking the trace of the anticommutator gives $\tau(AB(u))=0$. The momentum origin at which the measured pencil has the pure rest generator after removing drift and energy offset is $-z$. Where another instrument fixes absolute momentum or energy, these offsets can be observable. They must be reported. If the problem demands the law at the supplied origins one must additionally establish $z=0$ and $\alpha=0$.

## 2. A test at the two outer fronts

For a direction $u$ study propagation in one projected coordinate, with Fourier symbol $e^{-itH(su)}$ for real $s$ and fixed $t>0$. A point launch with a passive maximally entangled reference and a coherent projection back onto the same internal pair reads the normalized trace of the propagator. Call the inverse Fourier transform of this trace $F_u(t,dx)$, using the convention that $e^{-itsb}$ gives a unit atom at $x=tb$. These complex amplitudes include phase. Squaring an ideal point singularity would be ill-defined.

Suppose $L(u)$ has distinct extreme velocities $`b_-<b_+`$. Write $f_\pm$ for the coefficients of the atoms at $tb_\pm$. Assume the observation resolves the actual outer arrivals. A completely cancelled atom could hide a velocity. The time restriction below ensures that no atom cancels completely.

**Front theorem.** Take at least two independent kinetic directions. Use the basis $e_i$ and both sums and differences $e_i\pm e_j$ for $`i<j`$. At any one time satisfying $`t\,\mathrm{diam}(\mathrm{spec}\,M)<\pi`$, the scalar comparisons

$$
 |f_+|+|f_-|=1
$$

in every tested direction are equivalent to the target of section 1. Thus a finite list of directional front readings can replace an independently supplied kinetic square and mass condition. These are exact singular data of a continuum system. Extracting them exactly from a finite width packet is a separate experimental problem.

### Why the fronts carry the compressed rest operator

Write $L(u)=\sum b_jP_j$, $M=D+O$, where $D=\sum P_j M P_j$ is block diagonal. Expand the propagator in time-ordered insertions of $O$ about $sL(u)+D$. With zero insertions the inverse Fourier transform gives an atom at each $tb_j$ with coefficient

```math
 f_j=\frac1n\mathrm{tr}_{P_j}\exp(-it M_j),
 \qquad M_j=P_j M P_j\ \text{on its range}.
```

Every term with $k\ge1$ insertions is integrated over $k+1$ nonnegative flight times with sum $t$. A nonzero path visits at least two different velocities since $O$ has zero diagonal blocks. The final position is the sum of flight times weighted by the visited velocities. This nonconstant affine function of the simplex variables pushes the time integral into an absolutely continuous spatial measure, by integration along any one varying coordinate. For $d$ distinct velocities the total variation at order $k$ is at most $`d^{k+1}\|O\|_{\rm op}^k t^k/k!`$. Consequently the entire remainder is absolutely continuous and creates no atoms. The entire response lies between the two extreme positions.

This derivation gives a crude resolution bound. If the minimum velocity spacing is $\delta>0$, an interval of length $w$ receives continuous amplitude of absolute value at most

```math
 d^2\|O\|_{\rm op}(w/\delta)\exp(dt\|O\|_{\rm op}).
```

Hold all but two flight times of different velocity fixed. The remaining interval has length at most $w/\delta$ rather than the full flight time, and the outer simplex volume is $t^{k-1}/(k-1)!$. Sum over $k\ge1$. A normalized compact launch of spatial width $a$ can enlarge the affected interval by $a$ under convolution. Other apparatus errors and momentum cutoffs need independent control.

### Why two extreme atoms select the kinetic algebra

Each $|f_j|$ is at most $\mathrm{rank}(P_j)/n$ by the triangle inequality. The assumed time bound places the eigenphases of every compressed matrix on an arc shorter than a semicircle, so none of these traces is zero. Saturation at the two outer atoms forces the absence of any interior velocity. It also forces all phases within each extreme block to coincide. No two distinct eigenvalues in the allowed interval differ by $2\pi/t$. Therefore $M_\pm$ are scalar on their respective ranges. [Edges.lean](Edges.lean) includes the matrix equality step for saturated phase average.

It remains to prove that the multiplicities balance. Denote $B(e_i)$ by $B_i$. For any tested label $u$, a traceless two-level operator satisfies

$$
 B(u)^2=a_u B(u)+q(u,u)I
$$

where $a_u$ is the sum of its two distinct eigenvalues. Add the equations for $e_i+e_j$ and $e_i-e_j$ and compare with twice those for $e_i,e_j$. Independence of $B_i,B_j$ gives $a_{i+j}=a_i+a_j$ and $a_{i-j}=a_i-a_j$. Hence $C_i=B_i-a_iI/2$ has scalar square, as does $C_i+C_j$. By polarization every linear combination of the $C_i$ has scalar square. They are independent since their traceless parts are. Their trace Gram form is therefore positive definite.

For each $C_i$ choose a nonzero combination orthogonal to it in this Gram form. The combination is invertible and anticommutes with $C_i$ by polarization, so conjugates it to its negative. Thus $\tau C_i=0$ and $a_i=0$. All $B(u)$ now have scalar square and opposite eigenvalues of equal multiplicity for every nonzero direction. Both mixed tests do useful work. The commuting traceless matrices $\mathrm{diag}(1,1,-2)$ and $\mathrm{diag}(1,-2,1)$ and their sum each have two levels. Their difference has three. In only one effective direction two levels alone need not have equal counts.

### Why coherent fronts select the rest term

For a basis direction let $c=\sqrt{q(u,u)}$, $\Gamma=B(u)/c$ and $P_\pm=(I\pm\Gamma)/2$. By the kinetic relations,

$$
 P_\pm B(z) P_\pm=\pm q(z,u)P_\pm/c .
$$

The two compressed means of $M$ are $\alpha\pm q(z,u)/c$ by the definitions in section 1. The measured scalarity therefore says $P_\pm A P_\pm=0$. Adding the signed blocks gives $`\{A,\Gamma\}=0`$. This holds on a basis and hence everywhere. Conversely the target supplies precisely these scalar compressions and only two velocities. Their two normalized amplitudes have modulus one half at every $t$. Once the kinetic square is supplied separately, testing scalar compression on the basis alone suffices, even for one balanced direction.

## 3. A finite interference decision without resolving a spatial singularity

Choose the calibrated reference $-z,\alpha$ of section 1 or a candidate pair to be tested. For a chosen direction and $h>0$ set

$$
 H_\pm=H(-z\pm h u)-(\alpha+\ell(-z\pm h u))I=A\pm h B(u).
$$

These are the full generators with offsets removed. Assume a passive entangled reference of dimension $n$, a uniform four-branch programme, coherent relative phases, and both forward and inverse evolution for time $t$ at the two settings. Apply the four alternatives $e^{itH_+}, e^{-itH_+},-e^{itH_-},-e^{-itH_-}$ to the active half. Project the programme back onto its uniform launch. With $`\|T\|_2^2=\tau(T^\dagger T)`$ its return probability is

```math
 P=\tfrac14\|\cos(tH_+)-\cos(tH_-)\|_2^2 .
```

Indeed the return amplitude operator is the average of the four signed unitaries. Acting on half of a normalized entangled pair turns squared vector norm into this normalized trace. No spin tomography, resolved mass labels or separately implemented kinetic generator are needed.

If $`t\|H_\pm\|_{\rm op}\le r<\pi`$, the map $x\mapsto\cos(t\sqrt x)$ is injective on $[0,r^2/t^2]$. Thus zero probability forces $H_+^2=H_-^2$, or $`\{A,B(u)\}=0`$, independently of the kinetic square. Conversely the anticommutator suffices. On a basis this decides the full rest condition. At $H_\pm=I\pm Z$ and $t=\pi$ the flag vanishes despite $`\{I,Z\}\ne0`$.

With no prior bandwidth, test three positive times whose pairwise ratios are irrational, for example $1,\sqrt2,\sqrt3$ in the same units. If two nonnegative frequencies $x,y$ have the same three cosine readings, each time satisfies $t_j(x\pm y)\in2\pi\mathbb Z$ for one sign. Two signs must agree, so irrationality forces $x=y$ or $x+y=0$. Thus the joint cosine map is injective on the nonnegative line. Simultaneous spectral calculus recovers the square on the joint eigenspaces. This is an exact criterion. Arbitrarily precise near-aliases at high frequency preclude a uniform finite-error inference without further bounds. Two irrationally related times alone can suffer opposite-sign coincidences.

In fact

```math
 \frac{ht^2}{2}\frac{\sin r}{r}\|\{A,B(u)\}\|_2
 \le\sqrt P\le
 \frac{ht^2}{2}\|\{A,B(u)\}\|_2 .
```

The absolute scalar derivative on that interval lies between $t^2\sin(r)/(2r)$ and $t^2/2$. In a left eigenbasis of $H_+^2$ and a right eigenbasis of $H_-^2$, differences of the functions multiply each matrix entry of their argument difference by the corresponding divided difference. This proves the norm bounds for noncommuting matrices too. The [simulation](edgecheck.py) explicitly propagates all four alternatives. A finite string of no hits can only bound $P$ statistically. It does not certify a mathematical zero.

## 4. An alternative when only the energy origin is unknown

If normalized kinetic involutions $\Gamma_i=B(e_i)$ for a $q$-orthonormal basis can be applied, the origin of energy drops out of a different measurement. At the chosen momentum origin take $U=e^{-itM}$ and $E_i=\tau(\Gamma_i U\Gamma_i U)$. An overlap with the initial entangled state returns with probability $|E_i|^2$. Here $M$ is the rest term at that chosen origin.

In an eigenbasis of $M$ with eigenvalues $\lambda_j$, $E_i$ is the characteristic function at $-t$ of $\lambda_j+\lambda_k$ with weights $`|(\Gamma_i)_{jk}|^2/n`$. These weights have uniform marginals. The variance of this sum is precisely $`\|\{M-\tau M I,\Gamma_i\}\|_2^2`$. If $`t\,\mathrm{diam}(\mathrm{spec}\, M)\le\pi/2`$, subtraction of two independent copies and the bounds $2x^2/\pi^2\le 1-\cos x\le x^2/2$ for $|x|\le\pi$ give

```math
 \frac{4t^2}{\pi^2}\|\{M-\tau M I,\Gamma_i\}\|_2^2
 \le 1-|E_i|^2
 \le t^2\|\{M-\tau M I,\Gamma_i\}\|_2^2 .
```

For $T=M-\tau M I$ let $\mathcal P_i(T)=(T-\Gamma_i T\Gamma_i)/2$. These are orthogonal projections in matrix space and commute because the two minus signs from exchanging distinct kinetic matrices cancel. Their product gives an exact anticommuting rest term $`T_*`$ and

```math
 \|T-T_*\|_2^2 \le
 \tfrac14\sum_i\|\{T,\Gamma_i\}\|_2^2
 \le\frac{\pi^2}{16t^2}\sum_i (1-|E_i|^2).
```

The first bound follows by simultaneous diagonalization of the projections. The echo requires a separate kinetic operation. The opposite-momentum comparison instead requires an energy reference and coherent control of full evolution. The [neutral transition test](Neutral.md) removes both offsets automatically but requires a different ideal limit.

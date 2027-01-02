# A quantum reader inside the dynamics it measures

**R596 · Nonlinear evolution and the leading cost of a local record**

[Hamiltonian](Canonical.md) · [Sharp lower bound](Cost.md) · [Explicit finite bound](Nonlinear.md)

Use the homogeneous Hamiltonian $H(v,X,a)$ and $h=1/(N\Omega)$ of [Canonical](Canonical.md). For a level offset $x$ write $\alpha=a_0+x$. Use the 31 symmetric levels and rational midpoint probabilities $p_x$ from [R595](../Draft-R595/Spectrum.md), or any fixed finitely supported centered distribution with $0\le\alpha\le1/8$. Initially each of the $N$ cells is in $\sum_x\sqrt{p_x}|x\rangle$. Let $Y=\sum_i x_i$, $a=a_0+Y/N$. The cells enter the Hamiltonian through this **operator**, with no substitution of its expectation. The probability notation below is a device for summing components of a pure vector.

## 1. A specified positive quantization

Take $L^2(\mathbb R^{14})$ for shape and stream modes. For their canonical coherent states $|X;h\rangle$ of covariance $hI/2$, write $T_h$ for the isometric coherent-state transform with measure $dX/(2\pi h)^{14}$. Isometry follows from Fourier integration in momentum followed by Gaussian normalization. Use the positive form

```math
 {\cal H}_a(v)=T_h^* H(v,\cdot,a)T_h .
```

This is anti-Wick quantization **of the reduced square root**. Quantizing the constraint and taking its square root afterwards is another choice. The same ordering is used for every input. The initial packet can be squeezed independently of the ordering.

Here are domain details for the uncut symbol. Each form is closed since the map $`\sqrt H\,T_h`$ is closed. Gaussian times polynomial vectors are dense and in its domain. The symbol has a positive lower bound, and at most exponential growth times a polynomial in the canonical variables. On the active interval $H^2$ is a sum of nonnegative terms. Curvature contributes a fixed nonnegative shape factor times $\exp(4v/3)$, the energy terms have bounded relative $v$ derivatives through second order, and the derivatives of $a f$ are controlled by the positive mass term. Thus $H$ is comparable to $H(0,X,a)$ uniformly and $|\partial_v^j H|\le C H$ for $j=1,2$. The weighted form domain is fixed and the forms are twice continuously differentiable there by domination, using one-sided smooth continuation at cutoff. The constant-domain evolution theorem gives a unitary propagator for $`i h\partial_v={\cal H}_a(v)`$. See [Kisyński’s theorem, statement 3.10 and hypotheses 3.8](https://arxiv.org/pdf/2112.11063#page=13). Join a second interval with $f=0$ after cutoff. Evolution there acts trivially on the cells.

Take the finite direct sum of the sector evolutions with their spectral projectors. This is one linear unitary for each $N$. Nothing in its definition indexes $\beta$. Different cases are displaced copies of a single centered Gaussian state of the 14 modes, with covariance $hR/2$, $R+iJ\ge0$. A fixed finite Gaussian purification handles mixed states. Only the initial centers vary. A superposition evolves by linearity, with its own normalization if the input packets overlap. Replacing a superposition by a gas of averaged populations would be an additional assumption.

## 2. The exact tangent calculation

Along one classical central orbit at $a_0$, translate by the moving phase-space center, rescale by $\sqrt h$ and remove the scalar action. Write

```math
 d=(a-a_0)/\sqrt h=\sqrt{\Omega/N}\,Y,\qquad
 \xi=(\hat q,\hat p),\quad [\xi_r,\xi_s]=iJ_{rs}.
```

The Weyl translation cancels the spatial linear terms by Hamilton's equations. Indeed its logarithmic derivative is a scalar plus the symplectic pairing of the velocity with the canonical generators. The remaining scalar linear in $d$ contributes exactly $\exp(-i\Omega S Y)$. The quadratic generator in these coordinates is
$$
 \tfrac12\xi^T H_{XX}\xi+d H_{aX}\xi+\tfrac12 d^2 H_{aa}
 +\tfrac14\mathrm{tr}(H_{XX}).
$$
The last term is the anti-Wick smoothing of the pure spatial quadratic. It is common to all $d$. Conjugating by the common homogeneous quadratic flow sends $\xi$ to $M(v)\xi$ by the commutator equation. The interaction generator is now $d h_v^T\xi+d^2 H_{aa}/2$.

The commutator of the two anti-Hermitian linear generators at $v>s$ is $-i d^2 h_v^T J h_s$. It is scalar. The Weyl product law on time partitions and ordinary Riemann integration therefore give the interaction unitary
$$
 \exp(-i d\ell^T\xi)\exp(-i d^2 K/2).
$$
The same $K$ that differentiates the classical action includes **both** the direct second derivative and this ordered commutator. Even complete removal of a final displacement need not remove the phase accumulated on the way.

Let $`T=\sqrt{\Omega/4}\,\ell^T`$ be a row, $C=T R T^T$, $\Lambda=-\Omega K/2$. Tracing the initial Gaussian against the displacement gives a joint cell density matrix with factor

```math
 \exp\!\left[-i\Omega S(Y-Y')-C(Y-Y')^2/N
          +i\Lambda(Y^2-Y'^2)/N\right]
```

multiplying the initial matrix element. This is exact for the quadratic dynamics. For a correction $\exp(-itY^2/N)$ put $L=\Lambda-t$. Tracing all but one cell leaves the ideal waveform $r_x=\sqrt{p_x}\exp(-i\Omega Sx)$ multiplied at matrix element $(x,x')$ by the noise factor
$$
 e^{-C(x-x')^2/N+iL(x^2-x'^2)/N}
 \left(\sum_b p_b e^{2iL(x-x')b/N}\right)^{N-1}.
$$
[The numerical implementation](echo.py) also checks this against a two-cell trace. A correction is a supplied readout operation, separate from the writing dynamics.

## 3. Why the leading error survives the full square root

The following estimate is for fixed $\Omega$, the finite write interval and fixed Gaussian covariance in scaled variables. No large-$`N`$ uniformity over arbitrary packet squeezing is claimed. It is useful because the difference between the two endpoint preparations only enters the very small error left after a large cancellation.

Let $\Phi_h(d)$ denote the exact final packet after removing the common translations and the scalar linear phase. In the squared norm averaged over the independent level weights, one has

```math
 \Phi_h(d)=\Phi_2(d)+\sqrt h\,\Phi_3(d)+{\cal E}_h(d),\qquad
 (\mathbb E\|{\cal E}_h\|^2)^{1/2}=O(h).
```

Here $\Phi_2$ is the quadratic solution above including its common flow. The norms of $\Phi_3$ and its first $d$ derivative are bounded by fixed polynomials in $|d|$. We give the justification because an $O(\sqrt h)$ norm bound alone would leave the desired error coefficient undetermined. For related wave-packet expansions see [Hagedorn and Joye](https://arxiv.org/abs/math-ph/9911036). The argument below treats this particular anti-Wick generator.

After translation and scaling the exact symbol before subtracting scalar and linear terms is $`H(v,X(v)+\sqrt h\,Z,a_0+\sqrt h\,d)/h`$, quantized at unit scale in $Z$. Taylor-expand in $(Z,d)$ through degree three. The generator is $G_2+\sqrt h G_3+h B_h$ with $G_j$ the anti-Wick homogeneous Taylor terms of degree $j$. For some finite $B,m_1$ the residual symbol satisfies

```math
 |B_h(Z,d)|\le B(1+|Z|+|d|)^{m_1}\exp(B\sqrt h\,|Z|).
```

Indeed four derivatives of the roots have polynomial-exponential growth by their positive lower bounds, the trigonometric factors are bounded with their derivatives, and the parameter segment stays in $[0,1/8]$. All centers lie in a fixed compact set. This estimate uses real variables only.

Define $\Phi_3$ by $i\partial_v\Phi_3=G_2\Phi_3+G_3\Phi_2$ with zero initial data. In the quadratic interaction frame the forcing is a polynomial of degree at most three in the fixed canonical operators and $d$, acting on the initial Gaussian. This follows by conjugating each monomial by the affine canonical evolution. The integrated coefficients are bounded on the finite interval. Returning to the moving frame gives a polynomial times a Gaussian centered at a displacement linear in $d$, times a scalar phase quadratic in $d$. A derivative in $d$ preserves this description with a larger fixed degree. Gaussian propagation here also follows directly by substituting a quadratic exponential in the Schrödinger equation, or factoring the symplectic flow into linear changes of variables, Fourier transforms and quadratic phases on short intervals. The covariance and inverse covariance stay bounded.

Substituting $\Phi_2+\sqrt h\Phi_3$ leaves a residual $h(G_3\Phi_3+B_h\Phi_2+\sqrt h B_h\Phi_3)$. The coherent transform of each polynomial Gaussian has Gaussian tails centered at $O(|d|)$, with polynomial prefactors, also in the purified description. The synthesis map is a contraction. Integrating the displayed symbol bound times the transformed Gaussian therefore bounds the residual norm by

```math
 h\, B'(1+|d|)^{m_2}\exp(B'\sqrt h\,|d|).
```

These test vectors lie in the operator domains by the same integrability test. Duhamel's formula and unitarity give the expansion. To average it, $`\sqrt h\,|d|`$ is bounded and every fixed even moment of $d$ is uniformly bounded. In the expanded moment of $Y$ each nonzero monomial uses each independent index at least twice, leaving $O(N^r)$ terms at degree $2r$.

## 4. Projection onto one record

Write $Y=Y_0+x$ with the other $N-1$ cells in $Y_0$. Let $z(x,\mathbf b)$ be any unit complex correction diagonal in all level strings, identical across the six inputs. After removing the ideal one-cell waveform, the exact error $F=1-\langle r|\rho_1|r\rangle$ is

```math
 F=\tfrac12\mathbb E_{\mathbf b,x,x'}\|
 z(x,\mathbf b)\Phi_h(d_x)-z(x',\mathbf b)\Phi_h(d_{x'})\|^2 .
```

This is the variance identity for a vector average. Here $d_x=\sqrt{\Omega/N}(Y_0+x)$ and $x,x'$ are independent. No observation of the geometry is allowed. For no correction, or the specified fixed quadratic correction, the root mean square phase difference of the correction is $O(N^{-1/2})$, also after multiplication by any fixed polynomial in $d_x,d_{x'}$. The derivative bound on $\Phi_3$ and $|d_x-d_{x'}|=O(N^{-1/2})$ give
$$
 |\sqrt F-\sqrt{F_2}|=O(1/N),\qquad F=F_2+O(N^{-3/2})
$$
since the tangent error $F_2=O(1/N)$ by [Cost](Cost.md). This proves transfer of the leading coefficient for the full nonlinear unitary. The conclusion concerns *one* cell after tracing all other degrees of freedom.

For arbitrary diagonal corrections that achieve $F=O(1/N)$, the uncorrected pair estimate and the triangle inequality first give $\mathbb E|z(x,\mathbf b)-z(x',\mathbf b)|^2=O(1/N)$. Multiplication by any fixed polynomial of $d$ still gives a difference tending to zero in root mean square by Cauchy–Schwarz, bounded phases and the moment bounds. Thus the projected cubic term contributes $o(N^{-1/2})$ in norm and $F=F_2+o(1/N)$. This argument also applies along subsequences. It suffices for the lower bound against arbitrary diagonal phases. Corrections doing worse at leading order cannot lower the optimum.

## 5. A coherent control experiment without a label register

Take a fixed normalized superposition of the six *initial packets* with coefficients $b_j$, normalized using their actual Gram matrix. After a common diagonal correction the reduced state of any fixed number of cells tends to the corresponding mixture of the ideal records for the fixed quadratic correction, with weights proportional to $|b_j|^2$. The per-branch convergence follows from the one-cell bound and a union bound on the commuting record projectors. Here is why the cross terms vanish.

Distinct classical centers stay distinct at the final volume by uniqueness of the reduced flow. In the partial trace over gas, geometry and the discarded cells, each matrix element of a cross term averages overlaps of packets centered on two distinct orbits. Replace each by its quadratic plus cubic approximation, at cost $O(1/N)$ by Cauchy–Schwarz. Fixing finitely many levels only changes the moment estimates by bounded factors. On $|d|\le N^{1/4}$ for both histories the displacements of their centers are $O(\sqrt h N^{1/4})$. The overlap of the resulting polynomial Gaussians is exponentially small in $1/h$ up to polynomial factors. One can bound it by integrating the product of absolute coherent transforms, since the displaced centers remain separated in position or momentum. Outside that range the moment bounds with a sufficiently high fixed exponent give $O(1/N)$ or less. Initial overlaps have the same separation. This proves the claimed local mixture limit, with $O(1/N)$ suppression of cross terms. The global evolution is unitary throughout. There is no postulate that the superposition first sources one averaged geometry and no derivation here of a single experienced outcome.

A further test distinguishes this account from treating the two extreme branches as a new gas at zero bias. In their equal coherent superposition, a fixed cell tends to the half-and-half mixture of the endpoint waveforms, while a separately prepared balanced gas tends to its own waveform. With the [R595 near-orthogonal code](../Draft-R595/Spectrum.md), the limiting probabilities for the balanced waveform projector differ by more than $1-10^{-23}$. This is a conditional comparison of two initial states. A real experimental discriminator would require a verified preparation and independently justified matter and gravity couplings.

# When expansion keeps a quantum notebook

**R81 · Daniel John Murray · Bounded Observer programme · Local mathematical model**

[Guide](../README.md) · [R80 clock and notebook](../../R80/Capture/README.md) · [Replay](check.py) · [Results](results.txt) · [Lean](Flow.lean) · [Axiom report](Lean-log.txt)

A finite clock can write the right answer and later undo it. Can a reversible system retain that answer without an irreversible switch?

**Yes, if a physical coordinate can expand without bound.** A contracting packet encounters a centrifugal barrier. The barrier runs the eight operations of R80. As the packet escapes, the coupling weakens. A finite preparation below gives a probability of missing the completed notebook below **one in a million at any chosen late read**. There is no bath or imposed change of coupling. There is a prepared inward motion and unbounded room to escape.

An exact selection rule holds in the specified class. Among connected paths with one operation per link, perfect transfer with the smallest possible range of scattering phases forces a particular spectrum and a unique real tridiagonal coupling up to signs. It has the same quadratic spectrum as angular momentum. A linearly spaced comparison with the same extreme eigenvalues gives **64.34%** completion instead of 100% in the scattering limit.

## 1. Which assumption selects the radial law?

[R69](../../../measure-2026-12-24/R69/Keep/README.md) protected a record through a finite remaining travel distance on an expanding classical background. [R73](../../../measure-2026-12-24/R73/Record/README.md) and [R75](../../../measure-2026-12-24/R75/Streams/README.md) asked how the record changes its source. Here we conserve a single Hamiltonian and quantize the expanding coordinate. It represents a separation or scale. It obeys no Einstein equation. This is a different geometry with a solvable reciprocal influence.

Work on $L^2((0,\infty),dr)$ with a finite path $0,\ldots,N$ and data. Fix units $\hbar=1$ and unit radial mass. Supply the quadratic kinetic energy and a local, derivative-free Hermitian matrix potential. Impose continuous dynamical similarity $r\mapsto ar$, time intervals $\mapsto a^2$ times themselves, $a>0$. The kinetic term scales as $a^{-2}$. Requiring the same for the potential gives $a^2V(ar)=V(r)$, so $V(r)=V(1)/r^2$. This symmetry is extra. Composing bounded scale ratios alone does not select the dynamics.

Take an irreducible real symmetric tridiagonal matrix $B$ with negative off-diagonals after a sign choice and eigenvalues $\lambda_j\ge3/4$. Define
$$
 L_B=-\partial_r^2+B/r^2,\qquad H_0=L_B/2,\qquad
 \nu_j=\sqrt{\lambda_j+1/4}.
$$
For ordered unitary data gates $U_i$, set $W_0=I,\ W_{i+1}=U_i W_i$ and $D=\sum_i |i\rangle\langle i|\otimes W_i$. Use $H=D(H_0\otimes I)D^\dagger$ plus the constant bare data energy 3 on the R80 sector. Only neighboring clock sites couple. The forward matrix element carries $U_i$, the reverse carries $U_i^\dagger$. The gates preserve bare excitation. The sum is time independent and bounded below.

In the frame obtained by applying $D^\dagger$, each clock eigenmode sees its own radial barrier. Projecting back onto the completed site gives the intended data $W_N|\phi\rangle$ for **any** radial input initially independent of the data at site zero. Thus at any time the joint probability of readiness and record $y$ is $P_N(t)p_{\rm circuit}(y)$. Keep unfinished runs visible. The program is supplied by the matrices $U_i$. The radial law does not choose the program.

## 2. The incoming and outgoing comparison

For $s\ne0$ write $C_s f(r)=|s|^{-1/2}e^{ir^2/(2s)}f(r/|s|)$. Choose the product packet $C_{-T}f$ at time $-T$. For $t,T>0$ set $u=1/t+1/T$. On removing the bare energy and working before gate conjugation one has the exact identity

```math
 \boxed{C_t^\dagger e^{-i(t+T)H_0} C_{-T}
       =S\,e^{iu H_0},\quad
 S=\exp[-i\pi(I+\sqrt{B+I/4})].}
```

Here $C_s$ acts only on the radial factor. The phase convention is tied to these reference packets.

**Proof.** The bound $\nu_j\ge1$ fixes the self-adjoint realization without a free boundary condition. The [unitary Hankel transform, Theorem 5.2](https://arxiv.org/pdf/0911.5569) with kernel $\sqrt{kr}J_\nu(kr)$ diagonalizes $L_\lambda$ as $k^2$. Evaluate the heat-regularized spectral integral using [Weber's integral](https://dlmf.nist.gov/10.22.E67) and take the strong limit from positive damping. At positive time $h$ the sector kernel of $e^{-ih H_0}$ is

```math
 e^{-i\pi(\nu+1)/2}\frac{\sqrt{rr'}}{h}\,
 e^{i(r^2+r'^2)/(2h)}J_\nu(rr'/h).
```

For negative time use its complex conjugate. The kernel limit can be tested on compactly supported smooth functions away from zero and extended by unitarity. Substitute $h=t+T,\ r=tx,\ r'=Ty$. Removing the two quadratic phases changes the exponent to $-i(x^2+y^2)/(2u)$ and the Bessel argument to $xy/u$. Comparison with the negative time kernel gives the boxed phase. Strong continuity gives $S$ for every fixed $L^2$ packet as both times grow. Sending only $t$ to infinity leaves $u=1/T$. This difference has a measurable effect.

## 3. The least phase range selects the barrier

Order the simple eigenvalues $\lambda_0<\dots<\lambda_N$. The **unwrapped** scattering phase range in units of $\pi$ is $\nu_N-\nu_0$. It is a property of the specified potential. Phase measurements modulo $2\pi$ alone cannot determine it.

**Necessity.** Suppose $S|0\rangle$ equals $|N\rangle$ up to phase. The endpoint components of each real normalized eigenvector $v_j$ are nonzero, by the tridiagonal recurrence. They must agree in magnitude. To determine their relative signs, expand the endpoint entry of $(zI-B)^{-1}$ by cofactors, then take its residues. For $p(z)=\det(zI-B)$ this gives
$$
 v_j(0)v_j(N)=\frac{\prod_{i=0}^{N-1} B_{i,i+1}}{p'(\lambda_j)} .
$$
The sign is $(-1)^j$. Adjacent phases therefore differ by an odd multiple of $\pi$. Increasing $\nu_j$ forces $\nu_{j+1}-\nu_j$ to be a positive odd integer. The width is at least $N$. At equality all gaps equal one. Fixing $\nu_0=\ell+1/2$ forces
$$
 \lambda_j=(\ell+j)(\ell+j+1),\qquad \ell\ge1/2.
$$
The endpoint weights $v_j(0)^2$ are proportional to $1/|p'(\lambda_j)|$ with sum one. Orthogonalize $1,z,\ldots,z^N$ in this measure, choosing alternating leading signs. Multiplication by $z$ in this basis reconstructs the whole tridiagonal matrix. Indeed, applying these polynomials to the initial basis vector generates the site basis successively. This inverse spectral technique also occurs in [Vinet and Zhedanov's transfer chains](https://arxiv.org/abs/1110.6474). Here the phases depend on square roots of shifted eigenvalues.

**Attainment.** Put
$$
 b_i=(N-i)(i+\ell+1),\quad d_i=i(N-i+\ell+1),\quad
 B_{ii}=\ell(\ell+1)+b_i+d_i,\quad B_{i,i+1}=-\sqrt{b_i d_{i+1}} .
$$
Before symmetrizing, the part above the constant acts on functions by
$$
 b_i[f(i)-f(i+1)]+d_i[f(i)-f(i-1)].
$$
This is self-adjoint for positive weights satisfying $w_i b_i=w_{i+1}d_{i+1}$, and conjugation by $\sqrt{w_i}$ gives the stated matrix. It preserves degree on polynomials through degree $N$. In degree $j$ the first differences give $2(\ell+1)j$ and the second differences give $j(j-1)$ in the leading coefficient. Thus its eigenvalues after the constant shift are precisely the required quadratic sequence. Reflection preserves the weights and commutes with the matrix. Reversing a degree-$`j`$ eigenpolynomial multiplies its leading coefficient by $(-1)^j$, so simplicity gives that parity throughout. Consequently $S$ is reflection times a common phase.

For integer $\ell$, this has a concrete angular representation. Take two spins $s=(N+\ell)/2$ in the subspace of total magnetic number $\ell$. Use $m_1=\ell-s+i$, $m_2=s-i$. The diagonal of total squared angular momentum is $2s(s+1)+2m_1m_2$, and the usual raising and lowering factors give $\sqrt{b_i d_{i+1}}$ between neighbors. Alternate basis signs to obtain $B$. This is a realization of the angular matrix, with the data gates attached separately. It supplies no derivation of physical particle spins.

**Counterexample.** With $N=8,\ell=2$, the endpoints are 6 and 110. Replace $B$ by $58I-6.5A$ with $A_{i,i+1}=\sqrt{(i+1)(8-i)}$ and zero diagonal, the original R80 path. Its eigenvalues are equally spaced from 6 to 110. They cannot satisfy the required second difference of two. Direct evaluation of $|\langle8|S|0\rangle|^2$ gives 0.6433609299. This concerns the original hopping profile **inside the new radial law**. The original R80 clock still reaches unit probability at its appointed time. A finite clock with only its time parameter changed could also approach perfect transfer if someone supplied just the right stopping schedule. The joint radial test below distinguishes that explanation.

## 4. A finite preparation and the cost of the remaining error

Keep $N=8,\ \ell=2$. Normalize $`f(x)=c\,x^6 e^{-x^2/2}`$ in $dx$. At $-T$ begin with $g=|0\rangle f$ in the incoming packet coordinates. Write $Q=I-|0\rangle\langle0|$ on the path and $`A_*=L_B-13/2`$. Because $S$ reflects, the failure probability of finding the clock anywhere except site 8 is exactly

```math
 p_{\rm miss}(t)=\|Q e^{iuA_*/2} g\|^2.
```

The centered operator removes only a common phase. Its exact moments are

```math
 \|A_*g\|^2=1069/66,\qquad \|Q A_*g\|^2=320/33,\qquad
 \|A_*^2g\|^2=916075/308.
```

Indeed $B_{00}=30$ cancels the singular derivative of $x^6$, and $B_{10}^2=240$. The density of $x^2$ is gamma with shape $13/2$ and unit scale, giving $\langle x^{-4}\rangle=4/99$. The off-site norm squared is $240\cdot4/99$. The remaining variance of $x^2$ is $13/2$. To evaluate the fourth moment, apply twice the rule that $`A_*`$ acting on a term $x^p e^{-x^2/2}v$ yields, after suppressing the Gaussian,
$$
 x^{p-2}(B-p(p-1)I)v+x^p(2p+1-13/2)v-x^{p+2}v .
$$
The [rational replay](check.py) integrates these polynomial squares exactly.

The spectral theorem and $|e^{iz}-1|\le|z|$ yield $p_{\rm miss}\le u^2(1069/66)/4$. For **every** chosen $t\ge T=4096$ this is below $9.655\times10^{-7}$. A second-order remainder sharpens the prediction.
$$
 \left|\sqrt{p_{\rm miss}}-\frac u2\sqrt{320/33}\right|
 \le \frac{u^2}{8}\sqrt{916075/308}.
$$
This follows by applying $|e^{iz}-1-iz|\le z^2/2$ and the reverse triangle inequality. The following brackets round outwards.

| Time after the reference event | Probability of missing the notebook |
|---|---:|
| 4,096 | $5.7551$ to $5.8046$ times $10^{-7}$ |
| 8,192 | $3.2407$ to $3.2616$ times $10^{-7}$ |
| Infinite-time limit with this finite launch | $1.4418$ to $1.4481$ times $10^{-7}$ |

The bounded ratio $h=(t-T)/(t+T)$ familiar from the earlier scale comparisons gives $uT(1+h)=2$. Successive ratios compose by $(h_1+h_2)/(1+h_1h_2)$. The error approaches a nonzero floor as $h\to1$ at fixed launch scale. Improving the launch precision requires a larger initial separation. The initial root mean square radius is $T\sqrt{13/2}$. The packet has infinite support even for a finite value of $T$.

### A sharp price for the escape route

Fix any normalized incoming shape $f$ smooth and supported away from zero with compact support, independent of $T$. The same argument applies to the regular Gaussian above. Write $m=\langle x^2\rangle_f$, $R_{\rm launch}^2=T^2m$, and let $E_T$ be the initial mean energy of motion plus barrier, excluding the bare tape. The quadratic launch phase implies $E_T\to m/2$. Take the late limit first, so $u=1/T$. Differentiating the unitary group at zero on this fixed vector gives

```math
 \lim_{T\to\infty} T^2 p_{\rm miss}(\infty;T)
 =\tfrac14\|Q L_B |0\rangle f\|^2
 =\tfrac14 B_{10}^2\langle x^{-4}\rangle_f.
```

Only one off-diagonal edge contributes at first order. Two applications of Cauchy–Schwarz give $m^2\langle x^{-4}\rangle_f\ge m^2\langle x^{-2}\rangle_f^2\ge1$. Hence
$$
 \boxed{\lim_{T\to\infty} E_T R_{\rm launch}^2 p_{\rm miss}(\infty;T)
 \ \ge\ \frac{N(\ell+1)(N+\ell)}8.}
$$
The right side is 30 for the nine-site example. The bound is sharp as an infimum. After taking this limit for each shape, concentrate smooth shapes on successively thinner annuli about a fixed positive radius. Their moment products approach one. There is no uniform assertion for profiles that change with $T$ or launch states correlated with the work gates.

## 5. The clock changes the expansion

The common pulse is not an imposed scalar time change. The force operator is $B/r^3$ before gate conjugation. Each conserved clock eigenmode therefore contributes a different outward force. This changes the radial state.

In a separate diagnostic ensemble project onto eigenmode $j$ in the conjugated frame, or prepare the corresponding dressed state. This checks a commuting spectral label and radial observables, and can spoil the coherent endpoint transfer. Put
$$
 k_j=\langle f,L_{\lambda_j}f\rangle=\frac{13}{2}+\frac{2}{11}(\lambda_j-30).
$$
The launch energy of motion and barrier in this sector is $E_j=(13/2+k_j/T^2)/2$. Add the common bare energy 3. For the original unsorted launch the average total energy is $3+(13/4)(1+T^{-2})$. These energies are conserved. The homogeneous potential gives $d^2\langle r^2\rangle_j/dt^2=4E_j$ by the dilation commutator, with no boundary term for these regular packets. Starting at $-T$ with $\langle r^2\rangle=(13/2)T^2$ and derivative $-13T$, one gets
$$
 \boxed{\langle r^2\rangle_j(t)=(13/2)t^2+k_j(1+t/T)^2 .}
$$
The coordinate label $t=0$ is a common reference event set by the launch phase. The individual minima need not occur there. The two extreme modes give **$47/22$ and $463/22$** at that event. A prescribed radial trajectory independent of the clock modes would give the same radius distribution for both preparations. An observation of the split alone cannot identify the whole Hamiltonian.

## 6. Which resources did the construction use?

This closed model exchanges an irreversible latch for an unbounded radial degree of freedom. The inward preparation, angular spectrum, data gates, empty notebook and radial Hamiltonian remain assumptions. The direction of time is selected by the launch. A time-reversed packet can undo the write. The late bound concerns a single read of the unmeasured evolution. It grants neither permanent protection against interventions nor a fresh supply of tapes. Confining the radius to a reflecting finite interval would remove the escape argument. For a pure point Hamiltonian the launch state recurs arbitrarily closely, as one sees by truncating to finitely many energetic components and using simultaneous phase recurrence. That would exclude the uniform late bound on a clock launched at site zero.

[Flow.lean](Flow.lean) checks 21 algebraic steps including the homogeneous potential, minimal width and forced spectrum given odd gaps, the affine obstruction, the endpoint weight identity under its residue inputs, ratio composition, late bound and radius algebra. The operator, scattering, inverse spectral and recurrence arguments are written proofs. The [Python output](results.txt) includes 30 exact finite mirror checks, numerical inverse reconstructions and a direct scattering polynomial applied to the archived R80 gates. All 192 joint probabilities agree with the independently calculated circuit law. Two meshes test the small residual propagation in the inverted coordinate. The error brackets use analytic inequalities and rational moments, independent of mesh convergence. No laboratory data or priority claim accompanies this model.

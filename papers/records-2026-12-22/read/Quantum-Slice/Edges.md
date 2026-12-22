[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Edges.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which clock comparisons survive a quantum energy budget?

**Bounded Observer · Conditional field calculation · 21 December 2026**  
[Guide](README.md) · [Centred failure](Mesh.md) · [Selected Lean checks](../../collection/Quantum-Slice/Edge.lean) · [Numerical checks](../../collection/Quantum-Slice/edges.py) · [Log](../../collection/Quantum-Slice/edges.txt)

A grid can approximate a continuum derivative on every fixed smooth function and give the wrong answer for a family of bounded-energy waves. Here one change to the scalar energy fixes that problem for two local time advances. The same grid still fails for two spatial shifts under a mean energy constraint. A strict spectral ceiling changes that conclusion.

**Setting.** These are equal-time statements in the free scalar sector of a fixed flat periodic box. Smearings are fixed smooth functions. Compare each normalized commutator with the stated spatial generator **on the same mesh**. No comparison of Hilbert spaces on different meshes is required. The spatial generator is tested as an equal-time kinematic operation. Generic spatial shifts are not symmetries of a fixed metric Hamiltonian.

## 1. Give each endpoint half the link energy

Use $n$ sites per direction on a torus of period $2\pi$ with $a=2\pi/n$, dimension three unless specified, and $\hbar=1$. Write $x,y=x+a e_i$ for a positive edge, $\nabla_e\phi=(\phi_y-\phi_x)/a$, and $\bar u_e=(u_x+u_y)/2$. The cell conjugate to $\phi_x$ is $a^3 p_x$. With mass $\mu\ge0$ choose

```math
H_N=\frac{a^3}{2}\left[\sum_x N_x(p_x^2+\mu^2\phi_x^2)
 +\sum_e\bar N_e(\nabla_e\phi)^2\right],
\qquad
D_v=a^3\sum_e v_e\,\bar p_e\,\nabla_e\phi.
```

The last two factors commute exactly on each edge. All generators are quadratic, so the normalized commutator equals the Weyl quantization of the Poisson bracket. The contribution of each edge follows from
$$
\bar N_e(M_y p_y-M_xp_x)-\bar M_e(N_y p_y-N_xp_x)
=(N_x M_y-M_x N_y)\bar p_e .
$$
Thus **exactly on the mesh**
$$
[\widehat H_N,\widehat H_M]/i=\widehat D_W,\qquad
W_e=(N_x M_y-M_x N_y)/a .
$$
This is a link expression for the time-time bracket. In the continuum comparison take $v_e=(N\partial_i M-M\partial_i N)(x+a e_i/2)$. Midpoint expansion gives $\eta=W-v=O(a^2)$ in every fixed smooth norm for the natural continuous extension. Classically $`|D_\eta|\le3\|\eta\|_\infty H_1`$ by the edge energy inequality. Quantum mechanically the total ground energy diverges, so this classical bound alone does not suffice.

## 2. A uniform quantum estimate

For each normalized state with expectation of $H_1$ **above its ground infimum** at most $E$,
$$
\boxed{\quad |\langle [\widehat H_N,\widehat H_M]/i-\widehat D_v\rangle|
 \le C_{N,M,\mu}(1+E)\sqrt a\quad}
$$
for small $a$. Begin with finite oscillator sums and use the resulting form bound to pass to finite-energy states. Both operators inside the comparison are first computed at finite cutoff on the common polynomial core. The expectation refers to the commutator form after its algebraic reduction. Individual products on a general state can have smaller domains.

Normalize coordinates and momenta by $a^{3/2}$. Let $\Omega$ be the positive frequency matrix with eigenvalues
$$
\omega_k=(\mu^2+4a^{-2}\sum_i\sin^2(k_i a/2))^{1/2}.
$$
First take $\mu>0$. In real orthogonal normal coordinates write $D_\eta$ as the symmetric quantization of $p^\top A\phi$. Put $L=\Omega^{1/2}A\Omega^{-1/2}$. The ordinary operator norm satisfies $`\|A\|\le C\|\eta\|_\infty/a=O(a)`$, hence $`\|L\|=O(\sqrt a)`$. We also need the Hilbert–Schmidt norm of $B=(L+L^\top)/2$.

Compute the same norms in the unitary Fourier basis, where the transpose of a real matrix becomes the adjoint. For one axis with $m=k-l$ taken modulo $n$ in the central frequency box,
$$
A_{kl}=\frac{2i}{a}\widehat\eta_i(m)\cos(k_i a/2)\sin(l_i a/2).
$$
Use midpoint Fourier coefficients normalized by the site count and lift $k=l+m$ consistently for the half angles. Wrapping both indices changes neither the product nor the bound. The frequencies satisfy $|\omega_k-\omega_l|\le |m|$ by the sine Lipschitz bound. In the symmetrized expression use
$$
\omega_k\cos(k_i a/2)\sin(l_i a/2)-\omega_l\cos(l_i a/2)\sin(k_i a/2)
=(\omega_k-\omega_l)\cos(k_i a/2)\sin(l_i a/2)-\omega_l\sin(m_i a/2).
$$
Since $2|\sin(l_i a/2)|/a\le\omega_l$, this bounds $|B_{kl}|$ by $`C|\widehat\eta_i(m)|\,|m|\sqrt{1+|m|/\mu}`$ per axis. The sum over $m$ of squared coefficients weighted by $(1+|m|)^3$ is $O(a^4)$ by smoothness. For example use discrete Parseval on the field and its first and second forward differences, whose symbols control the central frequencies uniformly. There are $n^3$ choices of $l$. Thus $`\|B\|_{\rm HS}^2=O(n^3 a^4)=O(a)`$.

In creation and annihilation variables the number-preserving part is controlled by $`\|L\|\langle\mathcal N\rangle`$. Symmetric ordering cancels the scalar trace term. The pair terms use the symmetric matrix $B$. In real normal modes diagonalize $B$ orthogonally. If $n_i$ are expected occupation numbers in the new oscillator basis, $|\langle a_i^2\rangle|\le\sqrt{n_i(n_i+1)}\le n_i+\sqrt{n_i}$. The resulting bound on the pair contribution is

```math
\|B\|\langle\mathcal N\rangle+\|B\|_{\rm HS}\sqrt{\langle\mathcal N\rangle}.
```

The total number is bounded in expectation by $E/\mu$. The two bounds prove the claim.

For the massless case remove the uniform mode in the oscillator estimate. The lowest nonzero $\omega_k$ is bounded below by $2/\pi$ for $n\ge2$. The gradient kills the uniform coordinate. Only the normalized uniform momentum times the linear combination of nonzero coordinates from row zero of $A$ remains. Its expectation is bounded by $\sqrt{2E}$ times the root mean square of that combination. The latter is $O(a)\sqrt{1+E}$ by the row norm and the nonzero frequency gap, using the creation and annihilation bounds for one normalized linear combination. The uniform momentum is free and the infimum need not be attained. One can start on Schwartz functions in that mode.

## 3. An obstruction for spatial shifts

A one-dimensional test suffices, or take a wave constant in the other coordinates, reporting densities per volume. Write $D_v=p^\top A_v\phi$ in canonical normalization. For the edge rule,
$$
A_{e^{irx}}e^{ikx}=i(2/a)\sin(ka/2)\cos((k+r)a/2)e^{i(k+r)x}.
$$
Take $v=\cos x,w=\sin x$. Their continuum Lie bracket is 1. The discrete Poisson bracket is $p^\top[A_v,A_w]\phi$. Multiplication of those two Fourier shifts gives the constant-generator symbol $i\sin(ka)/a$ times the extra factor
$$
\frac{\sin a}{a}\cos(ka) .
$$
At $k=n/4$ for $n$ divisible by four the result is zero. For a massless wave take $p=\cos(kx)$ and $\phi=\sin(kx)/\omega_k$. Its energy density is $1/2$. The target $D_1$ per volume is $1/(2\sqrt2)$. Displacing the oscillator vacuum by this classical wave gives the same discrepancy in quantum expectation. The undisplaced symmetrized momentum-coordinate expectation is zero. Use a separate centred wavepacket of bounded energy for the massless zero mode, or give the field a fixed positive mass and use the corresponding frequency, with the same limiting result.

**Why a wider fixed stencil cannot solve this generally.** Consider a scalar translation-covariant fixed finite stencil of the form
$$
A_{e^{irx}}e^{ikx}=(i/a)F(ka,ra)e^{i(k+r)x}.
$$
Require real actions for real fields, hence $F(-\theta,-\rho)=-\overline{F(\theta,\rho)}$. Take a smooth fixed multiplier, periodic in the first argument, with a real odd constant-shift function $d(\theta)=F(\theta,0)$ satisfying $d(0)=0,d'(0)=1$. These assumptions include the displayed edge rule. In $[A_+,A_-]$ the two products before the common $-1/a^2$ are
$$
F(\theta,-a)F(\theta-a,a),\qquad F(\theta,a)F(\theta+a,-a).
$$
Their difference is $-2a d(\theta)d'(\theta)+O(a^2)$ because the second-argument derivatives cancel. Since $[A_{\cos},A_{\sin}]=(i/2)[A_+,A_-]$, uniform agreement on the bounded-energy waves above would require $d(\theta)(d'(\theta)-1)=0$ at every interior angle. Use sequences of integer frequencies with $ka\to\theta$, avoiding exact zero and Nyquist frequencies, and then continuity. The energy normalization has $a\omega_k\to 2|\sin(\theta/2)|$ in this test. On $[0,2\pi]$ the nonzero maximum of $d^2$ lies in the interior, where $d'=0$. This is a contradiction. [Lean](../../collection/Quantum-Slice/Edge.lean) checks the extremum argument given these hypotheses on the interval. The conclusion concerns this shift class and energy dispersion. A changing stencil, additional fields or a different high-frequency energy can alter the test.

## 4. A stronger, physically different restriction

A coherent displacement has an unbounded energy tail. For one excited frequency with excess mean energy $`E_*`$, the excess second moment is $`E_*^2+\omega_k E_*`$ in these units. As the frequency increases, holding the mean fixed grows this second moment. In the [table](../../collection/Quantum-Slice/edges.txt) this is the second moment of energy **density** on a circle of length $2\pi$, excluding the separate uniform mode.

If one instead restricts to the spectral subspace of excitation energy at most a fixed $`E_*`$ for the massive field, every occupied mode has $`|k|\le\pi E_*/2`$ by the sine bound. For the two specific shifts the discrepancy is translation invariant with a purely imaginary odd multiplier. The corresponding real matrix is skew and commutes with $\Omega$. The operator has only number terms, diagonal in travelling waves, with coefficients up to sign
$$
\frac{\sin(ka)}{a}\left[\frac{\sin a}{a}\cos(ka)-1\right].
$$
They are $`O_{E_*}(a^2)`$ on the occupied modes. The particle count is at most $`E_*/\mu`$, proving convergence in norm on that spectral subspace for this pair. The restriction is on the input to the **full** commutator. Projecting the separate generators before multiplying them could discard intermediate modes.

Even a bounded second moment suffices for this particular expectation. In the central box the absolute coefficient is bounded by $C a |k|(1+|k|)$ using $|1-\cos x|\le |x|$ there. The summed number weights are then bounded by $C'a\langle H_{\rm exc}+H_{\rm exc}^2\rangle$, since $\sum_k\omega_k^2 n_k$ is dominated by the square of the excitation energy on each number state. This gives a precise example of a distinction between a mean budget and control of fluctuations.

**Scope.** No finite time evolution, all-pairs shift algebra or quantized metric is inferred from these comparisons. The example isolates which energy condition has physical consequences for an observer. A comparable positive excitation operator and common states for [the solved metric](Tilt.md) are missing.

## 5. Refinement to the optimal rate for the time-time test

We can strengthen the estimate in section 2 to **$O(a)$** at a fixed positive mean excitation budget, and exhibit a family attaining this order. This section uses real normal modes before any Fourier change of basis. Set $R=\Omega^{-1/2}$ on the massive or nonzero modes. Since the sum of the squared gradients is bounded by $\Omega^2$ as a quadratic form, $`\|RLR\|=\|A\Omega^{-1}\|\le C\|\eta\|_\infty=O(a^2)`$. This also bounds $`\|RBR\|`$ and gives $O(E a^2)$ for the number term. The entrywise estimate of section 2 yields

```math
\|BR\|_{\rm HS}^2\le C a^4 \sum_l\omega_l^{-1}=O(a^2)
```

by counting shells of central frequencies in three dimensions. For the pair expectation, apply Cauchy–Schwarz over $j$ to the vectors $\sum_i B_{ij}a_i^\dagger\psi/\sqrt{\omega_j}$ and $\sqrt{\omega_j}a_j\psi$. Commuting the creation terms once in the first squared norm gives the vacuum term $`\|BR\|_{\rm HS}^2`$ and a number term bounded by $`E\|RBR\|^2`$. Thus the pair contribution is bounded by

```math
\sqrt{E}\,(\|BR\|_{\rm HS}^2+E\|RBR\|^2)^{1/2}.
```

The uniform momentum estimate from section 2 already suffices in the massless case.

**Sharpness for one pair.** Take $\mu=1,N=1,M=\sin x_1$. The error coefficient on axis one is $(2\sin(a/2)/a-1)\cos(x_1+a/2)$ at a left endpoint. Its two nonzero Fourier coefficients have order $a^2$. In the formula for $B_{kl}$ with $k=l+e_1$ take $al$ in a fixed small box about $(0,\pi/2,\pi/2)$. At its centre the frequency ratio tends to one, the first sine vanishes and the other sine equals $\sin(a/2)$. On this box the scaled multiplier after extracting the error coefficient extends continuously to $a=0$ by taking the first difference of smooth functions with rescaled frequency bounded away from zero. Shrink the box to keep its magnitude away from zero. There are order $a^{-3}$ such entries, each of size at least a constant times $a^2$. Therefore $`\|B\|_{\rm HS}^2`$ is bounded above and below by positive multiples of $a$.

The vacuum coupling is $`\|D_\eta|0\rangle\|=\|B\|_{\rm HS}/\sqrt2`$, from the symmetric two-creation term. The normalized vector $\xi$ along this coupling has two particles and energy at most $2\omega_{\max}$. Take the two superpositions $`\sqrt{1-p}|0\rangle\pm\sqrt p\,\xi`$ with $p=E/(2\omega_{\max})$ for small $a$. Both fit the budget. At least one expectation has magnitude at least $`2\sqrt{p(1-p)}\|B\|_{\rm HS}/\sqrt2`$, of order $a$. The [log](../../collection/Quantum-Slice/edges.txt) checks the norms and this lower bound for $E=1$. This result is for the comparison of time advances in a fixed scalar theory. The independent spatial failure in section 3 persists.

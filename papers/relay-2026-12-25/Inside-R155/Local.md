# Which cone can a recoiling detector certify?

**R155 · Written theorems and a local counterexample**

[Arithmetic checks](local.py) · [Results](local.txt)

A detector can gain internal energy while emitting radiation. Its kinetic energy pays both bills. **One finite detector with a fixed positive gap can in principle test positivity over its entire range of velocities.** The key is to allow several copies of a radiation excitation in the final state. An arbitrarily small violation then pays a finite gap.

There is a sharp limitation. When the detector is already at the bottom of its conserved sector, the range of velocities it can certify is determined by the lowest neutral energies. A local field may carry signals faster than any such detector. Assuming these detectors reach the signal front may therefore assume the very positivity one wants to explain.

## 1. A recoil theorem with a finite witness

Take finite-dimensional additive momentum space. A velocity $v$ acts on momentum $k$ by the linear pairing $v(k)$. No length is needed. Let $\Sigma$ be a closed neutral excitation spectrum of pairs $(\omega,k)$ with nonnegative energies, closed under addition. Use two bands of a detector with the same charges, ground energy $g(P)$ and excited energy $e(P)>g(P)$, continuous and finite at every momentum. Assume $g$ convex with minimum at zero. Ground refers here to the lower internal band, which need not minimize over states containing extra radiation.

Let $V_g$ be the closed convex hull of all supporting slopes of $g$ at all momenta. A supporting slope at $P_0$ satisfies $g(P)\ge g(P_0)+v(P-P_0)$. For a differentiable band it is the group velocity in the usual energy and momentum units. Write $h_g(k)=\sup_{v\in V_g}v(k)$, allowing infinity.

**Theorem.** Suppose all initial momenta can be scanned and the candidate final energy is the sum of the recoiled detector energy and a neutral spectral energy. The following two conditions are equivalent.

1. No neutral spectral point allows $g(P)=e(P-k)+\omega$ at any $P$.
2. Every $(\omega,k)\in\Sigma$ satisfies $\omega\ge h_g(k)$.

In condition 1 one can equally exclude only strict sign crossings. This is a statement about spectral support and energy accounts. A spectral point need not have nonzero probability by itself.

**Proof.** A supporting slope at $P$ gives $g(P)-g(P-k)\le v(k)\le h_g(k)$. Thus condition 2 leaves a strict deficit after paying for excitation.

Conversely if $`\omega<h_g(k)`$, some supporting slope at a finite $P_0$ has $v(k)>\omega$. Choose any integer

$$
n>\frac{e(0)-g(P_0)+v(P_0)}{v(k)-\omega}.
$$

Additivity puts $(n\omega,nk)$ in the spectrum. The residual

$$
G(P)=g(P)-e(P-nk)-n\omega
$$

is negative at zero, since $e(-nk)>g(-nk)\ge g(0)$. At $P=nk$ the support bound makes it strictly positive. Varying $P$ on that segment gives the required crossing. Both endpoint signs persist in an open neighborhood of the spectral point. This proof uses finite recoil and the actual value $e(0)$. It also works if the gap is a fixed constant at every momentum.

**Resource cost.** Each witness is finite. There is no uniform bound on multiplicity, momentum, run time, apparatus size or the inverse of a matrix element. Testing only through multiplicity $n$ and finding no crossing on that segment implies $\omega\ge[g(nk)-e(0)]/n$. A finite list of null detections cannot certify that kinematic statement. Stability of absorption in the reverse experiment adds no missing channels unless access to the reverse preparations and a nonzero coupling are independently established.

## 2. What local operations add

Here is one sufficient route to the additive spectrum. Suppose translations $U(z)$ are strongly continuous, preserve the vacuum $\Omega$, and act on bounded local observables by $\alpha_z$. Assume observables commute at sufficiently large spatial separation and that vacuum expectations cluster under those separations. Let $\mu_A$ be the joint spectral measure of $A\Omega$ and take $\Sigma$ to be the closure of the union of these supports. This is the vacuum observable sector. Other charges require separate reasoning.

For a large spatial translation $r$, put $C_r=A\alpha_r(B)$. Each finite product belongs to some bounded region, which may grow. For fixed spacetime displacement $z$, commute the separated factors and cluster to obtain

$$
\langle C_r\Omega,U(z) C_r\Omega\rangle
\longrightarrow
\langle A\Omega,U(z) A\Omega\rangle
\langle B\Omega,U(z) B\Omega\rangle .
$$

Indeed the separated groups are $`A^*\alpha_z(A)`$ and $`\alpha_r(B^*\alpha_z(B))`$. Fourier testing against a smooth compactly supported spectral function is justified by the uniform norm bound and its integrable Fourier transform. The limiting spectral measure is the convolution $`\mu_A*\mu_B`$. Every neighborhood of a sum of two support points therefore has positive weight for some finite separation. Taking closures proves additivity. This argument does not make $C_r$ an interaction that a particular small detector can implement.

### A sufficient readout condition even for singular spectra

Suppose a weak transition has the following leading response coefficient, averaged over a scan $P(\lambda)=\lambda nk$, $0\le\lambda\le1$, and divided by observation time $T$. Write $s=(\eta,q)$ and $G(\lambda,s)=g(P(\lambda))-e(P(\lambda)-q)-\eta$.

```math
R_T=\int d\mu_A(s)\int_0^1 d\lambda\,
m(\lambda,s)\frac1T\left|\int_0^T e^{itG(\lambda,s)}dt\right|^2 .
```

This form results from squaring the first order time integral for a momentum conserving transition when the remaining squared coupling and scan density are $m\ge0$. Assume some accessible $A$ gives positive weight to a neighborhood $B$ of the amplified violation where the endpoint signs are strict. Require $m\ge m_0>0$ there near the resonances and a uniform Lipschitz bound $L>0$ for $G$ in $\lambda$. One may shrink to a compact subset of positive weight with uniform endpoint margins and a uniform coupling bound on $|G|$ sufficiently small.

For every such $s$, a root has a surrounding interval of length $2/(LT)$ with $|G|\le1/T$ for all sufficiently large $T$. On that interval the squared integral divided by $T$ exceeds $T/2$, directly from the sine formula. Thus

$$
\liminf_{T\to\infty}R_T\ge m_0\mu_A(B)/L>0
$$

using the retained subset as $B$. Small transverse momentum spread also works if the uniform bounds persist. A scan avoids assuming a smooth density at a selected energy. This is a lower bound on a perturbative coefficient, with the coupling expansion taken first. It is neither a finite-coupling late-time probability nor a guarantee of a measurable rate. To infer positivity from silence one needs such coverage for every possible violation, including the amplified channels. A detector coupling only to one quantum can miss the entire construction.

## 3. A precise circularity test for internally assembled bodies

Suppose now that $g$ really is the finite convex **floor of a charge sector** $a$. Let $B(k)$ be the neutral energy floor. Assume addition of separated clusters across sectors and a state of opposite charge at momentum zero of finite cost $C$. Infima suffice. Adding a resting body to neutral radiation, then separately adding the resting opposite charge to the moving body, gives

$$
g(k)-g(0)\le B(k)\le g(k)+C .
$$

The support bounds imply

$$
h_g(k)=\lim_{n\to\infty}\frac{g(nk)}n
      =\lim_{n\to\infty}\frac{B(nk)}n .
$$

For the first equality, a support at $nk$ gives the upper bound $g(nk)\le g(0)+nh_g(k)$. Every fixed support at $P_0$ gives a lower bound $nv(k)+g(P_0)-v(P_0)$. Divide by $n$ and take the supremum. The second equality follows by the displayed sandwich.

In fact the full velocity set can be reconstructed,

```math
\boxed{\displaystyle V_g=\{v:\ v(k)\le\omega\ \text{for all }(\omega,k)\in\Sigma\}.}
```

Neutral addition gives $B(nk)\le n\omega$, proving one inclusion. For the other, every $v$ on the right satisfies $nv(k)\le B(nk)$, hence $v(k)\le h_g(k)$ for all $k$. A point outside a closed convex set in finite dimensions is strictly separated by some linear functional, so $v\in V_g$. Here the neutral spectrum must be the one used to define the floors.

Consequently every such sector floor gives the same velocity hull. If one claims access to every velocity inside a proposed signal cone using these floors alone, that claim already entails positivity for the whole cone. It needs independent evidence. A fast wave packet, an excited branch and a minimum-energy moving body have different roles.

## 4. Local counterexample with two fields mixed by the equations

In one spatial dimension consider two real canonical free fields collected in $\Phi$ with

```math
\partial_t^2\Phi-D\partial_x^2\Phi+A\Phi=0,\qquad
D=\mathrm{diag}(1,1/4),\qquad
A=\begin{pmatrix}16/25&1/4\\1/4&181/400\end{pmatrix}.
```

The mass matrix is positive definite. The conserved local energy density is half the sum of $|\partial_t\Phi|^2$, $(\partial_x\Phi)^TD\partial_x\Phi$ and $\Phi^T A\Phi$. The flux $-(\partial_t\Phi)^TD\partial_x\Phi$ has absolute value at most that density. Integration on a contracting interval proves propagation speed at most one. The same equation propagates the field commutator from canonical initial data supported at coincidence, giving locality for this cone.

The squared frequencies are the two eigenvalues of $Dk^2+A$. Both exceed $k^2/4$ and the high-frequency speeds approach $1/2$ and $1$ by the two-by-two eigenvalue formula. Both eigenvectors have a nonzero first component, so a local first-field probe sees both branches. The fast branch permits packet velocities arbitrarily close to one. At $k=1$ the lower frequency is exactly $4/5$. Hence full unit-cone positivity fails. Yet every multiparticle energy exceeds or equals half the absolute total momentum. The vacuum is a ground state of every $H-vP$ with $|v|\le1/2$.

For an explicit material sector one may adjoin free tagged fields with energies $\sqrt{1+P^2/4}$ and $\sqrt{4+P^2/4}$. The lower branch is a charge floor. One tag is required, and additional excitations cost at least half their momentum magnitude, which cannot lower the energy of the tag at fixed total momentum. Such detectors are protected kinematically even against radiation from both mixed fields. This is an example of locality with restricted detector coverage. It does not exclude building a faster apparatus by other means, and the free model itself supplies no scattering vertex.

**What a faster detector would change.** Hypothetically insert $g(P)=\sqrt{1+P^2}$ and $e(P)=g(P)+1$. For $n$ copies of the slow point $(4/5,1)$ the maximum kinetic saving after emission is bounded by $n/5$, so $n\le5$ cannot cross, by the strict speed bound at finite momentum. At $n=10$ the residual is negative at $P=9.95$ and positive at $P=9.96$. [Rational sign checks](local.txt) verify the bracket. This is the predicted failure of kinematic protection if the faster probe can be prepared and the channel exists.

## 5. Where established field theory applies

The finite recoil comparison is related to the critical velocity for a moving impurity, where allowed excitation numbers and recoil enter the energy account. [Castin, Ferrier-Barbut and Salomon, Section 2](https://arxiv.org/pdf/1408.1326). Inertial detector calculations with a prescribed trajectory also show excitation when a phase velocity falls below the detector speed. [Husain and Louko](https://arxiv.org/pdf/1508.05338). The argument above keeps the final detector momentum in the account.

Kuckert's Proposition 5.1 assumes passivity for **all** inertial generators in the chosen unit cone and translation unitaries in the observable von Neumann algebra, with a cyclic vector. It concludes the spectrum condition. [Kuckert, Section 5](https://arxiv.org/pdf/hep-th/0107236). A selected family of quiet detectors need not implement those cycles or velocities.

Bros and Epstein impose microcausality and spectral positivity relative to the **same** Lorentz cone. Under their field and translation hypotheses this fixes the shape of stable spectral shells and the relevant continuum boundaries. [Bros and Epstein, Sections 2–3](https://arxiv.org/pdf/hep-th/0204118). Thus if the detector argument provides full coverage in the required sectors, their result supplies a route to matched dispersion laws. It does not determine the initial cone, the mass values, the transition rates, or whether an arbitrary selected feature inside a continuum is a spectral boundary.

For instance, consider the R154 contact example $F(P)=s+a/s$ with $s=\sqrt{1+P^2}$ and $`0<a<1`$. Its group velocities approach both unit endpoints and its energies exceed $|P|$. But $F(P)^2-P^2=1+2a+a^2/(1+P^2)$ varies. It could not be an isolated massive shell or a covered continuum boundary under those full field-theoretic assumptions. The explicit mode coupling in that example made no such locality claim.

**One further obstruction survives full neutral coverage.** Consider a free complex field with mass $m$ and conserved integer charge $Q$. Replace the time generator by $H_\mu=H_0-\mu Q$ with $`0<\mu<m`$. Each charged field simply acquires a time-dependent phase, so locality is unchanged. All charge-preserving observables have unchanged evolution. Energies remain nonnegative, but the two one-particle energies are $\sqrt{m^2+p^2}\mp\mu$. The lower one lies below $|p|$ at sufficiently large momentum. Every process of fixed total charge, including energy exchange with an internal detector whose charge is counted, cancels the shift. This is an ambiguity in extending observable translations to charged fields. A fixed reference for the charged generators or additional spectral assumptions are needed to remove it. For example, if each excitation has an equal-energy opposite-charge partner at the same momentum and clustering combines them, neutral positivity applied to the doubled point immediately gives charged positivity.

No general implication from a detector's finite size, stability, or ability to exchange messages to the required full-cone coverage has been assumed.

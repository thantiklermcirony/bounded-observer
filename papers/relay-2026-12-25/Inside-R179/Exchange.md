# Can two clocks distinguish what separate calibrations miss?

**Daniel John Murray · Bounded Observer · R179 · Main physics working paper**

[Guide](README.md) · [Energy law](Legendre.md) · [Inverse problem](Spectrum.md) · [Independent resonance comparison](Pairing.md) · [Feedback model](Gravity.md) · [Bounds](exchange.py) · [Results](exchange.txt)

Consider two worlds with the same set of wavelengths, the same interaction strengths and even the same set of products of wavelength-inverse and strength. Measuring the clock's inverse vacuum mass at **every** bare inertia cannot distinguish them. All power sums of the couplings also agree. The two worlds differ in which strength goes with which mode.

In a specified finite reduction, a single measurement on **two visible clocks** distinguishes this pair with error below 1.5% under each hypothesis. They evolve freely between preparation and readout. Their kinetic energy changes the dynamics of the other modes through the same term that changes their own inertia. The bound survives slowly expanding homogeneous geometry driven by the joint mean energy. No truncation in the oscillator occupation numbers is needed.

The price is substantial. We assume quantum mechanics, selected spatial modes, a coherent superposition of different clock momenta, a timed collective readout, and in §5 a particular semiclassical rule for gravity. An unobserved system that keeps a record of which clock moved can destroy the comparison. No observation of such fields in nature is claimed.

## 1. Which facts about the two worlds coincide?

Use units $\hbar=1$ and tensor speed 1. Take $k_0=3\sqrt2/4$ and the following pairing from [Pairing](Pairing.md).

| $k_i/k_0$ | $b_i$ in A | $b_i$ in B | $b_i k_i/k_0$ in A | $b_i k_i/k_0$ in B |
|---|---|---|---|---|
| $1/2$ | $1/16$ | $1/8$ | $1/32$ | $1/16$ |
| $1$ | $1/8$ | $1/32$ | $1/8$ | $1/32$ |
| $2$ | $1/32$ | $1/16$ | $1/16$ | $1/8$ |

The classical extra coordinates can stay at zero on identical visible histories. The resting quantum frequencies agree, as does the product rest ground state. The eigenvalue lists of the coupling matrices agree, so every trace of a matrix power agrees. In particular the leading inclusive coefficient of the separate R178 scattering model agrees if its couplings are matched. By [Legendre §6](Legendre.md), the rest vacuum dispersion curvature is

```math
 F(M)=\int_0^\infty e^{-Mt}\prod_i(1+b_i k_i t)^{-1/2}\,dt .
```

It is identical in A and B for every $M>0$. Yet the full kinetic laws are different because the association of $b_i$ to $k_i$ differs. The example depends on *selective* spatial access. Giving every species the same full spatial list would turn this particular change of labels into a permutation with no observational effect.

For a concrete finite geometry use a periodic cube of initial side $4\pi/k_0$ and volume $M=(4\pi/k_0)^3$ between 1600 and 1700. Retain one real mode at each of the first, second and fourth axial harmonics, one per field. For instance each can be an equal, unit-normalized sum of the three axial cosine modes, with isotropic **spatially averaged** gradient tensor. All other spatial modes have been left out of the model. This is a deliberate idealization of mode selection. A full field equation can source other modes.

## 2. The two-clock experiment

Keep the homogeneous visible coordinates $T,X$ of equal inertia $M$, with no potential between them. Write $p,q$ for their momenta. Only $T$ has the extra derivative coupling. The static Lagrangian is

$$
 L=\tfrac M2(\dot T^2+\dot X^2)+
       \tfrac12\sum_i[(1+b_i\dot T^2)\dot Q_i^2-k_i^2 Q_i^2].
$$

The Hamiltonian in a momentum fiber is $(p^2+q^2)/(2M)+h_p$. Put $Z=\sum_i P_i^2/2$, $V=\sum_i k_i^2Q_i^2/2$, $g(v)=\tfrac12\sum_iP_i^2/(1+b_i v^2)$. The ordinary transform of [Legendre](Legendre.md) gives

```math
 h_p=V+R(p),\qquad
 R(p)=\sup_w\{g(w)-M(w-p/M)^2/2\}.
```

Use normalized smooth momentum packets $f$ supported in $[2M-0.05,2M+0.05]$ and $l$ supported in $[0.01,0.05]$. One can use smooth bumps to keep position moments finite. The supports are disjoint. Both lie strictly in the uniform regular region $|p|\sqrt{\max b}<2M$. This excludes the competing branch ambiguity of the Legendre map at every hidden momentum. Prepare

$$
 \Psi(0)=\frac{f\otimes l+l\otimes f}{\sqrt2}\otimes\Omega,
$$

where $\Omega$ is the product rest vacuum for $Z+V$, the same in both models. The initial state has even exchange parity. At elapsed proper time $t\in[641.66,641.86]$ measure the sign of the swap $\mathcal S:(T,X)\mapsto(X,T)$, keeping the hidden modes untouched. This is parity of the clock difference. Assign **even to A, odd to B**. The readout needs coherent access to both arms. The launch energy is finite and supplied at preparation.

For $p$ in the high band and $q$ in the low band the bare kinetic phase is the same on both paths. Set $\chi_p=e^{-ih_p t}\Omega$. The error for desired sign $s$ is the average, against $|f(p)l(q)|^2$, of

```math
 \tfrac14\|\chi_p-s\chi_q\|^2 .                                   \tag{1}
```

This follows by applying $(1-s\mathcal S)/2$ on the two disjoint supports. It requires no return to the initial clock positions. One clock advances much farther than the other. What is tested is the coherence under exchanging them. The source of elapsed time is an extra resource. [Pairing](Pairing.md) instead uses a gate on the mean clock position.

## 3. Why the final signs differ

Let $`E_*=\sum k_i/2`$. For low momentum, $0\le Z-R(q)\le q^2/(2M)$ by using $w=0$ in the supremum. Thus $`\|\chi_q-e^{-itE_*}\Omega\|\le tq^2/(2M)<0.00051`$.

For high momentum set $u=p/M$, $m_i=1+b_i u^2$. The quadratic comparison $h_{\rm lin}=V+g(u)$ has ground energy $E_{\rm lin}=\sum k_i/(2\sqrt{m_i})$ and gap $\delta=\min k_i/\sqrt{m_i}$. Define $d_i=k_i\sqrt{m_i}/2$. From [Legendre §4](Legendre.md) the exact ground energy $E_p$ obeys

$$
 0\le E_p-E_{\rm lin}\le
 D=\frac{27}{512M}\left[(\sum_i\sqrt{b_i}d_i)^2+2\sum_i b_i d_i^2\right].
$$

Indeed $h_p\ge h_{\rm lin}$, and the upper bound comes from evaluating the difference in the quadratic ground state. The exact ground state exists by the confining lower bound. Every normalized ground vector has squared overlap at least $1-D/\delta$ with the quadratic ground state by the spectral gap. Here $D/\delta<1/2$, so there cannot be two orthogonal ground vectors.

The squared overlap of the rest and quadratic ground states is $W=\prod_i2m_i^{1/4}/(1+\sqrt{m_i})$. For any two pure states the operator norm between their projectors is the square root of their lost squared overlap, by diagonalizing on their span. The triangle inequality now bounds the probability $L$ outside the exact ground component of the rest vacuum by

$$
 L\le(\sqrt{1-W}+\sqrt{D/\delta})^2 .
$$

The following outward bounds use the full momentum and time intervals. [Exact rational enclosure](exchange.py) checks the square roots, $\pi$, and the margins.

| Quantity | A | B |
|---|---|---|
| $`E_*-E_{\rm lin}`$ | $(0.185965,0.185979)$ | $(0.190958,0.190973)$ |
| $M D$ | $<0.03$ | $<0.03$ |
| $W$ | $>0.992$ | $>0.992$ |
| $\delta$ | $>0.43$ | $>0.43$ |
| $`\lvert(E_*-E_p)t-j\pi\rvert`$ | $<0.07$ at $j=38$ | $<0.07$ at $j=39$ |

In particular $L<0.0093$. On the exact ground subspace the desired sign is $s=(-1)^j$, with phase error at most 0.07. Orthogonal components can disagree maximally. Consequently

```math
 \tfrac14\|\chi_p-s e^{-itE_*}\Omega\|^2\le
 L+0.07^2/4<0.010525 .
```

Adding half the low-momentum error to the square root gives **static error below 0.011**. This is an interference measurement of an energy difference. Adding the same scalar to both arms changes nothing. A momentum-dependent subtraction that changes $`E_p-E_*`$ would change the clock law and the predicted outcome. No independent, momentum-dependent counterterm is allowed in this comparison.

## 4. Which record matters?

The signal above can live in a relative phase even if the two hidden states have almost unit overlap modulus. Reading only a loss of visibility would discard it. A clock-local change to the dispersion could also produce a phase. The result discriminates the stated two hypotheses. It does not prove from a single parity measurement that hidden modes exist. An uncontrolled relative phase or an asymmetric change in a visible clock is an alternative explanation. Compare [Spectrum](Spectrum.md) for a modulus-based inversion, [Pairing](Pairing.md) for a number transfer and [purity](Purity.md) for a test insensitive to purely visible unitary evolution.

## 5. Coupling the energy back to the volume

Take the homogeneous, spatially averaged semiclassical prescription in [Gravity §8](Gravity.md), with no relative potential. Put $z=\log A$ for the scale factor $A$, $z(0)=0$. For this experiment both visible momenta are conserved, and the finite number of spatial modes still have their **full** occupation ladders. Use

```math
 \begin{aligned}
 \mathcal H_z &= e^{-3z}(p^2+q^2)/(2M)+h_{p,z},\\
 h_{p,z}&=e^z V+R_z(p),\\
 R_z(p)&= e^{-3z}\sup_w\{g(e^{-3z}w)-M(w-p/M)^2/2\},\\
 i\dot\Psi&=\mathcal H_z\Psi,\qquad
 \dot z=\sqrt{\frac{8\pi G}{3}
       (\rho_\Lambda+ e^{-3z}\langle\mathcal H_z\rangle/M)} .
 \end{aligned}                                                     \tag{2}
```

The powers follow from the volume and the inverse metric on spatial gradients. The comoving coordinates of the modes are fixed. Use $G>0$, $\rho_\Lambda\ge0$ such that initially $\dot z\le9\cdot10^{-12}$ for both preparations in the units of this example. For instance $G=10^{-24}$ and $\rho_\Lambda=1$ suffice since the initial matter density is below 2.01. No measured value is inferred for either parameter. This is an expanding branch with slow expansion, not a static solution at nonzero matter density.

On $0\le z\le0.01$ the unique maximizing velocity is regular. Uniformly on the two momentum bands,

$$
 0.63 Z\le R_z(p)\le Z,\qquad
 |\partial_z R_z(p)|\le4.5 Z,\qquad
 |\partial_z h_{p,z}|\le 8 h_{p,z} \quad\text{as forms}.
$$

Use $w=p/M$ for the lower bound and $e^{-0.03}/(1+(2.00004)^2/8)>0.63$. The derivative of the exponential prefactor costs at most $3Z$, while $|v g'(v)|\le Z/2$. These estimates also imply $|h_{p,z}-h_{p,0}|\le 8z h_{p,0}$ as forms. Since the total energy derivative along a solution is its explicit parameter derivative times $\dot z$, $\langle\mathcal H_z\rangle\le e^{8z}\langle\mathcal H_0\rangle$. Consequently $\dot z\le\dot z(0)e^{5z/2}<10^{-11}$ until $z=0.01$. This keeps $z<10^{-8}$ through time 643.

**Existence over the window.** Here are domain details for (2). Work on the bounded conserved visible momentum bands. The common operator domain is that of $Z+V$ (tensored with visible momentum space). The term $R_z-e^{-3z}Z$ is a bounded multiplier between $-e^{-3z}p^2/(2M)$ and zero by testing $w=0$. The quadratic oscillator part $e^{-3z}Z+e^z V$ has the same domain with uniformly equivalent graph norms over this compact range. This follows, for example, by integration by parts in momentum coordinates, where the real cross term between $Z$ and $V$ is bounded below by a constant times minus the squared norm. Smooth rapidly decreasing functions are a common core. Regularity of the maximizer and the derivative bound give strong continuous differentiability from this domain to the Hilbert space for any prescribed continuously differentiable path $z$. The common-domain evolution theorem applies to these self-adjoint generators. See [Schmid and Griesemer on Kato's theorem](https://arxiv.org/abs/1203.4700).

For completeness, iterate the following map on nondecreasing continuously differentiable trial paths starting at zero, with slope at most $10^{-11}$. Evolve the state with the trial path and integrate the right side of (2) to obtain the next path. The energy estimate just given makes this map invariant on $[0,643]$. The propagated graph norms are uniformly bounded. Indeed a stepwise frozen evolution preserves the instantaneous graph norm on each step. Changing $z$ by $\Delta z$ multiplies it by at most $1+C|\Delta z|$ by domain equivalence and the derivative bound. The total variation is bounded. The estimate passes to the strong limit by weak compactness in the graph domain.

For two trial paths, Duhamel thus bounds their state difference by $C_1\int_0^t|z_1-z_2|$. Their expectation difference is bounded by $C_2$ times the sum of their state norm difference and $|z_1(t)-z_2(t)|$ by inserting and subtracting the same operator on the two domain vectors. The square root is Lipschitz away from zero because one momentum is always in the high band. The difference of the next paths at $t$ is therefore bounded by $C_3\int_0^t|z_1-z_2|$, with finite constants on this window. Iteration converges by the factorial estimate. The same bounds give uniform convergence of the derivatives, hence a continuously differentiable solution, and uniqueness by Grönwall. Energy differentiation can also be obtained from differences of the two expectations using graph continuity. This argument is for (2) and the bounded momentum sector only.

**The read survives.** Remove the visible kinetic phase along the actual path. It is a momentum-dependent unitary commuting with the exchange, so it has no cost in (1). In each fiber compare the remaining hidden state with the static evolution from $\Omega$. Along the actual trajectory its hidden energy stays below $`e^{8z}E_*<2`$, and the static energy stays below $`E_*<2`$. Thus the static form energy in the moving state is at most $2/(1-8z)$. Differentiate the overlap. By Cauchy–Schwarz for the form difference, the absolute derivative is bounded by

$$
 8z\sqrt{2\cdot 2/(1-8z)}\le17z .
$$

The norm distance squared is at most twice the integral of this bound. It is at most $17\cdot10^{-11}\cdot643^2$, so the norm error is below $0.0084$. The estimate is uniform and survives integrating over visible momenta. Projecting onto the wrong exchange sign and using the triangle inequality gives

$$
 \boxed{\Pr(\text{wrong sign})\le(\sqrt{0.011}+0.0084)^2<0.015.}
$$

The feedback law acts on the joint expectation of the superposition. Branchwise classical metrics would be a different rule. No bound here controls shear, local gravitational records of the paths, unretained spatial modes, or a quantized metric.

## 6. What has and has not been unified

The same finite kinetic law sets the clock dispersion, the hidden excitation frequencies, and the energy sourcing (2). The clocks themselves supply the energy after launch. The result uses no separately timed modulation during the evolution. The vacuum, finite spatial selection, derivative interaction, quantization, mean-energy rule and access to preparation and swap measurement still enter as assumptions. Absolute time and the implementation of a nonlocal exchange read are real physical costs. The model is one consistent finite comparison, with no derivation of these assumptions from bounded observation alone.

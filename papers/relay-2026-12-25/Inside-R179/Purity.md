# Can a clock correction alone explain the result?

**Daniel John Murray · Bounded Observer · R179 · Control for a competing explanation**

[Guide](README.md) · [Same pair and apparatus](Exchange.md) · [Checks](purity.py) · [Results](purity.txt)

An extra term in the clock's own energy can shift an interference fringe. A fitted phase can therefore explain the sign of a swap without any extra field. Here is a different measurement on the same initial state that excludes every closed, deterministic, unitary dynamics of the two visible clocks **alone**, assuming pure preparation and identical independent copies. The test can detect a lost record. It cannot say who took it.

## 1. Two exchanges with different meanings

The measurement in [Exchange](Exchange.md) interchanges **the two clocks inside a single preparation**. Here prepare two copies independently. At equal elapsed times, interchange **the entire visible pair between copies**, leaving the other modes alone. For visible density operator $\rho$ the probability of an antisymmetric outcome is

```math
 P_{\rm anti}=\tfrac12(1-\mathrm{tr}\,\rho^2).
```

Expand the exchange in any orthonormal basis to get this identity. Any identical pure visible outputs give zero. A closed visible Hamiltonian can be interacting, nonlinear in the momenta, time dependent, or miscalibrated and still preserve purity. The test requires the same unitary, same pure input and same time in both copies. A distribution of unrecorded times or phase errors can also make a mixture.

Two-copy measurements of purity have an experimental precedent in [Islam and collaborators](https://greiner.physics.harvard.edu/papers/201512-measuring_entanglement_entropy_in_a.html). The short-time calculation below is related to the entanglement timescale of [Yang](https://arxiv.org/abs/1707.05792) and [Cresswell](https://arxiv.org/abs/1709.10064). The application here concerns the reciprocal inertia of this clock, with a separate finite bound.

## 2. A strict criterion in the free model

Take the static kinetic law in [Spectrum §1](Spectrum.md), with a visible pure packet in the regular interval and a hidden pure state in the oscillator domain, initially independent. Include any uncoupled visible reference in the packet. Two independent draws $p,r$ from its clock momentum distribution select two normalized hidden evolutions $\chi_p,\chi_r$. Tracing out the hidden sector and squaring the kernel gives

$$
 P_{\rm anti}(t)=\tfrac12\mathbb E_{p,r}\big[1-|\langle\chi_p,\chi_r\rangle|^2\big].
$$

The same identity holds for the common mean-energy trajectory of Exchange because the generator remains diagonal in clock momenta. Purely visible kinetic phases disappear. In static geometry the short-time coefficient is

```math
 \lim_{t\downarrow0}\frac{P_{\rm anti}(t)}{t^2}
 =\tfrac12\mathbb E_{p,r}\mathrm{Var}_{\Omega}(D_p-D_r)
 =\tfrac14\mathbb E[(D_p(P)-D_r(P)-D_p(P')+D_r(P'))^2].          \tag{1}
```

Here $P,P'$ are two independent hidden momentum vectors drawn from the initial hidden distribution. To see the first equality, rotate both states by the inverse evolution of one. Project the other orthogonally to the initial vector. Its derivative at zero is the perpendicular part of $-i(D_p-D_r)\Omega$. The squared projection is exactly the bracket on the preceding line. The uniform momentum-band bound on $D_p$ permits dominated convergence. The second equality is the elementary two-sample variance identity.

For any $|p|>|r|$ the absolute maximizing velocity at $p$ is strictly larger than at $r$, since the unique regular solution increases with positive momentum and the law is even. At fixed remaining hidden momenta, the derivative of $D_p-D_r$ in $P_i^2$ equals

$$
 \frac12\left(\frac1{1+b_i v_p^2}-\frac1{1+b_i v_r^2}\right).
$$

This is strictly negative for every active $b_i$. Thus any level set of the difference has at most two values of $P_i$ per slice, and has Lebesgue measure zero. A normalizable hidden oscillator state on the line has an absolutely continuous momentum law. Its variance in (1) is strictly positive. Therefore, given a spread of **absolute** clock momenta, the coefficient vanishes **if and only if no active coupling is present** in this class. Motion of opposite signs at the same absolute momentum is blind to this interaction. The conclusion is exact for the stated finite law with normalizable hidden states. Generic loss of purity in nature has many explanations.

## 3. A finite test on the very same A and B preparations

Use either law of [Exchange](Exchange.md), including its optional feedback (2), with the same common pure input. Read a pair of copies at the same time $2\le t\le2.1$ in the model units. Call $p$ the high momentum and $q$ the low one. Compare the high fiber first to the static quadratic evolution from the rest vacuum. For $u=p/M$ and $m_i=1+b_i u^2$, the momentum variance of each ideal oscillator is

$$
 \langle P_i^2\rangle_t
 =\tfrac{k_i}{2}\left[\cos^2(k_i t/\sqrt{m_i})+
                       m_i\sin^2(k_i t/\sqrt{m_i})\right]
 \le k_i m_i/2.
$$

The ideal state is Gaussian. The norm of the discrepancy between the exact and quadratic static generators applied to it is bounded by

```math
 \frac{27\sqrt{105}}{512M}\left(\sum_i\sqrt{b_i}\,k_i m_i/2\right)^2.
```

Use the pointwise multiplier bound of [Legendre](Legendre.md), the triangle inequality for fourth moments of $\sum\sqrt b_iP_i^2$ in the $L^4$ norm, and $\langle P_i^8\rangle=105\langle P_i^2\rangle^4$. The sum is below one because $\sqrt{\max b_i}<0.354$, $\max m_i<1.501$ and $\sum k_i/2<1.86$. Integrating for at most 2.1 gives state error below 0.0008. The additional expansion error through 2.1 is below 0.00003 per fiber by the last estimate in Exchange §5. For the low fiber the static error relative to the rest state up to phase is below 0.000002 by Exchange §3.

In either hypothesis take the mode with $b_i=1/8$. Its $m_i$ lies between 1.499 and 1.501, and its angle lies between 0.86 and 1.83. The sine is at least 0.75. The sudden change from rest followed by a constant inertia gives final mean occupation in the rest basis

$$
 \nu=\frac{(m_i-1)^2}{4m_i}\sin^2(k_i t/\sqrt{m_i})>0.023 .
$$

The squared overlap of that single-mode squeezed vacuum with its initial state is $(1+\nu)^{-1/2}$. Thus the norm of the component of the ideal high state perpendicular to the full rest vacuum exceeds 0.104. The vector error of the high fiber and the projector error for the low fiber together cost less than 0.001. It follows that $1-|\langle\chi_p,\chi_q\rangle|^2>0.01$. Half the independent visible momentum pairs use opposite bands, giving

$$
 \boxed{P_{\rm anti}>1/400}
$$

under both A and B. This test addresses a different question from the late sign measurement. It needs new copies, since making an early measurement can destroy a later signal.

With 2,000 independent pairs the probability of missing every antisymmetric outcome under these assumptions is below $e^{-5}$. Observing such an outcome rejects the ideal pure visible-only explanation. Mixed preparation, environmental noise, a shared environment between copies, uncertain relative read time or readout errors can invalidate that inference. In particular a hidden bath and the specific fields of these papers need not be distinguishable by this test. Real certification needs independent preparation and error controls.

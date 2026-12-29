# The same gravity-like reading, two different clocks

**Daniel John Murray · Bounded Observer · R381 · 29 December 2026**

[Stationary response](Field.md) · [Lean steps](Delay.lean) · [Direct update and mode tests](delay.py) · [Results](delay.txt)

A static fit can hide a decisive difference. Two local rules conserve exactly the same total and have the same stationary response to every source. In one, doubling the wavelength costs about sixteen times the waiting time. In the other it costs about four times. **A fast response would rule out a whole class of mechanisms even if every static test passed.** This is a prediction within a family of linear models. There is no measured gravitational relaxation here.

## 1. Let exchanges generate the compensation

On a finite connected graph let $B=D_r^{-1}\mathcal L$ for the positive conductance Laplacian. Its natural inner product weights sites by $r_i$. Constants are its entire kernel. Let $h=D_r^{-1}f$ be a local drive. Start the scalar $x$ at zero. Each tick compare the local values of a quantity $w$ and move the conserved scalar between neighbours in proportion to their difference,
$$
 w=Bx+\mu x-h,\qquad x^+=x-\tau B w .
$$
Only incident bonds enter each of the two stages. Every exchange cancels in $\sum_i r_i x_i$. In a stationary state $Bw=0$, hence $w$ is constant. The conserved initial total fixes this constant. Multiplying by $D_r$ gives
$$
 (\mathcal L+\mu D_r)x=f-r\frac{\sum_i f_i}{\sum_i r_i}.
$$
This derives the spread-out compensating term of [Field](Field.md) from local conservation, connected relaxation and the specified initial total. No site has to evaluate that average. The choice of conserved scalar, drive and exchange rule still needs a physical explanation.

There are two distinct sources here. The instantaneous forcing of $x$ is $\tau B h$, a local zero-sum change. The equilibrium equation has the effective source on the right above. An extra inverse Laplacian in reaching equilibrium makes that distinction possible. A locally neutral drive in the **equilibrium** equation instead has the cancellation described in Field.

For any positive eigenvalue $\lambda$ of $B$, choose $0<\tau\lambda(\lambda+\mu)<1$ uniformly over the spectrum. The equilibrium amplitude is $h_\lambda/(\lambda+\mu)$. The fraction still missing at tick $n$ is exactly
$$
 (1-\tau\lambda(\lambda+\mu))^n .
$$
The unscreened case $\mu=0$ gives a static response proportional to $1/\lambda$. The half-time is asymptotic to $\log(2)/(\tau\lambda^2)$. On a fixed low winding of the periodic graphs, $\lambda\sim p(k)$ is of order $L^{-2}$ by the cell calculation with the weighted eigenvalue problem. Thus the required time grows as $L^4$. At any fixed time the longest waves in an increasing system have seen a vanishing fraction of the final response.

## 2. Why the slow response is hard to avoid

**Scalar version.** On a translation-invariant lattice a finite-range reflection-symmetric time step on one real field has a Fourier update $x^+=(1-q(k))x+s(k)h$. Conservation of the total for arbitrary fields and drives gives $q(0)=s(0)=0$. Fixed finite stencils give analytic even functions, so $|s(k)|\le C|k|^2$. Suppose the stationary susceptibility $H=s/q$ is at least $m/|k|^2$ on a ray, $m>0$. For a stable low mode with $`0<q\le1`$,
$$
 q\le (C/m)|k|^4,\qquad
 1-(1-q)^n\le n(C/m)|k|^4.
$$
Half the static response requires $n\ge m/(2C|k|^4)$. These finite inequalities are checked in [Delay.lean](Delay.lean). A higher-order zero of the drive can make it slower.

**Several internal variables, one slow mode.** Here is a stronger statement without reflection symmetry. Use a fixed finite number of real variables per cell, with finite-range time-independent update and forcing on an infinite translation-invariant lattice, sampled on larger periodic boxes. In a fixed direction write the Fourier update at $k=\epsilon e$ as
$$
 y^+=T(\epsilon)y+d(\epsilon)h,\qquad z=c(\epsilon)y.
$$
The row measuring $z$ is fixed and local. Assume the following.

- At zero, 1 is a simple eigenvalue. All other eigenvalues have modulus strictly below 1. A left eigenvector $\ell$ expressing conservation obeys $\ell d(0)=0$.
- At small nonzero $\epsilon$ all modes are strictly stable. The stationary response of $z$ to a unit drive has magnitude at least $m/\epsilon^2$.

Then the number of ticks needed **to settle**, meaning the complex mode error remains below half the equilibrium magnitude, is at least of order $\epsilon^{-4}$.

**Proof.** The simple eigenvalue $\rho(\epsilon)$ and its projector $P(\epsilon)$ are analytic near zero by the characteristic polynomial and the isolated simple root (or by integrating the resolvent over a small fixed circle). The complementary powers decay uniformly as $C_0 r^n$ for some $r<1$ by the resolvent on a fixed circle enclosing that spectrum alone. The equilibrium response is
$$
 H=\frac{cPd}{1-\rho}+H_{\rm fast},\qquad H_{\rm fast}=O(1).
$$
Conservation makes $P(0)d(0)=0$. Hence $cPd=O(\epsilon)$ and the assumed pole implies $1-\rho=O(\epsilon^3)$. Real coefficients give $\rho(-\epsilon)=\overline{\rho(\epsilon)}$. The real part of $1-\rho$ is even, hence $O(\epsilon^4)$. Stability now implies $`0<1-|\rho|\le1-\mathrm{Re}\,\rho=O(\epsilon^4)`$.

Starting at zero, the missing response after $n$ ticks is $\rho^n(H-H_{\rm fast})+O(r^n)$. Its magnitude divided by $|H|$ is at least $|\rho|^n(1-O(\epsilon^2))-O(\epsilon^2)$. For all $n$ below a sufficiently small positive constant times $\epsilon^{-4}$ this exceeds one half by Bernoulli's inequality. A propagating phase can rotate a real projection sooner. The result uses both quadratures of the mode.

The assumption of just one slow mode is testable and essential.

## 3. A faster local mechanism with the identical equilibrium

For simplicity take unit volumes, write $B=C^\top C$ with $C$ the weighted edge gradient, and take $\mu=0$. Retain a current $j$ on edges. Start both $x,j$ at zero. Simultaneously update
$$
 v=C^\top j,\qquad x^+=x+\tau v,\qquad
 j^+=j+\tau C(h-Bx-2v).
$$
The total is still conserved because $C\mathbf1=0$. Only gradients can be generated from zero. Components of $j$ in the kernel of $C^\top$ are decoupled and stay zero. A fixed point has $v=0$ and $C(h-Bx)=0$, so the equilibrium is exactly that of section 1.

For an eigenmode of $B$ with $\lambda>0$ write $E=h_\lambda-\lambda x_\lambda$. Then $E^+=E-\tau\lambda v_\lambda$ and $v_\lambda^+=v_\lambda+\tau\lambda(E-2v_\lambda)$. The difference $E-v_\lambda$ is multiplied by $1-\tau\lambda$ at each tick. Solving the two recurrences gives the missing fraction
$$
 \frac{E_n}{h_\lambda}=(1-\tau\lambda)^n
 \left(1+\frac{n\tau\lambda}{1-\tau\lambda}\right).
$$
Take $0<\tau\lambda<1$. For $n\tau\lambda\to t$ this tends to $(1+t)e^{-t}$, strictly decreasing for $t>0$. The half-time now grows as $1/\lambda$, hence as $L^2$. The additional current creates a second slow direction. This is how the faster rule escapes the previous theorem. More general mechanisms can have other timescales.

## 4. What a bounded observer could distinguish

The [test program](delay.py) uses a periodic cubic graph with unit conductances and $\tau=1/256$ for both rules. It computes the following half-times for the longest axial mode from the exact formulas, rounded up to the first tick by numerical log comparisons.

| Side length | Exchange only | Exchange with current |
|---:|---:|---:|
| 16 | 7,656 | 2,822 |
| 32 | 120,154 | 11,181 |
| 64 | 1,913,214 | 44,614 |
| 128 | 30,574,562 | 178,349 |
| 256 | 489,045,669 | 713,286 |
| 512 | 7,824,141,526 | 2,853,037 |

At side eight the current mechanism is initially slower, 734 versus 517 ticks. The evidence is in scaling. Direct local iteration on the side-eight graph agrees with the formulas on all 512 modes at eight times. The large rows use formulas. They are not billions of simulated ticks.

In a weak probe, the linear harmonic-volume reading on the one-site graph is a known nonzero multiple of the field mode at that time if the geometry follows it quasistatically. That factor cancels in the fraction of the final reading. Compare two or more wavelengths in one large sample, or the same winding on different sizes. Estimate both quadratures of the response. Ratios tending to four when doubling wavelength would exclude the specific $L^4$ model. A reproducible sequence settling in $o(L^4)$ ticks with the required static pole would exclude the whole one-slow-mode family, provided a tick has a common physical calibration. A few sizes cannot prove an asymptotic law. Finite precision, the time to gather records and dynamic back-reaction all require separate modelling.

## 5. Relation to earlier physics and to the founding law

The first example uses the familiar conserved scalar relaxation of Gaussian Model B, discretized here without noise. For context see [Praestgaard, Schmittmann and Zia, section II](https://arxiv.org/pdf/cond-mat/0010053#page=4) and [Chattopadhyay et al.](https://arxiv.org/abs/2304.07279) on dynamic scaling in a stochastic interacting model. The fourth power alone is an established phenomenon. Here it is used as a diagnostic for a proposed static reading and compared with a second realization. No priority claim is made.

Both mechanisms are dissipative descriptions with continuous state variables. Neither supplies a closed finite quantum dynamics. A finite closed unitary cannot implement indefinite exact attraction for all initial states on all accessible degrees of freedom. A proposed microscopic account needs a time horizon, an explicit place where the lost distinctions go and a way to measure the transient using an internal clock. That is where this result meets the finite-memory work.

# Can a memory measure the geometry it helps to produce?

**Daniel John Murray · The Bounded Observer · R227 · Main analytical draft for independent review**

[Guide](README.md) · [Autonomous example](Write.md) · [Recovering the clock without compression](Passive.md) · [Earlier stream model](Carrier.md)

The previous result let material contribute to gravity but treated the material as pressureless. What if a part of the energy operates a memory? We give the memory an internal state. Its motion, its pressure under compression and its contribution to gravity must then come from the same energy.

**Within this model a local clock comparison is sensitive to scale exactly where the trace of the material stress can distinguish nearby internal states at fixed density.** A measurable compression response supplies the missing comparison. There is a complete local failure class. The material can still store information in that class.

## 1 · A dynamical carrier

Away from the weak fronts of section 4, assume a smooth conformal spacetime of dimension $d+1$, $d\ge2$, signature $(+,-,\ldots,-)$ and a known representative $h$. Write the physical metric as $g=\ell^2 h$, $\ell>0$. One could supply the conformal class by the conditional route of R225–226. Here it is an input. Take a conserved nonvanishing directed particle current, the $d$-form

```math
 \mathcal J=n\,\iota_U\mathrm{vol}_g
            =r\,\iota_V\mathrm{vol}_h,\qquad
 V=\ell U,\qquad r=\ell^d n .
```

The velocity is unit in the corresponding metric. The measured crossing counts and $h$ give $r,V$. It suffices to know the count normalization up to a common constant for logarithmic derivatives.

Let the material have a finite-dimensional internal phase space $Z$ with a fixed symplectic form $\omega$. Use the convention $\iota_{X_f}\omega=d_z f$. Each cell has energy per particle $e(n,z)$ with no further dependence on position or clock history. The law is unknown. We assume identical cells and a common identification of their internal states. Define
$$
 U(z)=X_e(n,z),\qquad
 \rho=n e,\qquad P=n^2 e_n,\qquad
 T=(\rho+P)U^\flat\otimes U^\flat-Pg .
$$
The pressure formula follows by varying a cell's volume at fixed state and particle number. These are reversible local laws with no shear stress, heat conduction or particle production. For the perfect fluid variational background see [Brown](https://arxiv.org/abs/gr-qc/9304026). The internal dynamics and measurement assumptions are specified here.

One way to realize the equations is to use material coordinates with a fixed number form. Each worldline contributes the integral of a local symplectic potential minus $`e\,d\tau`$, weighted by its particle count. Choose the potential with exterior derivative $-\omega$. Varying the internal path gives the Hamilton equation. The potential term has no spacetime metric and the count is fixed. In spacetime coordinates the energy term is $`-\int\rho\,\mathrm{vol}_g`$. At fixed current, $\delta n/n=(U^aU^b-g^{ab})\delta g_{ab}/2$, giving the stated perfect fluid stress by metric variation with this signature. Impose $\nabla_a T^{ab}=0$ for an isolated carrier. Its energy component is consistent identically,

```math
 U(\rho)= (e+n e_n)U(n)+n\,d_z e(X_e)
         =-(\rho+P)\nabla_a U^a .
```

The last internal contraction vanishes by antisymmetry. Pressure can change because of internal motion even when the instantaneous internal energy is conserved at fixed density. The spatial Euler equation is an additional equation, not a consequence of the internal one. In [Write](Write.md) all three close together with gravity in a homogeneous model.

## 2 · Two readings and an identity

In units of the representative clock let

```math
 Y(x,z)=\ell X_e(n,z),\qquad
 L(x,z)=\ell\, n\partial_n X_e(n,z),\qquad
 D=Y-dL .
```

Here $Y$ is the measured internal velocity at state $z$. The second reading $L$ is the response of that velocity to a small fractional compression at fixed internal state and fixed local clock conversion. Section 4 gives an ideal way of isolating it without an externally calibrated clock. Measuring the ordinary rate along a changing history alone generally does not supply $L$.

For a spacetime derivative at **fixed internal state**, the chain rule gives

```math
 \boxed{\quad \partial_a Y-L\partial_a\log r
              =D\,\partial_a\log\ell .\quad} \tag{1}
```

If working on the actual history $z(x)$, subtract $D_zY[\partial_a z]$ from the total derivative. Equivalently use a generator recovered by state tomography, as below. Compare states in the same material frame. Unobserved rotations of that frame can masquerade as dynamics.

The trace $`\Theta=\mathrm{tr}_g T=\rho-dP`$ satisfies
$$
 \boxed{\quad \iota_D\omega=\frac{\ell}{n}d_z\Theta.\quad} \tag{2}
$$
Indeed $`d_z\Theta=n\,d_z(e-dn e_n)`$ and the symplectic form does not depend on density. The state variation includes only physically available tangent directions on the internal phase space. On a restricted set one must check which components can be excited and read.

Thus $D\ne0$ at a state if and only if some first-order variation of that state changes the trace at the given density. This is exactly the condition for the vector equation (1) to determine every component of $d\log\ell$ there, provided the fields of readings and derivatives are available. If only derivatives along the material history are available, only the component along the history follows.

With Einstein's law $G+\Lambda g=\kappa T_{\rm total}$ one has

```math
 R=\frac{2(d+1)\Lambda-2\kappa\,\mathrm{tr}_g T_{\rm total}}{d-1}.
```

For variations of the carrier state at fixed density with the other traces fixed, the corresponding constitutive trace contribution to $d_z R$ is $`-2\kappa n\,\iota_D\omega/((d-1)\ell)`$. This comparison concerns different admissible configurations. It does not permit varying curvature and stress independently on a single fixed solution. Equation (1) itself uses no gravitational field equation.

In particular a constant rest energy, a state-independent binding contribution and an additive vacuum term can contribute to gravity without producing any internal comparison in (1). An absolute energy cannot be recovered from an unobservable common phase.

## 3 · The precise scope of reconstruction

Choose any fixed linear component $b$ with $b(D)\ne0$. Then
$$
 \beta_a=\frac{b(\partial_aY-L\partial_a\log r)}{b(D)}
$$
must agree for every component and every tested state, including testing the undivided relation at zeros. Where nonzero tests cover a connected region this determines at most one metric up to a positive constant. Density of the tested open set suffices for uniqueness by continuity of $\beta$. For existence one needs a smooth common one-form, $d\beta=0$ and zero periods around all loops, then $\ell$ is obtained by integrating $\beta$. If $h$ is replaced by $e^{2\tau}h$, $r,Y,L$ multiply by $e^{d\tau},e^{-\tau},e^{-\tau}$ respectively. The inferred $\beta$ changes by $-d\tau$, leaving the reconstructed metric unchanged.

There is a local converse for the **internal constitutive law**. With the recovered $\ell$, put $n=r\ell^{-d}$ and $F=Y/\ell$. Equation (1) gives
$$
 \partial_a F=(L/\ell)\partial_a\log n.
$$
On a patch where $dn\ne0$ use $n$ as one coordinate. The other derivatives vanish, so $F$ depends on position through $n$ alone with logarithmic slope $L/\ell$. For a Hamiltonian realization require $\iota_F\omega$ exact in $z$ at each $n$. Integrate on each internal chart with a fixed base value. This gives $e$ up to a function of $n$ alone. At repeated density values and across critical levels require agreement of the reconstructed laws and smooth extension, including the slopes. On an open constant-density region one still has to check that the assigned slopes refer to the same law. The Euler equation, any remaining energy contribution, gravity and the actual availability of the measurements must all be checked separately.

When $D=0$ throughout a connected density interval for all internal states, $n\partial_n X_e=X_e/d$. Therefore on a connected state space
$$
 e(n,z)=e_0(n)+n^{1/d}b(z).
$$
The converse is immediate. The state-dependent part has $P=\rho/d$ by itself. Its contribution to trace is zero, and $Y=r^{1/d}X_b$ for every scale. Rescaling the physical clock and assigning the same counts to a different volume exactly compensate. This does not prevent $X_b$ from generating a nontrivial internal computation. Nor does a single zero of $D$ imply this law on a neighbourhood. Gravitational or other independent experiments may still determine the scale.

For errors, let an entry of (1) be $a=\beta b$ with measured values $\hat a,\hat b$ and absolute bounds $\epsilon_a,\epsilon_b$. Any compatible $\beta$ satisfies
$$
 |\beta-\hat a/\hat b|\le
 \frac{\epsilon_a+|\hat a/\hat b|\epsilon_b}{|\hat b|-\epsilon_b},
 \qquad |\hat b|>\epsilon_b .
$$
A small trace contrast is a genuine conditioning problem. The bounds must include derivative and compression errors, and the error in estimating the fixed-state response.

## 4 · Reading the compression derivative on a sound front

An ideal experiment can use a weak discontinuity. This means the fluid variables are continuous across a moving surface with a finite jump in their first derivatives, not a shock of finite amplitude. Assume piecewise smooth solutions, a physical metric and a representative $h$ both piecewise smooth and at least $C^1$ in common coordinates and a wave front transverse to the material histories. In particular $\ell$ is $C^1$. The result is conditional on a resolved such front. It does not assume the experiment can create arbitrary sharp features without cost.

Let $k$ be the surface conormal. Continuity makes each first derivative jump a multiple of $k$. Denote jumps by brackets. Since $U(z)=X_e(n,z)$ has continuous right side and $k(U)\ne0$, $[\partial z]=0$. Hence

```math
 \boxed{[\partial_a Y]=L\, [\partial_a\log r].} \tag{3}
```

One nonzero density jump in derivatives suffices. $Y=V(z)$ is itself a velocity. Differentiating it requires more resolution than measuring the state. Smooth parts of the conversion between the two clock conventions do not jump. In particular (3) does not require knowing $\ell$ to separate compression from an ordinary lapse drift.

To check which surface can carry the jump, take instantaneous local inertial rest coordinates for $g$. Write the density and spatial velocity derivative amplitudes as $N,W$. The continuity and spatial Euler equations at the jump are

```math
 k_0 N+n\,\mathbf k\cdot W=0,\qquad
 (\rho+P)k_0 W+\mathbf k\,P_n N=0 ,
```

where $P_n$ is taken at fixed $z$. Thus $k_0^2=c_s^2|\mathbf k|^2$ with
$$
 c_s^2=\frac{n P_n}{\rho+P}=\frac{P_n}{\rho_n}.
$$
We require $\rho+P>0$ and $`0<c_s^2<1`$ for a distinct propagating sound cone. This is the frozen-state characteristic speed. Low-frequency relaxation can give a different response. For comparison see [Disconzi and Speck on the acoustic structure of relativistic Euler](https://arxiv.org/abs/1809.06204). The jump calculation above includes the advected internal state explicitly. Continuous stress supplies no singular layer for Einstein's equation in this model. No existence or global stability theorem for such coupled fronts is assumed here.

To use (1) at many events one needs the slope field, for instance by many comparable small compressions or by fitting and testing a common constitutive law. One front gives information on that surface only. The finite width of a pulse, dissipation and errors in differentiating noisy records are outstanding experimental issues.

## 5 · Internal quantum states and a direct rejection test

For a finite internal Hamiltonian $H(n)$ use a density matrix $Q$ and $e=\mathrm{Tr}(Q H)$. Assume unitary internal transport in proper time with $\hbar=1$ and a fluid stress defined by the mean energy. This is an effective matter model coupled to classical geometry. In a fixed basis write $M^\circ$ for removal of the matrix's scalar part. The generator readings are now
$$
 Y=\ell H^\circ,\quad L=\ell n(H_n)^\circ,\quad D=Y-dL .
$$
The measured state satisfies $V(Q)=-i[Y,Q]$. Identity (1) holds entry by entry for the generator. For a trace-zero variation at fixed density

```math
 \delta\Theta=\frac{n}{\ell}\mathrm{Tr}(\delta Q\,D).
```

This version permits comparing preparations with different populations. On a single fixed unitary orbit the available variations can be fewer. For instance a state commuting with $D$ has vanishing trace derivative along that orbit, even if the generator contrast in another state is large. One cannot read a generator from a stationary eigenstate.

For two-level systems write $Y=\mathbf y\cdot\boldsymbol\sigma$. The polarization $\mathbf b_i$ obeys $V(\mathbf b_i)=2\mathbf y\times\mathbf b_i$. Two nonparallel unit polarizations obeying the same law at the same density determine the entire vector through
$$
 2\left[\sum_i (I-\mathbf b_i\mathbf b_i^T)\right]\mathbf y
   =\sum_i\mathbf b_i\times V(\mathbf b_i).
$$
The bracket has smallest eigenvalue $1-|\mathbf b_1\cdot\mathbf b_2|$. Using tagged subpopulations makes their energies part of the source. Density matrices and slopes must still be estimated from ensembles or reproducible trials. There is no claim that a single quantum object reveals all of its components without disturbance.

A useful two-state rejection experiment is to prepare the same density with different internal states. A nonzero measured $D$ predicts which state contrasts change the material trace and which do not. If a trace contrast can also be isolated by independent curvature and other source measurements, its relative ratios at the same density and scale are fixed by the displayed equation even with unknown $\kappa$. Disagreement rejects at least one assumption about the energy, the state measurement or the gravitational coupling. This is a prediction for a specified material law, not evidence that any given material realizes this isolation.

[The worked memory](Write.md) has noncommuting internal dynamics, and [the passive comparison](Passive.md) shows how even exact generator histories can be ambiguous before the compression measurement.

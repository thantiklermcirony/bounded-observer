# One receiving site inside a gravitating array

**R66 · Daniel John Murray · A conditional local construction**  
[Guide](../README.md) · [Calibration proof](Bounds.md) · [Circuit and resources](../Array/README.md) · [Checks](check.py) · [Output](results.txt)

## 1. What changes when the observer is in one place?

R65 uses a single memory coupled to a whole volume. Here every interaction with the measured fields is local. Information moves only at a collision with a traveling carrier. The final answer is in one three-state register at one site. Between preparation and return we use the local volume of the material as a clock. A field common to the sites makes the readings comparable.

We will obtain an example with a probability of an incorrect label below $`8\,10^{-6}`$ for all three specified internal geometries and the whole bias range, *within the ideal model*. This is a performance bound for a chosen protocol. It is not the probability that any geometry describes nature.

**Change of gravitational prescription.** We use the classical Einstein equations with the **expectation** of matter stress, as in [R63](../../R63/Memory/README.md). The memory and message labels evolve quantum mechanically. The geometry, trajectories, local strain and winding fields are classical. Unlike [R65](../../R65/Coupled/README.md), we do not let a fluctuating pressure excite quantum fields. This permits an exact homogeneous source with a spatially local quantum communication protocol. Section 6 identifies what this choice can hide.

## 2. Matter, clocks and carriers

Take $c=8\pi G=1$, fixed action $\hbar$, zero cosmological constant and a marked flat initial space $\mathbb R^3$. The interval needed is finite. The homogeneous solution is used without a spatial boundary and the protocol uses a finite subset. We take no energy credit from remote sites outside the causal region.

Use $ds^2=-dt^2+\sum_i a_i^2 (dy^i)^2$, initially $a_i=1$. Let $V=\prod_i a_i$, $x_i=\log a_i-(\log V)/3$. Material labels are $Y^A=y^A$. Their local rest matrix is $B^{AB}=g^{\mu\nu}\partial_\mu Y^A\partial_\nu Y^B$. The measured volume and shape are $(\det B)^{-1/2}$ and $X=\mathrm{dev}(-\log B/2)$ using the marked material metric. On the solution the diagonal of $X$ is $x$. This requires stored physical reference lengths. It makes $V$ accessible without measuring an entire spatial section.

Write $\lambda^2=m n_0$ for the initial rest energy density with $m>0$ the energy per carrier site and $n_0$ the initial number density. Let $d=n_0^{-1/3}$ denote the initial lattice spacing. In these units $m$ has units of length, $\lambda$ inverse length and $\hbar$ area. The local rest energy per initial material volume divided by $\lambda^2$ is

```math
 E=1+\tfrac{\mu}{2}\|X\|_F^2+\beta\epsilon^4 (V-1)^2(2-V)^4 X_{11},\qquad
 \mu=\tfrac14,\quad |\beta|\le1 .
```

Use proper action density $-\lambda^2 E/V$. The bias is a common, unknown initial setting of the material in this family. The factor $\epsilon^4$ specifies its range. We assume no bias in the local clock calibration. Pressure in principal direction $i$ is $-\lambda^2\partial_{\log a_i} E/V$. Homogeneous labels solve their field equation by spatial constancy of the currents and vanishing time components.

A qutrit at a site has the additional proper Hamiltonian
$$
                 m g w(V)(X_{11}-X_{22})J,\qquad
                 J=\mathrm{diag}(-1,0,1),\quad 0\le g\le1/512. \tag{1}
$$
Here $w$ is one common function, fixed in §4. The rest energy is already charged to the material. The sign of this additional interaction need not be positive. At each writing site the expectation of $J$ is zero throughout the pulse. Both the energy contribution and its first strain derivatives in the source therefore vanish. This also holds for the corresponding force on the marked site. Outside the pulse the registers are degenerate. Their ideal controls conserve internal energy. Pressure fluctuations are discussed in §6.

**Communication has energy.** Supply six streams of massless carriers, one along each signed axis. At launch there is one carrier of each stream per cell of volume $d^3$, of energy $\alpha m/6$ each with $\alpha=1/16$. Initial positions are the cubic lattice sites. Each null geodesic passes successive sites on its axis. Directional comoving momentum is conserved, so the energy is divided by $a_i$ at later times. Degenerate quantum message labels can be exchanged or transformed at a crossing without changing the trajectory or momentum. Use a common random translation of the whole marked array and streams, uniform within a cell, **inside the source expectation**. At fixed time each stream is still a translated lattice. Its expected energy density is uniform, and opposite currents cancel. Thus
$$
 \rho_{\rm msg}=\frac{\lambda^2\alpha}{3V}\sum_i a_i^{-1},
 \qquad p_{{\rm msg},i}=\frac{\lambda^2\alpha}{3V a_i}.
$$
The random shift leaves every relative travel and collision identical. The source is the ensemble mean. Individual realizations of point particles do not have homogeneous stress. The material is a continuum carrying the site registers. The streams and charge labels are idealized particles with internal Hilbert spaces, not constructed wave packets. There is no cost assigned to the circuitry that performs the ideal gates beyond the assumed matter rest energy. The classical collision trajectories and timing are not extra output registers.

## 3. Local evolution

Keep the four fields and normalization of [R63](../../R63/Memory/README.md). The angle gradients are $\lambda\epsilon$ in the three marked directions. Only the first angle has coefficient $f_K(\sigma)^2$ where $f_{-1}=\cosh$, $f_0=1$, $f_1=\cos$. Start $\sigma=0$ with proper velocity $\lambda\epsilon$. The angular currents have zero time component and zero spatial divergence. The three field laws have identical initial stress. The curvature label $K$ belongs to this internal surface of field values.

Use $u=x_1-x_2$, so by reflection and exchange symmetry of the **mean** stress $x=(2,-1,-1)u/3$. Write $`d\tau=\lambda\,dt/V`$ and use dots for $\tau$ derivatives. Let $b=V(V-1)^2(2-V)^4$, $H=e^{-4u/3}$, $U=e^{2u/3}$. The dimensionless energy constraint and evolution read

```math
\begin{aligned}
 D={}& V+\dot u^2/3+\dot\sigma^2/2+\mu V u^2/3+
      (2/3)\beta\epsilon^4 b u\\
 &+\frac{\epsilon^2 V^{4/3}}2(H f_K^2+2U)
   +\frac{\alpha V^{2/3}}3(e^{-2u/3}+2 e^{u/3}),\\
 \dot V={}&V\sqrt{3D},\qquad
 \ddot\sigma=-\epsilon^2 V^{4/3}H f_K f_K',\\
 \ddot u={}&-\mu V u-\beta\epsilon^4 b+
      \epsilon^2 V^{4/3}(H f_K^2-U)
     +\frac{\alpha V^{2/3}}3(e^{-2u/3}-e^{u/3}) .
\end{aligned} \tag{2}
```

Initially $V=1$, $u=\dot u=0$, $\dot\sigma=\epsilon$. These equations follow by adding $V^2\rho_{\rm msg}/\lambda^2$ to the radicand of [the classical clock reduction](../../R64/Clock/README.md). The shear force is minus $3/2$ times the partial derivative of the potential in $u$. The $\sigma$ force is minus the corresponding ordinary partial derivative. In differentiating $D$ along the flow, all contributions except its explicit volume derivative cancel. The momentum constraints hold pointwise on the homogeneous expectation solution since the net currents vanish. No spatial signal is propagated using a change of the total coordinate volume.

An exact scaling matters here. The only effect of $\lambda$ on (2) is the conversion to proper time and length. The launch strength is the gradient **relative to the density scale**, $\epsilon$. Lowering $\lambda$ at fixed $\epsilon$ also lowers the physical launch gradient. Increasing the spatial domain at fixed $\lambda$ leaves the clock unchanged.

## 4. Local pulse

Write $D_0=V+\alpha V^{2/3}$ at zero strength and $d\tau_0=dV/(V\sqrt{3D_0})$. On $`A=9/8<V<B=3/2`$ put

```math
 \xi=(V-A)/(B-A),\quad h_0=(\xi(1-\xi))^6,\qquad
 c_*=\frac{\int b h_0\xi\,d\tau_0}{\int b h_0\,d\tau_0},
 \qquad z=h_0(\xi-c_*).
```

Set $z=0$ outside. Define the strain weight and signal scale

```math
 w=\frac1V\left(\frac{d^2z}{d\tau_0^2}
       +(\mu V+\alpha V^{2/3}/3)z\right),
 \qquad R=\int V^{4/3}\tau_0^2 z\,d\tau_0 .
```

All integrals cover the pulse. The shape response to the chosen bias and the desired curvature response have different time profiles. The weighted center cancels the leading bias contribution. The [bounds](Bounds.md) establish

```math
 c_*\simeq0.501888846765205,\qquad R\simeq 1.01661764339\,10^{-8},\qquad
 -\int V w u\,d\tau=R\epsilon^4(K+\Delta),\qquad
 |\Delta|\le26000\,\epsilon^2 .
```

The last bound holds for $0<\epsilon\le1/8$ and all three laws and biases. It is useful only at the weaker end of that range. Agreement with a small error at larger strengths in a numerical trajectory is not a certificate.

A single register acquires phase $j\theta(K+\Delta)$ with
$$
                       \theta=\frac{m g R\epsilon^4}{\hbar\lambda}.
$$
The phase is local. It uses the proper-time integral of (1) and the identity $`\lambda\,dt=V\,d\tau`$. The drive function has no access to $K$ or the realized bias. Its calibrated constants assume the material parameters and message loading used to design it.

## 5. One complete finite trial

Take $\hbar=m=1$ in these units, $\epsilon=2^{-12}$, $\lambda=2^{-60}$. There are $`N=512^3=134\,217\,728`$ sites in the chosen cube. Its side in units of $1/\lambda$ is $512\lambda d=1/2048$. No other site stores an input needed for the protocol. Use the exact setting
$$
 g=\frac{2\pi\hbar\lambda}{3N m R\epsilon^4}\simeq0.000374740938529<1/512 .
$$
Choose one corner site for the reading. Start it in the equal three-level superposition and all others in level zero. The prepared state, at the start of writing, will be $\sum_{j=-1}^1|j\rangle^{\otimes N}/\sqrt3$. Here is a schedule including its creation.

1. **Before the pulse** copy the root's computational label by controlled addition modulo three into blank neighboring registers. Extend along the first axis, then from that line in parallel along the second, then from the plane along the third. There are $3(512-1)$ successive layers on disjoint edges. The unitary creates a superposition of equal labels. It never creates independent copies of an unknown quantum state.
2. **During the pulse** no message is required. Each marginal has zero mean $J$. The accumulated phase per branch is $j(2\pi/3)(K+\Delta)$.
3. **After the pulse** reverse the layers to leave the phase on the root only. Measure in the three Fourier vectors with components $e^{2\pi i j k/3}/\sqrt3$ for $k=-1,0,1$. The returned label is the estimate of the internal curvature.

Each forward edge uses a blank flying register as target at departure and swaps it into the blank site at arrival. For the reverse operation swap the descendant into a blank return carrier and subtract the parent label on arrival. This frees the flying register on the support of the state. Every operation has a unitary extension. At most one register of a stream is required per edge per layer. The carriers continue in the same directions with the same energy.

The bounds in the companion note give $`1/1.01<a_i<1.3`$ and $dV/dt<3\lambda$. In a clock window of width $12\lambda d$ there are at least $4d$ proper time units. A site waits at most $1.3d$ to see the next carrier in the chosen direction, then at most $1.3d$ for its arrival. Sites determine the layer from their marked coordinates and their local $V$. Travel time may depend on the law. Accept the first available carrier at the sender after the window opens and use its known stream index at the receiver, or take the first arrival in that window **after the first crossing there**. Along a given axis the stream crosses all sites synchronously, so the latter is exactly the one departing from the neighbor at that first crossing. At a boundary use a common half-open convention. Two extra layers cover the input and final one-site operations. The preparation windows occupy less than $1/8$ of relative volume and the return windows less than $1/2$. The gates and travel can use $4d$ per layer, totaling under $0.006/\lambda$ per phase without the remaining slack. The actual scheduled windows can take longer. Since $dV/dt\ge\sqrt{3}\lambda$, each lasts at most $12d/\sqrt{3}$, totaling under $0.01015/\lambda$ on either side. The local clock thresholds, blank internal states and address rules are preparation assumptions.

The correct-label probability is
$$
 p_K=\left(\frac{1+2\cos(2\pi\Delta/3)}{3}\right)^2 .
$$
For $|e|=|2\pi\Delta/3|<0.003246$, $1-p_K\le2 e^2/3$. The [interval replay](results.txt) bounds that loss by $`7.024\,10^{-6}`$. It concerns ideal pulse and gate settings and the classical expectation solution. Printing the rounded $g$ is not a proof of performance at arbitrary precision. The example uses a very long time, a very dilute array, and an assumed source of blank communication labels. It supplies no observed success rate.

## 6. What this construction spends and what it leaves open

For a causal curve the initial coordinate speed is at most 1.01. Equation (2) implies $dV/dt\ge\lambda\sqrt{3V}$ here. A site at doubling can only use initial sites within $1.01(2/\sqrt3)(\sqrt2-1)/\lambda<0.49/\lambda$. Thus even an infinite spatial section gives $O(1+1/(m\lambda))$ accessible sites for fixed spacing law. Extra remote volume cannot change this bound. We obtain more sites in the example by lowering the initial density and allowing more time, not by increasing the total spatial section.

There is a significant physical price for the coherent preparation. In a cell description the extra pressure difference between axes one and two, in units of $m n_0/V$, is $-2g w J$. The diagnostic averaged over the prepared cube has standard deviation $2g|w|\sqrt{2/3}$ in the equal-label state. It would shrink by $1/\sqrt N$ in the independent preparation. A vanishing *mean* suppresses none of the first fluctuation. A metric that responds to the branch rather than the mean can retain a record of the label. The [R65 calculation](../../R65/Coupled/Threshold.md) illustrates that risk in a different model. We have not shown that the same protocol survives local quantization of gravity or an individual realization of its point sources.

We have assigned momentum and energy to moving messages. We have assumed programmable degenerate internal gates, an exact clock reading, an initial marking and address system, ideal blank labels, and a final measurement. A theory of their fabrication, noise and finite-duration gate stress is absent. Likewise the time interval presumes a common expanding preparation. It is not a causal account of how the initial universe acquired that preparation. The [array results](../Array/README.md) price the accessible correlations and separate what is forced by the geometry from what is supplied by the choice of observer.

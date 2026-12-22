[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Relay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two light signals and a local test of the matter law

[Guide](README.md) · [Dynamics](Dynamics.md) · [Spatial returns](Returns.md) · [Material stretches](Contrast.md) · [Computation](../../collection/Reading-Law/relay.py) · [Output](../../collection/Reading-Law/relay.txt)

**Main result.** Within the homogeneous family there is a causal alternative to supplying a whole equal-time map. Two prearranged stations can send enough local readings to reconstruct the same rates $\mu,\nu$ as the loop test. Combine them with a central record. A discrepancy measures an extra directional stress under the stated gravitational and symmetry assumptions. Two explicit sources having the same energy and geometry give different answers.

## 1. What the stations send

At the initial free-clock value $T=0$ place stations on the $Z$ axis at $Z=\pm UD$, with proper central distance $D$. Use the shared raw labels $x=X,y=Y,z=Z+d$. Each station reads the inverse spatial gradient norms of $x,y$ on the clock slice and transmits them with its signed $z$ label. Denote these raw scales by $b_x,b_y$. The labels must be calibrated consistently across stations. There is no multiplication by the material kinetic weights $e^{pz}$ and $e^{qz}$ in this measurement.

With $d=0$ at launch, $b_x=B_0 e^{pZ}$ and $b_y=C_0 e^{qZ}$. The central spatial gradient of $z$ has norm $U$. Thus
$$
 2D=(z_+-z_-)/U,\qquad
 \mu=\frac{\log(b_{x,+}/b_{x,-})}{2D},\qquad
 \nu=\frac{\log(b_{y,+}/b_{y,-})}{2D}.
$$
The central laboratory can store its local readings while the messages travel. This reconstructs the parameters used to predict the loop returns **within the assumed family**. It does not measure geometric transport independently. Outside this class two stations do not generally determine curvature.

## 2. Can the messages reach the observer?

The inward null paths with fixed $X,Y$ obey $|dZ/dt|=1/A(t)$. By the metric symmetries these are null geodesics after reparametrization. The receiver follows the normal at $Z=0$, which can also be identified by the [corrected label](Observer.md). Both messages arrive at the same time $t_{\rm arr}$ when

```math
 D=\int_0^{t_{\rm arr}}\frac{A_0}{A(t)}\,dt .
```

From [Dynamics §4](Dynamics.md), $`-\theta/3<h_A<\theta`$ and $\theta\le3H/(1+Ht)$ on the expanding free-clock solution. Thus $(1+Ht)^{-1}\le A/A_0\le(1+Ht)^3$. For $0<2HD<1$ the signals necessarily arrive, with
$$
 \frac{\sqrt{1+2HD}-1}{H}\le t_{\rm arr}
 \le \frac{(1-2HD)^{-1/2}-1}{H}.
$$
The sufficient distance restriction need not be sharp. In the equal-rate expanding solution $A/t\to m>0$, so every fixed axial distance eventually communicates inward from launch.

This calculation presupposes stations prepared and synchronized before launch. It describes geometric optics, ignores the gravitational effect of probes, and idealizes emission at the sampling event. Finite packets need coding, intensity, collection area and a duration budget. The delay bound applies to the emitted wavefront, with no claim about a decoder finishing by that time.

## 3. A central check that needs no kinetic weights

Use the raw inverse gradient norms at the centre, including $b_z=A$, so $b_x=B,b_y=C$. Define two dimensionless records from their ratios to launch values,
$$
 S_{\rm raw}=-\log(A_rB_rC_r),\qquad
 Q_{\rm raw}=\log(B_r/C_r).
$$
These differ from the material-weighted quantities in [Contrast](Contrast.md). At launch $\dot Q_{\rm raw}=0$ and $\dot S_{\rm raw}=-3H$. Subtract the two transverse Einstein equations. The transverse pressures from the specified fields coincide at launch. Allow additional homogeneous matter with orthonormal pressure difference $\Delta\pi=\pi_X-\pi_Y$ and compatible constraints. In units $8\pi G_{\rm Newton}=1$ this yields

```math
 \boxed{\displaystyle
 9H^2\left.\frac{d^2Q_{\rm raw}}{dS_{\rm raw}^2}\right|_0
       -(\mu^2-\nu^2)=\Delta\pi .}
```

The trace term in trace reversal cancels. The ratio on the left uses no time calibration. The factor $H^2$ needs an independent rate measurement or, given the Einstein constraint, total density and the recovered rates as in [Returns](Returns.md). If proper time is directly calibrated, the first product is simply $\ddot Q_{\rm raw}(0)$. No external coordinate chart for the clock is required.

At exact distance, relative scale errors at most $\epsilon<1$ give rate errors at most $\delta=\log[(1+\epsilon)/(1-\epsilon)]/(2D)$. For estimates $\hat\mu,\hat\nu$ the error in their squared difference is bounded by $2\delta(|\hat\mu|+|\hat\nu|)+2\delta^2$. Distance, launch timing, alignment, local time-series error and the uncertainty in $H$ are separate costs. One can transmit rounded logarithms in a finite range with step $2e$ using $\lceil\log_2(1+\lceil{\rm range}/(2e)\rceil)\rceil$ bits per reading on a uniform grid including the endpoints. Log errors at most $e$ add at most $e/D$ to a rate error.

## 4. A pair of worlds that pass the same initial tests

Start with the same original model in both worlds. Add two independent minimally coupled free sectors, a massless scalar and an ordinary Maxwell field. Use the same total action in both cases.

* In case A only the added scalar is excited. Its value is spatially constant with normal rate $e$. Its energy is $e^2/2$ and all three pressures agree.
* In case B only the added Maxwell field is excited. Give it orthonormal electric field $e$ along $X$ and no magnetic field initially. Its density is also $e^2/2$. The electric Gauss constraint holds because its coordinate vector has only an $X$ component independent of $X$ and the volume density is independent of $X$. Its pressures along $X,Y$ are $-e^2/2,+e^2/2$, so $\Delta\pi=-e^2$.

Both added momenta vanish. Both data have the same spatial geometry, original fields, total energy, initial expansion, raw station readings and loop records. The distinct field states are not hidden from an observer with other sensors. They are indistinguishable to the listed initial tests. This is an initial-acceleration comparison. The free-clock travel estimate above was proved for the original solutions. In the two extensions the acceleration comparison is local and sufficiently nearby signals can be used on a smooth short-time development.

Choose $U=J=w=g=1$, $p=3/4,q=1/4$ and $e^2=1/2$. The constraint gives $H^2=19/16$. The signed central ratio is exactly **$8/171$ in A and zero in B**. The electric stress cancels the directional curvature term despite unequal spatial rates. This shows precisely why even the initial geometry, total energy and expansion cannot suffice to predict all later records.

## 5. Checks

[Ten simulated launches](../../collection/Reading-Law/relay.txt) use the original sectors only, $D=0.25$, five different geometries and both stretch preparations. The local record is fitted before signals arrive and compared later. At $U=1,p=0.75,q=0.25$ the inferred ratio is $+0.0503145$ and the arrival time is $0.28316$ in model units. Swapping axes reverses the ratio. The largest smaller-window discrepancy in the ten checks is below $10^{-7}$. The last line checks the two extra-sector predictions by exact rational arithmetic. It does not integrate the extended dynamics or simulate photon detection.

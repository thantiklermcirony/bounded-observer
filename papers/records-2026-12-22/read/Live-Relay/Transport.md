[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Transport.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Recover a spatial rotation from four delayed light signals

[Guide](README.md) · [Spatial returns](../Reading-Law/Returns.md) · [Evolving solutions](../Reading-Law/Dynamics.md) · [Calculation](../../collection/Live-Relay/transport.py) · [Output](../../collection/Live-Relay/transport.txt)

**A null ray can bend away from the side of a rectangle and still give its exact spatial transport angle.** In the homogeneous geometry below, the data needed at each end of a horizontal link are the direction of propagation and a locally calibrated ratio of directional stretches since launch. The ray can arrive long after the reference slice. A corner station can wait before sending the next message.

The output is the intrinsic Levi-Civita rotation of a specified loop on the reference slice. This is a reconstruction within a metric family. No photon traverses a spacelike rectangle. A measurement of polarization alone would generally answer a different question.

## 1. Setup and local calibration

Rescale coordinates at the reference time $t=0$ in [the homogeneous family](../Reading-Law/Dynamics.md) so that
$$
 ds^2=-dt^2+A(t)^2dZ^2+B(t)^2 e^{2rZ}dX^2+C(t)^2 e^{2sZ}dY^2,
 \qquad A(0)=B(0)=C(0)=1 .
$$
Here $A,B,C$ denote ratios to their launch values. The constants $r,s$ are the launch spatial rates $\mu,\nu$ of [Returns](../Reading-Law/Returns.md). In this note $s$ denotes the second rate. Either rate may have either sign. The reconstruction does not require the Einstein evolution equations or the values of these rates as inputs.

Place four stations at fixed spatial coordinates $(Z,X)=(0,0),(L,0),(L,W),(0,W)$, all at $Y=0$. Set them up before emission. They follow the freely falling normals $n=\partial_t$ with proper time $t$. The orthonormal axes
$$
 e_Z=A^{-1}\partial_Z,\qquad e_X=B^{-1}e^{-rZ}\partial_X,\qquad
 e_Y=C^{-1}e^{-sZ}\partial_Y
$$
are parallel along each station, since the time derivative of each normalization cancels the corresponding time connection. A local gyroscope can retain these axes. Their placement and signed alignment at launch are part of the calibration. One can use the directions of synchronized position gradients at launch, with the vertical direction checked by axial beams. No ratios of scalar gradient magnitudes between stations enter the angle estimator. Fixed raw position labels can drift after launch. This protocol follows the normals.

Each station measures

```math
 \Gamma(t)=A(t)/B(t),\qquad
 \log\Gamma(t)=\int_0^t (h_A-h_B)\,dt',\quad h_A=\dot A/A,\quad h_B=\dot B/B .
```

For instance, prepare infinitesimally neighbouring normal worldlines initially separated along the two local axes. The lengths of the corresponding connecting vectors change by factors $A$ and $B$. Their fractional rates measure the difference above. This is local strain calibration with a common reference slice, requiring no prior curvature estimate. Finite baselines, initial velocities, orientation drift and synchronization errors need their own allowances. When the evolution is isotropic, $\Gamma=1$ even during rapid expansion.

The carrier is a freely propagating geometric-optics signal, for example an independent test Maxwell pulse. A corner records the incident direction in its local frame, then emits a new pulse carrying the previous readings. The receiver must measure the **propagation direction**, reversing the sky bearing toward the source. Emission direction, reception direction, corner identity and the local ratios must be recorded for each horizontal link. No mirror law is assumed. Stations can use preset beams or a range of launch directions with direction tags. This idealization assumes a hit and successful transmission of the records. Energy, aperture, packet dispersion and gravitational feedback are outside the ray model.

## 2. The endpoint identity

Take a null geodesic from station $i$ to $j$ at the same height $Z_0$ and different $X$. Its conserved $Y$ momentum vanishes since otherwise $Y$ would be strictly monotone. Write the tangent with affine parameter $\lambda$ as

```math
 k=E(n+\cos\alpha\,e_Z+\sin\alpha\,e_X),\qquad E=dt/d\lambda>0 .
```

The sign of $\sin\alpha$ remains fixed and nonzero. The covariant momenta obey
$$
 P_X=B e^{rZ} E\sin\alpha=\text{constant},\qquad
 P_Z=A E\cos\alpha,\qquad
 \frac{dP_Z}{d\lambda}=r P_X\frac{dX}{d\lambda}.
$$
The last identity is the $Z$ geodesic equation, since $\partial_Z g_{XX}=2r g_{XX}$. Divide its integral by $P_X$ and use the common endpoint height. The result is
$$
 \boxed{C_{ij}=\Gamma_j\cot\alpha_j-\Gamma_i\cot\alpha_i
                  =r e^{rZ_0}(X_j-X_i).} \tag{1}
$$
The left side uses only endpoint data. The varying $Z$ along the flight and all intermediate scale factors have dropped out. Without eliminating frequency one gets the redundant checks
$$
 C_{ij}=\frac{A_j E_j\cos\alpha_j-A_i E_i\cos\alpha_i}
                   {B_i E_i\sin\alpha_i},\qquad
 \frac{B_j E_j\sin\alpha_j}{B_i E_i\sin\alpha_i}=1. \tag{2}
$$
Frequency ratios here refer to the same freely propagating ray. Across a relay its frequency may be reset. Equation (2) requires the separate transverse calibration $B$ and a known emitted frequency. It can catch errors in incidence, frequency or calibration.

To identify the spatial transport, use the launch orthonormal frame. In the $ZX$ plane the spatial derivatives are $\nabla_{e_X}e_Z=r e_X$, $\nabla_{e_X}e_X=-r e_Z$ and both frame derivatives along $e_Z$ vanish. The third axis stays parallel on this plane. A vector's angle relative to $e_Z$ therefore changes by $-r e^{rZ}dX$ under intrinsic transport. The angle on the **straight coordinate side at launch** is precisely $-C_{ij}$ even though the observed ray generally leaves that side.

Send the signals up, across, down and back. Both axial links have vanishing transverse momenta and zero intrinsic angle. With the actual signed propagation directions on both traversals, the launch rotation is $-\omega$ with
$$
 \boxed{\omega=C_{\rm top}+C_{\rm bottom}=rW(e^{rL}-1).} \tag{3}
$$
The first station receives the record at a later event on its own worldline. This closes the route in station space. Its gyroscopes define the reference for comparing that record with the launch frame. The orthogonal matrix is a rotation by $-\omega$ fixing $e_Y$, with trace $1+2\cos\omega$. One may compute the quarter-turn contrasts of [Returns](../Reading-Law/Returns.md) or retain the signed angle before taking a trace. Repeating in the other vertical plane replaces $B,r$ by $C,s$.

In fact, $C_{\rm bottom}=-rW$ determines a signed rate directly if $W$ is calibrated. Independently, $-C_{\rm top}/C_{\rm bottom}=e^{rL}$ if $rW\ne0$. The two inferred rates must agree. No inverse trigonometric branch choice enters (1). This protocol retains more information than a detector receiving only the final trace. Its costs cannot be read off from the [trace-only sensitivity bounds](../Reading-Law/Scale.md).

## 3. Flight time, launch windows and finite records

For the expanding solutions of [Dynamics §4](../Reading-Law/Dynamics.md), each scale factor ratio lies between $(1+Ht)^{-1}$ and $(1+Ht)^3$, where $H>0$ is the common initial expansion rate per direction. In units of launch distance a causal signal can follow a prescribed spatial curve at speed at least $(1+Ht)^{-3}$ by a suitable causal traversal. Define the increasing comparison time
$$
 \tau(t)=\int_0^t\frac{du}{(1+Hu)^3}
        =\frac{1-(1+Ht)^{-2}}{2H}.
$$
Starting at $t_i$, a receiver at the other end of a coordinate side of launch length $d_i$ can therefore be reached by $\tau(t)=\tau(t_i)+d_i$ if the right side is below $1/(2H)$. The trial traversal may require steering. The earliest arrival on the normal receiver is by a free null geodesic. Indeed a finite time slab has uniformly equivalent complete spatial metrics, so causal curves from the emitter stay in a compact launch ball on that slab. A limiting earliest causal curve exists and cannot contain a timelike shortcut. The geodesic identities above apply to such a ray. A targeting scheme that selects later images would require its own delay bound.

Let $t_{\rm last}$ bound the last initial emission since the reference slice. Include in $\Delta$ the sum of upper bounds on all local waits, including relaying and decoding delays for the last signal. Each delay advances $\tau$ by at most its proper duration. Thus
$$
 D_{\rm tot}=t_{\rm last}+\Delta+2L+W(1+e^{rL})<\frac1{2H}
 \quad\Longrightarrow\quad
 t_{\rm finish}\le\frac{(1-2HD_{\rm tot})^{-1/2}-1}{H}. \tag{4}
$$
With unknown $r$ use an upper bound on $r$ for planning. For a finite emission window apply (1) separately to tagged rays, using calibration at their individual emission and reception events. Formula (4) covers the final ray if relays meet the delay allowance, including any queuing. It gives no lower bound on achievable bit rate or collected intensity.

For a direct error test, assume $|\sin\alpha|\ge m>0$, $\Gamma\le G$ at each horizontal endpoint, and absolute direction and ratio errors at most $`\eta<m`$ radians and $\delta$, respectively. The derivative of cotangent and the sine Lipschitz bound give
$$
 |\widehat\omega-\omega|
 \le4\left(\frac{\delta}{m-\eta}+\frac{G\eta}{(m-\eta)^2}\right).
$$
The corresponding plain trace error is at most twice this. Calibration and angle readings can be rounded to finite grids in bounded ranges under this allowance. For instance a variable spanning a range $R$ with rounding error at most $e$ needs at most $\lceil\log_2(1+\lceil R/(2e)\rceil)\rceil$ bits. Nearly vertical shots are poorly conditioned. Position or endpoint-height errors change (1) itself and are excluded from this estimate.

## 4. Failure tests

**Time evolution.** In the moving orthonormal frame the free ray obeys
$$
 \dot Z=\cos\alpha/A,\quad \dot X=e^{-rZ}\sin\alpha/B,\quad
 \dot\alpha=\sin\alpha[(h_A-h_B)\cos\alpha-r/A],\quad
 \dot E/E=-h_A\cos^2\alpha-h_B\sin^2\alpha .
$$
Dropping the ratio $\Gamma$ generally biases the result. A fixed observer frame removes no shear by itself. Conversely the out-of-plane vector $e_Y$ is spacetime-parallel along every planar ray, since its covariant derivatives along $n,e_Z,e_X$ vanish. A polarization kept on this axis at the relays returns aligned even when (3) is nonzero. A polarization angle alone cannot be identified with the desired rotation.

**A geometry that passes the frequency check.** Replace $rZ$ in the transverse metric by $R(Z)$ in a static test geometry. Equation (2)'s frequency ratio still equals one. The recovered number now equals $`e^{R(Z_0)}\int R'(Z)\,dX`$, whereas the corresponding launch side requires $e^{R(Z_0)} R'(Z_0)\Delta X$. The two disagree in general. For example take $R=rZ+\lambda_2 Z^2/2$ on a neighbourhood of the lower edge from $X=0$ to $W$. The short spatial geodesic satisfies
$$
 Z_{XX}=R'(Z)\big(e^{2R(Z)}+2Z_X^2\big),\qquad
 Z(0)=Z(W)=0 .
$$
Rescaling $X=Wu$ and expanding the smooth short solution gives $Z=rX(X-W)/2+O(W^4)$. Thus the measured positive-direction coefficient differs from $rW$ by $-\lambda_2 rW^3/12+O(W^5)$. **Repeat the same edge at two widths** and test whether the inferred rate is independent of width. This can reject a model that passes (2). The static control is a kinematic test of the reconstruction assumptions. It is not proposed as an Einstein solution with the original matter fields.

## 5. Numerical checks

[transport.py](../../collection/Live-Relay/transport.py) uses standard Python. It evolves the original expanding homothetic launch $U=J=w=g=1$, integrates the angle and frequency equations, and shoots the two transverse rays to the receiving heights by bisection. The propagation code uses the true metric. The endpoint estimator sees only directions and scale ratios. The first emission is at $0.025$ and each of the three intermediate stations waits $0.01$. With $W=0.05$, a selection of the [recorded results](../../collection/Live-Relay/transport.txt) follows. The bare bias uses $\Gamma=1$ throughout.

| $r$ | $s$ | $L$ | Arrival | Recovered $\omega$ | Bare bias |
|---:|---:|---:|---:|---:|---:|
| 0.75 | 0.25 | 0.05 | 0.288459 | 0.00143295 | −0.0005791 |
| 0.75 | 0.25 | 0.10 | 0.423661 | 0.00292066 | −0.0009967 |
| 0.25 | 0.75 | 0.10 | 0.418079 | 0.00031644 | −0.0001391 |
| −0.50 | 1.50 | 0.10 | 0.422714 | 0.00121926 | −0.001561 |
| 0 | 1 | 0.10 | 0.417988 | 0 | 0 |

In the negative-rate example the bare sum even has the wrong sign. The calibrated residual was below $10^{-12}$ in all ten main runs. In the static control $r=\lambda_2=1$, the lower-edge bias divided by $W^3$ approached $-1/12$ while the frequency residual remained below $10^{-13}$. The computations also check the homogeneous constraints and step refinement. These are floating-point checks. The arrival bound uses earliest rays. A numerical shot satisfying the bound need not establish that it is the earliest image.

The protocol uses local measurements at several prepared worldlines, a common launch convention and a symmetry assumption extending between stations. It provides a way to compare the transport prediction with [the separate scalar-gradient survey](../Reading-Law/Relay.md). The metrology, matter budget and gravitational disturbance of a finite physical device remain separate questions.

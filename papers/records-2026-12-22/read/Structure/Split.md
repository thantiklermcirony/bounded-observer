[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Split.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A disturbance that changes distances without compressing the phase

[Guide](README.md) · [Linear equations](Scalar.md) · [Where the cancellation breaks](Twice.md) · [Checks](../../collection/Structure/split.py) · [Results](../../collection/Structure/split.txt)

**Exact separation in the linear system.** The apparent forcing by the spatial markers in [Scalar (3)](Scalar.md) can be removed altogether for the phase contrast. An independent wave of the markers leaves the phase density unchanged at first order when measured at fixed phase. It still changes the spatial metric, the relative motion of the markers and the relation between different clocks. This separation works for any positive kinetic coupling and any smooth potential depending only on the phase.

## 1. Let the coupling vary

Work at a fixed degree $n\ge2$, $\ell=n(n+2)$, $k^2=\ell/a^2$, with the identity spatial map on the closed background. Write $\chi=c_m/2>0$, and let $V$ be the potential in units of $\kappa$. Keep the longitudinal gauge definitions in [Scalar](Scalar.md), including $p=\dot q-v\Phi$. The equations used here are
$$
 \dot H=-\chi v^2-(\chi-1)/a^2,\quad \dot v=-3Hv-V_\alpha,
 \qquad \delta e=vp+V_\alpha q ,
$$
$$
 \Psi-\Phi=4\chi r,\quad
 \ddot r+3H\dot r+[\ell+4(\chi-1)]r/a^2=0 ,
$$
$$
 \dot\Psi+H\Phi=\chi(vq+\dot r),\quad
 (3-\ell)\Psi/a^2-3H(\dot\Psi+H\Phi)=
 \chi[\delta e+(3\Psi-\ell r)/a^2],
$$
$$
 \dot p=-3Hp-(k^2+V_{\alpha\alpha})q+3v\dot\Psi-V_\alpha\Phi.
$$
The dependence on $\chi$ follows by multiplying the old stress terms by $\chi$ and differentiating the background expansion equation in [Tensor §1](Tensor.md).

## 2. The pure marker wave

Put $d=\ell+3(\chi-1)>0$, $L=\chi\ell/d$ and $\tau=3L\dot r/k^2$. For **every** solution of the marker equation take

```math
 \Psi_r=Lr-H\tau,\quad \Phi_r=\Psi_r-4\chi r,\quad
 q_r=v\tau,\quad p_r=\dot v\,\tau . \tag{1}
```

The wave equation gives $\dot\tau=-H\tau-3L[1+4(\chi-1)/\ell]r=\Phi_r$. This verifies the velocity definition. Next,
$$
 \dot\Psi_r+H\Phi_r=L\dot r-\dot H\tau=\chi(v^2\tau+\dot r).
$$
The energy constraint reduces to $d(\Psi_r+H\tau)=\chi\ell r$. The difference between the right side of the last matter equation and $\dot p_r$ is $v[3(\dot\Psi_r+H\Phi_r+\dot H\tau)-k^2\tau]=0$. This uses $\ddot v=-3\dot H v-3H\dot v-V_{\alpha\alpha}v$ and no division by $v$.

Now $\delta e_r=-3Hv^2\tau$, so $\delta e_r+3Hvq_r=0$. Subtract (1) from any solution. The remainder has zero rod wave and equal metric potentials $\widehat P$, and its phase variables $\widehat q,\widehat p$ obey
$$
 \dot{\widehat P}+H\widehat P=\chi v\widehat q,\qquad
 -d\widehat P/a^2=\chi\big(v\widehat p+V_\alpha\widehat q+3Hv\widehat q\big).
$$
All phase contrast belongs to this remainder. With $\chi=1$ it is the system of [Bound](Bound.md). There is no restriction on the size of the **linear coefficient** of the added pure marker solution if the initial pair of the remainder is held fixed. Holding the raw potentials or velocities fixed while changing $r,\dot r$ can change the remainder.

At $\chi=1$ the subtracted variables are $\widehat P=P+H\tau$ and $\widehat W=W-H(1+3g\eta)\tau$ in [Scalar §3](Scalar.md). A displacement with $\dot r=0$ initially has $\tau=0$ there. Thus even a nonzero standing marker disturbance can be added with no change to the initial $P,W$ or to the subsequent linear phase contrast. **This extension does not apply to the velocity and lensing predictions.** The added lapse drives geodesic velocities by $\dot\tau$, and the lensing potential changes by $(L-2\chi)r-H\tau$.

## 3. See the shear directly

For the pure wave make a time displacement $\tau Y_n$ and a spatial displacement $D^i(3LrY_n/\ell)$ in the linear coordinate transformation. The shift stays zero since $a^2(3L\dot r/\ell)=\tau$. The lapse becomes unperturbed, $q=p=0$, and

```math
 \delta h_{ij}/a^2=-\frac{6Lr}{\ell}(D_iD_jY_n)_{\rm TF},\qquad
 \delta S=\frac{\ell-3}{d}r\,DY_n .
```

The spatial metric variation has zero trace. At equal proper time the phase is homogeneous, while the change in the logarithm of the marker volume density of [Clock](Clock.md) is $-\ell(\ell-3)rY_n/d$. The clock inferred from the phase energy and the clock inferred from marker volume can therefore disagree locally. The trace-free spatial change is the key to the [second-order effect](Twice.md).

## 4. Exact nearby solutions

On the present slice the construction in [Initial](Initial.md) works for these modes too. For the chapter's $\chi=1$ example replace $P$ there by $\Psi$, $vq$ in the extrinsic curvature by $vq+\dot r$, and the spatial identity by its target exponential displacement $\lambda r DY_n$. The spatial map is still a diffeomorphism for sufficiently small $|\lambda|$. The same algebraic constraint solution then has the prescribed first variation including the rod velocity. Smooth data with extra derivatives give second variations on the finite slab by a second differentiation of the reduced wave equations. Thus the second-order argument has nonempty examples. No bound on useful finite amplitudes follows.

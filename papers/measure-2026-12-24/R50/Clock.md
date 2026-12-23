# A material clock that pays for writing

**R50 · Classical gravity with an internal switch**  
[Guide](README.md) · [Fixed metric quantum calculation](Receiver.md) · [Numerical integration](clock.py) · [Output](clock.txt) · [Formal algebra](Receiver.lean)

A receiver should work when the sign of the incoming wave is kept secret. It should freeze its answer, so somebody can collect it later. It should also be possible to say what did the work when the detector pushed on the wave. Here is one exact classical solution with all three features, in a deliberately restricted family. A single fluid element at a crest gets the two signs. We leave the physical amplification of its memory open.

## 1. What is given

Use signature $(-+++)$, speed of light and $\hbar$ one, and an expanding cubic torus with angles $x_i\in[-\pi,\pi]$. Write $d\mu=d^3x/(2\pi)^3$. The metric, initial volume, frequency ratio and total number are
$$
 ds_{\rm geom}^2=-d\tau^2+(b/\omega_i)^2d{\bf x}^2,\quad
 V_i=(2\pi/\omega_i)^3,\quad w=\omega_i/H_0,\quad N=K H_0 V_i .
$$
Here $K,H_0>0$. We set the cosmological constant to $3H_0^2$. Use $z=n/(K H_0)$ for the local fluid number density in reference units. In the solution $b(0)=1$ and $z=b^{-3}$. Choose even integer $N$ large enough for the bounds below. Specifying $w,N$ fixes $K/H_0^2$. These are choices of system.

With no writing and vanishing wave, the reference history has $H/H_0=1+z$. At dimensionless proper time $\sigma=H_0\tau$ its scale and conformal distance are
$$
 B=(2e^{3\sigma}-1)^{1/3},\quad
 u(\sigma)=w\int_0^\sigma B(t)^{-1}dt=w\int_{1/B}^1\frac{dx}{1+x^3},\quad
 w=\pi\left(\int_{2^{-1/3}}^1\frac{dx}{1+x^3}\right)^{-1}.
$$
The reference volume doubles at $u=\pi$, $\sigma_f=\log(3/2)/3$. Numerically $w=26.177031816\ldots$ and $`20<w<32`$. Define **actual** conformal travel time by $ds=\omega_i d\tau/b$. Signals at light speed travel one unit in $x$ per unit of $s$. A prime denotes $d/ds$.

For a receiver of coordinate radius $`0<R\le1/2`$ let $T=0.6R$. Take two sensitivities
$$
 G_j(u)=16t^2(1-t)^2\quad (t=(u-u_j)/T\in[0,1]),\qquad
 u_1=0,\quad u_2=2.6-T,
$$
zero otherwise. They are continuously differentiable, have peak one, total variation two and area $I=8T/15=0.32R$ each. The material carries functions $g_j(\sigma)=G_j(u(\sigma))$. This is a programmed response to its own clock. The reference solution is used to design the instrument. It does not provide an external time-dependent force. Synchronized initialization is assumed.

A tempting shortcut is to gate a derivative measurement by a compressible density. Causal propagation then needs to be checked. For example, two normalized perturbations with bare speeds $v<1$ and one and kinetic terms $\tfrac12(\dot\xi^2-v^2\xi_x^2+\dot\phi^2-\phi_x^2)$ acquire the characteristic polynomial
$$
 (\lambda^2-v^2)(\lambda^2-1)-\gamma^2\lambda^2
$$
from the mixing term $\gamma\xi_x\dot\phi$. It is negative at speed one for any nonzero mixing and positive at sufficiently high speed. This example motivates using material variables with their own equations. It gives no general obstruction to a density coupling.

## 2. A local action

Take a conserved current **density** $`J^\mu=\sqrt{-g}\,n U^\mu`$ with $U^\mu U_\mu=-1$. A compact homogeneous phase $\theta$ carries charge $N/2$. Six further compact phases $\chi_a$ use periodic real lifts without winding. Set $F^2=K/24$ and $`\phi_a=\sqrt{F^2 V_i\omega_i}\,\chi_a`$. The material clock pair is $(\sigma,C)$. The two records for each component are real coordinates $X_{ja}$ with conjugates per particle $i_{ja}$. Let $L(C)=C$ on $C\ge1$ and $L(C)=C+(1-C)^2$ below one. The continuation keeps a positive floor and is unused.

With $g$ the metric determinant, use the coordinate Lagrangian density

```math
\begin{aligned}
 {\cal L}={}&\sqrt{-g}\left\{K({\cal R}-6H_0^2)
 -\tfrac12 F^2[(\partial\theta)^2+\sum_a(\partial\chi_a)^2]
 -H_0 n[6+L(C)]-3K H_0^2 z^2\right\}\\
 &+J^\mu\left\{\partial_\mu\ell+C\partial_\mu\sigma+
 \sum_{ja}i_{ja}(\partial_\mu X_{ja}-g_j\partial_\mu\phi_a)\right\}.
\end{aligned}
```

Variation of $\ell,X_{ja}$ gives current conservation and advection of $i_{ja}$. With a dot along $U$ the other material equations are
$$
 \dot X_{ja}=g_j\dot\phi_a,\qquad
 \dot\sigma=H_0 L'(C),\qquad
 \dot C=-\sum_{ja}i_{ja}(\partial_\sigma g_j)\dot\phi_a .
$$
The one-form multiplying $J^\mu$ must equal $-\mu_{\rm chem} U_\mu$ by variation of $J^\mu$, where $\mu_{\rm chem}=H_0(6+L+6z)$. The term linear in the current density is metric independent at fixed fields and $J^\mu$. The fluid energy density is the stated $H_0 n(6+L)+3K H_0^2 z^2$ and the pressure is $3K H_0^2 z^2$. This ideal memory has degenerate states with no separate self energy. Its blank state, calibration, retention and eventual erasure are real physical assumptions.

At rest the canonical charge density per $d\mu$ is $\pi_a=b^2\phi_a'-\sum_j g_j N i_{ja}$. It obeys $\pi_a'=b^2\Delta\phi_a$. The spatial integral is conserved while a region can exchange charge through its boundary. A pointer records weighted kinetic velocity $\phi_a'$. During switching this differs from $\pi_a/b^2$ by $\sum_j g_j N i_{ja}/b^2$. The counter needs the indicated field direction. Reading only the spatially uniform $\theta$ gives no signal.

## 3. Solve before averaging

Let $`h_a=(\cos x_1,\sin x_1,\ldots,\cos x_3,\sin x_3)_a`$. Put the material at rest, $J^0=N/(2\pi)^3$ in proper time coordinates, and set
$$
 \phi_a=A(s)h_a,\quad N i_{ja}=p_j h_a,\quad X_{ja}=Y_j(s)h_a,
 \qquad |p_j|\le1.
$$
Take uniform $\sigma,C$. Since $h\cdot h=3$, $h\cdot\partial_i h=0$ and $\partial_i h\cdot\partial_j h=\delta_{ij}$, the material one-form has no spatial part for $\ell=\ell(\tau)$ and the temporal component determines $\dot\ell$ by quadrature. The waves have zero net momentum flux and isotropic stress pointwise. This verifies the momentum constraints without spatial averaging. The apparatus is distributed through the material. Only the record inside the chosen region is used.

Write $v=A'$, $t=\sum_j p_j g_j'$, $h_{\rm exp}=H/H_0$. On $C>1$ the exact reduced equations are

```math
 \begin{aligned}
 (b^2v)'+b^2 A&=t,\qquad Y_j'=g_jv,\qquad NC'=-3wvt/b,\\
 \sigma'&=b/w,\qquad b'=b^2 h_{\rm exp}/w,\\
 E&=M_{\rm wave}/H_0=\tfrac32 wb(v^2+A^2),\\
 h_{\rm exp}^2&=(1+z)^2+z(C-6)/6+zE/(6N).
 \end{aligned}
```

Use the positive root. The background includes the phase energy $(N/2)^2/(2F^2 V_i b^3)$ and the rest energy at $C=6$. The wave pressure satisfies $p_{\rm wave}V/H_0=wb(3v^2-A^2)/2$. Hence
$$
 E'+\tfrac32 w b'(3v^2-A^2)=3wvt/b=-NC'.
$$
The term on the left after $E'$ is the pressure work per unit $s$. Switching can inject or remove energy and the clock accounts for it locally. The continuity equation with the Friedmann constraint gives the second Einstein equation on the expanding branch.

## 4. A uniform sign guarantee

Choose a hidden sign $d=\pm1$ and initialize

```math
 A(0)=0,\quad v(0)=d\,P/\sqrt3,\quad
 P=2048/R^2,\quad Y_j(0)=0,\quad C(0)=6,\quad \sigma(0)=0,\quad
 N\ge10^{24}(0.5/R)^4.
```

For $p_j=0$ the two signs give identical geometry at every time. The guarantee also holds for any of the allowed nonzero momenta, which can make the geometry sign dependent.

Put $q=0.5/R\ge1$. While expanding on the linear clock branch, $\rho=(A^2+v^2)^{1/2}$ satisfies $\rho'\le|t|/b^2$ by differentiating its square, or by regularization at zero. The total variation of the gates sums to four. Consequently
$$
 \rho\le P/\sqrt3+4\le5000q^2,\qquad
 N|C-6|\le3\cdot32\cdot4\cdot5000q^2 .
$$
This keeps $C$ above one. The absolute squared expansion correction is at most
$$
 \frac{1920000 q^2}{6N}+\frac{32\cdot5000^2 q^4}{4N}<10^{-14}.
$$
The expanding branch persists, with $|h_{\rm exp}-(1+z)|<10^{-14}$. The reference logarithmic rate $d\log B/d\sigma=1+B^{-3}$ decreases with $\log B$. Comparison gives $|\log b-\log B|\le10^{-14}\sigma$. Since $\exp(-x)$ has derivative bounded by one in magnitude on $x\ge0$, integrating $w/b-w/B$ gives $|s-u|<10^{-13}$ for $\sigma\le0.14$. These bounds close the continuation argument through $\sigma_f$, where $b<1.26$.

The vector $(bA,bv)$ evolves by rotation of unit frequency plus stretching $\mathrm{diag}(b'/b,-b'/b)$ and force $(0,t/b)$. Remove the rotation and integrate. Stretching contributes at most $(b-1)(|v(0)|+4)$ by the bound on $\rho$. The force adds at most four. Thus
$$
 |v-v(0)\cos s/b|\le(1-1/b)|v(0)|+4 .
$$
On the early window $\cos s>0.95$ and on the late one $\cos s<-0.66$. Using 0.66 for both magnitudes, $1.66/1.26-1-4/|v(0)|>0.30$. The signs are $d,-d$, respectively. Integrating the gates introduces $ds/du=B/b$, differing from one by less than $10^{-13}$.

**Result.** The first cosine pointer at the origin has $dY_1/I>330/R^2$ and $-dY_2/I>330/R^2$. Both freeze when their respective gate ends. For the normalized ball average in [the receiver calculation](Receiver.md), the extra cosine factor averages at least $1-R^2/22>0.98$. The same inequalities hold.

In this classical solution the correction to $\pi_a/b^2$ has magnitude at most one because the gates are disjoint, $|p_j h_a|\le1$ and $b\ge1$. At the end of each gate it vanishes exactly. The velocity bound throughout each window therefore gives the corresponding endpoint charge signs $d,-d$ for the first cosine component throughout the ball, where $\cos x_1>0$.

The [numerical diagnostic](clock.txt) stores $N(C-6)$ separately. The scale correction is too small for reliable subtraction in double precision. A smaller $N$ tests it outside the theorem. [Anisotropic expansion](Metric/README.md) is treated independently with free waves. Matching across the six directions and the material remains an assumption here. Neither a nonlinear stability proof for arbitrary perturbations nor a derivation of a unique gravitational action follows.

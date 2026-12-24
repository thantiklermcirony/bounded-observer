# What survives an average over the sky?

[Map](../README.md) · [Source and detectors](../Signal/README.md) · [Ring inverse](../Ring/README.md) · [Lean](Power.lean) · [Log](Lean-log.txt) · [Enclosures](check.py) · [Results](results.txt)

**The mean squared gravitational memory of the R94 pairings is exactly equal. Their fourth moments differ.** Splitting the squared signal into angular modes also reveals the difference. The cancellation in the mean extends to arbitrary decay distributions with matching individual photon and recoil spectra in this three-product model.

This is leading weak-field memory for a parent at rest, not a claim about all gravitational radiation. Use the [dimensionless jump matrix](../Signal/README.md) $H(\mathbf n)$ in the transverse traceless plane. Put $F=H:H$, the squared Frobenius norm, and $P=\langle F\rangle_{\mathbf n}$ for its normalized spherical average. An isotropically rotated source gives the same distribution at one fixed viewing direction. The overall strain factor $4GM/(Rc^2)$ must be restored for a detector.

## 1. Cancellation from conservation

Use positive timelike Minkowski products $g_{ij}=E_i E_j-\mathbf p_i\cdot\mathbf p_j$ in this calculation. Write $d_i=E_i-\mathbf n\cdot\mathbf p_i$, $m_i^2=g_{ii}$ and $\eta_i=+1$ for outgoing and $-1$ for incoming particles. Including the incoming parent makes $\sum_i\eta_i p_i=0$. The tensor $T^{\mu\nu}=\sum\eta_i p_i^\mu p_i^\nu/d_i$ then annihilates the null covector $(1,-\mathbf n)$. Align the third axis with $\mathbf n$. The time and longitudinal components cancel from $T:T$ and its Minkowski trace. This gives the usual soft gravitational kernel

$$
F=\sum_{ij}\eta_i\eta_j
\frac{g_{ij}^2-m_i^2m_j^2/2}{d_i d_j}.
$$

The parent has no spatial TT contribution in its rest frame. Omitting it from the conserved four-tensor would invalidate this identity. The underlying angular integral and cancellation of collinear logarithms are standard in [Weinberg's soft-graviton calculation](https://doi.org/10.1103/PhysRev.140.B516). See also [the relation to memory](https://arxiv.org/abs/1411.5745).

For positive masses combine the denominators using $\int_0^1 [a d_i+(1-a)d_j]^{-2} da$. The spherical average of $(E-\mathbf n\cdot\mathbf p)^{-2}$ is $1/(E^2-|\mathbf p|^2)$ by elementary integration. Integrating the remaining reciprocal quadratic gives

$$
K_{ij}=\left(g_{ij}^2-\tfrac12m_i^2m_j^2\right)
\frac{\mathrm{arcosh}(g_{ij}/(m_i m_j))}{\sqrt{g_{ij}^2-m_i^2 m_j^2}},
\qquad K_{ii}=m_i^2/2.
$$

At zero relative speed take the continuous limit. For the two photon legs temporarily assign equal small masses $\epsilon$, holding spatial momenta fixed and adjusting the parent rest energy to conserve four-momentum. As $\epsilon\to0$, a mixed pair with at least one photon and a nonzero limiting product contributes $g_{ij}\log[2g_{ij}/(m_i m_j)]+o(1)$. For each photon, $\sum_{j\ne i}\eta_j g_{ij}=-m_i^2$ kills the divergent coefficient. The finite mass corrections multiplied by $\log\epsilon$ tend to zero. This limit also agrees with direct angular integration. Each spatial transverse dyad is bounded by $|\mathbf p_\perp|^2/d_i\le 2E_i$, uniformly in the regulator. Exact photon rays are null sets here. We use noncollinear photons in the interior.

Normalize the limiting parent mass to one. Write $x,y$ for the two energies, $m$ for the daughter mass, $S=x+y,\ z=1-S,\ u=(1-m^2)/2,\ q=\sqrt{z^2-m^2}$. The photon pair product is $S-u$. Products with the daughter are $u-y,u-x$ and with the parent are $x,y$. Put $L(b)=b\log(2b)$, $L(0)=0$. Summing the ordered pairs gives

```math
\begin{aligned}
P(x,y)={}&2[L(u-x)-L(x)]+2[L(u-y)-L(y)]\\
&+2L(S-u)+(1+m^2)/2-2(2u-S)\log m\\
&-2(z^2-m^2/2)\mathrm{arcosh}(z/m)/q .
\end{aligned}
```

This is a sum of a function of $x$, the same function of $y$ and a function of $S$. Equality of the marginal and sum distributions therefore suffices, even for the continuous examples of R94. For three outgoing particles with fixed masses the same structural reason applies. Each pair invariant is fixed by the energy of the remaining particle. For four products it can fail. Four equal-energy photons in two opposite pairs have identical individual spectra as the angle between the pair axes varies. If $c$ is the cosine of that angle, the kernel includes the variable part $4[L((1-c)/16)+L((1+c)/16)]$, strictly increasing for $`0<c<1`$.

## 2. An independent integral for the fourth moment

Now use only the three spatial momenta. The transverse $2\times2$ matrix before subtracting its trace has trace $1-m^2/d_3$. Its determinant is $[\mathbf n\cdot(\mathbf p_1\times\mathbf p_2)]^2/(d_1 d_2 d_3)$, by momentum closure and $\sum d_i=1$. Thus $F$ is half the squared trace minus twice the determinant. This identity keeps all recoil terms.

Choose polar axis $\mathbf p_1+\mathbf p_2$ and let $r$ be its viewing cosine. Write $a=(xS-t)/q,\ b=q-a,\ t=S-u$ for the longitudinal photon components and $A=t(2xy-t)$ for the squared momentum cross product. Let $d=z+qr$ be the daughter denominator and $g=1-d$. The other two denominators have the form $D_i=C_i\mp B\cos\phi$ with $C_1=x-ar,\ C_2=y-br,\ B^2=A(1-r^2)/q^2$. Their sum is $g$. Set

$$
V_1=|xr-a|,\quad V_2=|yr-b|,\quad
C=(1-m^2/d)^2/2,\quad k=2A(1-r^2)/(dg).
$$

Here $V_i=\sqrt{C_i^2-B^2}$. Then $`F=C-k\sin^2\phi\,(1/D_1+1/D_2)`$. The azimuthal mean of $\sin^2\phi/D_i$ is $1/(C_i+V_i)$ by division and the integral of $1/D_i$. A second division gives the mean of $\sin^4\phi/D_i$ as $(C_i+2V_i)/[2(C_i+V_i)^2]$. Differentiate its negative with respect to $C_i$ holding $B$ fixed to get the squared-denominator moment $3/[2(C_i+V_i)^2]$. Take continuous limits at the kinks.

Using $1/(D_1D_2)=(1/D_1+1/D_2)/g$ gives

$$
\langle F\rangle_\phi=C-kT,\qquad
\langle F^2\rangle_\phi=C^2-2CkT+k^2W,
$$
$$
T=\sum_i\frac1{C_i+V_i},\qquad
W=\sum_i\frac{3/2+(C_i+2V_i)/g}{(C_i+V_i)^2}.
$$

Average these over $r\in[-1,1]$ with weight $1/2$. The [replay](check.py) splits at the kinks and integrates Taylor polynomials through degree 15. For each panel it encloses the 16th coefficient over the full interval in Arb ball arithmetic, which bounds the integrated remainder by Taylor's theorem. It includes the analytic mean within the independent integral for each event. All six events have $q>0$.

## 3. Where the angular information went

Write $\Phi(\mathbf n)=\sum\eta_i d_i\log d_i$. On the unit sphere the trace-free Hessian of $\Phi$ equals $H$, since $D_A D_B d_i$ is pure trace and the second derivative of $d\log d$ is $1/d$. Taking two divergences gives $\Delta(\Delta+2)\Phi/2$. For an axis with cosine $v$ use $\Delta=\partial_v[(1-v^2)\partial_v]$. Substitution gives $m_i^4/d_i^3-E_i-3\mathbf n\cdot\mathbf p_i$ for each massive leg. The massless limit of the first term is $4\pi E_i$ times a unit delta at the particle direction. Its normalized integral is $E_i$, and away from that direction it vanishes in the limit. The monopole and dipole terms cancel by conservation.

Consequently the contribution of degree $\ell\ge2$ to the angular mean power is

```math
P_\ell=\frac{2(2\ell+1)}{(\ell-1)\ell(\ell+1)(\ell+2)}
\sum_{i,j=1}^3 w_i w_j\,\mathsf P_\ell(\widehat{\mathbf p}_i\cdot\widehat{\mathbf p}_j),
```

```math
w_1=x,\quad w_2=y,\quad
w_3=\frac{m^4}{2}\int_{-1}^1 \frac{\mathsf P_\ell(v)}{(z-qv)^3}\,dv.
```

Here $\mathsf P_\ell$ is the Legendre polynomial. The factor comes from integration by parts twice against $\Phi$, using the eigenvalue of the double divergence above and the spherical harmonic addition theorem with normalized sky measure. The parent has only a monopole. The [quantum calculation](../Quantum/README.md) independently evaluates many more degrees.

## 4. A measurable difference in principle

In units $1/25$, choose one row uniformly and rotate isotropically. A has pairs $(6,8),(7,8),(7,9)$ and B has $(7,7),(6,9),(8,8)$, all with $m=1/4$. The independent [numerical enclosures](results.txt) give the following rounded values.

| Quantity | A | B |
|---|---:|---:|
| Mean $F$ | 0.146079082138 | 0.146079082138 |
| Mean $F^2$ | 0.034799134652 | 0.034757579630 |
| Mean $P_2$ | 0.088158723315 | 0.088270384302 |
| Mean $P_3$ | 0.035530654740 | 0.035460753870 |

At one station with a uniformly random polarization angle, one signed channel $h_+$ in dimensionless units has second moment $\mathbb E F/4$ and fourth moment $3\mathbb E F^2/32$. This follows from $h_+=\sqrt{F/2}\cos 2\psi$. Hence even one such channel has a different distribution under the two laws. Resolving that difference requires many events, known selection and scale factors, physical access to the signal and controlled noise. The mean step itself is zero by isotropy. The full [eleven-direction reconstruction](../Ring/README.md) asks a different question about a single classical event.

The formal statements check the kernel cancellation after the angular reduction, the six-photon equality for any separated kernel, the transverse trace identity and the determinant and denominator algebra. The soft limit, spherical analysis and validated numerics are separate.

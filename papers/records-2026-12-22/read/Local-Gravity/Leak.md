[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Leak.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Total energy can hide a local source

[Guide](README.md) · [Homogeneous expansion](../Clock-Tail/Scale.md) · [Central memory](../Clock-Tail/Centre.md) · [Rational checks](../../collection/Local-Gravity/leak.py) · [Results](../../collection/Local-Gravity/leak.txt)

**A cutoff can violate the energy equation even at the first retained nonconstant frequency.** The example below has positive energy, exact spatial integrals and no register. Its total energy and momentum are conserved. Keeping the usual continuum stress and coupling its expectation directly to a local Einstein equation requires a further argument. The contracted Bianchi identity requires local conservation.

This flat toy problem tests the projection step in Scale. It uses a positive spring whose stiffness depends on a second field. It does not calculate the defect for the specific prepared apparatus or change the homogeneous balance in Scale. The example embeds in a three-dimensional torus for classical plane data. The quantum calculation here is in one space dimension.

## 1. The missing force

On a circle of length $2\pi$ use $d\mu=dx/(2\pi)$, real orthonormal modes through frequency $N$ and projection $P_N$. Set $Q_N=1-P_N$. Let $u=(q,v)$ have conjugate momenta $p=(p_q,p_v)$, with mode commutators $[u_j,p_k]=i\eta\delta_{jk}$. Already
$$
 [q(x),p_q(y)]=i\eta\sum_{k=-N}^N e^{ik(x-y)}
$$
has magnitude $\eta$ at the antipode. A position kick at one point translates conjugate momentum throughout the circle. This also limits the literal spatial localization of a point gate at finite cutoff.

Use the positive Schrödinger Hamiltonian $`H=\int \rho\,d\mu`$, generator $H/\eta$, and the flat, minimally coupled continuum scalar stress evaluated on the truncated fields,
$$
 V=\tfrac12[q^2+(2+\sin q)v^2],\qquad F=\partial_u V,
$$
$$
 T^{00}=\rho=\tfrac12(|p|^2+|u_x|^2)+V,\qquad
 T^{01}=T^{10}=j=-p\circ u_x,\qquad
 T^{11}=P=\rho-2V.
$$
The circle product is the symmetrized dot product. There is no vacuum subtraction. Comparing to uncoupled oscillators gives $`\inf\mathrm{spec}\, H\ge\eta\sum_{k=-N}^N\sqrt{1+k^2}`$ for the two species.

The canonical equations give $\dot u=p$, $\dot p=u_{xx}-P_N F$. In differentiating $V(x)$ the kinetic commutator gives $p(x)\circ F(x)$, since each mode derivative contributes its basis function at $x$. Thus on smooth rapidly decreasing wavefunctions
$$
 \dot\rho+j_x=A=p\circ Q_N F,\qquad
 \dot j+P_x=B=-u_x\cdot Q_N F. \tag{1}
$$
Both right sides integrate to zero by orthogonality. The mismatch occurs before any numerical discretization of the product. The same projection mismatch occurs for classical modes.

## 2. A low frequency witness

Take $N\ge3$. Use a product Gaussian with variance $\eta/2$ in each position and momentum mode, zero symmetrized position-momentum covariance, and means
$$
 \bar q=\bar p_v=0,\qquad
 \bar v=\cos x+N^{-1}\cos Nx,\qquad
 \bar p_q=\cos Nx.
$$
Write $M=2N+1$, $D=2\sum_{k=-N}^N(1+k^2)$, and take $\eta=1/D$. The exact initial energy is
$$
 \langle H\rangle=\tfrac54+\tfrac1{2N^2}+\tfrac{\eta}{4}(D+3M)<2.
$$
Indeed the two species are independent, $\langle\sin q\rangle=0$, and the point variance of either position field is $M\eta/2$.

For every real position multiplier $f$, $\langle p_j\circ f\rangle=\bar p_j\langle f\rangle$ by the Gaussian phase. Hence only $F_q=q+\tfrac12\cos(q)v^2$ contributes to the expected energy defect. The constant variance term drops out under $Q_N$. With $\alpha=\exp(-M\eta/4)$ one obtains exactly at time zero
$$
 \langle A(x)\rangle
 =\alpha\cos Nx\left[\frac{\cos((N+1)x)}{2N}+\frac{\cos(2Nx)}{4N^2}\right].
$$
It is positive at the origin. The cosine coefficient at frequency one is

```math
 2\int\cos x\,\langle A\rangle\,d\mu
 =\frac{\alpha}{4N}\ge\frac{3}{16N}. \tag{2}
```

Reprojecting the stress to the retained band leaves this coefficient unchanged. Any periodic current correction with the same density has a first sine coefficient of $-\alpha/(4N)$ and rms at least $\alpha/(4\sqrt2 N)$. The test uses the initial derivative of a Gaussian in the operator domain. The defect needs no long-time instability.

## 3. How local can a repair be?

For a mean-zero function let $\partial_x^{-1}$ denote the zero-mean primitive. A symmetric conserved stress on this fixed flat background results algebraically from
$$
 \Delta\rho=0,\qquad J=\Delta j=-\partial_x^{-1}A,\qquad
 \Delta P=-\partial_x^{-1}(B+\dot J).
$$
This uses a whole spatial slice. It supplies neither a metric variation nor a positive local energy condition. Identically divergence-free improvements alone leave (1) unchanged.

**Sharp spatial derivative count for the current.** Keep $\rho$ fixed. Ask for an instantaneous current correction formed from $u,p$ and their spatial derivatives through order $r$ at the observation point. Assume its expectation in displaced packets is a smooth function of these local mean values and derivatives with three continuous displacement derivatives. This includes smooth local symbols of moderate growth in symmetric ordering. Covariances can depend on $N$. Translation averaging permits a translation-invariant rule, even if the original coefficients depend on position. A rule satisfying (1) for every packet must have $r\ge2N$.

To see this, complexify the real trilinear Taylor coefficient at zero means. Use $\bar p_q=b e^{ilx}$, $\bar v=c e^{iNx}$ and the two other means zero. At order $bc^2$, the defect has coefficient $\alpha/2$ at frequency $2N+l$ for every integer $-N\le l\le N$. The current coefficient $R(l)$ is a polynomial of degree at most $r$ in $l$ because only one factor carries that frequency. Conservation requires
$$
 i(2N+l)R(l)=-\alpha/2 .
$$
For $r<2N$ the difference is a polynomial of degree at most $2N$ with $2N+1$ roots. Evaluation at $l=-2N$ contradicts the polynomial identity. Conversely derivatives through order $2N$ reconstruct all retained Fourier amplitudes at a point by the Vandermonde matrix on $ik$, $-N\le k\le N$. They therefore suffice to compute the primitive, at the cost of encoding the entire slice.

The obstruction is to a **uniformly bounded spatial derivative order** with fixed density and the stated dependence. It leaves open changing the density, auxiliary dynamical stresses, spatially nonlocal completion and other regulators.

## 4. A controlled limit

Here is a bound on the expectation defects themselves at any time. Set
$$
 Z=\int (|u|^2+|u_x|^2)d\mu,\qquad E=\langle H\rangle,\quad E_3=\langle H^3\rangle .
$$
The one-dimensional Fourier Cauchy inequality gives $`\|v\|_\infty\le2\sqrt Z`$ since $\sum_{k\in\mathbb Z}(1+k^2)^{-1}<4$ (bound the terms from $k=3$ by the integral of $x^{-2}$ from 2). Differentiating $F$ gives

```math
 \|F_x\|_2\le 3\sqrt Z+4 Z+2Z^{3/2},\qquad
 \|Q_N F\|_2\le \frac{\|F_x\|_2}{N+1}.
```

Apply Cauchy first in the state and then in space. For either $Y=A,B$,
$$
 \int|\langle Y\rangle|d\mu
 \le\frac{9}{N+1}\sqrt{2E(1+8E_3+24\eta^2 D E)}. \tag{3}
$$

For the moment estimate used here, $Z$ is a weighted sum of squared mode coordinates with trace of weights $D$. Put $f=Z^2/(1+Z^2/R^2)$. Then $\Delta_{\rm modes}f\le12DZ$, using $f'\le2Z$, $f''\le2$ and $|\nabla Z|^2\le4DZ$. Integration by parts and the form inequality $H\ge Z/2$ give, for a normalized vector $\phi$ with finite $E_3$,

```math
 \tfrac12\langle f Z\rangle-3\eta^2D\langle Z\rangle
 \le\mathrm{Re}\,\langle f\phi,H\phi\rangle
 \le\sqrt{2E_3\langle fZ\rangle}.
```

The last step uses $f\le Z^2$ and $H\phi$ in the energy form domain. The multiplier and its first derivatives are bounded at fixed $R$. Young's inequality and $R\to\infty$ give $\langle Z^3\rangle\le8E_3+24\eta^2DE$. This proves (3) since $(3\sqrt Z+4Z+2Z^{3/2})^2\le81(1+Z^3)$.

Both spectral moments are conserved. For the packets of §2 they are uniformly bounded. Indeed $Z$ has bounded moments of every fixed order by the Gaussian moment formula and $\eta D=1$. Write $\delta$ for the vector of mode position deviations and $U$ for the complete position potential including gradients. Then
$$
 H\phi=g\phi,\qquad
 g=U+\tfrac12(|\bar p|^2+2M\eta-|\delta|^2)+i\bar p\cdot\delta.
$$
Here $U\le3Z/2$ and $|\nabla U|\le\sqrt{DZ}+3\sqrt Z+Z$ by the gradient term and the projected force. Hence $|g|$ and $\eta|\nabla g|$ are bounded by a constant times $1+Z$. Inserting $g\phi$ into the energy form gives bounded $E_3$. Thus (2) and (3) have the same order for the integrated absolute defect. The bound concerns expectation values of the right sides in (1), which are well-defined as forms with these moments.

A bound on mean energy alone would not give (3). At fixed $N$ multiply the three nonzero wave amplitudes in §2 by $a\ge1$ and mix that packet with the zero-mean packet using weight $a^{-2}$ for the large displacement. The mean energy stays bounded while the first defect coefficient grows linearly in $a$. Even convergence of the defect in the controlled family supplies no exact local constraint at any finite cutoff.

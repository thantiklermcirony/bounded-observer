# Which rate is forced, and whose clock measures it?

**R57 · Consequences of the [one-field theorem](Slice.md)**  
[Short diagonal derivation](Isotropy/README.md) · [Try a competing law](Isotropy/index.html) · [Local example](Load/README.md)

## 1. A rate in calibrated units

Use the normalized scalar constraint $\widehat F+\widehat h=0$ from the theorem and $\rho=\widehat h=\ell(E)$. On a spatially flat homogeneous isotropic slice put $\widetilde X=pI$ in the translated momenta. The metric equation in normal time with unit normalized lapse is $\dot g=\widehat F_{\widetilde X}=-(p/\gamma)g$. Thus the expansion per direction is $H=-p/(2\gamma)$, and the scalar equation is
$$
 -3p^2/(2\gamma)+c_0+\rho=0,\qquad
 \boxed{H^2=\frac{\rho+c_0}{6\gamma}}.
$$
In the Einstein convention $\gamma=1/(16\pi G)$ and $c_0=2\gamma\Lambda$. Neither value follows from the proof. The response to traceless momentum in the metric equation is $u=2/\gamma$. The slope of $H^2$ is $u/12$. This ties a response to a change of shape to a response to a change in energy.

**Link to the R56 clock calculation.** Suppose a phase generator $\mathcal F$ per reference volume has slope $\mathcal F'(\rho)=1/H$ with $H>0$. Suppose the non-derivative response to a small density profile $R$ at this background through degree two is
$$
 \mathcal F(\rho+\langle R\rangle)-\tfrac12 C(\rho)\mathrm{Var}(R).
$$
For disjoint changes $R=vA+wB$ with nonzero means the mixed derivative at zero is $(\mathcal F''+C)\langle A\rangle\langle B\rangle$. If all other terms have vanishing instantaneous mixed response and this test must cancel, then
$$
 C(\rho)=-\mathcal F''(\rho)=\frac1{12\gamma H^3}=\frac{u}{24H^3}.
$$
The gravity calculation supplies the rate dependence previously put in by hand. The assumed calibration and form of the instantaneous material term still matter. This does not compute the full response of an interacting quantum apparatus, which can have shear, derivative terms and constrained fields.

## 2. A counterexample if the energy label is left free

In the original representative write $E=h$ and $b(E)=h_{qq}h_W$ at a stationary material filling. Changing the normalization rescales the rate at unit lapse. If $H_{\rm old}$ uses the original unit lapse, the conversion is
$$
 H=\ell'(E) H_{\rm old},\qquad
 H_{\rm old}^2=\frac{b(E)(\ell(E)+c_0)}{6\gamma}.
$$
It is unsafe to call a freely rescaled lapse the proper time of a laboratory.

Start with a normalized Einstein constraint $F_0+h_0$ and $h_0=q^2/2+W$. In fixed density units take $f(z)=z+\alpha z^2$ on a branch with positive derivative. Define $F=-f(-F_0)$ and $h=f(h_0)$. They give the same zero set and rescaled flows there. At $q=0$, $b=[1+2\alpha h_0]^2$ and $\ell=f^{-1}$ up to an offset. With $c_0=0$, $6\gamma=1$, $\alpha=1$ and $h_0=1,2$, the pairs $(E,H_{\rm old}^2)$ are $(2,9)$ and $(6,50)$, while $(\rho,H^2)$ are $(1,1)$ and $(2,2)$. Both zero-density limits are $(0,0)$. A change of time and density labels can simulate a nonlinear law. It cannot supply an independent observable difference once the same physical calibration is used.

## 3. A separate route using a moving clock on a flat torus

There is a second test that never uses the field as a purely spatial marker. It needs much less geometric freedom. It tests the rate law alone. Use the canonical scalar $h=q^2/2+W$ for this route. It already fixes $b=1$. Take a flat three-torus, fix an axis $i$ and let $X$ be diagonal and vary smoothly only with the periodic coordinate $s=x^i$. Write $P=X^{ii}$ and $E(s)=-F(X(s),0)>0$.

Choose a profile even about zero. For example $`X(s)=X_*+\delta\cos s\,U`$ with arbitrary diagonal $`X_*,U`$, period $2\pi$ and sufficiently small positive $\delta$. Then $E>2|P'|$ everywhere. The exact constraints are solved by
$$
 q=\sqrt{E+\sqrt{E^2-4P'^2}},\qquad
 \phi'=2P'/q .
$$
Indeed $q^2+\phi'^2=2E$ and $q\phi'=2P'$. The field gradient has zero period integral by oddness. The initial data are smooth global data on the slice and $q>|\phi'|$, so the scalar is time-directed at launch. The pointwise choice of eigenbasis does not prescribe a preferred physical frame for the law.

The current has only the axial component $\mathcal L^i=[G_X(X')]^{ii}+2P'$ by diagonal symmetry. Suppose some smooth lapse preserves the constraint from $s=0$ to the test point $\pi/2$ and runs at that point. Then $\partial_s(N^2\mathcal L^i)=0$ on that segment, even if $N$ depends on the transverse coordinates. At zero $X'=0$, so the constant vanishes. At the test point $`X=X_*`$ and $X'=-\delta U$. Divide by $-\delta$ and repeat with the three choices of axis. This gives
$$
 G_X(U)=-2U\quad\text{on diagonal arguments at }Y=0 .
$$
The [diagonal argument](Isotropy/README.md) now implies the same affine dependence of $H^2$ on $E$, including the possibility of a zero slope in this weaker test. This route avoids the full tensor classification and the local data lemma. No limit of short wavelengths is required. The angular frequency is fixed. A small amplitude keeps the preparations regular.

The [competing law](Isotropy/index.html) passes the tests at isotropy and to first order in a change of shape, yet gives $H^2=E^2/36$. It fails the actual nonzero shear test, so it cannot supply the assumed lapse on those preparations. This failure is a consistency obstruction to extending a candidate law to inhomogeneous data. It predicts no physical nonconservation in a world where those data cannot be prepared.

## 4. How far one can constrain the material

Return to the full classification. Assume separately that the normalized branch includes a flat isotropic gravitational state at the desired material density, and nearby points. For this paragraph use translated momenta and normalized matter energy $m=\widehat h$. The remaining bracket current on the two constraints is
$$
 \mathcal L=(m_q m_W-q)\nabla\phi .
$$
Fix an accessible state $`(\phi_*,q_*,W_*)`$ with $`W_*>0`$. Assume that at fixed $`\phi_*`$ and fixed $`m_*=m(\phi_*,q_*,W_*)`$, the interval between $`q_*`$ and zero admits a smooth solution $W(q)>0$, $m_W\ne0$ throughout, ending with $`m_q(\phi_*,0,W(0))=0`$. This is an extra accessibility assumption on a compact arc.

Use a short flat spatial interval with $\widetilde X=\mathrm{diag}(P(s),p,p)$, starting at $P(0)=p$ in the specified state. Prescribe $q(s)$ smoothly between $`q_*`$ and zero. The energy equation determines $W$ locally along the whole arc as a function of $P,\phi,q$. Solve

```math
 \phi'=\sqrt{2W},\qquad P'=q\,\phi'/2 .
```

By compactness the right side stays bounded on a sufficiently narrow tube about the arc, so a sufficiently short interval keeps $P,\phi$ inside that tube. The high derivative of the prescribed $q$ never enters this initial-data ODE. Both constraints hold throughout. If one lapse runs at the start and preserves the constraints on this interval, $N^2\mathcal L^1$ is constant. Its terminal value is zero. Consequently $m_q m_W=q$ at the target, and at accessible limits by continuity. In the original representative this is $h_q h_W=b(h)q$.

This allows nonlinear materials. For example $m=\sqrt{(1+q^2)(1+2W)}-1$ and $m=q^2/2+W$ both satisfy it. At $W=0$ the squared weak wave speed $m_{qq}m_W$ is respectively $1/(1+q^2)$ and one. A common constraint law does not fix every propagation speed or select a unique matter theory. [Multiple active materials](Audit/README.md) enlarge the ambiguity further.

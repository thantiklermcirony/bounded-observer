# Can two-body consistency fix the coupling?

**Daniel John Murray · The Bounded Observer · R242 · Constructive non-uniqueness at the level of scattering tests**

[Guide](README.md) · [Threshold test](Conversion.md) · [Matrix checks](spectrum.py) · [Fourier experiment](channels.py)

There is a tempting numerical answer to the question about coupling. Requiring the entire first derivative of scattering to be positive gives a threshold of one third. That requirement is stronger than the physical positive-energy contraction and the stated crossing relation. Here we construct counterexamples, including values below one third.

The result concerns matrices of two-body data. It does not build a local quantum field theory or a full unitary many-body scattering operator. In particular, [Tilt](Tilt.md) independently finds a classical instability in the unmodified partial determinant at large tilt. In this paper we only test amplitudes about the calibrated vacuum.

## 1 · Complete the slope before imposing positivity

Use the conventions of [Conversion](Conversion.md), with $x=s/(4H)$, $t=T/H$, $`0<t<1`$, $0<\eta\le1$ and $\delta=1-\eta$. Here use the original partial determinant and $\nu=0$. The sixteen ordered two-particle slots split into two material labels $R$ and two signals $S$ on each side. The initial slope $S(x)=I+i x L+o(x)$ has

* diagonal blocks $t I$ on $RR$, $I/t$ on $SS$, $\eta I$ on $RS,SR$,
* a block $-\delta |r\rangle\langle s|/2$ from $SS$ to $RR$ and its transpose, where $r=\sum_i|ii\rangle$ and $s=\sum_a|aa\rangle$ are the unnormalized same-kind pairs,
* a swapped mixed block $-\delta/2$ times the exchange of the two slots, and its transpose.

The same-kind pure terms follow by expanding the two determinants. [spectrum.py](spectrum.py) calculates all entries independently. The left partial transpose $\Gamma$ exchanges the conversion and swap terms, so $\Gamma L=L$. The symmetric mixed state $(|ia\rangle+|ai\rangle)/\sqrt2$ has eigenvalue $(3\eta-1)/2$. A negative value would contradict contractivity of the **whole matrix** immediately above zero in the complex plane. This extra condition should be kept distinct from real positive energy unitarity. Partial transpose need not preserve positivity on entangled states.

There is a positive definite matrix $P$ with $(P+\Gamma P)/2=L$. Set $K_R=|r\rangle\langle r|$, $K_S=|s\rangle\langle s|$ and $F_R=\Gamma K_R$, $F_S=\Gamma K_S$. Starting with just the diagonal blocks above, add

$$
 \delta\left[t(K_R-F_R)+t^{-1}(K_S-F_S)
       -|r\rangle\langle s|-|s\rangle\langle r|\right].
$$

This gives $P$. Before rescaling the two same-kind blocks by congruence with $\sqrt t$ and $1/\sqrt t$, the eigenvalues on their singlets are $1+\delta\pm2\delta$, on their traceless symmetric states $1-\delta$, and on their antisymmetric states $1+\delta$. The mixed blocks are $\eta I$. Thus $P\succeq t\eta I$. This also proves positivity of the product-state slope for each nonzero product vector. Partial transposition simply conjugates the second factor in that expectation.

## 2 · Existence statement

For these slopes there are bounded holomorphic matrices on the upper half-plane with continuous boundary values, real-basis reciprocity, $S(0)=I$, derivative $iL$, and

$$
 S(-x)=\Gamma\overline{S(x)},\qquad
 S(x)^\dagger S(x)\preceq I \quad(x>0).
$$

Their leading deficit can be prescribed as $I-S^\dagger S=x^4 W+o(x^4)$ with **any fixed real symmetric positive semidefinite** $W$ on the ordered slots. To preserve an extra real symmetry choose an invariant $W$ compatible with crossing on the slope construction, for example a positive multiple of $I$. There is no assertion that a particular prescribed deficit describes the complete list of final states of an underlying theory. The construction may introduce very small energy scales. It does not fix any higher derivative coefficients beyond the specified data.

## 3 · Boundary construction and proof

Use the conformal coordinate $w=(\varepsilon+i x)/(\varepsilon-i x)$ for small $\varepsilon>0$. On the circle $w=e^{i\theta}$, so $x=\varepsilon\tan(\theta/2)$. Let $r_\theta=|\sin(\theta/2)|$ and $c_\theta=\cos(\theta/2)$. Below abbreviate these by $r,c$. For a real symmetric matrix field $A$ write

$$
 Y=\mathcal H A-(\mathcal H A)(0),\qquad
 \mathcal M(A)=\frac1{2\pi}\int_{-\pi}^{\pi}\frac{A(\theta)}{r^2}d\theta .
$$

The periodic Hilbert transform has multiplier $`-i\,\mathrm{sign}(n)`$, carrying cosine to sine. Then $A+iY$ is the boundary of an analytic function. Require $A(-\theta)=\Gamma A(\theta)$ and $A(0)=A'(0)=0$. The reflection gives $Y(-\theta)=-\Gamma Y(\theta)$ and $\Gamma\mathcal M(A)=\mathcal M(A)$. Differentiating the cotangent kernel after subtraction gives $Y'(0)=-\mathcal M(A)/2$. The integral is finite in $C^{1,\alpha}$ for $0<\alpha<1$. We take $S=I-A-iY$. Thus it suffices to arrange $\mathcal M(A)=\varepsilon L$.

For completeness, the Hilbert transform is bounded in this norm. For a Hölder function subtract its value at the evaluation point in the cotangent integral. The singularity is bounded by a constant times $|u|^{\alpha-1}$. For the difference at two points separated by $h$, integrate near both over a common interval of radius $3h$ about their midpoint using the individual subtractions. The near integrals are $O(h^\alpha)$. In the far region use the same subtraction at both points and the kernel difference $O(h/|u|^2)$. Its bound is $O(h\int_{2h}^\pi u^{\alpha-2}du)=O(h^\alpha)$. Restoring the changed subtraction costs at most $O(h^\alpha)$ because the integral of the kernel over the far region is bounded by the logarithm of a bounded endpoint ratio. Apply this argument also to the derivative, which commutes with the transform by periodic convolution or smooth approximation. These estimates give the needed norm control.

Define the following on the positive arc and extend by $\Gamma$ reflection. Take $`0<b<t\eta`$, and write

$$
 \Phi(Q)=\frac{128}{3}r^6 c^4 Q,\qquad
 J_b=\frac83 b r^6 I .
$$

In particular $\mathcal M(\Phi(Q))=(Q+\Gamma Q)/2$ and $\mathcal M(J_b)=b I$. This uses the circle averages of $r^4c^4$ and $r^4$, equal to $3/128$ and $3/8$ respectively. For a trial $A$ put

$$
 E(A)=(1-r^4)(Y^2/2+Y^4/8)
       +\frac{\varepsilon^4}{2}r^4c^4 W
       +\varepsilon^{9/2}r^5 I .
$$

Define this expression on the positive arc **before reflecting it**. Partial transpose does not in general commute with squaring. Take a fixed point of

$$
 A_{\rm new}=\varepsilon[\Phi(Q)+J_b]+ E(A),\qquad
 Q=P-bI-\mathcal M(E(A))/\varepsilon .
$$

This normalization fixes the derivative exactly at every iteration. The correction is small in $C^{1,\alpha}$. The value and first derivative of the reflected correction match at zero because $Y(0)=0$. At $\pi$ the factor $1-r^4$ vanishes with its derivative, $c^4$ vanishes, and the remaining scalar term is smooth there. All maps preserve symmetry. On a ball of radius $C\varepsilon$ in the closed space of $A$ above, $E=O(\varepsilon^2)$ and its Lipschitz norm is $O(\varepsilon)$. The map $\mathcal M$ is bounded since $A=O(|\theta|^{1+\alpha})$ near zero. The factor $1/\varepsilon$ in $Q$ cancels in the update. Choose $C$ larger than the norm of the leading input plus one. For sufficiently small $\varepsilon$ this maps the ball into itself and is a contraction. Its fixed point has bounded $Q$ uniformly positive definite by §1.

### Physical boundary contraction

On the positive arc $`\|Y\|=O(\varepsilon r)`$. Write $R=I-\sqrt{I-Y^2}$ and $U=I-R-iY$. Then $U$ is unitary. Our matrix is $U-F$ where

$$
 F=A-R=\varepsilon[\Phi(Q)+J_b]
   +\tfrac12\varepsilon^4r^4 c^4 W
   +\varepsilon^{9/2}r^5I+O(\varepsilon^2r^6).
$$

The error comes from $r^4 Y^2$ and terms of sixth and higher order in $Y$. Its uniform norm is bounded by a constant times the displayed order. Consequently

$$
 I-S^\dagger S=2F+(U-I)^\dagger F+F(U-I)-F^2 .
$$

The last three terms have combined norm $O(\varepsilon^2r^7+\varepsilon^5r^5)$, using $0\le r\le1$. The positive floor from $J_b$ absorbs the $O(\varepsilon^2r^6)$ and $O(\varepsilon^2r^7)$ terms. The $\varepsilon^{9/2}r^5 I$ term absorbs the remaining error even when $W$ has a kernel. Thus the contraction holds all along the positive boundary. Since $r\sim x/\varepsilon$ at zero for fixed $\varepsilon$, the leading deficit is $x^4W$. This supplies the regularity in [Conversion §3](Conversion.md) as well. Locally $Y$ has a linear term plus $O(r^{1+\alpha})$ with derivative remainder $O(r^\alpha)$.

On negative energies only the crossed relation is imposed. For every fixed normalized complex product vector, the forward expectation there is the conjugate of the positive-side expectation with the second polarization conjugated. Each such scalar forward amplitude is therefore contractive throughout the disk by the maximum principle. The same need not be true for an entangled contraction. The negative eigenvalue in §1 creates no paradox.

A different normalization or a specification of **all** three-body and higher analytic channels could tighten these constraints. For the two-body formulation and its limitations compare [Elias Miró and collaborators](https://arxiv.org/abs/1906.08098) and [Multiparticle Flux-Tube S-matrix Bootstrap](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.134.041601).

## 4 · Independent numerical check

[channels.py](channels.py) uses a nine-component invariant matrix basis, verifies its multiplication against full matrices and implements the iteration with $\varepsilon=0.006$, $t=0.5$ and $b=t\eta/4$. It rescales the unknown by $\varepsilon$ for conditioning. The chosen $W$ is positive with a nontrivial same-kind cross term. No output of the logarithmic test is used to set the iteration.

The [log](channels.txt) includes a deliberately difficult resolution check. The slope estimate uses the imaginary part of $(S_{11,22}-S_{12,21})/2$ divided by $x^2$ at bins $n$ and $2n$, normalized by the actual log separation. This cancels analytic odd terms and has the same predicted logarithmic coefficient as the first entry alone. At fixed $n$ both window and discretization errors matter. The raw values use $n=12$. The reported correction weights $n=12,24,48$ by $(-4,17,-4)/9$ to suppress errors proportional to $n^{-2}$ and $(n/N)^2$. This extrapolation is a diagnostic with no certified error radius. The coarsest raw estimate even has the wrong sign at $\eta=0.85$. Increasing resolution supports the analytical limit. A few finite samples cannot prove contractivity or replace the existence argument.

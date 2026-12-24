# What crossing fixes and what a clock still sees

[Back to R82](../README.md)

**One specified relativistic crossing law fixes the exchange scale to $\pi$.** It also fixes the time difference between two internal channels. Yet even *exact complex amplitudes* at any finite list of energies can miss arbitrarily large common delays. Here is a construction and the extra assumption under which a single timing equality would settle the ambiguity.

## The crossing input

Use a massive elastic doublet in $1+1$ dimensions, $p=m(\cosh\theta,\sinh\theta)$, $u=\theta_1-\theta_2$, with the faster incoming rapidity first. Keep the outgoing tensor factors on the same rapidity lines. For the particular SU(2) Thirring kink and antikink convention we use the published matrix and crossing law of [Nakayashiki and Takeyama, §2.1](https://arxiv.org/pdf/math-ph/0105040#page=2).

```math
S(u)=f(u)\frac{uI-igP}{u-ig},\quad v=i\pi-u,\quad
S(v)=C_1S(u)^{t_1}C_1,\quad
C=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad C_1=C\otimes I .
```

$I$ is the identity and $P$ swaps the two internal labels. The first-leg transpose is linear. SU(2) preserves the alternating tensor $C$. The antiunitary identification $C$ times complex conjugation squares to $-I$ (pseudoreality). Here the crossed states belong to the **same** multiplet. If antiparticles live in a distinct species, crossing generally relates different amplitudes. A separate argument would be needed to identify them.

In this convention the right factor is $C_1$, and replacing it by its inverse reverses the entire crossed sign. The map sends $I\mapsto-I$, $P\mapsto P-I$. Thus writing $S=aI+bP$ gives $a(v)=-a(u)-b(u)$ and $b(v)=b(u)$. At any regular crossed pair with $b\ne0$,

$$
-1=\frac{a(u)}{b(u)}+\frac{a(v)}{b(v)}
=\frac{i(u+v)}{g}=-\frac{\pi}{g}.
$$

So $g=+\pi$. Reversing rapidity and the analytic strip together reverses $g$. Reversing just $g$ fails. A common crossing sign cancels from this ratio but changes the scalar equation. The scalar-only branch $b=0$ evades the argument.

## A physical example and a timing prediction

With $z=u/(2\pi i)$ define

$$
N(z)=\Gamma(1/2+z)\Gamma(1-z),\qquad
f_0(u)=-N(z)/N(-z).
$$

This is the [Thirring scalar above](https://arxiv.org/pdf/math-ph/0105040#page=3), rewritten by gamma recurrence. For $w=1/2-z$, $N(w)=N(z)$ and $wN(-z)=zN(-w)$. Hence $v f_0(v)=u f_0(u)$, exactly the required scalar crossing condition. Each gamma argument has positive real part in $`0<\mathrm{Im}\,u<\pi`$, so the scalar has no interior poles or zeros. Its simple zero $f_0(u)\sim(u-i\pi)/(i\pi)$ cancels the apparent edge pole, giving $S(i\pi)=I-P$. Conjugation and reflection give $S(u)^\dagger=S(-\bar u)$ and $S(u)S(-u)=I$ wherever regular. The threshold sign $S(0)=-P$ gives $-I$ after the explicit permutation to spatial ordering. This exchange convention is supplied by the model. An overall minus sign also satisfies the two functional equations. No statistics of three-dimensional matter follow.

The singlet to triplet ratio $q=(u+i\pi)/(u-i\pi)$ eliminates **every** common phase. With $\hbar=c=1$, $E=2m\cosh(u/2)$ and $u>0$, the relative [Smith delay](https://journals.aps.org/pr/abstract/10.1103/PhysRev.118.349) is

$$
\tau_{\rm singlet}-\tau_{\rm triplet}
=\frac{d\arg q}{dE}
=\frac{-2\pi}{(u^2+\pi^2)m\sinh(u/2)}.
$$

These are internal SU(2) channels. A channel difference measures relative phase evolution, with no inference about superluminal propagation.

## Identical matrices at any finite set of energies

Write $x=\sinh u$. The open strip maps into $`\mathrm{Im}\,x>0`$ and crossing preserves $x$. Multiplying by a scalar $F(x)$ preserves factorization. For instance $B_s(x)=(x-is)/(x+is)$ with $`0<s<1`$ has physical strip zeros but no poles. It inverts under $x\mapsto-x$ and has modulus one on the real axis. Even products keep the threshold sign. These are examples of the [CDD freedom discussed by Smirnov and Zamolodchikov, §§7,9](https://arxiv.org/pdf/1608.05499).

For a small exact example, $B_{1/2}^2$ and $B_{1/4}B_{13/16}$ agree at $x=1$. Each block has phase slope $2s/(x^2+s^2)$. The first product's slope exceeds the second's by $64/425$ there and is strictly larger throughout $1/4\le x^2\le3$.

**General construction.** Take any distinct positive nodes $x_j=\sinh u_j$ and any desired additional delays $D_j>0$. For $a,b>0$ put

$$
G(x)=a x-\frac b x+
\sum_j c_j\left(\frac1{x_j-x}+\frac1{-x_j-x}\right),\qquad
F(x)=\frac{G(x)-i}{G(x)+i},\qquad
c_j=\frac{2\cosh u_j}{D_j m\sinh(u_j/2)}.
$$

This is a symmetric instance of [boundary interpolation in the Pick class](https://arxiv.org/abs/0905.4759). Each summand maps the upper half-plane into itself, so $|F|<1$ there. Real coefficients and oddness of $G$ give Hermitian analyticity and unitarity for $F$. The transformation maps each real pole of $G$ to a removable singularity for $F$, with $F(0)=F(x_j)=F(+\infty)=1$. Near a node $G(x_j+h)=-c_j/h+O(1)$, hence

```math
F(x_j+h)=1+2ih/c_j+O(h^2),\qquad
\left.\frac{d\arg F}{dE}\right|_{u_j}=D_j.
```

The two scattering matrices agree exactly at every queried node. All spin probabilities at fixed rapidities agree **everywhere**. Only a measurement sensitive to the common phase across energies or relative to a reference can see the difference. The same construction applies after a deterministic adaptive sequence of finitely many point queries to the bare solution.

## A sharp price and a way to distinguish them

Generalize $F(\sinh u)$ to an additional multiplier $H(u)$. Assume it is bounded and holomorphic in the strip, regular across the real line, unit modulus there, crossing symmetric and normalized by $H(0)=1$. These are extra analytic hypotheses. Crossing gives unit modulus along the top too.

**Every nonconstant such multiplier adds strictly positive delay at every $u>0$.** To prove this, apply the maximum modulus principle on expanding rectangles to

$$
H(u)\exp[-\epsilon\cosh((u-i\pi/2)/2)].
$$

The real part of the cosh is at least $`\cosh(\mathrm{Re}\,u/2)/\sqrt{2}`$ throughout the strip. Letting $\epsilon$ decrease to zero gives $|H|\le1$. Near a real point $t$, the first nonconstant term of $\log(H(t+h)/H(t))$ must be $i c h^k$ for real nonzero $c$. Its real part must be nonpositive in every inward direction. Since $-c\sin(k\arg h)$ changes sign there for $k>1$, we must have $k=1$ and $c>0$. Thus $d\arg H/dE>0$.

Consequently **one exact equality with the bare delay** forces $H=1$ in this class. If $H(+\infty)=1$ as well, matching at $n$ distinct positive nodes with a nonconstant multiplier costs at least $n+1$ full phase turns along the positive axis. Each interval between successive matches, including the endpoints, requires a turn. The construction attains this bound since $G$ increases from $-\infty$ to $+\infty$ on each interval. Equivalently, the common added delay $\Delta\tau$ obeys the sharp bound

```math
\int_{2m}^{\infty}\Delta\tau(E)\,dE \ \ge\ 2\pi(n+1).
```

Finite error bars weaken the test. For example $B_s^2$ approaches one with vanishing extra delay on every compact positive energy band away from threshold as $s\downarrow0$.

## A finite packet check

For a continuously differentiable normalized outgoing energy amplitude $A(E)$ with compact support above threshold, use the Fourier convention $e^{-iEt}$. Parseval and integration by parts give the temporal centroid shift under multiplication by $H$ as $`\int \|A(E)\|^2(d\arg H/dE)\,dE`$. This is a Fourier observable with a fixed common time reference. It need not equal the displacement of a peak or a particular detector reading.

There is a useful finite-band consequence. If $`\|A(E)\|^2\ge p_{\min}>0`$ throughout an interval containing $k\ge2$ exact matches, the centroid shift is at least $2\pi p_{\min}(k-1)$ for any nonconstant allowed multiplier. Each of the $k-1$ gaps contributes a full turn, and other energies cannot cancel it. With endpoint phase errors at most $\epsilon<\pi/2$, an integrated delay across one gap must lie within $2\epsilon$ of a nonnegative multiple of $2\pi$, now **including zero**. Accurate finite point readings alone cannot exclude a nearly constant multiplier.

[The replay](check.py) uses $m=a=b=1$ and $(x_j,D_j)=(0.5,0.125),(1,2),(1.7,11)$. At the central node the added delay is 2. Over the cosine-fourth-power amplitude supported within $0.04$ energy units of that node, the shift is **246.73031**. A narrow phase turn inside the band drives the difference. The Fourier sum agrees with the weighted derivative and was rechecked at half the sampling density. [Numerical results](results.txt)

[Cross.lean](Cross.lean) checks the crossing map, scale, gamma identities and completed crossing, relative derivative, two-block example, finite sum positivity, contraction, oddness and local node derivative. [Lean log](Lean-log.txt) The strip argument, winding count, assembly at distinct nodes and Fourier interpretation are analytic arguments above. Run `python -B check.py` with mpmath and NumPy and `lean -j3 -DwarningAsError=true Cross.lean` with the release mathlib environment.

The gamma solution is a known model. These tests do not establish local fields, ultraviolet completeness of the alternatives, a unique mass, a derivation of crossing from observers or a measurement of our universe.

# A channel opens and the signal appears on the other side

**Daniel John Murray · The Bounded Observer · R202 · 26 December 2026**

[Guide](README.md) · [Interactive model](index.html) · [Calculation](bands.py) · [Output](bands.txt) · [Analytic test](Opening.md)

Consider a detector coupled to two continua. One is already open. The other begins at energy zero in local units. The second can produce a square-root increase in its own loss while the total signal has zero square-root coefficient **above** the opening. In the example the missing coefficient appears below.

## 1 · A self-adjoint example

On the direct sum of one central amplitude and $L^2([-4,4],dt)$ and $L^2([0,4],dt)$, let both continua have multiplication energy $t$. Couple the central amplitude to each by a square-integrable vector and its adjoint. The squared amplitudes per unit $t$ are $\gamma/\pi$ on the first and $\lambda\sqrt t/\pi$ on the second, with $\gamma,\lambda>0$. Give the central site energy $a+4\lambda/\pi$. This operator is bounded and self-adjoint. A common shift can make all energies positive. This describes detuning dependence, with no Lorentz locality attributed to the model.

By block elimination the retarded central response at real $x$ is $G=1/D$ in the convention $(H-x-i0)^{-1}$. For $|x|<4$ set $h=\sqrt{-x-i0}$, positive below and $-i\sqrt{x}$ above. Then

$$
 D=a-x-i\gamma-\frac{\gamma}{\pi}\log\frac{4-x}{4+x}
   +\lambda h-\frac{2\lambda}{\pi}h\arctan(h/2).
$$

Indeed the old integral is the logarithm plus $i\gamma$. In the new one substitute $t=u^2$. Up to $\lambda/\pi$ this gives $`\int_0^2 2u^2/(u^2+h^2)\,du=4-\pi h+2h\arctan(h/2)`$, by continuation from positive $h$. The constant cancels against the chosen central energy. For real evaluation above the opening use $`\arctan(-iy)=-i\,\mathrm{artanh}(y)`$.

The total signal is $`W=\mathrm{Im}\,G=(\gamma+\lambda\sqrt{\max(x,0)})|G|^2`$. Thus both partial losses are nonnegative and both respond to the coupling. Write $G_0=(a-i\gamma)^{-1}$ and $C=\lambda G_0^2$. Expansion gives $G=G_0-C h+O(|x|)$. The coefficients $u,v$ of $\sqrt{|x|}$ in $W$ below and above obey

```math
 u=-\mathrm{Im}\,C,\qquad v=\mathrm{Re}\,C,\qquad
 \sqrt{u^2+v^2}=\frac{\lambda}{a^2+\gamma^2}.
```

The right side is also the coefficient of the newly opened partial loss. At $a=\gamma=\lambda=1$ the pair is $(-1/2,0)$. At $x=0.0001$ the new channel carries about $0.0049505$ while the old channel falls from $0.5$ to about $0.4950506$. The change in the sum is about $0.0000011$. The entire effect would be easy to underestimate by inspecting the upper side only.

## 2 · Why a square root occurs

At fixed total momentum, suppose two particles have a smooth relative energy with an isolated nondegenerate minimum. For simplicity take analytic energy and coupling near this minimum, so the local Morse coordinates can be chosen smooth. With relative momentum measure $d^3q$ and Hessian $H>0$ at the minimum, write the excess in the new coordinates as $|y|^2$. The Jacobian at zero is $2^{3/2}/\sqrt{\det H}$. For an amplitude vector $f$ at the minimum, angular integration then gives the coupled density at excess $t$,

```math
 \frac{2\pi\,2^{3/2}}{\sqrt{\det H}} f f^\dagger \sqrt t+O(t^{3/2}).
```

The linear terms average to zero. Here the prefactor changes with the normalization of the momentum measure. Integrating as in §1 produces the square-root term in $D$, with a positive coefficient matrix. The result applies locally when remaining contributions are regular and there are no coincident singularities. If the coupling vanishes at the minimum or the particles interact through a long-range force, a different leading law can result. See [the Coulomb analysis](Coulomb.md). For context on ordinary two-body cusps see [Guo, Liu and Sakai, §3](https://arxiv.org/pdf/1912.07030#page=15).

## 3 · A finite error budget

Use operator norm for a matrix response, absolute value for a scalar. Assume that for $|x|\le4r^2$ we have

```math
 D(x)=D_0+L h+R(x),\quad \|R(x)\|\le K|x|,\quad
 A=\|D_0^{-1}\|,\quad q=\|L\|+2rK,\quad 2rAq<1.
```

Writing $G_0=D_0^{-1}$ and $\Delta=D-D_0$, use the identity

$$
 G=G_0-G_0\Delta G_0+G_0\Delta G_0\Delta G .
$$

Since $`\|\Delta\|\le q\sqrt{|x|}`$, the inverse bound $`\|G\|\le A/(1-2rAq)`$ gives

```math
 \|G-G_0+G_0 L G_0 h\|\le M |x|,\qquad
 M=A^2K+\frac{A^3q^2}{1-2rAq}.
```

At the four readings $x=\pm r^2,\pm4r^2$ define $Y_\pm=(W(\pm4r^2)-W(\pm r^2))/r$. With individual absolute errors at most $\eta$, each scalar contrast differs from its corresponding coefficient by at most $5Mr+2\eta/r$. No measurement exactly at the opening is needed. Timing, calibration, location of the opening, integration bins and finite width effects must be included in that error. With a smooth comparison signal of slope bounded by $P$, each measured contrast instead has magnitude at most $3Pr+2\eta/r$.

**Concrete separation.** In the model of §1 for $|x|\le1$, take $K=1+2\gamma/(3\pi)+4\lambda/(3\pi)$. Bound the logarithm by integrating its derivative, and the arctangent by its absolute power series on $|h/2|\le1/2$. At the unit parameters take $r=0.001$ and $\eta=10^{-6}$. Then $K<2$, $A<1$, $M<4$, and each contrast error is below $0.022$. At least one measured contrast must exceed $0.32$ in magnitude, even using just the coefficient norm of $1/2$. A signal with slope bounded by 10 has both measured contrasts at most $0.032$. The bound of 10 specifies the comparison class. Analyticity alone supplies no such number.

[The replay](bands.txt) checks 1,485 configurations and the numerical margins. This is a synthetic measurement design. A physical energy scan is different from changing total momentum at fixed invariant mass. The same formulas can test a proposed transverse detuning if its variation, matrix elements and remainder bounds have been independently calibrated.

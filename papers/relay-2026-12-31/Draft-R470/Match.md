# Nine uses of the selector

[Full evolution](Cones.md) · [Source](matched.py) · [Calculations](matched.txt)

The raw circuit is the [eight-state selector of R468](../Draft-R468/Selection.md). Let $M$ be a constant four-label unitary taking label zero to $(\sqrt2,1,1,1)/\sqrt5$, tensored with the spin identity. Use
$$
 W=M^\dagger\mathrm{diag}(-I,e^{ixX},e^{iyY},e^{izZ})M.
$$
The first block is $A/5$ where $A$ is defined in [Cones](Cones.md). Its return probability is $p=r^2/25\in[1/25,1]$, independent of the input spin at each fixed phase. One use consists of fixed mixers and one on-site or unit shift per rail in its spin eigenbasis. It has a finite inverse with the same support.

## Set a zero of the failure at a prescribed value

We specialize the known Chebyshev fixed-point search and nesting method of [Yoder, Low and Chuang](https://arxiv.org/pdf/1409.3305#page=4). Let $P$ project on the first pair, $Q=I-P$, $C=Q+\zeta P$ with unit phase $\zeta$, and replace the present unitary $B$ by
$$
 B'=B C B^\dagger C B,\qquad a=|\zeta-1|^2 .
$$
If $PBP$ on this pair is $K$, with $K^\dagger K=pI$, expand $B C B^\dagger=I+(\zeta-1)BPB^\dagger$. The new upper block is $K[2\zeta-1+(\zeta-1)^2p]$, and the lower part of the input columns is multiplied by $\zeta(1-ap)$ since $(\zeta-1)^2=-a\zeta$. In particular
$$
 1-p'=(1-p)(1-ap)^2 .
$$
We retain the whole unitary at every stage.

Write $T_3(x)=4x^3-3x$, $T_9=T_3\circ T_3$ and
$$
 \tau=\frac{\cos(\pi/18)}{\sqrt{24/25}}>1,\quad
 a(z)=\frac{4z^2}{4z^2-3},\qquad
 \zeta(z)=1-\frac{a(z)}2+\frac i2\sqrt{a(z)(4-a(z))}.
$$
Use $z=\tau$ on the first tripling and $z=T_3(\tau)$ on the second. For $z\ge1$ the parameter $a(z)$ lies in $(1,4]$. For a signed square root $x$ of the failure, $x[1-a(z)(1-x^2)]=T_3(zx)/T_3(z)$. Thus the final failure probability is exactly
$$
 F(p)=\frac{T_9(\tau\sqrt{1-p})^2}{T_9(\tau)^2}.
$$
Since $\tau\sqrt{1-1/25}=\cos(\pi/18)$ is the largest root, $F(1/25)=0$. The zero is double as a function of $p$. The success probability over the entire physical interval is at least $1-T_9(\tau)^{-2}=0.51997754\ldots$, with equality at the interior extrema. The degree has survived and the return is certain where the two selected cones occur.

Finish by left multiplying the designated outputs by $-J$ and by the conjugate of the scalar phase of the accepted amplitude at $p=1/25$ relative to $A/r$. That scalar is the product of the two update factors times $1/5$ evaluated at the corresponding probabilities. Its modulus is one by the matched zero. The factor at any other $p$ is smooth, generally complex, and never vanishes on the interval. This is the $V$ used in the full construction.

## What nine optimizes

Consider a one-parameter amplitude circuit starting with an unknown two-way rotation of success amplitude $\sqrt p$. Use an odd number $L$ of alternating forward and inverse calls separated by phases on the designated rail, including a final forward call. In its two-dimensional invariant input/output frames a call has entries $\pm\sqrt p,\pm\sqrt{1-p}$ up to the sign convention. For the general block this follows for each input direction by taking the normalized two output components as basis and pulling the orthogonal companion back through the unitary. The intermediate phase gates respect this pairing. In a path from the designated rail to itself, the number of flips is even. Thus its success amplitude is $\sqrt p$ times a polynomial in $p$ of degree at most $(L-1)/2$. Failure is a real polynomial of degree at most $L$ with $F(0)=1$ and $0\le F\le1$ throughout $[0,1]$.

For the exact condition $F(1/25)=0$ the first possible odd $L$ is nine. Indeed $2F(\sin^2(\theta/2))-1$ is an even bounded trigonometric polynomial with value one at zero and minus one at $2\arcsin(1/5)$. For completeness, a polynomial of degree at most $L$ in $\cos\theta$, bounded by one, cannot fall this far before $\pi/L$. Otherwise compare with $\cos(L\theta)$. The difference is zero at zero, strictly negative at the early minimum and alternating weakly in sign at $\pi/L,\ldots,\pi$. Any shared interior extremum counts at least twice and a shared endpoint at least once, yielding at least $L+1$ roots counted with multiplicity in the cosine coordinate. The identically equal case has no early minimum. Since $7\cdot2\arcsin(1/5)<\pi$, seven and below are excluded.

**Minimax at nine.** Among all real failure polynomials of degree at most nine with the above constraints and the exact zero at $1/25$, none has a smaller maximum on $[1/25,1]$ than the displayed $F$. Suppose $G$ improved it. At the four interior positive maxima of $F$, $G-F$ is strictly negative. Between consecutive maxima is an interior zero of $F$ where $G-F\ge0$. Each such gap contributes at least two roots with multiplicity. There is also a double root at $1/25$, a root at zero, and a root between the last maximum and one, including one. This would require at least ten roots. Thus the same known Chebyshev profile is also optimal under this particular matching requirement.

This is a query bound in the specified alternating amplitude model. A different microwave, optical or lattice implementation with knowledge of the whole target need not pay the same call count. The circuit uses nine raw calls. [Direct replay](matched.txt) uses no intermediate measurements.

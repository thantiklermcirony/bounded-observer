[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Return.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can extra channels shorten the return?

[Guide](README.md) · [Geometric proof](Geometry.md) · [Earlier calculation](../Area-Detector/Transfer.md) · [Tests](Tests.md) · [Calculation](../../collection/Return-Law/returnlaw.py)

**No, for the stated parity-even kinetic class.** The two-field return cost from chapter 24 is exact for every finite number of fields. In fact it suffices to restore the response matrix on the one receiving direction. The other directions can finish out of calibration. A test of just the receiving gain can miss a failure of return.

This proof uses a scalar entire function of an auxiliary complex variable. The integer sequence below labels exact interpolation points. These are mathematical samples of a transformed evolution. There is no assumption of two-dimensional motion in the full system.

## 1. Statement without coordinates in space

Let $A(s)$ be an integrable real symmetric matrix on a finite interval $[0,S]$. Write

```math
 C'=A C,\quad C(0)=I,\quad C_*=C(S),\qquad
 \ell=\int_0^S\|A(s)\|_{\rm op}\,ds.
```

Let $b$ be a real unit vector. **Return on $b$** means $`C_*^T C_* b=b`$. In particular $`a=C_* b`$ has unit norm. Define $\theta=\arccos(b^T a)\in[0,\pi]$. Then
$$
 \boxed{\ell^2\ \ge\ \theta(2\pi+\theta).} \tag{1}
$$
Every angle in this interval is attainable with equality in a plane. For $n=1$ only zero angle occurs. More generally, for any specified $O\in SO(n)$ the minimum cost to reach $`C_*=O`$ is $`\sqrt{\theta_*(2\pi+\theta_*)}`$, where $`\theta_*`$ is the largest absolute principal rotation angle of $O$. This uses the operator norm. A sum of costs across channels is a different optimization problem.

In [the area model](../Area-Detector/Transfer.md), $s=\log(R/R_0)$, $M$ is the matrix of field kinetic coefficients with $M(0)=I$ in this parameter, $U$ transports the direct front, and $C=U^T$. Its equations are
$$
 -M\preceq\dot M\preceq M,\qquad
 \dot U=-M^{-1}\dot M U/2,\qquad
 U^T M U=I.
$$
The order condition is the dominant energy condition on the kinetic sector for all field gradients in the stated symmetry class. It implies $A=-U^T\dot M U/2$ is symmetric of norm at most $1/2$. Conversely any such control yields the permitted path $M=(C^TC)^{-1}$ by differentiation. The transpose of the transported response of the receiver is $`C_* b`$. Thus return on $b$ means $M_{\rm end} b=b$, a vector identity. This normalization uses the positive kinetic form at launch.

To align that response completely with a launch direction orthogonal to $b$ one needs $\theta=\pi/2$. With $T=R_{\rm end}/R_0$ the necessary and sufficient budget is
$$
 \boxed{\log T\ge\pi\sqrt5.}
$$
The maximum normalized cross response is

```math
 \sin\!\left(\min\left\{\frac{\pi}{2},
       \sqrt{\pi^2+\frac{(\log T)^2}{4}}-\pi\right\}\right).
```

This settles the gap between the lower and upper bounds in [chapter 24 §5](../Area-Detector/Transfer.md) for this class. It is a statement about a front and its calibration. It is not a bound on general communication, on trailing signals, or on theories with extra derivative interactions.

## 2. A parameter that turns growth into rotation

For complex $w$, let $F(w)$ be the endpoint for generator $wA(s)$. The time-ordered expansion of $F$ is absolutely convergent, with term of degree $j$ bounded in norm by $(|w|\ell)^j/j!$. It is therefore entire. The following bounds and symmetries retain information that term-by-term estimation loses:

```math
 \|F(w)\|\le e^{\ell|\mathrm{Re}\,w|},\qquad
 F(-w)^T F(w)=I,\qquad
 F(\bar w)=\overline{F(w)} .
```

Differentiate the squared complex norm of a trajectory. Its derivative is $2\mathrm{Re}(w)$ times a real quadratic form bounded by $`\|A\|`$ times that norm squared. The transpose product is constant by symmetry of the generator. The last identity uses real coefficients. On the imaginary axis $F$ is unitary.

Return on $b$ says exactly $F(1)b=F(-1)b=a$. Consider

```math
 g(z)=a^T\frac{F(iz)+F(-iz)}2\,b.
```

It is even and entire, real on the real axis, with $`|g(z)|\le e^{\ell|\mathrm{Im}\,z|}`$. In addition
$$
 g(0)=\cos\theta,\quad g(i)=g(-i)=1,\quad g'(i)=g'(-i)=0.
$$
For the derivative, differentiate $(F(-w)b)^T(F(w)b)=1$ at $w=1$. The two endpoint vectors coincide, giving $a^T[F'(1)-F'(-1)]b=0$. This vanishing derivative is the extra information supplied by return.

## 3. A positive series for the gap

Only $0<\ell<\pi\sqrt3$ requires proof. At zero the motion is constant. Above the range even $\theta=\pi$ satisfies (1). Put
$$
 \Omega=\sqrt{\pi^2+\ell^2},\quad
 X(z)^2=\Omega^2+\ell^2 z^2,\qquad
 H(z)=-\cos X(z),\quad
 D(z)=\frac{\sin X(z)}{X(z)},\quad
 \Psi(z)=(1+z^2)D(z).
$$
All functions used of $X$ are even, so their power series define entire functions of $z$ without a branch choice. At $z=\pm i$, $X^2=\pi^2$. The function $H$ has the same value and derivative as $g$ there. The zeros of $\Psi$ are double at these two points and simple at
$$
 z=\pm x_j,\qquad x_j=\frac{\sqrt{j^2\pi^2-\Omega^2}}{\ell},\quad j=2,3,\ldots .
$$
Here $\pi<\Omega<2\pi$. There is no zero of $D$ at $X=0$.

Integrate $(g-H)/(z\Psi)$ on squares centred at zero with half-side $(N+1/2)\pi/\ell$, taking sufficiently large $N$. On their boundaries choose the square root with $X(z)=\ell z+O(1/|z|)$, available by the series at infinity. On the vertical sides the real part is within $O(1/N)$ of an odd half multiple of $\pi$. On the horizontal sides the imaginary part has magnitude tending to infinity. Consequently $`|\sin X|\ge c\,e^{\ell|\mathrm{Im}\,z|}`$ and $`|\cos X|\le C e^{\ell|\mathrm{Im}\,z|}`$, using $|\sin(u+iv)|^2=\sin^2u+\sinh^2 v$. The integral tends to zero since the integrand is $O(|z|^{-2})$ there. The singularities at $\pm i$ are removable. At positive real nodes
$$
 H(x_j)=(-1)^{j+1},\qquad
 x_j\Psi'(x_j)=(-1)^j(1+x_j^2)\ell^2 x_j^2/(j\pi)^2 .
$$
The residues at opposite nodes are equal. The sum of absolute values converges by the inverse square decay. The residue at zero gives the identity

```math
 \boxed{
 \cos\theta+\cos\Omega=
 2\frac{-\sin\Omega}{\Omega}
 \sum_{j=2}^{\infty}
 \frac{(j\pi)^2\,[1-(-1)^{j+1}g(x_j)]}
 {(1+x_j^2)\ell^2 x_j^2}.} \tag{2}
```

Every term on the right is nonnegative, since $|g(x_j)|\le1$ and $\sin\Omega<0$. Hence $\cos\theta\ge-\cos\Omega=\cos(\Omega-\pi)$, which proves (1).

The series is more informative than the inequality. For any finite set of nodes the corresponding sum alone lower bounds the angular deficit in cosine. A single nonzero sample defect excludes exact saturation. This is a theoretical test on a known control law. Imaginary multiplication of a matter action has no assumed experimental interpretation.

## 4. Equality and the whole return map

For a desired $\theta\in[0,\pi]$ take $\Omega=\pi+\theta$, $\ell=\sqrt{\Omega^2-\pi^2}$. Use a unit parameter interval, the planar rotation $Q$, its generator $J$, and $H_0=\mathrm{diag}(1,-1)$. Let
$$
 A(s)=\ell Q(\Omega s)H_0 Q(-\Omega s).
$$
The integrated norm is $\ell$. Passing to the rotating frame gives
$$
 F(w)=Q(\Omega)\exp(w\ell H_0-\Omega J).
$$
Since $JH_0+H_0J=0$, the square of the exponent at $w=1$ is $-\pi^2 I$. Therefore $F(1)=-Q(\Omega)=Q(\theta)$. Reflection changes the sign of the rotation. A linear change to an interval of length $2\ell$ gives the area-model speed $1/2$.

Every real proper orthogonal matrix is an orthogonal direct sum in a suitable constant basis of planar rotations and identities, pairing the $-1$ eigenvalues. Run the designs for all blocks simultaneously over the same unit interval. At every instant the largest block cost is that of the largest angle. The converse follows by testing (1) on a real unit vector in the corresponding plane. The matrix result follows, including degenerate eigenvalues. An improper orthogonal matrix is unreachable since the determinant stays positive.

There is also an alternative interpretation of equality for a single returning vector. In the nontrivial open range of §3 each node must have $g(x_j)=(-1)^{j+1}$. Unitarity and equality in the real part of the unit-vector inner product force
$$
 F(i x_j)b=(-1)^{j+1}a .
$$
The same holds at the negative nodes. The vector function $[F(iz)b-H(z)a]/D(z)$ has removable singularities at all the real nodes and also at $\pm i$ by return. It is entire and bounded by $O(|z|)$ on the same squares. Cauchy estimates show it is affine. Thus any extremal vector has the full response
$$
 F(iz)b=H(z)a+(c+izd)D(z)
$$
with real $c,d$. In particular $`c=(b+\cos\Omega\,a)/D(0)`$, $a^Tc=0$, $|c|=\Omega$ and $|d|=\ell$, the last by unitarity at real $z$. The even scalar transform $g$ is forced at every complex parameter. [Geometry](Geometry.md) gives a complementary description in real time.

## 5. A finite product version

For positive definite real symmetric matrices $P_j$, suppose $P_m\cdots P_1=O$ is orthogonal. The piecewise constant symmetric generator $\log P_j$ on each successive unit interval gives

```math
 \sum_j \|\log P_j\|_{\rm op}\ge\sqrt{\theta_*(2\pi+\theta_*)}.
```

This lower bound is an infimum even for finite products with exactly the required endpoint. To see this, approximate the rotating control by equally spaced samples in the same rotating frame. There is a small strength adjustment that imposes return exactly.

For a planar block with angle $\theta$, use $m$ factors with $m>2(1+\theta/\pi)$ and put

```math
 \beta=(\pi+\theta)/m,\qquad
 d_m=\mathrm{arcosh}\!\left(\frac{\cos(\pi/m)}{\cos\beta}\right),\qquad
 P_j=Q(j\beta)\exp(d_m H_0)Q(-j\beta),\quad j=1,\ldots,m.
```

Here one needs $\beta<\pi/2$, so take $m>2(1+\theta/\pi)$. The factors are positive with determinant one. In the rotating frame the $`m`$th power is taken of $D_m=\exp(d_m H_0)Q(-\beta)$. This matrix has determinant one and trace $2\cos(\pi/m)$, hence its distinct eigenvalues are $\exp(\pm i\pi/m)$. Thus $D_m^m=-I$ and $P_m\cdots P_1=Q(\theta)$. The cost $m d_m$ tends to $\sqrt{(\pi+\theta)^2-\pi^2}$ by the expansions of cosine and hyperbolic cosine at zero. For multiple blocks use a common $m$ and note that $d_m$ increases with the target angle. The finite-product infimum is exactly (1). This argument is about the existence and cost of a chosen factorization. It does not assert that every finite factorization is optimal.

## 6. Exactly $m$ equal binary stretches

There is a sharper answer when the meter can only change by equal binary stretches. Here each factor is $\exp(d B_j)$ with the same $d\ge0$, and $B_j$ a real symmetric involution, $B_j^2=I$. Its eigenspaces and their multiplicities may change at every step. This specifies stretch factors $e^d,e^{-d}$ and puts no bound on the number of fields. The hardware condition matters. We do not assume an arbitrary positive matrix has this spectrum.

For $m\ge3$ and a receiver returning on $b$, the exact minimum per step for an angle $\theta$ is

```math
 \boxed{\displaystyle d_m(\theta)=
 \mathrm{arcosh}\,\frac{\cos(\pi/m)}{\cos((\pi+\theta)/m)}}\tag{3}
```

provided $`\pi+\theta<m\pi/2`$. At or above that last angle there is no finite solution. The planar design in §5 attains (3). In particular **four** are needed for a right angle under this specification. For one or two positive definite factors a whole orthogonal product can only be the identity, since the product of two is similar to a positive matrix. With one or two binary steps even a single returned vector cannot turn, as shown below.

**Proof.** Suppose $d>0$. Write $C(z)=\prod_{j=m}^{1} \exp(iz B_j)$, with the rightmost factor acting first. At $z=-id$ this is the desired product and at $+id$ its inverse transpose. For real $z$ every factor is unitary. With $a=C(-id)b=C(id)b$, define the real polynomial $P$ by
$$
 P(\cos z)=a^T[C(z)+C(-z)]b/2 .
$$
Each factor is $I\cos z+iB_j\sin z$. Only even powers of sine remain after symmetrization, so $P$ has degree at most $m$, parity $m$, and $|P(X)|\le1$ on $[-1,1]$. By the endpoint argument of §2, $`P(x_*)=1`$, $`P'(x_*)=0`$ at $`x_*=\cosh d>1`$ and $P(1)=\cos\theta$. For $m=1$ these conditions are impossible and for $m=2$ they force $P=1$. The zero-cost case is immediate.

For $m\ge3$ set $`c=\cos(\pi/m)/x_*`$ and $\beta=\arccos c$. Compare with $H(X)=-T_m(cX)$, where $T_m(\cos z)=\cos(mz)$. It has the same parity, endpoint value and vanishing derivative. If $m\beta\ge2\pi$ then $\theta\le m\beta-\pi$ is automatic. Otherwise,

```math
 D(X)=(P(X)-H(X))/(X^2-x_*^2)^2
```

is a polynomial of degree at most $m-4$. For $m=3$ the numerator must vanish. For $m\ge4$ interpolate $D$ at the $m-3$ points
$$
 r_j=\cos(j\pi/m)/c,\qquad 2\le j\le m-2 .
$$
They decrease strictly within $(-1,1)$ since $\beta<2\pi/m$. Here $H(r_j)=(-1)^{j+1}$, so $(-1)^jD(r_j)\ge0$. In the Lagrange formula at 1, the coefficient of $D(r_j)$ has sign $(-1)^{j-2}$. Every contribution is nonnegative. We obtain $P(1)\ge H(1)=\cos(m\beta-\pi)$ and $\theta\le m\beta-\pi$. This proves (3), including the unattainable angle when $m\beta$ could approach but never reach $m\pi/2$. Equality in the nontrivial range fixes the whole scalar polynomial, since then every interpolated difference vanishes.

The physical budget is $\log T=2md_m$ at maximum speed. These designs switch the direction of the material derivative at finitely many corners, keeping $M$ continuous. They give the same direct-front limit as smooth transport. A finite pulse sees additional transient terms if the derivatives jump. [Tests](Tests.md) explains how to bound them. The unrestricted finite-product result of §5 and the exact binary result of §6 have different hypotheses.

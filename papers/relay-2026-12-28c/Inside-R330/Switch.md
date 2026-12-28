# A single transfer test for equality of two energy laws

**R330 · Daniel John Murray · Finite mathematical model for review**

[Study guide](README.md) · [Numerical checks](compare.txt) · [Selected Lean steps](Arc.md) · [Literature and scope](Prior.md)

A switch connects two settings of the world. In the first, the internal dynamics has dimensionless Hermitian generator $A$. In the second it has $B$. R323 sought both matrices by using many preparations and measurements. Here the question is smaller. **Are the two generators the same on anything we can reach?** A single binary population, known exactly, suffices under the following conditions.

Use time in units of the original tick and energies in units of $\hbar$ per tick. On the two settings and one common finite state space take the time-independent generator

```math
 K=\begin{pmatrix}A&gI\\gI&B\end{pmatrix}.
```

Start in setting zero with internal density matrix $\rho$. Read the setting after $T>0$, with $gT=L=\pi/2$. Call the probability of still being in setting zero $\epsilon$. The identification between the spaces and the coupling strength are physical inputs. Only a simultaneous change of energy origin is immaterial. A known unitary correspondence in the off-diagonal block can be reduced to this form by changing coordinates on one side.

## Exact answer

$\epsilon=0$ if and only if the isolated evolutions agree at **all real times on the launch support**. Equivalently, $A$ and $B$ agree on the smallest $A$-invariant subspace containing that support. A full-rank launch therefore gives

```math
 \boxed{\epsilon=0\quad\Longleftrightarrow\quad A=B.}
```

There is no assumption of a prior common tick, a bound on energies, nondegenerate spectra or commutation of $A$ and $B$. A measured zero count in a finite number of trials does not establish zero probability.

### Proof by the length travelled

First take a unit launch vector $v$. Use scaled time $u=gt$ and write the two physical components as $e^{-itA}a(u)$ and $-i e^{-itB}b(u)$. Set $C(u)=e^{itB}e^{-itA}$, a unitary for each $u$. Then

```math
 a'=-C^\dagger b,\qquad b'=Ca,\qquad x=(a,b),\quad x(0)=(v,0).
```

On the real unit sphere of the complex space, using real parts of inner products, $x$ has unit speed. The length to $L$ is exactly $\pi/2$. If all population transfers then $x(L)=(0,w)$ with $w$ unit. These endpoints have spherical distance $\pi/2$. The only shortest arc is $`y(u)=(\cos u\,v,\sin u\,w)`$. Indeed the inner products of $x(u)$ with the two endpoints are at least $\cos u$ and $\sin u$ by the lengths on each side. These lower bounds already exhaust the squared norm. Thus $x=y$. The equation for $b'$ gives $C(u)v=w$ for $`u<L`$, and the initial value forces $w=v$. The two isolated trajectories coincide throughout the interval and hence everywhere by analyticity. Differentiating at zero gives $(B-A)A^k v=0$ for every $k\ge0$. Conversely these identities make the two trajectories identical, and the displayed arc solves the equations.

For a mixed launch one can apply this argument to its eigenvectors or purify and evolve the system alone. Define the common subspace

```math
 \mathcal D=\bigoplus_E \big(\ker(A-EI)\cap\ker(B-EI)\big).
```

It is the largest invariant space on which the generators agree, by diagonalizing their common restriction. An input supported there misses every discrepancy on its orthogonal complement.

## A finite error estimate

Use a pure launch as above, including a purification if needed. Set $`t_0=\|a(L)\|=\sqrt\epsilon`$, $`r=\|b(L)\|`$, and choose a unit $w$ with $b(L)=rw$ (arbitrary if $r=0$). Define $y$ as before. The endpoint projection obeys

```math
 \langle x(u),x(L)\rangle_{\mathbb R}\ge\sin u,\qquad
 \langle b(u),w\rangle_{\mathbb R}\ge r\sin u-t_0\cos u.
```

For the second inequality decompose $(0,w)$ along $x(L)$ and its orthogonal complement. The coefficients have lengths $r,t_0$, and the perpendicular component of $x(u)$ has length at most $\cos u$. Together with the starting projection this gives

```math
 J=\int_0^L\|x-y\|^2du
 \le \int_0^L 2\sin u\,(t_0\cos u+(1-r)\sin u)\,du
 = t_0+L(1-r).
```

Integrating by parts with $y''=-y$, using the unit speeds and the endpoint derivatives, yields

```math
 J'=\int_0^L\|x'-y'\|^2du=J+2\langle v,a(L)\rangle_{\mathbb R}\le J+2t_0.
```

The skew-adjoint block matrix in the equations of motion is an isometry. The squared norm by which $y$ misses those equations is exactly $`\|C(u)v-w\|^2`$. Subtract the equations of $x$, bound the squared norm of a sum by twice the sum of squares and integrate. With $`\bar C=L^{-1}\int_0^L C(u)\,du`$,

```math
 L(1-\|\bar C v\|^2)
 \le\int_0^L\|C(u)v-w\|^2du
 \le 2(J+J')\le(8+4L)\sqrt\epsilon.
```

The first inequality minimizes the mean squared deviation over constant vectors. The last uses $1-r\le t_0$. [Arc.lean](Arc.lean) checks selected inner-product identities and scalar implications. The differential equations and integral steps are written arguments.

## When the isolated ticks agree

Suppose $e^{-iA}=e^{-iB}$ and $T$ is a positive integer. Write $P_E,Q_E$ for their respective energy projections, zero for missing energies. The two generators preserve each eigenspace of the common tick. There, energy differences are integer multiples of $2\pi$. Integrating across whole periods gives $\bar C=\sum_E Q_EP_E$. For the maximally mixed launch define

```math
 \delta=1-\frac1d\sum_E\mathrm{tr}(P_EQ_E)
 =\frac1{2d}\sum_E\|P_E-Q_E\|_{\mathrm{HS}}^2 .
```

Orthogonality of the $Q_E$ gives $`1-\|\bar C v\|^2=\delta`$ on the normalized maximally entangled purification. Thus

```math
 \epsilon\ge\left(\frac{L\delta}{8+4L}\right)^2 .
```

The bound is conservative. For the R329 three-position example, one of three energies is shifted by $2\pi$. The full tick is unchanged and $\delta=1/3$. The actual probability of a missed transfer at one tick is about 0.324579. The same signal occurs with the position-zero launch because it weights the three energies equally. With two opposite integer shifts the trace difference cancels but the missed-transfer probability rises to about 0.649158. [Calculated examples](compare.txt).

Equality of settings in this test includes the relative scalar energy selected by the apparatus. If the off-diagonal element is uncalibrated or a different control acts in each setting, a transfer error has more than one explanation. In particular the apparatus changes the joint evolution throughout the waiting time. Access to isolated gates at tick boundaries cannot implement it.

[Weak coupling over several ticks](Weak.md) shows how to obtain larger quantitative signals. [An internal memory](Memory.md) removes the requirement to inspect the transfer precisely at its maximum.

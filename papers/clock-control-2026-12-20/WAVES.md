# Which sign does a wave require?

[Orders of observation and curvature](Movers.md) · [Shared rooms](ROOMS.md) · [Exact calculation](waves.py) · [Transcript](waves.txt)

There are two separate questions about a proposed gravity law. Does its local equation admit two-way waves? Does the particular grid update keep those waves under control? Here the answers differ. The originally proposed forward operator has a growing vacuum mode. A staggered alternative retains local conservation and the room comparisons and removes this particular instability.

## 1. A time direction without a chosen spatial length

**[P] Conditional result.** Begin with the ten-coefficient classification in [the clock argument](Movers.md). It assumes four axes, freely varied compact step records, symmetry, conservation, gauge invariance, regularity and 28 orders of access including four reverse orders. It gives an oriented response
$$
W^{ij}=\sum_{a,b}H_{ia,jb}P_{ab}
$$
with $P$ symmetric and $H$ the complementary curvature. No signature has been chosen in this formula. Suppose an independently identified empty region obeys $W=0$. Remove the unobservable gradient changes before counting disturbances.

Call $p$ a characteristic direction when replacing every forward difference by its component $p_i$ admits a nonzero curvature with zero response. This is an algebraic test. It can be implemented on a local shape with second differences $p_i p_j$ by using

```math
f_p(x)=\sum_i p_i^2\binom{x_i}{2}+\sum_{i<j}p_i p_j x_i x_j
```

times a constant symmetric amplitude. The same polynomial controls the leading, long-wavelength plane-wave equation. The finite-wavevector test uses the actual difference symbol and is treated below.

Write $Q=\mathrm{adj}(P)$, the cofactor matrix transposed. For nonzero $p$ the characteristic condition is exactly
$$
p^{\mathsf T}Qp=0 .
$$

**Proof.** Change the basis of this algebraic calculation so the covector is the first coordinate. This changes the alternating volume symbol by an overall nonzero factor. The six spatial entries of the amplitude are the free variables after removing the four gradients. The map from those six entries into curvature is injective, as the time-space curvatures reproduce them up to a common sign and scale. Only the restriction of $P$ to the three-dimensional kernel of $p$ survives the complementary contraction. Diagonalize this restricted symmetric form by a change of basis and call its entries $a,b,c$. Up to a common factor the diagonal block of the response is

```math
\begin{pmatrix}0&c&b\\c&0&a\\b&a&0\end{pmatrix},
```

and the off-diagonal entries are weighted by $-c,-b,-a$. The diagonal block has determinant $2abc$. For restriction ranks $3,2,1,0$ the six-variable map has ranks $6,4,3,0$. It loses rank exactly when the restriction is singular. Its determinant as a restricted three-form is the complementary minor of $P$, proportional to $p^{\mathsf T}Qp$ by the cofactor formula. These changes of basis refer to the symbol at one point. They require no lattice rotation symmetry.

**The sign test.** Require a regular time direction $Q_{00}\ne0$. For every nonzero real spatial covector $k$, require two distinct real roots in $\omega$ at $p=(\omega,k)$. Completing the square gives
$$
\left(\omega+Q_{0s}k/Q_{00}\right)^2
=-k^{\mathsf T}\left(Q_{ss}-Q_{s0}Q_{0s}/Q_{00}\right)k/Q_{00},
$$
where $s$ denotes the spatial block. The right-hand form must be positive definite. Thus $Q$ has one sign opposite the other three, and is invertible. Since $P$ is proportional to $Q^{-1}$, it has the same one-versus-three split up to overall sign. Conversely this condition on the spatial form gives the required roots. At a nonzero real null covector the restriction has rank two, leaving two independent nongauge amplitudes. No Euclidean length was needed to ask whether two real roots exist.

**What is paid for.** This recovers the signature given a particular wave requirement. A bounded observer need not see such waves. The orientation, dimension, admissible changes, free propagation and meaning of zero source are still inputs. A definite form passes the earlier algebra but cannot give this pair of real roots.

## 2. Nine readings that would fix the axes

Choose operational units in which the following directions are *proposed* to be characteristic. Test the six covectors $(1,\pm e_i)$ and the three $(5,3e_i+4e_j)$ for $`1\le i<j\le3`$. Here the $e_i$ are spatial coordinate labels. Each test asks for a nonzero curvature with vanishing source.

The first six force $Q_{0i}=0$ and $Q_{ii}=-Q_{00}$. Each of the last three then measures $24Q_{ij}$ in the quadratic form. Consequently a regular time direction and nine successes force $Q$ proportional to $\mathrm{diag}(1,-1,-1,-1)$, hence $P$ proportional to $D=\mathrm{diag}(-1,1,1,1)$. The nine scalar tests are independent. The [rank check](waves.txt) verifies that deleting any one reduces the rank to eight. Independent calibration of strength is still required. An additional direction such as $(3,1,2,2)$ is a held-out prediction of the fitted cone.

The numbers $3,4,5$ encode a target empirical relationship. Selecting them because the desired metric already has those nulls is a consistency example only. In an actual inference, measure the directions first, solve the homogeneous linear system for $Q$, check the signature and withhold additional directions. Finite bandwidth, noise, clock synchronization and the distinction between a genuine free wave and an externally driven source must be controlled. No such physical data have been fitted here.

## 3. A failure of the original update

**[F] Unrestricted stable forward evolution.** For the original forward geometry with $P=D$ a Fourier factor $z^x$ has difference symbol $p_i=z_i-1$. Take
$$
h_{22}=-h_{33}=3^{x_0}(-1)^{x_1},\qquad h_{ij}=0\text{ otherwise}.
$$
The symbol is $(2,-2,0,0)$. The field is transverse, trace-free and null. All sixteen entries of the Einstein table vanish. Yet $K_{02,02}=-4\cdot 3^{x_0}(-1)^{x_1}$. This is observable curvature, so a gauge choice cannot remove the growth. At the spatial origin the checker gives $-4$ and $-26244$ at ticks zero and eight. Arbitrarily small initial amplitude postpones breakdown of the linear regime without stabilizing the update.

Even changing the coefficients cannot give unrestricted two-sided unit-modulus propagation with strict real roots for this stencil. In a spatial direction $k$ made of zeros and ones, put $z_i=z$ on active axes and one elsewhere, with $|z|=1$. For each real characteristic root $a$ at $(a,k)$ the time multiplier is $1+a(z-1)$. Unit modulus for all such phases requires $a=0$ or $1$. Distinct roots would give the sum one for each axis. But the sum of roots $-2Q_{0s}k/Q_{00}$ is linear in $k$, so two axes together give two. This contradicts the requirement. The argument concerns free evolution for all spatial phases in both time directions. Local conservation identities and the finite open-box calculations remain valid.

## 4. A staggered alternative

**[P] Model calculation.** Place spatial steps one unit apart and time ticks half a unit apart in units with characteristic speed one. Use the commuting centred differences
$$
d_i=\alpha_i(E_i^{1/2}-E_i^{-1/2}),\qquad \alpha=(2,1,1,1).
$$
Spacing is a design choice. Use the same loop and complementary contraction with $d$ replacing the forward differences and $P=D$. Give each component $h_{ij}$ and each output $W^{ij}$ its own set of sample positions $x-(e_i+e_j)/2$ for integer $x$. A diagonal component lives on the integer sites. Applying $d_i$ changes the parity of coordinate $i$ on the doubled lattice. The four loop terms therefore use compatible positions. The diagonal choice of $P$ makes the contraction land on the indicated output positions. This uses one sample per component per cell.

Gauge invariance and divergence cancellation follow from commuting differences. In particular put
$$
Y_{ij}(x)=\alpha_i\alpha_j W^{ij}\big(x-(e_i+e_j)/2\big).
$$
Then $Y$ is symmetric and $\sum_i\Delta_iY_{ij}=0$ exactly, by evaluating the centred divergence at $x-e_j/2$ and multiplying by $\alpha_j$. This is the forward row convention needed by [the shared rooms](ROOMS.md). Different components in a table now sit at different physical offsets. A physical instrument would have to justify this registration.

The checker constructs ten elementary symmetric step impulses and four gauge inputs using the loop definition in doubled coordinates. It checks full integer divergence and symmetry, then makes every directed calibration at each of the ten tested room shapes. All 320 pulses carry four units after common integer scaling and reverse under the same charged apparatus. Thus the room comparison still has its calibration inputs. The [subsequent classification](ORDER.md) uses different orders for this stencil. It derives four coefficients and the sharp stability condition under those assumptions.

**Vacuum control.** In vacuum the trace equation gives zero Ricci curvature. Expanding Ricci gives $\Box h_{ij}=d_i v_j+d_j v_i-d_i d_j t$, with $v_j=\sum_a D_{aa}d_a h_{aj}$, $t=\sum_a D_{aa}h_{aa}$ and $\Box=\sum_a D_{aa}d_a^2$. The right side is a symmetrized gradient. Taking the loop therefore gives $\Box K=0$. For a spatial Fourier mode define $\ell=4\sum_{i=1}^3\sin^2(k_i/2)$. The curvature amplitude obeys
$$
u_{n+1}=(2-\ell/4)u_n-u_{n-1},
\qquad \sin^2(\omega/2)=\tfrac14\sum_i\sin^2(k_i/2).
$$
Here $\omega$ is phase per tick. For $0<\ell\le12$ the roots are distinct and on the unit circle, and for real amplitudes
$$
4(u_n-u_{n-1})^2+\ell u_nu_{n-1}
$$
is a positive definite invariant by substitution. For complex amplitudes apply it separately to real and imaginary parts. At zero spatial frequency the scalar recurrence permits an affine mode. For homogeneous vacuum steps the spatial second time differences vanish by the Ricci equations, so the actual homogeneous loop vanishes. The estimate concerns linear free curvature modes. It supplies no bound on arbitrary gauge coordinates, nonlinear evolution or forced resonances.

## 5. A source can vanish while its wave travels on

Let $U$ be any symmetric forward-conserved source with finite past, for instance a compact preparation. Define $T_{ij}$ at the shifted positions by $D_{ii}D_{jj}U_{ij}/(\alpha_i\alpha_j)$. It satisfies signed centred conservation. Solve $\Box\bar h=-T$ by the scalar recurrence on each component, setting all fields to zero sufficiently early. The divergence of $\bar h$ solves the homogeneous equation with zero past, hence vanishes. In four dimensions trace reversal is its own inverse. Taking
$$
h=\bar h-\tfrac12 D\sum_a D_{aa}\bar h_{aa}
$$
in the loop gives $G(h)=-\Box\bar h=T$. The registered output is exactly $Y=U$. The forward geometric operator and the staggered one need not have the same finite-support inverse. Here the solution is allowed a tail.

The [integer replay](waves.py) uses the packet that defeated the compact forward reconstruction in [the original test](FACES.md). After clearing denominators the full table matches at every spatial site through tick four, including the zero exterior, and the steps still have a nonzero tail at tick five. This demonstrates a solution to a specified source equation. The independent reason why matter supplies that source is precisely what the room or clock premises must establish.

The use of staggered grids and commuting differences in gravity has precedents. See [Meier on constrained transport](https://arxiv.org/abs/astro-ph/0312052) and [Di Bartolo, Gambini and Pullin on preserving constraints](https://arxiv.org/abs/gr-qc/0404052). The particular registration, tests and limits above are stated for this calculation. No claim that the repair is unique, fundamental or experimentally selected follows.

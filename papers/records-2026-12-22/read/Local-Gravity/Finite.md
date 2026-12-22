[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much noise must a calibrated local record carry?

[Guide](README.md) · [Local preparations](Locality.md) · [Calibration](Calibration.md) · [Candidate clock record](Record.md)

For the vacuum complement pair of [Locality, section 4](Locality.md), put $\nu=\eta/x^2>0$. Exclude the idle oscillator, including indirect information about its occupation. Use a single common local quantum measurement with real output $R$ calibrated by
$$
 \mathbb E_0R=0,\qquad \mathbb E_1R=1 .
$$
The subscripts refer to signal occupations zero and one. Require integrable outputs at both inputs and finite second moment at zero. The answer depends on which algebra is available.

| Information available | Minimum or limiting vacuum second moment |
|---|---|
| Position smear alone | $(1+\nu)^2/2$ |
| Enlarged quantum oscillator in section 1 | $1/2+\nu$, attained by a number measurement |
| Local algebra with fixed regular remaining complement | Strictly above $1/2+\nu$, with a positive gap given below |
| Local algebra allowing the remaining complement to be prepared for the test | Infimum $1/2+\nu$, approached by finite squeezing |

Thus a quantum measurement can recover the $\nu^2/2$ penalty of the position-only estimator in the limit of suitable preparations. The linear penalty $\nu$ remains for this choice of vacuum pair. These are single-trial bounds under a common measurement law. They do not establish a gravitational readout mechanism.

## 1. Reduce the local experiment to a noisy quantum oscillator

Use the initial canonical decomposition in [Locality](Locality.md). The selected pair is $Q,P$. The second pair $Q',P'$ is in an independent vacuum with variances $1/2$. Its profiles come from $k=j-b$ and $\ell$, where $j$ is a smooth central test of integral one, $b$ is the remote test, and $\ell=1$ on the accessible radius-20 ball with smooth cutoff before radius $20.5$. Use unit commutator scale for the normalized fields, dividing physical fields by $\sqrt\eta$. For tests $u,v$ in the ball their signal position and momentum are

```math
 \begin{aligned}
 \mathsf q(u)&=\alpha(Q'+Q/\sqrt\nu)+q_c(u-\alpha j),
 &\alpha&=\int u,\\
 \mathsf p(v)&=\beta P'+p_c(v-\beta\ell),
 &\beta&=\int jv .
 \end{aligned}
```

The subscript $c$ denotes the symplectic complement of **both** pairs. The selected momentum is absent because its normal data lie outside the ball. All other available input degrees of freedom are common to both preparations and independent of these pairs.

Replace $Q'+Q/\sqrt\nu,P'$ by a single canonical pair $X,Y$ with $[X,Y]=i$. This is an exact representation of the accessible statistics. Indeed, on the two oscillator factors the shear implemented by $\exp(-iQP'/\sqrt\nu)$ conjugates $Q'$ in the Heisenberg picture to $Q'+Q/\sqrt\nu$ and leaves $P'$ fixed. After the shear one can trace out the selected factor. This proves the reduction for the generated von Neumann algebra and all its positive operator valued measurements, including limits of bounded effects. The complementary factor remains in a fixed state. With its cyclic vector denoted by $\Omega$, the resulting input is

```math
 \rho_n\otimes|\Omega\rangle\langle\Omega|,\qquad
 \rho_n=\int p_n(q)\,e^{-iqY/\sqrt\nu}|0\rangle\langle0|e^{iqY/\sqrt\nu}\,dq,
 \quad p_0(q)=e^{-q^2}/\sqrt\pi,\quad p_1(q)=2q^2p_0(q).
```

Granting the whole $X,Y$ algebra can only enlarge the class of measurements. Section 3 explains why this enlargement matters even with access to arbitrary local smears.

## 2. Solve the enlarged problem exactly

The following calculation also covers an independent Gaussian momentum noise added later. Write $V=(1+1/\nu)/2$ and let $W\ge1/2$ be the momentum variance. Initially $W=1/2$. Denote the centred Gaussian density operator with these diagonal variances by $\rho=\rho_0$. In the position kernel, set $m=(z+z')/2$ and $r=z-z'$. Gaussian integration gives

```math
 K(z,z')=\frac{1}{\sqrt{2\pi V}}\exp[-m^2/(2V)-Wr^2/2],
 \qquad \rho_1-\rho_0=\frac1\nu\,\partial_V\rho .
```

The last identity is exact. The derivative of a centred Gaussian density in its variance at variance $1/2$ is $(2q^2-1)p_0(q)$. Increasing that mixing variance by $h$ increases $V$ by $h/\nu$. Differentiation under the mixture integral is justified in trace norm by a Gaussian times a polynomial majorant.

Define

```math
 R_*=\nu\left[X^2-V+\frac{Y^2-W}{4W^2}\right],\qquad
 D_W=\nu^2\left(2V^2-\frac{1}{8W^2}\right).
```

Then

```math
 \frac{R_*\rho+\rho R_*}{2}=D_W(\rho_1-\rho_0).
 \tag{1}
```

Indeed symmetric multiplication by $X^2$ gives $(m^2+r^2/4)K$. Symmetric multiplication by $Y^2$ gives $-(\partial_m^2/4+\partial_r^2)K$. The $r^2$ terms cancel in (1), leaving $\nu(1-1/(16V^2W^2))(m^2-V)K$. Equivalently $`R_*/D_W`$ is the symmetric logarithmic derivative for the difference of these two states.

The quadratic $`R_*`$ is a scaled and shifted harmonic oscillator, essentially self-adjoint on Schwartz functions. All polynomial moments used here are finite by the Gaussian kernel and its derivative. In particular $`\mathrm{Tr}\,\rho R_*=0`$, and $`\mathrm{Tr}(\rho_1-\rho_0)R_*=1`$ since the position variance increases by $1/\nu$. Pairing (1) with $`R_*`$ gives $`\mathrm{Tr}\,\rho R_*^2=D_W`$. These identities may equivalently be evaluated by applying the differential operators to the rapidly decreasing kernels and integrating the diagonal.

### Why a general measurement cannot do better

Let $M$ be the common measurement on the oscillator and complement, with outcome $y$. For the clipped output $y_L=\max(-L,\min(L,y))$ write $`A_L=\int y_L\,dM`$ and $`C_L=\int y_L^2\,dM`$. These are bounded and $A_L^2\le C_L$ by the positive measurement dilation, or Cauchy–Schwarz in the dilation space. In expectations below $`R_*`$ acts trivially on the complement. Equation (1) implies

```math
 \mathbb E_0[(A_L-R_*)^2]\le
 \mathbb E_0[y_L^2]+D_W-2D_W(\mathbb E_1 y_L-\mathbb E_0 y_L).
 \tag{2}
```

The left side means the squared norm of the difference acting on the input, averaged over a spectral decomposition of $\rho$. No invariant domain for $A_L$ is required. The trace products with $`R_*`$ are finite by its finite second moment. Calibration and dominated convergence give
$$
 \boxed{\mathbb E_0R^2\ge D_W.}
$$
The spectral measurement of $`R_*`$ attains equality on the oscillator. At $W=1/2$ this is particularly simple,

```math
 R_*=2\nu N-\tfrac12,\qquad
 N=(X^2+Y^2-1)/2,\qquad D_{1/2}=\tfrac12+\nu .
```

The position-only law instead has density difference divided by the vacuum density equal to $(X^2-V)/(2\nu V^2)$. Cauchy–Schwarz gives its optimum at $\nu(X^2-V)$ with second moment $2\nu^2V^2=(1+\nu)^2/2$. Both comparisons use the same finite $\nu$. The position in [Calibration, section 3](Calibration.md) is $\sqrt\nu X$ in the present units.

### The optimum determines a discrete law

The enlarged optimum fixes the measurement after slicing by the common complement. To see this, dilate that sliced oscillator measurement to a self-adjoint operator $T$ with isometry $J$. In (2) the right side is exactly

```math
 \sum_i\lambda_i\|y_L(T)Jh_i-JR_*h_i\|^2
```

for the positive eigenvalues and Hermite eigenvectors of $\rho$ given below. At equality it tends to zero. Therefore $Jh_i$ lies in the domain of $T$ by monotone convergence of its clipped second moments and $`TJh_i=JR_*h_i`$. The finite Hermite span is a core for the quadratic oscillator, since the quadratic maps levels at most two steps and grows at most linearly with the level, making each finite vector analytic. Closedness extends the intertwining to the full domain of $`R_*`$. Applying both resolvents at nonreal arguments shows the compressed spectral measure is that of $`R_*`$.

For $W=1/2$, conditional on the original position $q$, the shifted oscillator is coherent with real amplitude $q/\sqrt{2\nu}$. Its number probabilities are Poisson with mean $q^2/(2\nu)$ by expansion in the number basis. The optimal output therefore has conditional mean $q^2-1/2$ and conditional variance $2\nu q^2$. In particular it is calibrated for **every** number input. Its variance at input $n$ is

```math
 \mathrm{Var}_n R_*=\frac{n^2+n+1}{2}+(2n+1)\nu ,
```

using $\langle Q^2\rangle_n=n+1/2$ and $\langle Q^4\rangle_n=3(2n^2+2n+1)/4$. This calculation minimizes the vacuum variance. It does not assert separate optimality at each excited input.

## 3. A strict local gap at each fixed regular complement

Return to $W=1/2$. Measuring $Y=P'$ directly would require the test $\ell$ extending beyond the ball. The following argument rules out even a sequence of alternative local measurements approaching the enlarged optimum for one fixed complement.

Choose a real smooth test $a$ just outside radius 20 with $(a,\ell)=1$, possible by smoothness at the edge. In the reduced representation put
$$
 Z=X+Z_c,\qquad Z_c=q_c\big(a-(a,f)b-k\big).
$$
The test in $Z_c$ is orthogonal to $f$ and $\ell$, so this is a complementary position. For local $v$ its pairing with $v-\beta\ell$ is $-\beta$. This cancels $[X,\beta Y]=i\beta$ in the commutator with $\mathsf p(v)$. All the local positions commute with $Z$ as well. Hence $U_t=e^{itZ}$ commutes with every local effect, including $A_L$. This is an algebraic witness of the missing momentum information. It need not be implemented by the observer.

The oscillator state $\rho$ has full rank. In a Hermite basis $h_n$ of width $s=(V/W)^{1/4}$ its eigenvalues are
$$
 \lambda_n=(1-z)z^n,\qquad
 z=\frac{2\sqrt{VW}-1}{2\sqrt{VW}+1}\in(0,1).
$$
This follows by matching the Gaussian kernel to the Hermite generating sum (Mehler formula), with $h_0(x)\propto e^{-x^2/(2s^2)}$ and $`h_1(x)=\sqrt2\,x h_0(x)/s`$. Write $e_i=h_i\otimes\Omega$ and $\phi_c(t)=\langle\Omega,e^{itZ_c}\Omega\rangle$. Taking the $e_0,e_1$ matrix element of the commutator and using $[A_L,U_t]=0$ gives

```math
 |\phi_c(t)\langle h_0,[R_*,e^{itX}]h_1\rangle|
 \le\|(A_L-R_*)e_0\|+\|(A_L-R_*)e_1\|.
```

The squared right side is at most $`(\lambda_0^{-1}+\lambda_1^{-1})\mathbb E_0[(A_L-R_*)^2]`$. The oscillator matrix element equals $`-i\sqrt2\,\nu t\,e^{-s^2t^2/4}/s`$, by $[Y^2,e^{itX}]=e^{itX}(2tY+t^2)$ and the first two Hermite functions. Sending $L$ to infinity in (2) gives, for every real $t$,
$$
 \boxed{\mathbb E_0R^2\ \ge\
 \tfrac12+\nu+
 \frac{2\nu^2 t^2e^{-s^2t^2/2}|\phi_c(t)|^2}
 {s^2(\lambda_0^{-1}+\lambda_1^{-1})}.}
$$
Regularity makes $\phi_c$ continuous at zero with $\phi_c(0)=1$. A sufficiently small nonzero $t$ gives a strictly positive gap. For Gaussian $Z_c$ of variance $m_c$, take $t^2=1/(m_c+s^2/2)$ to maximize this displayed addition. This is a lower bound on the gap. The exact optimum for an arbitrary fixed remaining complement may depend on more of its correlations.

## 4. Approach the bound with a local canonical pair

The gap cannot be uniform over all choices of remaining complement. Keep the vacuum pair $Q',P'$ fixed. Choose a central smooth test $w=1$ on the support of $j$, vanishing outside a slightly larger central ball. Choose a smooth unit-integral test $j_1$ in the accessible plateau disjoint from the support of $w$. Then
$$
 P''=p_c(w-\ell),\qquad Q''=q_c(j-j_1)
$$
are a canonical pair in the remaining complement. Indeed $(b,w-\ell)=(k,w-\ell)=0$, the position test pairs to zero with $f,\ell$, and the mutual pairing is one. Put this third pair independently in a centred squeezed Gaussian with momentum variance $\delta>0$ and position variance $1/(4\delta)$. Each finite choice preserves the Hadamard property by the [smooth symplectic projection argument](Fluctuations.md). Use the same complement for both occupations and the reference.

The actual central tests $\mathsf q(j),\mathsf p(w)$ are now represented by $X,Y+P''$. They form a canonical pair. Their Weyl characteristic function is that of the enlarged oscillator multiplied by the classical independent Gaussian momentum factor $e^{-\delta t_Y^2/2}$. Thus section 2 applies **exactly** to this local pair with $W=1/2+\delta$. The quadratic spectral measurement belongs to its local von Neumann algebra by regularity of the finite canonical representation. It attains
$$
 D_{1/2+\delta}
 =\tfrac12+\nu+\frac{\nu^2}{2}\left[1-(1+2\delta)^{-2}\right].
$$
For example, $\nu=1$ gives position-only second moment $2$, enlarged optimum $1.5$, and local second moment $1.5+21/242<1.587$ at $\delta=1/20$. The local pair recovers the enlarged bound in the limit $\delta\downarrow0$. This changes the remaining complement and sends its conjugate variance to infinity. It supplies no bounded preparation cost. At fixed finite $\delta$ the strict gap in section 3 remains.

The table concerns the specified mode split, its independent vacuum pair, and the ordinary local measurement assumption of [Locality](Locality.md). Allowing the second pair itself to be squeezed changes the noise parameter. Access to the idle oscillator, a correlated preparation label, or a separate state-dependent classical output also changes the experiment. The optimized measurements are input-algebra possibilities. No claim is made that the particular spacetime observable in [Record](Record.md) implements them.

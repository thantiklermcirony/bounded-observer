# The cost of calibrating several clocks selects an interaction

**Daniel John Murray · Bounded Observer · R392 · 29 December 2026 · Main mathematical draft**

[Calculation](network.py) · [Results](network.txt) · [One response](Selection.md) · [How calibration can arise](History.md)

Suppose two instruments have separately measured local rates. The rates do not tell us whether the systems interact. Give each system its own two-level rotation and those rates are possible. Couple them in many different ways and the same initial rates remain possible.

Now impose one more condition. **Minimize the initial free energy above thermal equilibrium needed to sustain those rates using the same calibration.** Both the measurement algebra and a specific interaction follow. In the two-clock case the answer is

$$
H=-g_1 Y_1-g_2 Y_2+JY_1Y_2,\qquad
\boxed{\tanh(\beta J)=\tanh(\beta g_1)\tanh(\beta g_2)} .
$$

A scalar energy and a decoupled spectator are suppressed here. The temperature reference and both signed rates are inputs. There is no adjustable coupling left. The general answer is a logarithm of a positive sum. It works at every finite size, but imposes severe physical costs as the number of clocks grows.

**This is a conditional selection theorem.** There is no premise in the comparison law that says nature minimizes this initial investment. Actual operation, long-run reset, bandwidth and the ability to read a clock at a finite delay are different criteria. This distinction makes a physical test possible.

## 1. What is specified

Take an unknown finite quantum carrier with total free Hamiltonian $H$ in units with $\hbar=1$. Fix an inverse temperature $\beta>0$ in the same energy units. There are $n$ pairs of binary questions $X_i,Z_i$. Start with the following conditions.

* A faithful state $\rho$ is restored on average by each unread question. Answers are immediately repeatable. The conditioned states for a question $P$ are then $\rho(I\pm P)/2$ and $P$ is a Hermitian involution commuting with $\rho$. Indeed the two branches have orthogonal supports since a repeat is certain, and their sum fills the space. The effects must be those support projections.
* Questions in distinct pairs commute. This can be checked by zero outer disagreement in the three-question trials of [R391](../Draft-R391/Rigidity.md) under the preceding condition. There is **no** assumed relation between the two questions of a pair. We have not assigned tensor factors, a spectrum or any spatial arrangement.
* Write $K_{PQ}(t)$ for the mean product of the two answers with a free wait in between. Fix a nonzero signed initial half-rate for each pair,

$$
g_i=\tfrac12 A_i'(0),\qquad
A_i(t)=\tfrac12[K_{X_i Z_i}(t)-K_{Z_i X_i}(t)].
$$

No stationarity of $\rho$ under the free waits is required for this theorem. The single measurement followed by a wait has $K_{PQ}(t)=\mathrm{Tr}(\rho P e^{itH}Qe^{-itH})$. Hence with $Y_i=\mathrm i[X_i,Z_i]/2$,

```math
g_i=-\mathrm{Tr}\,\rho Y_i H .
```

This follows by cyclicity and commutation with the two signs. $Y_i$ is a Hermitian contraction. It commutes with all $Y_j$, commutes with $\rho$, and changes sign under conjugation by $X_i$ or $Z_i$.

The question is to minimize
$C=D(\rho\Vert\tau)$,
$`\tau=e^{-\beta H}/\mathrm{Tr}\,e^{-\beta H}`$,
over **all** such finite realizations. Natural logarithms make $C$ the dimensionless excess free energy $\beta(F_\beta(\rho)-F_\beta(\tau))$, where $F_\beta(\rho)=\mathrm{Tr}(\rho H)-S(\rho)/\beta$. It prices the state relative to the thermal state of its own Hamiltonian. It does not price the fabrication of that Hamiltonian. Measurements are part of the data and the optimization. Auxiliary resources for repeating them are a [separate bill](Price.md).

## 2. The answer at every finite size

Use the uniform average $\mathbb E$ over independent mathematical signs $y_i=\pm1$. For a real vector $\lambda$ put $m_y=1+\sum_i\lambda_i y_i$. There is exactly one solution of

```math
\sum_i|\lambda_i|<1,\qquad
\mathbb E\, y_i\log m_y=\beta g_i\quad(1\le i\le n).
```

The minimum and all minimizing carriers, up to unitary identification, are

$$
\boxed{\displaystyle
 C_{\min}=-\mathbb E\log m_y,\qquad
 H=-\frac1\beta\log\left(I+\sum_i\lambda_i\sigma_{y,i}\right)\otimes I_E
 + I\otimes B.}
$$

Each labelled pair acts as the standard Pauli $X,Z$ on its own two-level factor. The state is
$`\rho=2^{-n}I\otimes e^{-\beta B}/\mathrm{Tr}\,e^{-\beta B}`$.
The spectator Hamiltonian $B$ is arbitrary. The visible part is stationary and its measured third axes are conserved. Hidden state updates within the permitted instruments need not be unique.

**Existence and uniqueness.** On the closed unit ball of the sum of absolute values minimize
$`\mathbb E\,m_y\log m_y-\beta\lambda\cdot g`$
with $0\log0=0$. The objective is strictly convex since distinct vectors give distinct arrays and $x\log x$ is strictly convex. On the boundary at least one $m_y$ vanishes. Moving a small distance towards zero increases these zero entries and has one-sided derivative $-\infty$, while the positive entries and linear term have finite directional derivatives. The minimum lies inside. The derivative equations give precisely the displayed system. Conditioning on every sign except $i$ shows that $\lambda_i$ and $g_i$ have the same sign. In particular every coefficient is active. The independent mathematical signs enter as a consequence of the symmetry used below. There is no random independent preparation assumption about the actual sites.

## 3. An exact identity for the cost above the minimum

Use the solution $\lambda$ just found. In any candidate realization put
$M=I+\sum_i\lambda_iY_i$,
$\omega=\rho M$,
$f(u)=u\log u$ and
$m_{\max}=1+\sum_i|\lambda_i|$.
All eigenvalues of $M$ are strictly positive. The sign-changing conjugations give
$`\mathrm{Tr}\,\rho Y_i=\mathrm{Tr}\,\rho Y_i\log\rho=0`$.
Thus $\omega$ is a density matrix. No commutation of $M$ with $H$ is needed.

**Exact deficit.**

```math
\boxed{\displaystyle C-C_{\min}=
 D(\omega\Vert\tau)+\mathbb E f(m_y)-\mathrm{Tr}\,\rho f(M).} \tag{1}
```

Insert $\log\omega=\log\rho+\log M$ and the formula for $\log\tau$. The energy term changes by $-\beta\sum_i\lambda_i g_i$. Hence
$`D(\omega\Vert\tau)=C+\mathrm{Tr}\,\rho f(M)-\beta\lambda\cdot g`$.
By the rate equations,
$\mathbb E f(m_y)=\mathbb E\log m_y+\beta\lambda\cdot g$.
These two equalities prove (1).

The second difference in (1) is also nonnegative. Resolve the commuting $Y_i$ jointly in the state $\rho$, with eigenvalues $c_i\in[-1,1]$. Given $c$, draw independent signs with conditional means $c_i$. Their unconditional law is exactly uniform, since

```math
\Pr(y)=2^{-n}\mathrm{Tr}\,\rho\prod_i(I+y_iY_i)=2^{-n}.
```

Every nonempty product in the expansion changes sign under one conjugation that preserves $\rho$. The conditional mean of $m_y$ is the corresponding eigenvalue of $M$. Jensen gives the claim. More precisely $f''(u)=1/u\ge1/m_{\max}$ on the relevant interval. Conditional variance and the binary identity $`I-Y_i^2=\{X_i,Z_i\}^2/4`$ therefore give

```math
\boxed{\displaystyle C-C_{\min}\ge D(\omega\Vert\tau)
 +\frac1{8m_{\max}}\sum_i\lambda_i^2
 \mathrm{Tr}\,\rho\,\{X_i,Z_i\}^2.} \tag{2}
```

The bound separates two reasons to pay more. The initial questions may fail to be perpendicular in the Pauli sense. Even with ideal axes the thermal state can differ from the specific tilt of the calibration state. By Pinsker, $`\|\omega-\tau\|_1\le\sqrt{2(C-C_{\min})}`$. These estimates weight the support actually occupied. A tiny coefficient or a low-weight part of the apparatus can be poorly constrained.

**Equality.** Faithfulness and the nonzero coefficients force $`\{X_i,Z_i\}=0`$ for each pair. The $X_i$ sign exchanges the two $Z_i$ eigenspaces unitarily. Use it to identify them, then use cross-pair commutation to repeat on the residual space. This gives the stated tensor product with $\rho=I/2^n\otimes\eta$. Relative entropy vanishes precisely at $\tau=\rho M$. Taking the matrix logarithm of this equality yields the displayed Hamiltonian, with $B=-\beta^{-1}\log\eta$ up to a scalar. In particular $[H,\rho]=0$ follows. Conversely these operators meet every requirement with ordinary projective updates and have exactly the prescribed rates and cost.

Zero target rates can be deleted from this argument. Their dual coefficients vanish. The proof would not certify a Pauli factor for them. If all targets are zero the minimum is zero. For one nonzero rate the solution reduces to $\lambda=\tanh(\beta g)$, $H=-gY$ up to a scalar and spectator, and $C_{\min}=\log\cosh(\beta g)$, consistent with the small-delay limit of [Selection](Selection.md).

## 4. What the coupling predicts

With two active pairs expand the logarithm in the four commuting words. The coefficients of $Y_1,Y_2$ are fixed by the rates. Write the remaining one as $J$. The thermal weights are proportional to $\exp[\beta(g_1y_1+g_2y_2-Jy_1y_2)]$. The coefficient of $y_1y_2$ in these **weights** must vanish, since $m_y$ is affine. Factoring into hyperbolic functions gives exactly the displayed relation for $J$ in the introduction. Thus $J$ has the sign of $g_1g_2$ and $0<|J|<\min(|g_1|,|g_2|)$. The saving against two uncoupled optimal qubits is exactly $\log\cosh(\beta J)$ in dimensionless free energy. Indeed the partition function for the traceless visible Hamiltonian is $4\cosh(\beta g_1)\cosh(\beta g_2)/\cosh(\beta J)$.

Averaging over the second conserved sign gives
$$
 A_i(t)=\sin(2g_it)\cos(2Jt),\qquad
 K_{Z_i Z_i}(t)=\cos(2g_it)\cos(2Jt).
$$

A single observer can see the extra factor even with no access to the other site. For positive rates

```math
 J=\tfrac12\int_{|g_1-g_2|}^{g_1+g_2}\tanh(\beta x)\,dx.
```

It increases strictly with $\beta$. Thus a measured splitting would determine a temperature **if** the minimum rule were accepted. Testing that rule requires an independent calibration of the temperature, or additional rates and consistency checks. A [four-schedule test](Compare.md) can separate this signal from random local fields that imitate the local two-reading response. An uncoupled model with $J=0$ has the identical initial slopes and fails these later predictions.

For any number of clocks the local response is the average of the corresponding rotation over all other signs, with the rate
$$
G_i(y_{-i})=\beta^{-1}\mathrm{arctanh}
\left(\frac{\lambda_i}{1+\sum_{j\ne i}\lambda_j y_j}\right).
$$
Its mean is $g_i$. The Taylor series of the logarithm converges absolutely since $\sum|\lambda_i|<1$. In the coefficient of a nonempty product on a subset $S$, every surviving term uses odd powers on $S$ and even powers elsewhere. They all have the same sign $`(-1)^{|S|}\mathrm{sign}\,\prod_{i\in S}\lambda_i`$, and at least one term survives. **Every subset interacts**, including beyond pairs. This is a warning for locality. It is not a derivation of forces decaying with distance.

## 5. A real limit of this objective

The minimum allows arbitrary spectral width. At fixed identical nonzero rates and fixed temperature the largest required energy difference grows exponentially in the number of clocks. The unchanged initial slope can coexist with vanishing response at every fixed delay. [Large-system analysis](Scale.md) explains the mechanism. [A bounded spectral range](Range.md) solves the constrained problem. A viable dynamics for real observers has to earn observable responses at finite times and account for the resources required to maintain them.

[The synthetic checks](network.txt) test the cost identity away from optimality, the appearance of higher-order terms and the predicted two-clock response. These are consequences of a proposed physical premise. No priority, physical observation or complete derivation of natural dynamics is claimed.

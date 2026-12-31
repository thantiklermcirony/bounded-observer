# What can two quiet detectors force?

**Daniel John Murray · The Bounded Observer · R471 · 31 December 2026 · Local mathematical study for review**

[Reader's guide](README.md) · [Stability and size](Size.md) · [Circuit replay](ports.py) · [Preceding classification](../Draft-R470/Records.md)

## Result

Consider a reciprocal device with a finite number of coherent routes. Its controls have names and phase settings. Nothing specifies the angles between the operators acting on the input. We ask when two probability costs can both be zero.

* The first cost checks whether the apparatus preserves a distinction between two ways to perturb it.
* The second cost checks whether it leaves information in the register that selected one of the elementary commands when the signal returns.

The first zero alone forces a decomposition into sectors. Each sector has a particular count of active controls and a sum-of-squares response. Together with the first, the second zero forces all sectors to use **all** declared controls. The two zeros together are equivalent to the full Clifford form below. This is also the optimizer of a finite decision problem. Neither a scalar baseline nor a nominated input dimension is required.

This replaces a list of calibration equalities in R470 by a task with a precise optimum. The architecture and the choice of task remain physical assumptions. A bounded system has no demonstrated obligation to optimize this task.

## Apparatus

Let $n\ge2$ be the number of available controls, $d\ge1$ the input dimension, $\tau=\mathrm{Tr}/d$, and $`\|X\|_2^2=\tau(X^\dagger X)`$. Write $`\{X,Y\}=XY+YX`$. Use the same input space on launch and return. Between a fixed isometry and its adjoint, each route has either a constant sign $-1$ or one phase $e^{\pm i k_j}$. Thus
$$
 A(k)=-M+\sum_j(P_j e^{ik_j}+Q_j e^{-ik_j}),\qquad
 M,P_j,Q_j\succeq0,\qquad M+\sum_j(P_j+Q_j)=I .
$$
Conversely, stack the positive square roots to realize every such table. Use
$$
 W_j=P_j+Q_j,\quad B_j=P_j-Q_j,\quad C=2\sum_jW_j-I,\quad
 F(k)=A(k)^\dagger A(k).
$$
The probability of return from the completely mixed input is $\tau F(k)$. Full coherent access to the device and its inverse is a further requirement for the detector protocol.

## The perturbation experiment

At a centre $a$ along a command vector $v$ compare two randomized actions.

* Make a quarter turn with a fair sign.
* Stay put three times in four, otherwise make a half turn.

For the centres and vectors below the difference of the return effects is
$$
 H_a(v)=\frac{F(a+\pi v/2)+F(a-\pi v/2)}2
       -\frac{3F(a)+F(a+\pi v)}4 .
$$
This finite expression measures the coefficient of $t^2$ in the even response about the centre. Indeed on the permitted lines the even difference is $2uH+u^2D$ with $u=1-\cos t$. The unique mixture of stays and half turns cancelling the $u^2$ term uses half turns with probability $1/4$. No derivative measurement is needed.

Draw independent entries of $v$ with probabilities $1/2$ for zero and $1/4$ for each sign. For the centre use zero with probability $2/(n+2)$ and each isolated half turn $\pi e_j$ with probability $1/(n+2)$. At zero perturb along $v$, at the isolated centre along $e_j$. The weights give equal mean exposure per axis in the two parts since $\mathbb E v_j^2=1/2$. Define

```math
 K(v)=\frac{2H_0(v)+\sum_j H_{\pi e_j}(e_j)}{n+2},\qquad
 Z=\mathbb E_v\,\tau K(v)^2 .
```

The same $v$ must be kept throughout a trial. Averaging the matrix before squaring loses precisely the information about differences between challenges.

### Measuring a square as a count

Let $U(k)$ be the complete device and $\Pi$ its return projection in the launch frame. The input block of $U(k)^\dagger(2\Pi-I)U(k)$ is $2F(k)-I$. Prepare the two actions with equal probabilities **in superposition**, and prepare the centre and action choices with amplitudes given by square roots of the probabilities above. Apply that reflection on every branch. Multiply the second action by $-1$, undo the command preparation and count the joint event of zero command and returned input. The resulting block is $K(v)$ because the two constants cancel. The probability, averaged over challenges and a mixed input, is $Z$. There is no conditioning on a successful preliminary trial.

One can instead estimate $\tau K(v)^2$ by pairing settings in the [two-return test](../Draft-R470/Records.md) with the appropriate signed weights. That estimator need not be nonnegative on each trial. A classical mixture of the two actions alone cannot implement the coherent count.

## Why the first zero is restrictive

Put $H_j=H_0(e_j)$ and $`T_{ij}=\{B_i,B_j\}`$. Expanding the amplitudes gives

```math
 H_j=B_j^2-\tfrac12\{C,W_j\},\qquad
 H_0(v)=\sum_j v_j^2 H_j+\sum_{i<j} v_i v_j T_{ij}.
```

At the reversed centre the triple $(C,W_j,B_j)$ becomes $(C-2W_j,-W_j,-B_j)$ in the one-axis expansion. Hence

```math
 H_j+H_{\pi e_j}(e_j)=2(B_j^2-W_j^2)=-4\{P_j,Q_j\}.
```

Let $`L=-4\sum_j\{P_j,Q_j\}`$. The constant, the functions $2v_j^2-1$ and the products $2v_i v_j$ are mutually orthonormal under this finite random choice. Therefore

```math
 (n+2)K(v)=L+\sum_j (2v_j^2-1)H_j+2\sum_{i<j}v_i v_jT_{ij},
```

```math
 \boxed{(n+2)^2 Z=\|L\|_2^2+\sum_j\|H_j\|_2^2+\sum_{i<j}\|T_{ij}\|_2^2 .}
```

**A decision interpretation.** Suppose an adversary can choose the challenge and the input state. Maximize the worst expected advantage of the quarter-turn action over its alternative. This advantage can never be strictly positive since

```math
 (n+2)\mathbb E_v\,\tau K(v)=-8\sum_j\tau(P_jQ_j)\le0 .
```

Zero is attainable, for example by parking every route. Achieving zero requires every $K(v)$ to be positive semidefinite. The trace inequality and full support force each to vanish. Thus the worst-case optimum is equivalent to $Z=0$. The optimization permits inactive devices. That is why the second test matters.

**Classification.** If $Z=0$, all terms of the boxed identity vanish. Each $\tau P_jQ_j$ is the squared normalized Hilbert–Schmidt norm of $P_j^{1/2}Q_j^{1/2}$. Its vanishing gives $P_jQ_j=0$ and $W_j^2=B_j^2$. Positivity gives $W_j=|B_j|$. The pair terms imply that $B_i$ commutes with $B_j^2$ for every pair. By spectral calculus all $W_j$ therefore commute with one another and with all $B_i$, as does $C$. Now $H_j=0$ becomes $W_j(W_j-C)=0$.

Split into simultaneous eigenspaces of the $W_j$. Each is invariant under every $B_i$. On such a space write $C=c_m I$. Every positive weight equals $c_m$. If there are $m$ of them, completeness gives
$$
 c_m=2m c_m-1,\qquad c_m=\frac1{2m-1}.
$$
For $m=0$ the device on this sector is parked, $A=-I$. Otherwise the active set $S$ carries Hermitian operators $\Gamma_j=B_j/c_m$ with

```math
 \{\Gamma_i,\Gamma_j\}=2\delta_{ij}I,\qquad
 A_S(k)=c_m\left[\left(1-\sum_{j\in S}(1-\cos k_j)\right)I+
              i\sum_{j\in S}\Gamma_j\sin k_j\right] .
```

Here $m=1$ is allowed. Both zero and one active control give unit return probability at all settings, though the amplitudes can differ. There is no sector with zero baseline probability. Conversely every direct sum of these forms gives $Z=0$. The positive weights on an active sector are $P_j,Q_j=c_m(I\pm\Gamma_j)/2$ for its active controls and $M=(m-1)c_mI$. Inactive controls have zero weight.

This class also exactly describes the following two inequalities. Symmetric infinitesimal disturbances at zero cannot reduce any input's return at quadratic order in any direction. On average over isolated reversals and mixed input, the same holds when perturbing each reversed axis. Indeed these give $H_j\succeq0$ and $\sum_j\tau H_{\pi e_j}(e_j)\ge0$. The trace identity forces all $H_j=0$ and $P_jQ_j=0$. Testing $e_i\pm e_j$ then gives $T_{ij}=0$. The converse follows from the displayed form.

## Which of the controls are shared?

Give the zero command weight $n-1$ and give each of the $n$ isolated half turns weight one. Normalize by $2n-1$. Put a minus sign on the half-turn branches. Undo the choice of command and count a return with **any nonzero command**. Write $X_j=C-2W_j=A(\pi e_j)$ and $c=1/(2n-1)$. The returned amplitude on zero command is always $cI$ since
$$
 (n-1)C-\sum_j X_j=I .
$$
This equation explains the weights. With positive weight $a$ at zero and identical weight $b$ on each signed half turn, canceling the unknown $C$ requires $a=(n-1)b$. With $Y$ the nonzero-command return probability, expansion gives

```math
 E:=(2n-1)Y=(n-1)\tau C^2+\sum_j\tau X_j^2-c
 =(n-1)\|C-cI\|_2^2+\sum_j\|X_j+cI\|_2^2 .
```

Ordinary mixed returns at the stated settings also give this difference. The coherent port gives a direct nonnegative count.

It follows that $Y=0$ forces $C=cI$ and every $W_j=cI$. It imposes no anticommutation on its own. For example take $P_j=Q_j=cI/2$ and $M=(n-1)cI$. Then $Y=0$ and $Z>0$.

**Joint result.** The minimum of $Y+Z$ over all finite input dimensions and positive tables is zero. It is attained exactly by

```math
 M=(n-1)cI,\qquad P_j,Q_j=c(I\pm\Gamma_j)/2,\qquad
 \{\Gamma_i,\Gamma_j\}=2\delta_{ij}I.
```

Any strictly positive weighting of the two costs selects the same minimizers. The zero setting then has ordinary return probability $c^2$ on every input. The controlled first-order response divided by $c$ squares to $(\sum_j q_j^2)I$ in direction $q$. This recovers Euclidean geometry for the local response in these phase units. Globally the response is periodic. For two controls set to angles $x,y$ and all others zero the return probability becomes
$$
 c^2\big[1+2(1-\cos x)(1-\cos y)\big].
$$
For example two simultaneous sixth turns at $n=3$ give 6%, a setting outside the calibration menu.

**A second interpretation without selecting a numerical weight for the costs.** Minimize the largest mixed return among zero and the isolated half turns. Their weighted average is $c^2+Y$, so the optimum is $c^2$ and exactly corresponds to $Y=0$. Among these devices impose that a symmetric small perturbation at zero cannot reduce return at quadratic order for any input or direction. Now $H_j=B_j^2-c^2 I\preceq0$ by $-cI\preceq B_j\preceq cI$. The opposite inequality forces equality, and the paired directions force anticommutation. This gives the same joint family. None of these optimization tasks has yet been derived from the mere existence of a physical observer.

**What a count means.** With $Z=0$ alone, a mixed baseline can combine several $c_m^2$. If $n=3$, attaining the smallest possible value $1/25$ forces all three controls in every sector. If more controls are available, 4% can arise from a mixture. If neither comparison is justified, 4% can be an arbitrary calibration. The two costs test the route to the number. They do not pick $n=3$ out of all possible worlds.

## A strong failure outside the architecture

The tests use only quarter-turn grid points. Arbitrarily long extra sequences can be chosen to stay hidden there if the wiring assumption is dropped. For example multiply the return amplitude by the unitary $e^{4ik_1 D}$ on the output, where $D$ is any Hermitian involution. It is the identity on the grid. Indeed every $F(k)$ is unchanged even off grid. Yet the odd derivative gains $4DC$ in direction one, which need not preserve the local metric. This extra output operation is outside the one-layer reciprocal model. A comparison of amplitudes at a new angle or an independent verification of the wiring can expose it. No amount of repeating these two counts alone excludes it.

[Stability and the input dimension](Size.md) · [Implementation and limitations](README.md)

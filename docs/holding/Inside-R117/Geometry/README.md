[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Geometry/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A closed sequence of readings can rotate the memory

**R117 · What hyperbolic addition can and cannot tell us**

[Overview](../README.md) · [Two carriers and the Clifford theorem](../Relative/README.md) · [Try the experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R117/index.html) · [Matrix replay](../../../../papers/records-2026-12-25/Inside-R117/Geometry/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R117/Geometry/check.txt)

Imagine a detector that can ask a series of yes-or-no questions without ever learning which qubit a device holds. Every reported path can be corrected. Can the observations come full circle while the qubit itself changes? **Yes. Even the order of the questions can be written into that qubit.** An additional calibrated phase operation makes the difference readable on the same detector.

In the example below two internal speeds are 1 and 2. Nevertheless the bounded comparison law often called UHL in this project holds exactly. That is an important limitation on what we can infer about spacetime from that law.

## 1. The geometry comes from a repair condition

In the [minimal shell theorem](../Relative/README.md), the message occupies half of one total energy shell. Each setting has a dichotomic Hermitian involution $A_i$. Demand that one can exactly undo any reported one- or two-step history, with no intermediate correction. For the positive real filters specified there, if both alternatives participate, this entails

```math
 \{A_i,A_j\}=2g_{ij}I .
```

It also suffices for all reported lengths given scalar compression of the individual settings. Here specialize to unbiased encodings $W^\dagger A_i W=0$. The quadratic form $g$ is positive semidefinite because $A(x)^2=g(x,x)I$ for $A(x)=\sum x_i A_i$. Remove null combinations, which represent the zero matrix. This scalar product is on **comparison settings**. No spatial rulers have been introduced.

Write $n$ for a unit setting. In the four-setting device every real unit combination is physically among the allowed mixers. In fact the lower off-diagonal block is a unitary by the square identity. Calibrate the positive first-port operator with contrast $`0<t<1`$ and take the second port by replacing $t$ with $-t$,

```math
 K(n,t)=\sqrt{(I+t A(n))/2}=\sqrt{d}\,B,\qquad
 d=\tfrac12\sqrt{1-t^2},\quad B=\exp(r A(n)/2),\quad r=\mathrm{artanh}\,t .
```

For speeds 1 and 2 the cosine and sine interferometer gives these operators up to branch phases. Use angles $\pi/4\mp\arcsin(t)/2$ on the two assignments. This requires a common phase offset, selected delay and calibrated mixers. The ability to implement arbitrary directions and strengths is extra control.

Act on $u I+A(x)$ by multiplying on both sides by $B$. Use $A(n)A(x)A(n)=2g(n,x)A(n)-A(x)$. With $c=\cosh r$, $s=\sinh r$, $w=g(n,x)$, the transformed coefficients are

```math
 u'=cu+sw,\qquad w'=su+cw,\qquad x'_\perp=x_\perp .
```

Thus $u^2-g(x,x)$ is invariant. Starting at $(1,0)$ gives the forward sheet of a unit hyperboloid. Project to $z=w/u$. The update is precisely
$$
 \boxed{z'=\frac{z+t}{1+zt}},\qquad |z'|<1 .
$$
In one direction it adds rapidities. At small contrasts the additive approximation is good. A linear extrapolation misses the denominator. In different directions the operations need not commute.

This is a probability calculation. For a branch word $M=K_m\cdots K_1$, the forward recursion gives $M M^\dagger=(\prod d_i)(u I+A(x))$. The effect $M^\dagger M$ follows the reverse recursion. Its scalar is the same by equality of traces since each $A_i$ is off diagonal. Its compression therefore gives probability $u\prod d_i$ for **every** input. The next positive port has conditional probability $(1+t z)/2$. In particular
$$
 P(++\mid i,j)=\frac{1+t_i t_j g_{ij}}4.
$$
Two-question frequencies can reconstruct the Gram matrix and predict every longer ordinary port distribution. This works with the unbiased code and the specified positive instruments. General instruments with the same single-step effects can rotate states between readings.

## 2. Three positive ports that close the loop

Use code coordinates and $`A_U=\begin{pmatrix}0&U^\dagger\\ U&0\end{pmatrix}`$ with $W$ the top block inclusion. Take $A_1=A_I$ and $A_2=A_{i\sigma_x}$. The directions are orthogonal. Let $B_1,B_2$ denote the positive normalized filters. The first two steps give
$$
 B_2 B_1^2 B_2 = c_1 c_2 I+s_1 A_1+c_1 s_2 A_2 .
$$
Use as the third filter its inverse positive square root. This is another allowed $B_3$, with direction opposite $(s_1,c_1s_2)$ and contrast $\sqrt{1-1/(c_1 c_2)^2}$. The normalized product now obeys $B_3 B_2 B_1 (B_3 B_2 B_1)^\dagger=I$. The next detector reads the starting probabilities again.

The product itself need not be identity. Put $a=\tanh(r_1/2), b=\tanh(r_2/2), q=ab$. Then
$$
 B_3 B_2 B_1=\frac{I+q A_2 A_1}{\sqrt{1+q^2}},
 \qquad U=W^\dagger B_3 B_2 B_1 W=\frac{I-iq \sigma_x}{\sqrt{1+q^2}}.
$$
To verify, the first candidate is unitary by anticommutation. Right multiply $B_2B_1$ by its adjoint. Up to a positive factor this leaves $(1+q^2)I+(a-ab^2)A_1+(b+ba^2)A_2$. Its scalar squared minus the vector norm squared is $(1+q^2)(1-a^2)(1-b^2)>0$. Hence the remainder is positive, proving the polar decomposition. Reversing the first two questions and adjusting the closing filter replaces $U$ by $U^\dagger$.

For equal contrast $t=1/2$, $q=(2-\sqrt3)^2$. The closing contrast is $\sqrt7/4$. The selected history has probability $\prod d_i=9/128$ in either order. None of the other seven histories is thrown away in the normalization. Count every attempt and test this branch rate as well. The loop is heralded, with no intermediate repair. An observer correcting the known $U$ before looking would erase this signature.

## 3. Why the original readings cannot see the change

After the loop, every possible continuation $D$ drawn from the original family obeys $W^\dagger D^\dagger D W=p_D I$. Thus all such future probabilities are unchanged even under adaptive choices. This is an exact blindness result. It applies to the recorded port labels alone. Knowing the implemented matrices lets the observer **predict** a rotation, while verifying it requires a different test.

One extra gate suffices. Let $A_j=A_{i\sigma_y}$ and apply $R_j=\exp(-i\pi A_j/4)$, followed by an ordinary first-setting read with contrast $1/2$. All operations lie inside one total energy shell. The measured effect on the code becomes
$$
 W^\dagger R_j^\dagger (I/2+A_1/4) R_jW
 = I/2+iW^\dagger A_j A_1 W/4=I/2+\sigma_y/4 .
$$
For initial $|0\rangle$, the two loop orders have conditional mean $\langle \sigma_y\rangle=\mp 2q/(1+q^2)=\mp 1/7$. Thus the analyzer should give
$$
 \boxed{P(+\mid +++,12)=13/28,\qquad P(+\mid +++,21)=15/28.}
$$
Without the phase gate both give $1/2$. A computational-basis read would give the same flip probability $q^2/(1+q^2)\simeq0.00512834$ in either order. The signed read is more revealing. For general equal strengths $t$ the magnitude of the mean is $t^2/(2-t^2)$.

**The reachable ambiguity is as large as a qubit allows.** Varying the first two equal strengths varies $\arctan q$ continuously from zero to arbitrarily close to $\pi/4$. Reversing the loop gives the negative angle. Concatenating finitely many heralded loops gives any rotation about that axis. Substituting $i\sigma_y$ or $i\sigma_z$ supplies the other axes. By Euler angles every special unitary on the qubit is attainable on some nonzero-probability reported path. Its ordinary port response after the loop is still identical. This is an existence claim without a uniform success-rate guarantee.

For a test insensitive to how the qubit axes are named, repeat the calibrated phase probe along all three Pauli axes $P$, each time starting in the corresponding positive eigenstate. The positive-port loss from $3/4$ is $`\|[U,P]\|_F^2/16`$ by direct expansion. Summing and using $\sum_P P U P=2\mathrm{tr}(U)I-U$ gives $`1-|\mathrm{tr}\,U|^2/4`$. This vanishes exactly for a scalar $U$. The test detects an arbitrary qubit rotation up to global phase.

## 4. What this adds

The relation between optical filters, boosts and Wigner rotations is established. [Wigner rotations in polarization optics](https://arxiv.org/abs/quant-ph/0408181). The question here is when the underlying algebra follows from **correctability**, and which part of the resulting transport a restricted observer can verify. The display of hyperbolic addition alone cannot certify a common spacetime cone. This example satisfies it with two distinct local speeds. [What additional physical tests would imply a cone](../Model.md).

The [matrix checks](../../../../papers/records-2026-12-25/Inside-R117/Geometry/check.txt) include every signed path in 402 triangles and 500 longer histories. [Lean](../../../../papers/records-2026-12-25/Inside-R117/Bridge.lean) checks the scalar invariant, normalized step, bounds, polar positivity identity and analyzer arithmetic. The matrix classification and physical implementation are written arguments. This is a finite-model prediction, with no experimental evidence for the apparatus or a new law of spacetime.

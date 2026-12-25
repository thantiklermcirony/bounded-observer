# When delayed disagreement reveals a clock inside the apparatus

**Daniel John Murray · Bounded Observer · R182 · Finite histories**

[Guide](README.md) · [Reader experiment](One.md) · [Exact examples](late.py) · [Transcript](late.txt)

Move a pulse from the beginning of an experiment to the end. Nothing changes after one tick. After two ticks the answer reverses with certainty. Which physical resource have we just detected?

With the fixed unitary controls below, the apparatus already passes through distinct, distinguishable states. A stationary start is impossible. If the histories match exactly through tick $d-1$ and reverse perfectly at tick $d$, the initial state evolves through **at least $d$ mutually distinguishable stages** and the common carrier requires **at least $d+1$ dimensions**. A cycle with $d+1$ states attains the bound. The reader need not know the underlying Hamiltonian, the number of oscillators or their layout.

## 1. Two paths and one measurement

Let $W$ be a repeatable unitary time step, $V$ the same unitary pulse in either arm and $\rho$ a common initial density operator. Compare $W^j V$ with $V W^j$ by a balanced register. Use the same relative phase convention in each comparison, calibrated to constructive interference when $j=0$. The other output has probability

```math
 P_j=\tfrac14\|(W^j V-V W^j)\sqrt\rho\|_{\rm HS}^2 .
```

For a pure initial state replace $\sqrt\rho$ by its unit vector $\psi$ and use the ordinary norm. Repetitions require fresh preparations of the same state. The phase convention, time-independent controls, coherence and common carrier are substantive assumptions. The register reading is the only observed output in the theorem.

## 2. Exactly what a stationary start allows

Assume $W\rho W^\dagger=\rho$. Then $P_j$ is an average of $\sin^2(j\theta/2)$ under one probability distribution of phases. Indeed $W$ commutes with $\sqrt\rho$ and $X=V\sqrt\rho$ is a unit Hilbert–Schmidt vector. The step $X\mapsto W X W^\dagger$ is unitary on that space. Take the spectral measure of $X$ for this step and expand the squared difference. This requires stationarity under one tick only.

Here is a **complete finite test** for this unrestricted stationary model. Form the real matrix
$$
 T_{ij}=1-2P_{|i-j|},\qquad 0\le i,j\le r,\quad P_0=0 .
$$
The data admit a stationary unitary explanation if and only if $T$ is positive semidefinite. Necessity follows by averaging cosine Gram matrices. For sufficiency, realize $T$ as the Gram matrix of real unit vectors $v_0,\ldots,v_r$. Translation invariance makes $v_j\mapsto v_{j+1}$ an isometry from the first $r$ vectors' span onto the last $r$ vectors' span. Extend it to an orthogonal step on the whole finite span by matching orthonormal complements. Add one orthogonal initial vector fixed by the step. Let the pulse swap it with $v_0$. The comparison now gives precisely the prescribed probabilities. One may complexify the finite space and realize each operation by a nonnegative generator over unit time, choosing initial eigenphase zero for the step.

The underlying moment problem is classical. See [Yang and Xie on positive Toeplitz matrices and frequency restrictions](https://arxiv.org/abs/1605.02431). The swap construction explains what an unrestricted stationary apparatus can reproduce. It need not respect the specific oscillator pulse in [One](One.md).

### Sharp three-wait envelope

For $A=P_1$, $C=P_2$, $D=P_3$, put $z=\sin^2(\theta/2)$. Then $A=\mathbb Ez$, $C=4\mathbb E[z(1-z)]$ and $D=\mathbb E[z(3-4z)^2]$. If $`0<A<1`$ the exact feasible region is
$$
 0\le C\le4A(1-A),\qquad
 \boxed{\frac{(C-A)^2}{A}\le D\le
 1-\frac{(C-1+A)^2}{1-A}} .                                      \tag{1}
$$
The first bound uses concavity. The second follows by Cauchy–Schwarz with weight $z$ and then by reflecting $z$ to $1-z$, which sends $(A,C,D)$ to $(1-A,C,1-D)$. To attain the lower endpoint, put mass $`A/z_*`$ at $`z_*=1-C/(4A)`$ and the remainder at zero. It is legal since $`A\le z_*\le1`$. Reflect the construction for the upper endpoint. Mixing the two distributions gives every interior value. At $A=0$ only $(0,0,0)$ occurs. At $A=1$ only $(1,0,1)$ occurs.

Consequently a positive variance in [One (2)](One.md) has an energy interpretation given its physical model. The inequality itself has a wider origin. Even a perfect fit to (1) cannot establish the specific interaction.

## 3. A direct test of stored time

Forget stationarity. Write $\rho_j=W^j\rho W^{-j}$ for the state of the apparatus left alone for $j$ ticks. Let $Q_m(\sigma)$ denote the same minus-port test after $m$ ticks with input $\sigma$. Thus $P_m=Q_m(\rho)$. With $d\ge2$ assume

```math
 P_j\le e\quad(1\le j<d),\qquad P_d\ge1-f .
```

Take any $`0\le i<j<d`$. On either state run the same remaining wait $m=d-j$. The test is a measurement of the previously elapsed time. We get
$$
 \boxed{Q_m(\rho_i)\le4e,\qquad 1-Q_m(\rho_j)\le(\sqrt e+\sqrt f)^2.} \tag{2}
$$
Indeed let $X=\sqrt\rho$. Using $W^k X$ as the Hilbert–Schmidt amplitude for $\rho_k$,
$$
 (W^m V\pm V W^m)W^k X
 = W^m(VW^k-W^kV)X + (W^{m+k}V\pm V W^{m+k})X .
$$
Divide by two and use the triangle inequality. For $k=i$ take minus, so both indices are early. For $k=j$ take plus, so the last term has norm $\sqrt{1-P_d}$ after division, by the parallelogram identity. This proves (2).

Every pair of states in the first $d$ ticks therefore has trace distance at least $1-4e-(\sqrt e+\sqrt f)^2$, using the half-trace-norm convention. If the early probabilities and final miss probability are all at most 0.001, the distance is at least 0.992. This is a pairwise guarantee. It need not give one equally accurate simultaneous reading for all labels.

At zero error all $d$ supports are mutually orthogonal. One measurement of their orthogonal projections would read every elapsed tick from 0 to $d-1$. There is no assumption of a pre-existing spatial dial. For mixed states of finite rank $r$ the carrier must have at least $dr$ dimensions. The time label is stored in distinguishable physical states even if the observer has not been given a device for simultaneously projecting onto these supports.

## 4. The extra dimension

Suppose $P_1=\cdots=P_{d-1}=0$ and $P_d>0$. This weaker final condition already forces dimension at least $d+1$. In dimension $n\le d$ the characteristic polynomial of $W$ expresses every higher power, including $W^d$, as a linear combination of $I,W,\ldots,W^{n-1}$. Every earlier commutator kills $X$. Their linear combination must kill it too, contradicting the late event.

There is a direct spectral proof when $P_d=1$. In the doubled Hilbert–Schmidt space define
$$
 z_k=(W^k X,W^k V X)/\sqrt2 .
$$
The operator $S(a,b)=(V^\dagger b,V a)$ is a self-adjoint involution. The squared norm of the negative projection of $z_k$ is $P_k$. Thus $z_d$ is orthogonal to every earlier $z_i$. Translation of both indices preserves the inner product, so all $d+1$ vectors are mutually orthogonal. Yet the orbit lies in the span of the initial pair projected onto each distinct eigenspace of $W$ acting on the left. There must be at least $d+1$ distinct tick eigenphases in finite dimension. The same conclusion holds for any finite spectral support of the orbit, irrespective of the ambient multiplicities.

Here and below, a phase count means the number of points in the **support of the occupied spectral measure**. In infinite dimension a continuous spectrum can pass the test without any eigenvalues. On the unit circle with normalized uniform measure let $W$ multiply by $z$, start at the constant function and let $V$ reverse the sign of the vector $z^d$ while fixing its orthogonal complement. This gives the perfect pattern and no point spectrum. The finite count applies when testing rivals with finite support.

This doubled space does not artificially inflate the count of phases. Both components advance by the same $W$. The projection for each eigenphase contributes only one orbit vector. Conversely a carrier with $d+1$ basis states suffices. Cycle them in order with $W$, start at state zero and choose $V$ diagonal, equal to $+1$ except for $-1$ on state $d$. The first $d-1$ comparisons agree and the last one reverses perfectly. The states of a single orbit have period $d+1$.

For a mixed initial state it is essential to distinguish the orthogonality of the doubled vectors from a claim about the system alone. Equation (2) is the separate reason for distinguishability of the first $d$ system states. The perfect pattern alone need not distinguish stage zero from stage $d$ on the system.

## 5. Imperfect dimension witnesses

A short bound works for mixed states without reconstructing their density operators. Each earlier $z_i$ has negative projection norm at most $\sqrt e$, including $i=0$ where it is zero. At $d$ the positive projection norm is at most $\sqrt f$. Hence every inner product between distinct $z_i,z_j$ through $d$ has magnitude at most $\sqrt e+\sqrt f$, by translation to a pair ending at $d$. At lag $d$ the sharper bound is $\sqrt f$.

A unit-diagonal Gram matrix with off-diagonal magnitudes bounded by $a$ in dimension $d+1$ is positive definite if $da<1$. Indeed use $2|c_i c_j|\le|c_i|^2+|c_j|^2$ in its quadratic form. Consequently
$$
 d(\sqrt e+\sqrt f)<1
 \quad\Longrightarrow\quad
 \text{at least }d+1\text{ distinct tick phases}.
$$
Seven early probabilities below 0.001 and an eighth above 0.999 require at least nine phases. The numbers are probability bounds. Estimating them from finite counts needs a confidence budget.

## 6. Exact attainable examples

For $d=2$ a three-state cycle, with the third state alone phase-flipped by the pulse, has $P_1=0,P_2=1,P_3=0$. This violates the stationary bound with maximal disagreement at the second tick. It is a finite unitary experiment with a nonstationary initial state. A failed stationary prediction alone does not imply a new fundamental interaction.

To see why (2) stops at $d-1$, use two internal labels $a,b$ and $d$ positions. Advance around the positions cyclically. Give the wrap on label $b$ a minus sign and the wrap on $a$ a plus sign. Let $V$ exchange the labels and start at position zero with label $a$. Before the wrap the two orders agree, at the wrap they are negatives, yet the freely evolving apparatus at tick $d$ is back in its initial state. The label used by the other arm supplies the extra phase.

In [Energy](Energy.md) the same delayed response yields a sharp energy cost from a measured timing pattern. [Sharper dimension bounds](Sharp.md) treat the finite-error question. A direct clock interpretation requires that the time step, pulse and reference themselves have physically available implementations. Hidden changes in either operation or an uncontrolled register phase can falsify that premise. The result identifies distinguishable states within the assumed system. It makes no claim about awareness or subjective time.

# A bit that the shared clock should never deliver

**R53 · A finite operational obstruction for the expanding square root**  
[Guide](README.md) · [Try the test](index.html) · [Spatial response](Field/README.md) · [Pressure and controls](Stress.md) · [Proof extracts](Gate.lean) · [Independent replay](check.py) · [Results](results.txt)

**Claim.** A particular reduction to a single clock fails an operational locality test. The witness uses sixteen states and a positive matter Hamiltonian. An input choice changes only a degenerate bit at the sender. The two inputs have identical launch energy, expansion and pressure. In the proposed spatial interpretation they lie beyond the receiver's entire remaining light horizon. Yet the receiver's late memory reports the sender's bit with error below $2.6\times10^{-26}$ in the ideal model. No time selection, postselection or comparison of the two clocks after the run is used to extract the answer.

The assumptions matter. The experiment tests a proposed *extension* of the R52 homogeneous reduction to separated devices with local control and readout. R52 contained a homogeneous constraint, no local gravitational constraints. The test does not impute these predictions to the Einstein equations or claim a physical way to transmit outside the light cone.

## 1. The geometry assumed in the test

In units $c=\hbar=1$ let $H_0>0$ be a reference rate. Use a flat expanding torus, $b=1$ initially, $y=\log b$, $v=b^3$ and $h=d y/d(H_0\tau)$ in proper time $\tau$. Use $H$ for the matter energy in units of $H_0$. Retain the R52 prescription
$$
 i\partial_y\psi=G_y(H)\psi,\qquad
 G_y(H)=2\mathcal A v\sqrt{(1+1/v)^2 I+H/(\mathcal A v)},\quad
 \mathcal A=6K_g H_0 V_i,\quad K_g=1/(16\pi G_{\rm N}).
$$
It comes from choosing the expanding sign of the homogeneous constraint $p_y^2=4\mathcal A^2v^2 h^2$ and quantizing $-p_y$. The square root above gives $h$ on an energy eigenbranch. Only the positive branch is tested.

Use initial side $4/H_0$, with two cubes of side $1/(2H_0)$ separated by half a period between centers along one axis. Each occupies fraction $\nu=1/512$. The nearest gap in units of $H_0^{-1}$ is $3/2$. Positive matter energy gives $h\ge1$. The maximum remaining comoving light travel in those units on **any** such expanding history is bounded by
$$
 \int_0^\infty e^{-y}\frac{dy}{h}\ \le\ 1 .
$$
The same bound holds for the largest coordinate light speed across the branches at each scale. One may grant arbitrary instantaneous operations *within* each cube. Even crossing the empty gap remains impossible under that cone. A desired positive $\mathcal A$ is consistent with the chosen dimensions since $\mathcal A=384 K_g/H_0^2$. No measured cosmological parameter enters.

Here is the causal premise being tested. A receiver's record distribution can depend only on data in its causal past. A local choice in the other cube may vary independently. The entire joint state accessible in the causal past of the receiving record is held fixed, including initial correlations and local shares of any common resource. The record can actually be read in the receiving cube. A model denying any of those premises must say which one. The homogeneous constraint alone supplies no local gravitational field with which to establish them.

## 2. A reversible operation and a finite reader

Add the common matter energy $`H_*=\mathcal A(2+3/v)I`$. It gives $`h_* = 1+2/v`$. Use the dimensionless variable

```math
 z=(v-1+2\log v)/3,\qquad dz/dy=v h_*.
```

All interactions below are fixed functions of volume. A possible interpretation requires the same volume ratio to be available from conserved material density in each cube. That identification is a hypothesis under test. These formulae assume no external trigger choosing a special final value of $z$.

The sender has a bit $t=\pm1$ and a target qubit $B$ initially in the positive $Z$ state. The receiver has qubit $A$ in the positive $X$ state and a blank qubit $M$ in state $|0\rangle$. Only the sender's bit varies. Here $X,Y,Z$ are the usual Pauli matrices.

| Window | Matter term added inside the square root | Function |
|---|---|---|
| $`0<z<1`$ | $V(z)P_B$ | Copy the bit to $B$ |
| $`1<z<2`$ | $`\mathcal A v h_*^2\,\eta\, f(z-1)(Z_A+Z_B)/2`$ | Change the two local energies with no direct matter interaction |
| $`2<z<3`$ | $V(z-2)P_A$ | Store the negative-$`Y`$ outcome of $A$ as a 1 in $M$ |
| $z\ge3$ | zero | Retain the record indefinitely |

Set all additions to zero at the joins. In the controls the argument of $V$ indicates position $s$ within a window. The prefactor below uses the actual $v$ there. Put

```math
 q(s)=140s^3(1-s)^3,\quad
 V(s)=v h_*^2\left(\pi q(s)+\frac{\pi^2 q(s)^2}{4\mathcal A}\right),
```

```math
 P_B=|-\rangle_Z\langle-|_{\text{bit}}\otimes (I-X_B)/2,\qquad
 P_A=(I-Y_A)/2\otimes (I-X_M)/2.
```

The coefficient $\mathcal A$ used in the device is a fixed design constant for a given run. It does not depend on either bit. Each $P$ is a projector. On its range the square root becomes $`h_*[1+\pi q/(2\mathcal A)]`$. Compared with its kernel the integrated generator is precisely $`\pi\int_0^1q\,ds=\pi`$. Dropping the common phase, $I-2P$ is the controlled flip in each row. The meter's energy is included. Neither local device needs to subtract an unknown dynamical phase.

## 3. How a local phase becomes a message

In the middle window set $\eta=10^{-7}$ and
$$
 u=2s-1,\qquad f(s)=u(1-u^2)^3 .
$$
Each of the two additions acts on its own qubit. Neither acts on the other. In the joint $Z$ basis with signs $a,t$, the middle generator times $dy$ becomes

```math
 2\mathcal A\sqrt{1+\eta(a+t) f(s)/2}\,ds .
```

The opposite signs have baseline phase. The two equal-sign states have equal phases by $f(1-s)=-f(s)$. The middle unitary modulo a scalar is therefore

```math
 U=\mathrm{diag}(e^{id},1,1,e^{id}),\quad
 d=2\mathcal A\int_0^1\!\left[1-\frac{\sqrt{1+\eta f}+\sqrt{1-\eta f}}2\right]ds .
```

The first-order phase cancels. The curvature of the square root survives. At fixed $t$, the two amplitudes of the receiver are $(e^{id},1)/\sqrt 2$ or $(1,e^{id})/\sqrt 2$. The integrated control in the last window stores
$$
 P(M=1\mid t)=\frac{1+t\sin d}{2}.
$$
Thus the total variation distance of the two binary record laws is $|\sin d|$. This is also the trace distance of the two receiver states before reading, from their overlap $\cos d$. The chosen read is optimal. With both systems in the positive $X$ state the determinant of the two-by-two amplitude table instead gives concurrence $|\sin d|$. No inference about a field mediator follows from this entangling gate alone.

## 4. The size of the violation

Write $m=\int_0^1 f^2ds=1024/45045$, by polynomial integration. For $|w|\le1$ put $a=(\sqrt{1+w}+\sqrt{1-w})/2$. Then $1/2\le a\le1$ and
$$
 w^2=4a^2(1+a)(1-a),\qquad
 8(1-a)-w^2=4(1-a)^2(a^2+2a+2).
$$
Consequently $w^2\le8(1-a)\le w^2+20w^4$. [Lean](Gate.lean) proves the pointwise bounds. Since $|f|\le1$, taking $\mathcal A=k\mathcal A_0$ gives
$$
 \mathcal A_0=\frac{2\pi}{m\eta^2}\simeq 2.764\times10^{16},\qquad
 k\pi/2\ \le d\le (k\pi/2)(1+20\eta^2).
$$
For $k=1$ the phase misses $\pi/2$ by less than $3.2\times10^{-13}$. Reading 1 as positive and 0 as negative gives conditional error at most $(d-\pi/2)^2/4<2.6\times10^{-26}$. At any $0.9\le k\le1.1$, with the control constants set to the corresponding design, the error is below $0.0062$. These are analytic inequalities in an ideal finite model. Numerical roundoff in the [state replay](results.txt) cannot establish a probability this small.

A local model respecting the causal premise has a single probability $r$ in both trials. By the triangle inequality its largest error in either probability is at least $|\sin d|/2$. A fair coin attains this bound. More generally, if a proposed completion allows its initial locally available state to differ in trace distance by $\epsilon$ across inputs, and uses the same subsequent local channel, the required worst error is at least $(|\sin d|-\epsilon)/2$ by trace-distance contraction. To reproduce the ideal predictions by such an initial record requires **nearly the whole bit**. The homogeneous launch value of $h$ is exactly 3 on both inputs.

## 5. What survives a change in the clock

If each region instead reduces its own energy at coefficient $\nu\mathcal A$, the middle generator for either sign is proportional to $\sqrt{1\pm \eta f/(2\nu)}$. Reflection makes its integral identical for both signs. The state of $A$ at readout is still the positive $X$ state. The [independent model](Cells/README.md) gives exactly one half with locally calibrated controls. Even keeping the original control energy unchanged gives zero contrast. Its local pulse angle $\theta$ gives the common probability $\frac12\sin^2(\theta/2)$. To see how little calibration matters, let $V_\nu$ replace $\mathcal A$ by $\nu\mathcal A$ in the controls. Because the local generator's derivative in energy is at most $`1/h_*`$ there,

```math
 |\theta-\pi|\le\frac{\pi^2(1/\nu-1)}{4\mathcal A}\int_0^1q^2\,ds
 <10^{-12}\quad(k=1)
```

using $\sup q\le 140/64$. A scalar time reparametrization common to all branches and preserving all events cannot change the integrated phases. Enforcing separate constraints changes the dynamics.

The contrast also vanishes for any affine function of total energy with prescribed input-independent coefficients. [Rigidity](Rigidity/README.md) derives the converse when all local gaps can be tested against all loads. [A passive construction](Passive/README.md) examines the cost of matching arbitrarily many initial derivatives. [The exterior calculation](Exterior/README.md) explains why an earlier single-probe experiment can be imitated with a classical record of remote load.

## 6. Limits

The pulse shapes are deliberately chosen. The pressure check covers homogeneous energy variation on each eigenbranch. It gives no local solution for a fluid interface, no stress for unspecified support structures and no guarantee of a local Hilbert-space factorization in gravity. Uncontrolled phase noise can erase the record. In particular, asymmetric changes in the two halves of the middle pulse can leave a large first-order local rotation. The scale tolerance above preserves the reflection symmetry. [Independent timing variations](Timing/README.md) have an error bound even without a common center, provided each pulse retains zero area.

The shared-volume law remains usable on its stated homogeneous domain. What fails is its unrestricted use as a dynamics of independently chosen, spacelike-separated local devices under the stated cone. Which combinations of these devices, clocks and outputs a theory with local constraints will admit remains a physical question.

# The interaction that disappears from a perfect experiment

**Daniel John Murray · The Bounded Observer · R240 · Countermodel and a stronger selection test**

[Guide](README.md) · [Wave cones](Cones.md) · [Signal matrix](Matrix.md) · [Independent check](mixed.py)

## 1 · Change the law without changing any aligned reading

The last two papers consider the individual gradient matrices of the material and of the signals. There is also a matrix of **mixed** contractions

$$
 J_{is}=\nabla X^i\cdot\nabla\psi_s .
$$

Start from the selected square-root action and add a scalar $W(J)$ independent of the other field invariants. In the prepared geometry the material gradients are transverse, the signal gradients longitudinal. Thus $J=0$ for all the original waves, for all rotated **internal** polarizations, and for the entire longitudinal load experiment.

Take $`W(J)=\epsilon \|J\|_F^4`$ with $\epsilon>0$ in fixed units. Its value and its first two derivatives vanish at the origin. Every aligned stress, clock, signal, stored answer and linear probe of the original experiment agrees exactly. This remains true with unequal transverse expansion.

The modification also survives the test of a **small open causal neighborhood** around each strictly admissible aligned state. Along a wave covector $k$, the gradient variation used in Cones gives

$$
 \delta J_{is}=L_i(U_i\Gamma_s-p_i v_s),\qquad
 \delta^2 J_{is}=2 L_i U_i v_s k^2 .
$$

The last term vanishes for a null covector. On that cone the extra principal form is

```math
 D^2W(J)[D,D]=4\epsilon\|J\|_F^2\|D\|_F^2+
 8\epsilon\langle J,D\rangle_F^2,\qquad D=\delta J.
```

It is nonnegative, and strictly positive on nonzero $D$ when $J\ne0$. The strict time and spatial energy estimates survive by continuity near any interior aligned state. For timelike covectors the extra term from $\delta^2J$ is bounded in magnitude by a coefficient tending to zero with $J$ times $k^2(|U|^2+|v|^2)$. This can be absorbed by the strictly positive kinetic term of Cones locally. Thus small tilts give a genuinely different law which respects the local cone test. There is no assertion of a uniform neighborhood at the threshold.

This is a counterexample to uniqueness in the larger class by the original tests alone. One must make a different observation.

## 2 · A probe that changes the answer

Take a null covector with transverse part $p\ne0$ and choose a nonzero signal polarization $v$ perpendicular to $\Gamma$. With $U=0$ this is a light-speed mode of the original response. Its mixed variation is $`-(L_i p_i)_i\otimes v`$, which is nonzero. The positive quartic correction lifts this direction off the light cone at any nonzero $J$. Since both forms are nonnegative on the null cone, their sum has kernel equal to the intersection of the two kernels. The dimension falls below two. This works even when the tilt is tiny, although the effect shrinks quadratically with $J$.

An exact example makes the size of the effect explicit. Normalize $a=L_1=L_2=T=1$ and add $W$ with $\epsilon=0.1$. Take only one nonzero signal gradient, $`\nabla\psi_1=\delta\,dx^1`$. Probe the second signal with wave normal along $x^2$. For this polarization the mixed first derivatives of $W$ do not couple it back to the other fields. The square-root part contributes $(\omega^2-k_2^2)/\sqrt{1+\delta^2}$ and the correction contributes $4\epsilon\delta^2 k_2^2$. Hence

$$
 c^2=1-4\epsilon\delta^2\sqrt{1+\delta^2}.
$$

At $\delta=0.1$ this is about $0.99598$ instead of one. This is a conditional dimensionless prediction for given background data. It is a principal speed, without a claim of laboratory resolution or construction of a global tilted universe.

## 3 · A local converse without assuming convexity

Keep the selected baseline and allow **any** twice continuously differentiable additive function $W(J)$ with $W(0)=0,DW(0)=0$. On a small connected ball of mixed matrices impose the following two extra tests.

* The total principal form is nonnegative on the metric light cone.
* For the transverse null probes below, the total null form on the four material and signal polarizations has kernel dimension at least two.

For each fixed small $J$ we must be able to prepare the required local gradients. Use unit material gradients and set transverse signal derivatives to $-J_{is}$. Set axial derivatives to zero. A unit spatial probe along either transverse axis, or between them, has $\omega=1$ on the light cone. Adjust the two time derivatives to set $\Gamma$ independently to zero or to a small nonzero multiple of either signal basis vector. These choices remain near the vacuum in signal derivatives. The time derivatives and the probe direction may vary between trials while keeping $J$ fixed. This tests constitutive data at a point. A gravitational solution realizing an arbitrary laboratory control procedure is a further question.

Write $H=D^2W(J)$. For $\Gamma=0$ the baseline null form is $B|p|^2 |U|^2$ with $B>0$. The added null form is just $H[p\otimes v,p\otimes v]$. The first block already has rank two. The rank requirement forces the entire second block to vanish. Therefore

$$
 H[p\otimes v,p\otimes v]=0
$$

for all tested directions and all $v$. Two transverse axes and their normalized sum suffice to extend this to every $p$ by the quadratic identity. If the rank requirement is measured only for a sequence of nonzero $\Gamma$ tending to zero, the same conclusion follows by continuity of the three-by-three minors.

This identity alone permits a determinant term. The light-cone sign in the next trial excludes it. Set $p=e_i$ and choose $\Gamma$ parallel to a signal basis vector $e_r$, nonzero. Take $v=e_s$ for $s\ne r$ and $U=0$. The baseline null form and the added diagonal entry both vanish. In a positive semidefinite form such a vector is orthogonal to every other vector by testing arbitrary linear combinations. Pair it with a pure label variation $U=e_j,v=0$. The baseline cross term vanishes since $\Gamma\cdot e_s=0$. It follows that

$$
 H[e_i\otimes e_s,e_j\otimes e_r]=0\quad (s\ne r).
$$

The same-column entries vanish by polarizing the earlier identity in $p$. Thus every entry of $H$ vanishes at this $J$. Varying $J$ on the ball makes $W$ affine there, and the two normalizations make it identically zero.

This removes a whole additive family **under the extra light-mode test**. It does not preclude terms depending jointly on $M,C,J$ or higher derivatives. Requiring just that nothing outrun light does not by itself require two modes to stay exactly on the light cone. That difference is experimentally meaningful.

[Replay](mixed.txt) · [Measurement limitations](Test.md)

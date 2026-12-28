# A rest clock and the missing trace condition

**Daniel John Murray · Bounded Observer · R338 · Two conditional routes to a massive dispersion law**

[Guide](README.md) · [Two waits](Return.md) · [Paired experiment](Pair.md) · [Block algebra](Clock.lean) · [Calculations](returns.py)

## Why a second pair?

[Memory](Memory.md) leaves two active levels after protecting an arbitrary message in a saturated carrier. With three independent centered directions the active signal is $(T p)\cdot\sigma$ for an invertible real matrix $T$. A constant Hermitian rest term adds a scalar and a fixed vector times the Pauli matrices. The vector can always be canceled by shifting $p$. A gap between the branches somewhere does not ensure a gap everywhere.

More generally a homogeneous Hermitian signal invertible away from zero in at least two real directions must have even size. Its determinant on a connected sphere could not change sign between antipodes. In size two, invertibility in all three directions forces the traceless map to be injective. Indeed the determinant is $\ell^2-|Tp|^2$, negative somewhere on the kernel of the trace, hence negative everywhere away from zero. Thus four is the smallest active size for an everywhere separated affine extension in this class over unbounded three-momentum. A rank-deficient direction, a bounded momentum window or a different dependence changes the argument. The count excludes any protected multiplicity.

## What a clock can test

Take a more specific four-level model with two pairs,

```math
H(p)=\begin{pmatrix}A(p)&C\\C^\dagger&B(p)\end{pmatrix}.
```

Here $A,B$ are linear Hermitian matrices of size two and $C$ is a nonzero constant. These assumptions supply the pairing, the rest point and the allowed form of motion. A protected message may be tensored throughout as an identity. There is no rule here requiring two separate carriers to combine in this way.

Launch a uniform mixture in pair one at rest. If the singular values of $C$ are $s_1,s_2$ and $m=\max s_i$, the probability of transfer at time $t$ is the mean of the two $\sin^2(s_i t)$ by singular value decomposition. Full transfer at the earliest allowed time $\pi/(2m)$ forces both singular values to be $m$. Hence $C=mW$ with $W$ unitary. In the aligned basis use $mI$ and replace $B$ by $WBW^\dagger$. An arbitrary later full transfer would allow odd harmonics.

Write $D=(A+B)/2$, $E=(A-B)/2$. With $X,Y,Z$ the Pauli matrices the generator is

$$
H=m X\otimes I + I\otimes D + Z\otimes E.
$$

Under the rest evolution, conjugating $Z$ rotates it through a full turn in time $T=\pi/m$. Differentiate the propagator at $p=t\xi$ with respect to $t$ at zero. The integral of the conjugated $Z$ vanishes, leaving

```math
\left.\frac{d}{dt}e^{-iTH(t\xi)}\right|_{t=0}
=iT I\otimes D(\xi).
```

The plus sign comes from the rest propagator $-I$. Let $D_0$ be the traceless part of $D(\xi)$. The joint return probability with an idle reference has loss

```math
1-|\mathrm{Tr}\, e^{-iTH(t\xi)}/4|^2
=t^2 T^2\|D_0\|_{\rm op}^2+O(t^3).
```

Indeed the loss equals the normalized squared Hilbert–Schmidt norm of the traceless part of the unitary. Vanishing quadratic loss in a basis forces $D$ scalar by linearity. [Pair](Pair.md) gives an exact finite alternative using an intermediate measurement and only a two-level reference. Ordinary population transfer alone misses a common rotation.

## What the clock misses

If $D=\ell I$, the centered square is $I\otimes(m^2I+E^2)$. For $E=aI+v\cdot\sigma$ the traceless part of $E^2$ is $2a v\cdot\sigma$. Thus the square is scalar precisely when $a=0$ or $v=0$. For instance $E=\mathrm{diag}(2,0)$ passes the swap-average test, yet the two squared energies are $m^2+4$ and $m^2$. [Clock.lean](Clock.lean) checks the exact algebraic alternative. For a linear family that passes everywhere, a nonzero component of $v$ and the linear form $a$ cannot have identically zero product unless $a$ vanishes. The purely scalar family has rank at most one.

With equal sector traces, $E$ is traceless. Then

$$
H-\ell I=m X\otimes I+Z\otimes(v(p)\cdot\sigma),\qquad
(H-\ell I)^2=(m^2+|v(p)|^2)I.
$$

Consequently the nondegenerate branch has the massive Dirac form in coordinates supplied by its own response. [Return](Return.md) tests the full square directly including the trace obstruction, even when the pairing is unknown.

**A control that fails.** Let $A=v_1 p\cdot\sigma$, $B=-v_2 p\cdot\sigma$ for distinct positive speeds. These give an excellent rest clock and a global gap around zero. At radius $r$ the nearest absolute energy is $\sqrt{m^2+((v_1+v_2)r/2)^2}-|v_1-v_2|r/2$, with minimum $2m\sqrt{v_1v_2}/(v_1+v_2)$. Yet $D$ rotates the internal state and the cycle loses coherence quadratically. Sharing a rest clock does not compel the two slopes to match.

A quadratic correction such as $|p|^2 X\otimes I$ can change the dispersion while preserving the derivative test. The result concerns an affine law or a justified joint scaling limit in momentum and mass. Mass, coupling form and the demands placed on the clock remain physical inputs. Related reconstructions using quantum cellular automata impose different assumptions on dynamics and symmetry. See [D’Ariano and Perinotti](https://arxiv.org/abs/1608.02004).

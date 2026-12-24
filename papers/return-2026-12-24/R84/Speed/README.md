# How quickly can four spins write two records?

[Back to R84](../README.md) · [Exact calculation](check.py) · [Output](results.txt) · [Lean](Speed.lean) · [Axiom report](Lean-log.txt)

The fastest writer uses two full-strength links from the signal to **the same blank spin** and a half-strength link inside the blank. The link inside the signal can have any allowed strength, including zero. Switching links during the write cannot beat this static device.

## Problem and sharp answer

Start with signal pair 12 in either the singlet or any triplet state and blank 34 in a singlet. At a prescribed time, measure both original pairs' singlet/triplet labels. Success requires **both** answers to match the input label. Set $\hbar=1$ and allow only

$$
H=aP_{12}+bP_{34}+cP_{13}+dP_{14}+eP_{23}+fP_{24},
\qquad 0\le a,b,c,d,e,f\le J,\quad J>0,
$$

where $P$ swaps two spin-$`1/2`$ slots. The bound is per edge and simultaneous couplings are allowed. A Heisenberg convention with $\mathbf S_i\cdot\mathbf S_j$ uses $P_{ij}=2\mathbf S_i\cdot\mathbf S_j+I/2$, so the corresponding cap on the dot-product coefficient is $2J$.

The earliest perfect time and **all static minimizers** are

```math
T_*=\frac{\pi}{2\sqrt2 J},\qquad b=\frac J2,\quad a\in[0,J],
\qquad (c,d,e,f)\in\{(J,0,J,0),(0,J,0,J)\}.
```

The optimal worst-input success at any prescribed time $t\ge0$ is

```math
F(t)=\sin^2\!\left(\min\{\sqrt2 Jt,\pi/2\}\right).
```

With equal priors on the two labels, optimal average success is $(1+F(t))/2$. These optima include piecewise continuous time-dependent exchange in the same box. The bound excludes other interactions, additional spins, intermediate measurements and feedback. No entropy cost, timing source or physical realization follows from this model.

## Three coordinates suffice

Order the one-down basis by position of the down spin. Set

$$
A=(1,-1,0,0)/\sqrt2,\quad B=(0,0,1,-1)/\sqrt2,\quad
Z=(1,1,-1,-1)/2.
$$

$B$ is one triplet input with a singlet blank. All swaps preserve the subspace orthogonal to the equal-weight vector. There the two-triplet projector $(I+P_{12})(I+P_{34})/4$ is exactly $|Z\rangle\langle Z|$. Thus perfect recording requires $B\mapsto e^{i\phi}Z$. Applying the collective spin lowering operator divided by $\sqrt2$ once and twice gives two more orthonormal copies of the same three-dimensional dynamics. This covers every triplet input including superpositions. The singlet input is the product $D$ of two singlets and must return to its ray.

Write $g=c+d+e+f$, $u=c-d$, $v=e-f$, $h=(u-v)/2$, $w=(u+v)/\sqrt2$, $k=-(c+d-e-f)/\sqrt2$. Each one-down swap is $I-(e_i-e_j)(e_i-e_j)^T$ in coordinate unit vectors. In the order $A,B,Z$ this gives

```math
H_1=\begin{pmatrix}
-a+b+g/2 & h & k\\
h & a-b+g/2 & w\\
k & w & a+b
\end{pmatrix}.
```

## Speed limit

The squared norm of the coupling out of $B$ is $\Delta^2=h^2+w^2$. Its deficit from the maximum is a sum of nonnegative terms,

$$
2J^2-\Delta^2=(J^2-u^2)+(J^2-v^2)+(u-v)^2/4.
$$

It vanishes exactly at $u=v=\pm J$, which forces one of the two displayed cross-link choices.

For a normalized evolving state with amplitudes $\alpha,\beta,\zeta$ on $A,B,Z$, put $p=|\beta|^2$ and $q=2p-1$. The Schrödinger equation and Cauchy–Schwarz give

$$
|\dot p|=2|\mathrm{Im}[\bar\beta(h\alpha+w\zeta)]|
\le 2\Delta\sqrt{p(1-p)},\qquad
\dot q^2\le 4\Delta^2(1-q^2).
$$

Hence the angle $\theta=\arccos q$ can change by at most $2\sqrt2 J$ per unit time. To handle the endpoints rigorously, first differentiate $\arccos(rq)$ for $`0<r<1`$. Its speed is bounded by $2\Delta$ since $r^2(1-q^2)\le1-r^2q^2$. Integrate on each smooth interval, then let $r$ increase to one. Starting at $\theta=0$, reaching $Z$ requires $\theta=\pi$. At any earlier time $|\zeta|^2\le 1-p=\sin^2(\theta/2)$, proving the success bound.

## Equality and the signed candidate

For a static perfect transfer the input and target energies must coincide because $H$ is conserved. Thus $a-b+g/2=a+b$, or **$b=g/4$**, at any successful time. At the fastest time $\Delta=\sqrt2 J$ is necessary, so $g=2J$ and $b=J/2$.

For either extreme cross-link choice let $\sigma=u/J$. The singlet product obeys $HD=(J-a-b)D$, and $A$ decouples. On $B,Z$ the block becomes

```math
(a+J/2)I+
\begin{pmatrix}
J/2-b & \sigma\sqrt2 J\\
\sigma\sqrt2 J & b-J/2
\end{pmatrix}.
```

At resonance, $B$ evolves up to phase as $\cos(\sqrt2 Jt)B-i\sigma\sin(\sqrt2 Jt)Z$. This realizes the bound for $`t\le T_*`$ and preserves $D$ up to phase. For any later prescribed time choose a new static device with $J$ replaced by $\pi/(2\sqrt2 t)$. A fixed device oscillates and eventually erases its record.

The signed generator $K=P_{14}+P_{24}-P_{13}-P_{23}$ acts as $-2\sqrt2$ times the exchange of $B,Z$ and kills $D$. Its negative coefficients violate the box. Adding the uniform swap sum and rescaling yields

```math
H=\frac J2\left(K+\sum_{i<j}P_{ij}\right)+(a-J/2)P_{12}.
```

This is precisely the $\sigma=-1$ minimizer. The uniform sum acts as $2I$ on the three-dimensional block and vanishes on $D$. Interchanging the blank sites reverses $\sigma$. The records concern a label only. For example $Z$ is entangled across the two pairs and does not contain two copies of the initial triplet state.

### Can switching couplings tie the optimum in another way?

For a perfect write at $`T_*`$ the angle must increase at its maximum rate throughout. The same holds for equality in the success bound at any $`0<t<T_*`$. The deficit must then vanish almost everywhere. Thus $h=k=0$, $|w|=\sqrt2 J$ and $\alpha=0$. In the open time interval $\beta$ and $\zeta$ are nonzero. Saturating the imaginary-part bound forces $\bar\beta\zeta$ to be purely imaginary. Continuity prevents its imaginary part from changing sign, so $w$ must keep the same sign for $p$ to decrease. Finally,

$$
\frac{d}{dt}\mathrm{Re}(\bar\beta\zeta)=
-2(J/2-b)\mathrm{Im}(\bar\beta\zeta)
$$

forces $b=J/2$ almost everywhere. Only $a$ can vary freely, apart from changes on sets of times of measure zero.

## Failure controls

* If $c=d$ and $e=f$ then $\Delta=0$. The input $B$ cannot leave its ray. This includes the uniform Hamiltonian and the zero device.
* If $b=0$, the static resonance condition forces every cross-link to vanish. If $b=J$, it forces all four to equal $J$. Neither static device can write perfectly.
* With the extremal cross-links but a detuned blank the exact triplet success is $2J^2\sin^2(\Omega t)/\Omega^2$ where $\Omega^2=2J^2+(J/2-b)^2$. For $b=0$ or $J$ the maximum is $8/9$. This number refers specifically to the extremal cross-links.
* Simultaneous exchange is a supplied interaction. This calculation does not implement it through a single passage of four straight scattering lines or derive the couplings from a microscopic theory.

## Scope of verification

Run `python -B check.py` with SymPy. It constructs all six swaps on the full 16-state basis, verifies the three blocks and their projectors, tests the singlet product on both extremal families, and checks the rotating-frame evolution and failure controls by exact identities. `lean -j3 -DwarningAsError=true Speed.lean` with Mathlib checks seven results including the amplitude inequality, regularized angular bound, minimum time under the reduced assumptions, and the static equality constraints. The physical reduction and the argument classifying switching controls are given here in ordinary mathematics.

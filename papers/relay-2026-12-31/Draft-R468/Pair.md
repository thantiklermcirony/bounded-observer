# Same axes, different winding

**R468 · [Main result](Main.md) · [Two tests](Tests.md) · [Calculations](tick.py)**

## A known model as the target

Use the standard Pauli matrices $X,Y,Z$ with $XY=iZ$, in cyclic order. Put
$$
 A(k)=\left(\sum_j\cos k_j-2\right)I
      +i(\sin k_1 X+\sin k_2 Y+\sin k_3 Z),\qquad
 g(k)=A(k)/r(k)
$$
with $r$ the length of its four real coefficients. These are the lattice coefficients of [the model in §II of Wang et al.](https://arxiv.org/pdf/1408.5244#page=1) with $h=-2$ and $\delta=0$, here normalized as a unitary control map. See [context](Context.md). Put $a_i=1-\cos k_i$. The identity
$$
 r^2=1+2(a_1a_2+a_1a_3+a_2a_3)
$$
bounds $r$ between one and five. Each coordinate derivative of the unnormalized four-vector has length one. Dividing by $r$ and projecting tangent to the unit sphere gives speed at most one in each angle.

Use the boundary orientation of the unit sphere in the ordered real coordinates $(a_0,a_x,a_y,a_z)$. The preimage of $+I$ consists of the origin alone. A preimage must have all sines zero, and only that corner has positive scalar coefficient. The three-vector derivative at the origin is the identity. The degree is therefore **one**. The other seven corners map to $-I$. At the south pole the orientation is reversed, so the local signs there are three positive, three negative and one positive, classified by respectively one, two and three coordinates equal to $\pi$. Their sum is also one. The entire count includes the other end of the eigenphase interval. This is a control-space statement. It does not establish an isolated chiral particle in a static universe.

## A short product and a more deceptive one

Compare
$$
 V(k)=e^{ik_1 X}e^{ik_2Y}e^{ik_3 Z}.
$$
Each factor uses two opposite shifts. Along any single coordinate axis $g=V$ exactly at all phases. Both have linearization $`I+i\,k\cdot\sigma+O(|k|^2)`$ near the origin. Hence the leading eigenphase splitting is $2|k|$. This example uses a two-state crossing. It does not claim equality of every block or detector in the larger incidence construction of R467.

Define $P_S(t)=I+(e^{it}-1)(I+S)/2$ and $[A,B]=ABA^{-1}B^{-1}$. Let $a,b,c$ be these plates for $X,Y,Z$ on their respective coordinates. Set $u=P_{(X+Y)/\sqrt2}(k_2)$ and $v=P_X(k_3)$. Form
$$
 H(k)=V(k)[a,b][a,c][b,c][[a,u],v].
$$
At zero each commutator starts at second order or higher. Each also reduces to identity on the axes. At the corners, $P_S(\pi)=-S$. Each active pair contributes $-I$ because the matrices anticommute. The extra triple contributes $-I$ only when all three coordinates are $\pi$, since $[X,(X+Y)/\sqrt2]=iZ$. The signs then agree with $g$ at every corner. [Numerical checks](tick.txt) also show large disagreement between the corners.

## Why finite range cannot reproduce the target everywhere

Here is a direct two-state proof. It does not assume a factorization into shift layers. Take any output column $v(k)$ for a fixed unit input with values in $\mathbb C^2$, exactly normalized, whose entries are finite Fourier sums. Write it as $\sum_m c_m z^m$, $z_j=e^{ik_j}$. The product

```math
 \left(\sum_m c_m^* z^{-m}\right)\left(\sum_m c_m z^m\right)=1
```

holds on the torus. Coefficient uniqueness gives the same Laurent polynomial identity for all nonzero complex $z_j$, so the column never vanishes there.

Choose real $b$ so that a single exponent $`m_*`$ maximizes $b\cdot m$ on the nonzero support. Evaluate the column at $z_j=\exp(s b_j+ik_j)$ and normalize in the ordinary complex norm. As $s\to\infty$ this deformation converges uniformly to $`e^{im_*\cdot k}c_{m_*}/\|c_{m_*}\|`$. Indeed, dividing out the dominant positive real exponential leaves a finite sum of uniformly decaying corrections. Compactify the parameter interval by adding this limit. The limiting circle contracts in $S^3$ by rotating it into a fixed unit vector orthogonal to $`c_{m_*}`$. Thus the column has degree zero. This deformation proves a topological property. It need not be a sequence of allowed physical steps.

The target column $g(k)\psi$ has degree of magnitude one for any fixed unit $\psi$, since the map from unit quaternions to that column is a real orthogonal identification. Some output of $v$ must be **orthogonal** to it. Otherwise the nonzero overlap gives a continuous phase aligning the columns, after which their straight interpolation can be normalized without encountering zero. Multiplying a column by a continuous phase preserves its degree. In the $SU(2)$ completion with that first column this operation is right multiplication by $\mathrm{diag}(\lambda,\bar\lambda)$, which contracts in $SU(2)$ just as the circle above did.

Consequently neither $V$ nor $H$ can agree everywhere, even if an overall output phase is ignored. Every finite translation product has finite Fourier support. Additional unobserved states are harmless to this proof only when the two measured outputs for the input in question have full norm at every setting. [The postselection example](Selection.md) shows why this clause matters.

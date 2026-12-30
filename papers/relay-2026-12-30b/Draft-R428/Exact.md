# How to turn a bracket into an exact motion

**Daniel John Murray · Bounded Observer R428 · 30 December 2026 · Written proof for review**

[Guide](README.md)

A short sequence of switches can have the desired effect to leading order and leave a smaller unwanted rotation. A minimum-time argument for an exact target has to account for that remainder. Here two equal rotations on the outside of the sequence cancel it exactly.

## 1. The control contract and the result

Use Hermitian Pauli words, meaning signed tensor products of $I,X,Y,Z$. The available generators are specified one-site and two-site words of operator norm one. Either sign can be applied for a chosen duration. Write

$$
R_A(a)=e^{-iaA}.
$$

A primitive rotation costs $|a|$ in units with $\hbar=1$. The construction uses one generator at a time, with no drift, switching delay or charge for selecting its sign. Every inverse sequence costs the same as the forward sequence.

For a list of $m$ primitive words, repetitions allowed, define the left-nested bracket directions by

$$
P_1=A_1,\qquad P_j=\frac{[P_{j-1},A_j]}{2i},\qquad 2\le j\le m.
$$

Assume the last bracket is nonzero. At every step the two words must then anticommute, and $P_j=-iP_{j-1}A_j$ is another Hermitian Pauli word of norm one. The ordinary iterated commutator equals $(2i)^{m-1}P_m$.

**Claim.** For $m\ge2$ and $|\theta|<\pi/2$, the exact unitary $R_{P_m}(\theta)$ can be obtained in time at most

```math
\boxed{\displaystyle
  (5\cdot 2^{m-2}-2)\arcsin\!\left(|\sin\theta|^{1/m}\right)
  \ \le\ \frac{\pi}{2}(5\cdot 2^{m-2}-2)|\theta|^{1/m}.}
```

At most $2^{m+1}-3$ primitive rotations suffice. For $m=1$ use the original rotation. For zero angle do nothing. A negative target angle is obtained by inverting the entire positive construction. Section 4 improves the time constant for small angles.

The same upper bound applies if the given nonzero Pauli bracket has an arbitrary binary tree with $m$ leaves. The identity $[U,[V,W]]=[[U,V],W]-[[U,W],V]$ reduces the number of leaves in the right operand of each outer bracket. Once that operand is a leaf, recurse on the left operand. This expands the tree into left-nested brackets with the same multiset of leaves. At least one term is nonzero. Every nonzero term gives the same Pauli direction up to sign after normalization, since any reordering of a Pauli product changes it only by a sign. Choose one such term and set the sign of the target angle accordingly.

## 2. The three directions

Let $A,B$ anticommute, with $A^2=B^2=I$, and put $C=-iAB$. Then $C^2=I$ and $C$ anticommutes with $B$. Since $R_A(a)=I\cos a-iA\sin a$, direct multiplication gives

$$
R_A(a)R_B(b)R_A(-a)
=I\cos b-iB\cos(2a)\sin b-iC\sin(2a)\sin b .
$$

For $0\le a\le\pi/4$ and $0\le b<\pi/2$ choose

```math
g=\frac12\arctan\!\big(\cos(2a)\tan b\big),\qquad 0\le g\le b/2 .
```

Multiply on **both** sides by $R_B(-g)$. The $C$ term is unchanged because $R_B(-g)C=CR_B(g)$. The coefficient of $-iB$ becomes

$$
\cos(2a)\sin b\cos(2g)-\cos b\sin(2g)=0 .
$$

The scalar coefficient becomes $\cos b\cos(2g)+\cos(2a)\sin b\sin(2g)>0$. Unitarity therefore fixes the sign of the cosine, and the exact identity is

```math
R_B(-g)R_A(a)R_B(b)R_A(-a)R_B(-g)=R_C(c),
\qquad c=\arcsin\!\big(\sin(2a)\sin b\big).
```

As usual the rightmost factor acts first. This is equality of matrices including the phase. If $B$ is primitive and a pulse of angle $a$ about $A$ costs $T_A(a)$, the total cost is $2T_A(a)+b+2g\le2T_A(a)+2b$.

## 3. Choose the angles backwards

Take $0<\theta<\pi/2$, $u=(\sin\theta)^{1/m}$ and $b=\arcsin u$. Starting with $\theta_m=\theta$, set

```math
\theta_{j-1}=\frac12\arcsin\!\left(\frac{\sin\theta_j}{u}\right)
\quad\text{for }j=m,m-1,\ldots,2 .
```

This is well defined. If $\sin\theta_j\le u^j$, the quotient is at most $u^{j-1}$ and $0\le\theta_{j-1}\le\pi/4$. Thus $\sin\theta_{j-1}\le\sin(2\theta_{j-1})\le u^{j-1}$. The induction starts with equality. In particular $\theta_1\le b/2$.

Apply the identity successively with $A=P_{j-1}$, $B=A_j$, $a=\theta_{j-1}$ and the common $b$. It returns the angle $\theta_j$ exactly at every stage. Writing $T_j$ for the cost of the constructed sequence gives

$$
T_1\le b/2,\qquad T_j\le2T_{j-1}+2b,\qquad
T_m\le(5\cdot2^{m-2}-2)b .
$$

The second inequality in the claim follows from $\arcsin u\le\pi u/2$ by convexity and $\sin\theta\le\theta$. The number of rotations starts at one and at each step doubles and adds three. For two anticommuting primitive directions the formula costs at most $3\arcsin\sqrt{\sin\theta}$.

## 4. A smaller constant for a long bracket

Earlier pulses occur more often. Give them smaller angles. If the middle angle at level $j$ is $b_j$, the same cost recursion gives

$$
T_m\le w_1\theta_1+\sum_{j=2}^m w_j b_j,\qquad
w_1=2^{m-1},\qquad w_j=2^{m-j+1}\quad(j\ge2).
$$

Choose $0<\rho\le\pi/4$ and put

$$
s=2^{(m-1)/2}(\cos\rho)^{-(m-1)/m}u.
$$

Assume $s\le2\sin\rho$. Set $b_j=\arcsin(s/w_j)$ for all $j$, including a comparison angle $b_1$. They are at most $\rho$. Define

$$
M_j=(2\cos\rho)^{j-1}\prod_{k=1}^{j}\sin b_k .
$$

Then $M_m=\sin\theta$ since $\prod_{k=1}^m w_k=2^{(m-1)(m+2)/2}$. Also $M_1\le\sin\rho$ and $M_j/M_{j-1}\le\sin(2\rho)\le1$.

Run the backward recursion of Section 3 with denominator $\sin b_j$ at step $j$. If $\sin\theta_j\le M_j$, then the quotient is at most $`2\cos\rho\,M_{j-1}\le\sin(2\rho)`$. Hence $\theta_{j-1}\le\rho$ and

$$
\sin\theta_{j-1}
=\frac{\sin\theta_j}{2\cos\theta_{j-1}\sin b_j}
\le M_{j-1}.
$$

This gives $\theta_1\le b_1$. The chord bound for $\arcsin$ on $[0,\sin\rho]$ now yields

```math
T_m\le\sum_{j=1}^m w_j b_j\le\frac{\rho}{\sin\rho}\,m s .
```

For example $\rho=\pi/6$ gives the explicit sufficient time $`(2\pi/(3\sqrt3))m\,2^{(m-1)/2}u`$ whenever the corresponding $s\le1$. For fixed $m$ and each fixed $\rho$ the condition holds at all sufficiently small angles. Taking first the small-angle upper limit for the infimum time and then $\rho\downarrow0$ gives

```math
\limsup_{\theta\to0}\frac{T_{\inf}(\theta)}{|\theta|^{1/m}}
\le m\,2^{(m-1)/2}.
```

All pulse identities are exact before taking a limit. The calculation gives a sufficient time for one specified bracket. Minimal bracket length, a matching lower bound, robustness to timing errors and the physical availability of the signed controls each require separate arguments.

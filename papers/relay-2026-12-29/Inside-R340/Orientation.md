# A shared gap can still hide opposite orientation

**Bounded Observer · R340 · A conditional obstruction on a sphere of settings**

[Guide](README.md) · [Fixed contact](Clock.md) · [Numerical check](orientation.py) · [Results](orientation.txt)

An energy measurement can say how far apart two levels are. It misses the orientation of the eigenstates as the control goes round a sphere. Here one can allow a different contact in every direction and still obtain a restriction.

## The test

Use two qubit generators $A(p)=(T_Ap)\cdot\sigma$ and $B(p)=(T_Bp)\cdot\sigma$ with invertible real three-by-three coefficient maps. At every direction on a shell take one continuous matrix $V(p)$, commuting with $A(p)\otimes I+I\otimes B(p)$. Ask whether the **same coherent amplitude** from signs $(+,-)$ to $(-,+)$ can be nonzero everywhere. It may be a Hamiltonian matrix element or a unitary transition. The shell meets each positive ray continuously once. This is an additional continuum hypothesis.

**This is possible exactly when $T_B T_A^{-1}$ is a proper rotation.** First a nonzero matrix element requires equal gaps by equality of the two total energies. Even a nonempty open patch suffices for the quadratic identity $T_A^t T_A=T_B^t T_B$ by homogeneity. Thus the relative map is orthogonal. For determinant $+1$ one fixed change of basis on B aligns the axes and an ordinary swap works. The qubit implementation of a rotation by angle $t$ about $n$ is $\exp(-it n\cdot\sigma/2)$ by direct Pauli multiplication.

## Why a reversal costs zeros

If the determinant is negative, rotate B by a fixed proper rotation to make $B=-A$. Parametrize the shell by $n=T_Ap/|T_Ap|$. In the **same** eigenbasis of $n\cdot\sigma$ on both sides, the exchange is now from $|++\rangle$ to $|--\rangle$. These states both have total energy zero.

On the northern disk choose the normalized eigenvectors, with $c=\cos(\theta/2)$ and $s=\sin(\theta/2)$,

```math
|+_N\rangle=(c,e^{i\phi}s)^t,\qquad
|-_N\rangle=(-e^{-i\phi}s,c)^t .
```

On the southern disk choose $`|+_S\rangle=e^{-i\phi}|+_N\rangle`$ and $`|-_S\rangle=e^{i\phi}|-_N\rangle`$. Each pair is regular throughout its own disk. Thus the two expressions for the exchange amplitude on the equator obey

```math
f_S=e^{-4i\phi} f_N,\qquad f_N=\langle-_N,-_N|V|+_N,+_N\rangle .
```

If the amplitude never vanished, each boundary loop could be contracted to a nonzero constant through its own disk and would have winding zero. The displayed transition forces their windings to differ by four. For isolated zeros, choosing a separating great circle avoiding them and counting local winding with consistent orientation gives total index of absolute value four. Four simple zeros are possible in principle, as are fewer zeros with multiplicities or cancellation among additional zeros. The result gives no lower bound on the size of the affected patch for an instrument of finite resolution.

## A saturating example and an escape

For fixed unit $x$ write $N=n\cdot\sigma$, $X=x\cdot\sigma$ and

$$
P_0=(I+N\otimes N)/2,\qquad V_x=P_0(X\otimes X)P_0 .
$$

This acts only in the zero-energy pair and conserves the sum. Its exchange amplitude has modulus $1-(n\cdot x)^2$. It vanishes at precisely two poles of the $x$ axis, each a double zero. Replacing the second $X$ by a different, perpendicular Pauli axis $Y$ splits them into four simple zeros. The amplitude factors into two single-spin off-diagonal elements, each linear in the two local transverse coordinates to leading order at its own poles and nonzero at the other pair. For $x$ the third axis the two equatorial windings are $+2$ and $-2$. The unitary $\exp(-it V_x)$ has modulus of the transition equal to $\sin(t[1-(n\cdot x)^2])$ for $`0<t\le\pi/2`$, since the two diagonal entries in this sector coincide.

Randomly choose one of three orthogonal $x$ axes with equal weights and discard the label. The mean exchange probability is at least $4\sin^2(t)/9$ everywhere. Use concavity of sine on this interval and the mean square bound on the three numbers $1-n_i^2$, whose sum is two. Therefore a nonvanishing **count** across all settings is compatible with opposite orientation. The obstruction refers to one globally continuous amplitude with one specified pair of modes.

The winding argument is related to known topological obstructions to order parameters, including [Li and Haldane](https://arxiv.org/abs/1510.01730) and [Bobrow, Sun and Li](https://arxiv.org/abs/1810.08715). This application concerns a two-carrier contact. It does not identify those materials with the model or derive physical handedness. A finite menu can miss every zero. If instead a continuous contact extends to zero momentum and stays active there in the sense of [Clock](Clock.md), taking the limit of the conserved relation on each ray after division by its radius already gives a single fixed contact.

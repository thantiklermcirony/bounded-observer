# When do the operations inside a recorder become visible?

**R52 · A closed-path criterion and a test on four sites**  
[Guide](../README.md) · [Many copies](Many.md) · [Macroscopic correlations](Correlations.md) · [Interactive test](index.html) · [Finite algebra in Lean](Loop.lean) · [Numerical and rational checks](check.py) · [Output](results.txt)

A returning head on the original track follows a line in *history space*. Its return leg has a different index from its outward leg. That distinction matters. A genuine loop in the possible histories, where two routes lead to the same head state, changes the answer.

**Result.** In a finite class of positive graph Hamiltonians, the expectation of the expanding-branch scale rate at launch agrees with the empty computation precisely when every closed route from the launch vertex restores the input vector, including its phase. If a loop fails this test, the change in that expectation has a definite sign. A second result gives an ordinary head-position measurement that distinguishes two assumed gravitational laws within the model.

## 1. An entire computation can disappear from the scale equation

Let the vertices $v$ represent clock states. Attach a common finite internal space to each vertex. Take a connected undirected graph with positive weights $w_{uv}$, real vertex energies $d_v$, and directed unitary operations $U_{vu}$ for transitions from $u$ to $v$, with $U_{uv}=U_{vu}^\dagger$. Define a Hermitian Hamiltonian by
$$
 H_{vv}=d_v I,\qquad H_{vu}=-w_{uv}U_{vu}.
$$
Assume $H$ and its identity-operation counterpart $H_I$ are positive semidefinite. For example take a weighted graph Laplacian plus nonnegative potential. Fix the sign convention on hopping. On a chain the opposite sign can be obtained by alternating vertex phases. Start at $o$ with unit internal vector $\psi$.

On a tree define $W_v$ by composing the unitaries along the unique path from $o$ to $v$. Then $W_o=I$ and $H=W H_I W^\dagger$ with vertex-diagonal $W$. The equivalence works for arbitrary scale-dependent scalar coefficients with the same fixed gates. Thus an arbitrarily long sequence of reversible operations and a sequence of identity gates have identical clock statistics from that launch, even for the square-root evolution.

 
The computation survives in the internal state. Fixed pointer observables need not be preserved under $W$. This is the freedom behind the [memory-free alternative](../Trace.md). It applies only to the stated vertex energies and couplings. The work space must be energetically degenerate at each vertex or confined to such a sector. An energy cost depending on the value of a message breaks the premise.

## 2. The first disagreement is a closed walk

Let $\alpha>0$ exceed the largest eigenvalue of either Hamiltonian and set $T=\alpha I-H$. Then $T$ has nonnegative diagonal weights and nonnegative hopping weights times the unitaries. For each length $j$ the difference between the rooted $T_I^j$ and $T^j$ expectations is

```math
 D_j=\sum_{\gamma:o\to o,\ |\gamma|=j}
 w(\gamma)\big[1-\mathrm{Re}\,\langle\psi,U_\gamma\psi\rangle\big]
 =\tfrac12\sum_\gamma w(\gamma)\|U_\gamma\psi-\psi\|^2 .
```

Each wait at vertex $v$ has weight $\alpha-d_v$ and identity operation. Multiply weights and compose operations in path order. Expanding the matrix power proves the first equality, with reverse paths canceling the imaginary parts. Unitarity proves the second. [Lean](Loop.lean) checks the sum-of-squares step. Every $D_j$ is nonnegative. The first positive one occurs at the shortest closed walk that changes the actual input vector, including a nonzero relative phase. By triangular expansion the same length gives the first difference among rooted moments of $H$. This argument is related to unitary connections and path expansions of graph semigroups, as in [Güneysu, Milatovic and Truc](https://arxiv.org/abs/1306.6062).

At a fixed launch scale the positive expansion operator from the [reduced constraint](../Branch/README.md) has the form $\sqrt{aI+cH}$ with $a,c>0$. Its expectation difference, actual minus identity, is

$$
 \sqrt{a+c\alpha}\sum_{j\ge1} b_j
 \left(\frac c{a+c\alpha}\right)^j D_j,\qquad
 \sqrt{1-z}=1-\sum_{j\ge1}b_j z^j,\quad b_j>0 .
$$
This converges in norm since $0\le T\le\alpha I$. A single changed walk makes the difference strictly positive. If none change $\psi$, choose any spanning tree to define $W_v$. Every path to $v$ acts identically on $\psi$, by closing it with the reverse tree path. The span of $|v\rangle W_v\psi$ therefore carries the scalar graph dynamics. Agreement for **every** input is equivalent to identity transport on every loop. This is a comparison with the identity case. Arbitrary pairs of nontrivial gate assignments can still be indistinguishable.

## 3. Four sites and a sign in the order of two operations

Take a square with vertices $0,1,2,3$, unit weights and diagonal two. Launch at zero. Let the two length-two routes to vertex two apply the same operations in reverse order. Use the following controls.

- Commuting operations, for example two identities, give the ordinary four-cycle. The eigenvalues with multiplicity are $0,2,2,4$.
- Pauli $X$ and $Z$ anticommute. The two products differ by a minus sign. After choosing a tree basis this gives three ordinary edges and one reversed edge. The eigenvalues per internal component are $2-\sqrt2$ and $2+\sqrt2$, twice each.

Both have rooted energy mean two. Uniform diagonal weights of the Fourier modes, with a half shift for the reversed edge, give equal rooted moments through degree three. At degree four the ordinary square exceeds the reversed square by four. There are exactly two orientations of the shortest defective circuit.

Set the matter Hamiltonian equal to $\Omega x H$ with $\Omega=10^6$ and $\mathcal A=2\Omega$. There is no rest contribution from the workspace. This is a separate control with order-one active loading in the homogeneous constraint. It does not have the enormous population of the [meter example](../Branch/Meter.md).


In the mean-sourced law, $H$ commutes with the matter evolution. The mean expansion history is identical on the two squares, $h^2=(1+x^3)^2+x^4$. At launch the quantum-branch expectation of the rate for the reversed edge exceeds the ordinary one by
$$
 \frac{\sqrt{5-1/\sqrt2}+\sqrt{5+1/\sqrt2}}{2}
 -\frac{2+2\sqrt5+\sqrt6}{4}
 \simeq 0.000036073 .
$$
This is a derived rate operator in the reduced theory. An independent measurement law for that operator would require further assumptions.

## 4. Measure the position instead

Read the opposite vertex at log scale $Y=10\pi\sqrt5/\Omega$ from launch. For the reversed edge the probability is zero for both dynamics at every scale. The two-level spectrum makes every function of $H$ affine in $H$, and no direct edge connects zero to two.

For the ordinary square remove the phase of the central eigenvalue 2. The opposite-site probability for either generator is
$$
 P_2=\frac1{16}|e^{iA}+e^{-iB}-2|^2 ,
$$
where $A,B$ are the integrated positive generator gaps from 0 to 2 and 2 to 4. With $x=e^{-y}$ the two generators on energy $E$ are
$$
 g_{\rm mean}=\frac{\Omega x E}{\sqrt{(1+x^3)^2+x^4}},
 \qquad
 g_{\rm branch}=\frac{4\Omega}{x^3}\sqrt{(1+x^3)^2+x^4 E/2}.
$$
The first converts proper time to log scale. The second follows from the square-root constraint. The same input, matter Hamiltonian, clock and local test are used. Both laws are postulates.


Freezing only for a **bound**, the launch rates times $Y$ give $A_0=B_0=20\pi$ for the mean law and
$$
 A_0=40\pi\sqrt5(\sqrt5-2),\qquad B_0=40\pi\sqrt5(\sqrt6-\sqrt5)
$$
for the branch law. The true varying rates are controlled by their energy derivatives. These are $\Omega x/\sqrt{(1+x^3)^2+x^4 E/2}$ for the branch and the same expression at $E=2$ for the mean law. Their log derivatives in $y$ have absolute value at most one. The squared denominator is a positive sum of powers of $x$ with exponents between zero and four. At launch these derivatives in energy are at most $\Omega/2$. Integrating over the two energy intervals of width two and then over $y$ bounds each phase error by
$$
 \frac{\Omega Y^2}{2(1-Y)}<0.0026 .
$$
Here $e^y-1\le y/(1-Y)$ on the interval. Thus the mean amplitude is at most $0.0013$. The frozen branch phases lie within 0.361 and 0.281 radians of $21\pi$ and $19\pi$. Using $\cos t\ge1-t^2/2$ on the negative real part of the amplitude and subtracting $0.0013$ for the variation gives the following safe bounds.

| Opposite-site probability | Commuting | Anticommuting |
|---|---:|---:|
| Mean source | below 0.000002 | 0 |
| Expanding-branch generator | above 0.945 | 0 |

[The replay](results.txt) checks the spectral calculations, these inequalities and direct integration. A relative calibration error in the scale interval can accumulate over the many cycles. A single read after twenty half periods does not identify the generator among unrestricted alternatives. This test distinguishes the two specified laws at fixed settings. It has not been performed on a physical gravitational system. Programming the two generators into a simulator would test their implementations only.

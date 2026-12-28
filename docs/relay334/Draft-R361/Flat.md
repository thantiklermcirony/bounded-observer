[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Flat.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Can every flat world have the same empty energy?

**R361 · A finite counterexample and an obstruction at arbitrarily large sizes**

[Exact intervals](../../../papers/relay-2026-12-29/Draft-R361/flat.py) · [Enclosures](../../../papers/relay-2026-12-29/Draft-R361/flat.txt) · [Separate position-space calculation](../../../papers/relay-2026-12-29/Draft-R361/torus.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/torus.txt)

**A local rule cannot make these spectra agree.** Consider two periodic triangular networks. One closes after 4 steps along one axis and 12 along the other. The other closes after 6 and 8. Both have 48 vertices, 144 edges and 96 triangles. Every vertex has six neighbours. Either assigning a unit of room to each vertex or sharing it among the adjacent triangles gives the same local weights. So does **any** positive degree-only rule normalized at six that acts solely through those weights.

The total ground energies below are nevertheless different. This rules out exact equality across all finite flat networks for the stated fields. It does not rule out a common limiting energy per site. It leaves open a comparison of local defects at fixed global shape. No sign of gravity follows from this difference alone.

## 1. Physical input and Fourier calculation

Use the specified discrete model, with one unit of room for every regular site and face. Work on $\mathbb Z_m\times\mathbb Z_n$ with edges along $\pm(1,0),\pm(0,1),\pm(-1,1)$. These are abstract graph labels. A chosen regular triangular frame with angles $0,\pi/3,2\pi/3$ enters the spin operator. It is an input, not a derivation of spatial dimensions.

For the plain branch take the positive square root of the vertex graph Laplacian. For flow use the square root on the cubic dual graph scaled by $\sqrt{\kappa}$ with $\kappa=7.1$. Take one half the trace in each branch. For matter use the [Wilson convention](../../../papers/relay-2026-12-29/Inside-R360/Matter.md), with $W=0.816$, $r>0$, and minus half the trace of the absolute two-spin Hamiltonian. Use the chosen multiplicities 16 plain, 12 flow and 45 matter. These are assumed values in a model, with no claim that these are the observed field content or coupling constants of nature.

For periodic phases $x=2\pi i/m$, $y=2\pi j/n$, put

$$
t=6-2(\cos x+\cos y+\cos(y-x)),\quad
h=|\sin x+e^{i\pi/3}\sin y+e^{2i\pi/3}\sin(y-x)|^2 .
$$

The plain squared frequency is $t$. The two dual bands before scaling are $3\pm|1+e^{ix}+e^{iy}|$ from the two orientations of triangle. Their product is $t$ and their sum is six. Their two square roots add to $\sqrt{6+2\sqrt t}$. The two spin eigenvalues have opposite signs with magnitude $W\sqrt{r^2t^2/4+h}$ by summing the three forward hopping blocks with their adjoints. In a periodic spin frame the total contribution per momentum is therefore

$$
f_r(x,y)=8\sqrt t+6\sqrt{\kappa}\sqrt{6+2\sqrt t}
      -45W\sqrt{r^2t^2/4+h}.
$$

Sum this over all $mn$ momenta. Antiperiodic spin in either direction shifts the corresponding spin index by $1/2$ while leaving the two light branches periodic. The same spin boundary condition is used by all copies within a world.

## 2. A finite certificate

The table gives outward enclosures for $E_{4,12}-E_{6,8}$ with periodic spin. Energies are in the units of the model.

| Wilson parameter | Lower | Upper |
|---:|---:|---:|
| 0.5 | 6.04429640 | 6.04429665 |
| 0.7 | 5.39321044 | 5.39321069 |
| 1 | 4.91542371 | 4.91542396 |
| 1.4 | 3.96583599 | 3.96583623 |

At each parameter even allowing the spin boundary conditions to differ between the two worlds gives sixteen intervals excluding zero. The sign can change. For these 64 comparisons the smallest absolute separation exceeds 2.31. This is a statement about the four tested parameter values, with both systems at the same value.

The [certificate](../../../papers/relay-2026-12-29/Draft-R361/flat.py) encloses each cosine at the needed half angles using integer square roots and the cosine recurrence. Each sine is a complementary cosine. In $h$ the cross coefficients are exactly $1,-1,1$ in the order of the three pairs. All interval operations round outwards. The [second calculation](../../../papers/relay-2026-12-29/Draft-R361/torus.py) constructs the primal and dual incidence matrices and the complex spin hopping matrix in position space and checks all 32 individual spectra by sums of singular values. This floating-point test checks the implementation independently of the interval argument.

**Can someone inside tell?** For the unit adjacency matrix the diagonal of its fourth power counts four-step returns. It is 92 on the first graph and 90 on the second. Until that step they match. The two extra walks go around the short period in opposite directions. Normalization for a classical uniformly chosen step divides each by $6^4$. A quantum return amplitude generated by adjacency has the same moment in its fourth derivative. A calibrated clock and a return measurement are physical assumptions for reading it.

## 3. What survives on arbitrarily large regular graphs

This part uses periodic spin and any fixed $r>0$. Put $`M=\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)`$ and $\rho=\sqrt{(x,y)M(x,y)^T}$. The first nonconstant term of $f_r$ at zero is $c\rho$, where

$$
c=8+6\sqrt{\kappa/6}-45W\sqrt{3/2}<0.
$$

Indeed $t=\rho^2+O(\rho^4)$, $h=3\rho^2/2+O(\rho^4)$ and $r^2t^2$ starts at fourth order. This is the only singular momentum because $r>0$ and $t$ only vanishes at the origin of the period cell. The even Taylor terms of $t,h$ imply an expansion in polar coordinates with smooth angular coefficients. Through degree two it consists of a constant, $c\rho$ and a constant times $\rho^2$. Differentiating the remainder $j$ times gives $O(\rho^{3-j})$ for $j\le4$ by factoring the nonzero quadratic radial part inside each square root.

With Fourier coefficients normalized by $(2\pi)^{-2}$, for integer vector $k\ne0$,

```math
\widehat f_r(k)=-\frac{c}{2\pi\sqrt{\det M}}\,(k^TM^{-1}k)^{-3/2}
       +O(|k|^{-4}).
```

Here is a derivation. Subtract $c$ times the periodization of $\rho e^{-\rho}$. The difference has integrable fourth weak derivatives, since after smooth terms its fourth derivatives are $O(\rho^{-1})$ and the boundary terms around a shrinking circle vanish. Integration by parts four times along the larger coordinate of $k$ gives the stated remainder. For the subtracted function substitute $z=M^{1/2}(x,y)^T$. The Fourier integral of $e^{-a|z|}$ on the plane is $2\pi a(a^2+|\xi|^2)^{-3/2}$ for $a>0$. This follows by first integrating the radius in polar coordinates, then differentiating $`\int_0^{2\pi}(a+i|\xi|\cos t)^{-1}\,dt=2\pi/\sqrt{a^2+|\xi|^2}`$, obtained by the tangent half-angle substitution. Applying $-\partial_a$ at one gives $2\pi(2-|\xi|^2)/(1+|\xi|^2)^{5/2}$. The Jacobian and normalization supply the coefficient above.

Consider periods $(An,Bn)$ with $AB=1$ and integers $An,Bn$. Absolute summability permits averaging the Fourier series on the grid. Only frequencies that are multiples of the two periods survive. Thus the **total** energy has expansion

```math
E_{An,Bn}=n^2\widehat f_r(0)-\frac{c}{2\pi\sqrt3\, n}\,\mathcal S(A,B)+O(n^{-2}),
```

$$
\mathcal S(A,B)=\sum_{(i,j)\ne(0,0)}
[(Ai,Bj)M^{-1}(Ai,Bj)^T]^{-3/2}.
$$

The shape coefficient differs provably between two equal-size families. For $A=B=1$ the smaller eigenvalue of $M^{-1}$ is $1/3$. Count the $8k$ lattice vectors with largest coordinate magnitude $k$. This gives $\mathcal S(1,1)\le8\cdot3^{3/2}\sum_{k\ge1}k^{-2}<84$ using the integral bound on the sum. For $A=1/4,B=4$ just the two terms $(\pm1,0)$ give $2\cdot24^{3/2}>235$. Take $n$ through multiples of four. The difference of totals is positive for all sufficiently large $n$, at leading order independent of $r$. The [scaling check](../../../papers/relay-2026-12-29/Draft-R361/torus.txt) illustrates this limit.

For any fixed graph radius, every rooted neighbourhood on either graph is eventually the same triangular patch. Every additive energy correction determined by such a neighbourhood is then identical in total. The same holds for any bounded-radius room assignment that preserves the regular unit calibration and the stated operators. Even these local changes cannot cancel the finite shape difference universally. Changing the dispersion, adding fields with a compensated low-frequency slope, using global information or comparing only identical global periods are different questions.

## 4. Two readings of empty

A ground state at fixed Hamiltonian cannot supply net energy through a cyclic unitary operation on that system alone. Its mean energy is already minimal. This property holds separately for both worlds even if the minima differ. An operation that changes the geometry also changes the Hamiltonian. It needs its own dynamics and work accounting. Nor does the ground-state inequality guarantee that every flat web can coexist at zero cost.

This is why a rule about extracting no work from an empty state does not by itself entail equality of all flat finite ground energies. The difference per vertex in our two families goes to zero as $n^{-3}$. A local vacuum criterion or a comparison at fixed global shape remains viable. A mechanism that makes all geometries equivalent would need to explain how the observable returns above are compared.

Shape-dependent vacuum energy on flat tori is a familiar Casimir question. See [the toroidal field calculation](https://arxiv.org/abs/hep-th/9508086) and [work on Wilson fermions with compact lattice boundaries](https://arxiv.org/abs/2005.10758). The present calculation concerns the particular graph, multiplicities and allowed local changes stated here. No priority or gravitational detection is claimed.

[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Journey/Energy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A local quantum field and its contribution to expansion

[Journey](README.md) · [Accuracy](Accuracy.md) · [Shared dynamics](../Dynamics.md)

## 1. The sensing law

Use a periodic cube of comoving side $32A$, spacing $a=A/(1000M)$ and $A=10^{130}$. The tip is only $A/2000$ from home. Take three copies of the free noncompact lattice Maxwell field with orthogonal harmonic fluxes $d=b\kappa/A$ in fixed sectors. Sense the first copy. The lattice is a preferred regulator in this example.

In conformal variables put one real coordinate and electric momentum density on each positive link, with canonical momentum $a^3$ times the density. Use the sum of electric and forward-difference curl squares times $a^3/2$, imposing zero divergence of the electric field. The difference symbol is $(e^{ik_j a}-1)/a$. Its squared vector norm multiplies the transverse projector in the curl energy. Each nonzero momentum has two oscillator frequencies equal to
$$
\omega_k=(2/a)\sqrt{\sum_j\sin^2(k_j a/2)} .
$$
The proper excitation Hamiltonian is $H_\gamma/R$ with $H_\gamma=\sum\omega_k n_k$ summed over all copies and polarizations. We subtract the vacuum constant and retain all occupation numbers. The nonzero modes start in their joint vacuum. Harmonic energy enters separately.

For the fluctuating electric component $\mathcal E_l$ on a sensing link, ground variance and the diagonal transverse projector give
$$
\langle \mathcal E_l^2\rangle=\frac1{2(32A)^3}\sum_{k\ne0}\omega_k P_{xx}(k)
\le\frac{\sqrt3}{a^4}.
$$
This uses the full lattice bandwidth. A neutral hopping excitation controls an assumed unitary function of the local gauge-invariant momentum. Take smooth saturation $f$ equal to the identity on $[-9,9]$, derivative between 0 and 1 and constant on each side beyond $[-12,12]$, for example the integral of a smooth even cutoff. Set
$$
X_l=f\left(\frac{A(d+\mathcal E_l)}{\kappa R^2}\right).
$$

At fixed $R$ replace the operation by the one using $m=b/R^2$ and evolve the free field independently. On the vacuum tensored with **any** register state the difference of the unitaries, or their adjoints, has norm at most
$$
L=\frac{\pi N}{8}\frac{4A}{\kappa}\frac{2}{a^2}.
$$
Use the scalar Lipschitz bound inside spectral calculus and decompose in orthogonal $J_i$ sectors. The mean lies inside the identity region. Each bond plus its reverse maps the two positions to orthogonal outputs, with two identical lane copies. Its difference costs at most $M L$ on that subspace. There are three sensing bonds. Integration of the Schrödinger residual along the comparison state on the **actual metric history** costs
$$
\epsilon_{\rm field}\le 18 M L <10^{-8}.
$$
Only the comparison state needs to stay in the vacuum. The estimate in [Accuracy](Accuracy.md) includes any later consequences of that interaction for the quantum state. The metric history must still be controlled separately.

## 2. Apparatus energy and pressure

The dimensionless generator for the single-carrier sector, including the field excitations, is
$$
\mathcal H=K/R+U(R),\quad K=A H_\gamma,\quad U(R)=S I+T(R),\quad S=10^{10}M .
$$
Here $T$ contains all the Hermitian hoppings. Assign the memory and support their rest budget as part of $S$ and no additional pressure. This is an assumption about the complete effective apparatus. Construction and binding energy from underlying matter have yet to be accounted for.

Each hopping weight is below $M/2$ and every position has at most three neighbours. The block row bound gives $`\|T\|\le2M`$. Differentiating a sensing gate in $\log R$ costs at most $24\pi N/8$, since $|x f'(x)|\le12$. Norm differentiation is justified by bounded second log derivatives, uniform over the electric spectrum. Thus $`\|RT'\|\le10^9 M`$. For $h=\langle\mathcal H\rangle$,
$$
h\ge S-2M+\langle K/R\rangle,\qquad
|\langle R\partial_R\mathcal H\rangle|
\le10^9M+\langle K/R\rangle\le h .
$$
Initially $h=S$ since the carrier is at home and the field is in its vacuum sector. These bounds imply $|P_{\rm app}|\le\rho_{\rm app}/3$.

## 3. Backreaction

Use [the joint evolution](../Dynamics.md) with the three uniform fluxes included. The bound on pressure gives $h\le36S$ throughout the journey. For these values,
$$
A^2(\rho_{\rm flux}+\rho_{\rm app})R^6
\le 6\kappa^2\cdot9+36S\cdot27/(32^3 A^2)<6\cdot10^{-9}.
$$
The initial scalar strength can be chosen positive. The common proof yields $|\log(R/R_{\rm template})|<10^{-5}$ and $|R'/R|\le2$. The free propagator used in the residual comparison exists along that history. There is no independent clock input at the sensor.

The pressure here is a volume derivative. No spatial Einstein constraints are asserted. An undistorted packet needs calibrated hoppings over a large region. A lattice material whose dispersion changes significantly with expansion can give another answer.

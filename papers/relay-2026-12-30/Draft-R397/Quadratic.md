# The free generator forced by the records

**Daniel John Murray · R397 · Written reconstruction theorem**

[Network conditions](Network.md) · [Record probabilities](Changes.md) · [Small block construction](blocks.py) · [Results](blocks.txt)

The [network argument](Network.md) uses extra anticommuting signs. We remove them here and calculate the dimension and energies of each irreducible **physical** realization. The auxiliary signs do not count as physical degrees of freedom.

## 1. Result

Restrict to a physical irreducible block for $H,Q_1,\ldots,Q_m$. Draw an edge for $p_{ij}>0$ and take each connected component separately, including isolated vertices. In the next formulas $m$ denotes the size of that component and $A$ its signed matrix. Put
$$
 r=\mathrm{rank}(I-A),\qquad s=\mathrm{rank}(I+A),\qquad R=s+2r.
$$
For each component there are $R+m-1$ mutually anticommuting Hermitian signs. Different components commute. The component dimension and its contribution to the generator are
$$
 \boxed{d_c=2^{\lfloor(R+m-1)/2\rfloor},\qquad
 H_c=\tfrac{\mathrm i\omega}{2}\sum_{j=1}^{r} V_j W_j .} \tag{1}
$$
The $V_j,W_j$ are distinct members of the sign family in suitable coordinates. The total dimension is the product of the $d_c$. The generator is the sum of these contributions plus a scalar on the physical irreducible block. Multiple blocks may have arbitrary energy offsets and multiplicities.

This is a quadratic Majorana representation of a restricted motion. We make no claim of a particle for each sign, spatial locality or a microscopic fermion superselection rule. The common oscillation frequency is part of the data.

## 2. Transferring back to the physical operator algebra

Use the auxiliary construction in Network, denoting the original physical space by $\mathcal H$ and the auxiliary space by $G$. Choose a nonzero joint eigenprojection $E$ of the central matrices $C_{ij}$ in $\mathcal H\otimes G$. It determines the matrix $A$. Restrict the lifted operators to $E$. There the anticommutator inner products of $a_i(t)$ and $a_j(t')$ equal the entries of (3) of Network. Indeed at time zero the operators corresponding to $u_i,v_i,w_i$ are
$$
 \tfrac12(a_i+l_i),\qquad \tfrac12(a_i-l_i),\qquad b_i/\sqrt2 .
$$
Their Gram matrices are as stated there and mixed anticommutators vanish. If a real linear combination of the vectors is zero, the same combination of signs is Hermitian with square zero and therefore zero. This defines a well-defined Clifford map $\Gamma$ from their real span. Thus $`a_i(t)|_E=\Gamma(g_i(t))`$.

The individual physical questions need not preserve $E$. To handle this, choose a basis of $G$, set $\eta_i=\gamma_i^{\mathsf T}$ on a copy of $G$ and take the normalized vector $\Omega=\sum_j |j,j\rangle/\sqrt{\dim G}$. Since $(\gamma_i\otimes\eta_i)\Omega=\Omega$, the map
$$
 Ux=(E\otimes I)(x\otimes\Omega)
$$
intertwines every $Q_i(t)$ with $q_i(t)=\Gamma(g_i(t))\otimes\eta_i$. It also intertwines $H$ with $`(H\otimes I)|_E\otimes I`$. The map is nonzero since $`\mathrm{Tr}\,U^\dagger U=\mathrm{Tr}\,E/\dim G>0`$. Its squared modulus $U^\dagger U$ commutes with the original irreducible family and is a positive scalar times identity. Rescale to an isometry. The image is a reducing space for these Hermitian operators.

Consequently any identity constructed using sums and products of the $q_i(t)$ holds for the physical questions. The next step shows that the signs in (1) are such sums and products. No assumption that the external auxiliary space can be measured or built is involved.

## 3. Recovering the signs inside the physical space

Fix a component and a root label $o$. For any edge
$$
 [q_i(0),q_j(\tau)]/(2 A_{ij})=I\otimes\eta_i\eta_j .
$$
Multiplying along a path recovers $I\otimes\eta_i\eta_o$ for every vertex of the component. The choice of a representative signing affects orientations here. Multiplying $q_i(t)$ on the right by this recovered operator gives $\Gamma(g_i(t))\otimes\eta_o$. Their real span contains $\Gamma(x)\otimes\eta_o$ for every vector $x$ in this component's Gram space. In fact the two times $0,\tau$ recover the constant and cosine terms, and a quarter-period time recovers the sine term. This space has dimension $R$.

Take the following list of signs.
* The $R$ operators $\Gamma(x)\otimes\eta_o$ for an orthonormal basis of the component's Gram space.
* The $m-1$ operators $\mathrm i I\otimes\eta_j\eta_o$ for $j\ne o$ in the component.

They are Hermitian, square to identity and anticommute pairwise. Conversely they generate all $q_i(t)$ in the component by reversing the products above. Signs from distinct components commute because their Gram spaces are orthogonal and their index letters are disjoint. These assertions hold on the reducing image of $U$. In particular the sign operators are available on the original physical space as elements of the generated algebra. This is an algebraic statement. It does not assume that an experimenter has circuits to implement them.

## 4. Why no other generator remains on the block

Take the first $R$ signs in the basis of the stationary directions and the rotating planes. In each plane put $V_j=\Gamma(e_j)\otimes\eta_o$, $W_j=\Gamma(f_j)\otimes\eta_o$, using the basis in Network. The two root letters cancel in their product. Thus (1) generates exactly the observed rotations of all $q_i(t)$. The operator $H-\sum_c H_c$ commutes with every $Q_i(t)$ since the two generators give the same derivative at every time. It therefore commutes with the sign algebra just recovered, including every $H_c$, and so also with $H$. Physical irreducibility makes the difference a scalar.

For clarity, $n$ anticommuting signs on an irreducible complex space have dimension $2^{\lfloor n/2\rfloor}$. Split off the first two as $X,Z$, and write every remaining sign as $Y$ times a sign on the multiplicity, by anticommutation with $X,Z$. The new signs anticommute again. Continue until only a possible single scalar sign remains. The last sign permits two orientations when $n$ is odd. The same splitting leaves all other commuting components on the multiplicity. There is no remaining nontrivial multiplicity in an irreducible block. This proves the dimension in (1). Conversely one can use these signs directly, reversing section 3 to build the physical questions with either available orientation, as in [the block check](blocks.py).

## 5. A quantity with a thermal meaning

Write $r_{\rm tot}=\sum_c r_c$, $d=\prod_c d_c$ and $\langle H\rangle_0=\mathrm{Tr}(H)/d$. The signs $\mathrm i V_j W_j$ are commuting Hermitian involutions. Each $V_j$ flips exactly its own sign by conjugation. Therefore all $2^{r_{\rm tot}}$ simultaneous sign assignments have equal multiplicities. For $k=0,\ldots,r_{\rm tot}$ the centered energies and degeneracies are
$$
 E_k=\tfrac\omega2(2k-r_{\rm tot}),\qquad
 m_k=\frac{d}{2^{r_{\rm tot}}}\binom{r_{\rm tot}}{k}.
$$
For every real $\beta$ this yields

```math
 \boxed{\frac1d\mathrm{Tr}\,e^{-\beta(H-\langle H\rangle_0 I)}
 =\cosh(\beta\omega/2)^{r_{\rm tot}}.} \tag{2}
```

[Changes](Changes.md) proves that $r_{\rm tot}$ is the **largest possible number of simultaneous answer changes** at the half-period in a full joint observation. It is a support bound, which can be very hard to estimate from finite samples. This is a prediction about the spectrum. A claim that a physical state is thermal requires additional evidence.

The representation uses standard Clifford algebra and rotations of Majorana signs. Related work includes [Bravyi on fermionic linear optics](https://arxiv.org/abs/quant-ph/0404180) and [Chapman and Flammia on solvable spin Hamiltonians](https://arxiv.org/abs/2003.05465). The specific problem here starts with time-dependent comparison records and a finite quantum representation. No assertion of priority is made.

The reconstruction, including the return from the auxiliary calculation to physical operators, is a written proof awaiting independent review. The [finite examples](blocks.txt) cover pairs and triangles. The Lean proofs address earlier algebraic steps as stated in the [guide](README.md).

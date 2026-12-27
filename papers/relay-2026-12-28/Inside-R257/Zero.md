# A unit of winding with no gap closing

**Daniel John Murray · Bounded Observer · R257 · Interacting graph · Research in progress**

[Study guide](README.md) · [Occupation calculation](zero.py) · [Reproduce the checks](Checks.md)

Imagine observing every one of the sixteen fermion modes on a graph. Vary three fluxes around a small sphere of settings. The zero-frequency response has a subspace with Chern number of magnitude one. Yet the exact ground state is the **same vector at every setting**, with a positive lower bound on every excitation energy.

The mechanism is cancellation. Adding a fermion and removing one contribute with opposite signs at zero frequency. On two particular combinations of the probes they cancel exactly at the centre of the sphere. The added fermion can also leave the central site in a different internal state. Directly inserting a fermion on an outer site never prepares that combination.

## 1 · Graph, charge and conventions

There are seven vertices. A hub has four spinless fermion modes $a_1,\ldots,a_4$. Each of three triangles shares the hub and has two other vertices $x_j,y_j$, each with two modes. Order the hub modes first, then the outer modes $c$ in groups $(x_{j1},x_{j2},y_{j1},y_{j2})$. All sixteen modes are canonical and carry unit charge. The conserved number $\widehat N$ counts occupied modes.

The connected graph has nine edges and three independent loops. In a fixed gauge the hop from $y_j$ to $x_j$ has multiplier $e^{i\phi_j}$ and its reverse has the complex conjugate. The other two edges of each triangle have fixed matrix amplitudes. The parameter is $\phi\in(\mathbb R/2\pi\mathbb Z)^3$. There is no assumption about lengths or angles in physical space.

The energy origin and chemical potential are zero. In the one-fermion Green matrix use positive pole positions for adding a particle and negative pole positions for removing one. The occupied space of $-G(0)^{-1}$ is the **positive** spectral space of $G(0)$ where the inverse exists. For its projector $\Pi$ use

```math
 \nu=\frac{1}{2\pi i}\int\mathrm{tr}(\Pi\,d\Pi\wedge d\Pi)
```

with outward orientation in the ordered coordinates $(\phi_1,\phi_2,\phi_3)$. Reversing the orientation or the Chern sign convention reverses the reported signs.

## 2 · An explicit local interaction

In the hub Fock space write $|ij\rangle=a_i^\dagger a_j^\dagger|0\rangle$ for $`i<j`$. Set
$$
 |\Omega\rangle=\frac{|12\rangle+|34\rangle}{\sqrt2},\qquad
 |\Xi\rangle=\frac{|12\rangle-|34\rangle}{\sqrt2}.
$$

The vectors $`|A_i\rangle=\sqrt2\,a_i^\dagger|\Omega\rangle`$ are an orthonormal basis of the hub's three-particle sector. Each is a different occupation word up to sign. The vectors $`\sqrt2\,a_i|\Omega\rangle`$ likewise form an orthonormal basis of its one-particle sector. Define
$$
 b_i=|\Xi\rangle\langle A_i|,\qquad
 P_A=\sum_{i=1}^4|A_i\rangle\langle A_i|,\qquad
 U=I_{\rm hub}-|\Omega\rangle\langle\Omega|-P_A .
$$
The $b_i$ are odd hub operators. Each lowers the hub charge by one and acts only on a specified internal transition. They satisfy $\sum_i b_i^\dagger b_i=P_A$. They need no extra fermion modes.

Use the Pauli matrices $\sigma_1,\sigma_2,\sigma_3$ in $X,Y,Z$ order. With $I_2$ the two-dimensional identity define

```math
 R_j=\begin{pmatrix}0&e^{i\phi_j}I_2\\e^{-i\phi_j}I_2&0\end{pmatrix},
 \qquad
 V_j=\frac14\begin{pmatrix}I_2&i\sigma_j\\0&0\end{pmatrix}.
```

Each $V_j$ is four by four. Set
$$
 A=\mathrm{diag}(73/64,73/64,2,2),\qquad
 V=(V_1\ V_2\ V_3),\qquad
 D_0=\bigoplus_{j=1}^3(2I_4+R_j).
$$
The Hamiltonian on the full $2^{16}$-dimensional Fock space is

```math
 \widehat H=U+\gamma^\dagger M\gamma,\qquad
 \gamma=\begin{pmatrix}b\\c\end{pmatrix},\qquad
 M=\begin{pmatrix}A&V\\V^\dagger&D_0\end{pmatrix}.
```

Here the hub term means $U\otimes I_{\rm out}$. The quadratic expression denotes $\sum_{r,s}\gamma_r^\dagger M_{rs}\gamma_s$. The matrix $M$ is a coefficient matrix. Diagonalising it as a free Hamiltonian would give the wrong model. In particular $b^\dagger Vc$ transfers charge through an interaction conditioned on the hub state. Every term acts at a vertex or on an edge. Under a local charge rotation the $b_i$ transform with the same phase as the hub annihilators. Thus changing the distribution of link phases by a vertex gauge transformation is legitimate.

## 3 · Gap in the entire many-body spectrum

Let $P=\mathrm{diag}(1,1,0,0)$ on the four hub labels. Since $R_j^2=I_4$ and $VV^\dagger=3P/8$,
$$
 D_0\ge I,\qquad A\ge I,\qquad
 M\ge gI,\qquad g=1-\frac{\sqrt6}{4}>0 .
$$
The off-diagonal part of $M$ has norm $`\|V\|=\sqrt6/4`$. Positivity of the coefficient matrix gives an operator inequality even for the noncanonical $b_i$. Apply the matrix inequality to the column of vectors $\gamma_s|\psi\rangle$ for arbitrary $|\psi\rangle$. With $\widehat N_{\rm out}=\sum_\alpha c_\alpha^\dagger c_\alpha$ this gives
$$
 \widehat H\ge U+g(P_A+\widehat N_{\rm out})
 \ge g\big(I-|{\cal O}\rangle\langle{\cal O}|\big),\qquad
 |{\cal O}\rangle=|\Omega\rangle\otimes|0_{\rm out}\rangle .
$$
For the last inequality, every other hub state pays through $U$ or $P_A$, and any outer occupation costs at least $g$. Both $U$ and every component of $\gamma$ annihilate $|{\cal O}\rangle$. This proves uniqueness, total ground charge two and a gap at least $g$ **for every flux and in all charge sectors**.

## 4 · The full Green matrix

Let $f=(a,c)$ denote the physical canonical operators. Write $X_+$ for the matrix of columns $f_i^\dagger|{\cal O}\rangle$ and $X_-$ for the columns $f_i|{\cal O}\rangle$. Let $H_3,H_1$ be the actual Hamiltonians in those number sectors. For complex frequency $z$ off the poles use
$$
 G(z)=X_+^\dagger(zI-H_3)^{-1}X_+
 +\left[X_-^\dagger(zI+H_1)^{-1}X_-\right]^T .
$$
The transpose exchanges the removal indices. All removal states reached by these probes have energy one and lie on the hub. Their contribution is $I_4/[2(z+1)]$ on that block.

Adding on an outer site leaves the hub in $|\Omega\rangle$. The corresponding subspace is invariant with matrix $D_0$, since $b_i|\Omega\rangle=b_i^\dagger|\Omega\rangle=0$. Adding on the hub gives $|A_i\rangle/\sqrt2$ with empty outer sites. The subspace spanned by the four $|A_i\rangle$ with empty outer sites and the twelve states $c_\alpha^\dagger|\Xi,0_{\rm out}\rangle$ is invariant with matrix

```math
 \begin{pmatrix}A&V\\V^\dagger&D_0+I\end{pmatrix}.
```

The extra unit is the energy of $|\Xi\rangle$ under $U$. The off-diagonal signs follow from $b_i^\dagger c_\alpha c_\alpha^\dagger|\Xi,0_{\rm out}\rangle=|A_i,0_{\rm out}\rangle$. The two invariant addition subspaces are orthogonal. In particular the twelve intermediate states with hub $\Xi$ are present even with **every canonical outer probe** included.

Write $\mathbf s=(\sin\phi_1,\sin\phi_2,\sin\phi_3)$ and $S=\mathbf s\cdot\boldsymbol\sigma$. On the first two hub labels
$$
 V_jV_j^\dagger=I_2/8,\qquad
 V_j R_j V_j^\dagger=(\sin\phi_j)\sigma_j/8 .
$$
The remaining two rows vanish. Eliminating the $\Xi$ states gives the following two by two matrix and full response, wherever the indicated inverses exist,
$$
 W(z)=(z-73/64)I_2-\frac{3(z-3)I_2+S}{8((z-3)^2-1)},
$$
$$
 G(z)=
 \frac12\left(W(z)^{-1}+\frac{I_2}{z+1}\right)
 \oplus \frac12\left(\frac{1}{z-2}+\frac{1}{z+1}\right)I_2
 \oplus (zI_{12}-D_0)^{-1}.
$$
At zero frequency this reduces to
$$
 \boxed{G(0)=
 \frac12\big[I_2-(I_2+S/64)^{-1}\big]
 \oplus I_2/4\oplus(-D_0^{-1}).}
$$
The choice $73/64$ cancels the constant part of the active response at $\mathbf s=0$. It is an engineered parameter choice.

## 5 · What winds and how robustly?

For an eigenvalue $\lambda=\pm|\mathbf s|$ of $S$, the active eigenvalue of $G(0)$ is $\lambda/[2(64+\lambda)]$. Its sign agrees with that of $\lambda$. The other two hub eigenvalues are positive constants, and the entire outer block is negative. Thus the only varying occupied subspace is the positive line of $S$ with projector
$$
 \Pi_+=\frac12(I_2+\widehat{\mathbf s}\cdot\boldsymbol\sigma).
$$
The Pauli multiplication rule gives

```math
 \nu=\frac1{4\pi}\int
 \widehat{\mathbf s}\cdot(\partial_u\widehat{\mathbf s}\times
 \partial_v\widehat{\mathbf s})\,du\,dv
```

in oriented surface coordinates, summed over patches. This is the degree of the unit direction of $\mathbf s$.

There are eight isolated double zeros, indexed by centres $`\phi^*`$ with each coordinate zero or $\pi$. The derivative of $\mathbf s$ there is diagonal with entries $`\cos\phi^*_j`$. An enclosing sphere of radius $\pi/2$ in the local flux coordinates has

```math
 \nu=\prod_j\cos\phi_j^* .
```

Indeed each component of $`\sin(\phi^*+\delta)`$ can be deformed to $`(\cos\phi^*_j)\delta_j`$ by straight interpolation without a common zero on the sphere. The eight signs sum to zero. The ground-state line has zero Chern number on every surface because it has one constant normalized vector.

**A finite margin.** On that sphere $|\sin\delta_j|\ge 2|\delta_j|/\pi$, so $|\mathbf s|\ge1$. Every eigenvalue of $G(0)$ has magnitude at least $1/130$. Any continuous Hermitian error with operator norm strictly below $1/130$ uniformly over the sphere leaves the occupied index unchanged by straight interpolation. Preserving the surface index need not keep a double zero at precisely the same point. A finite list of readings without an interpolation bound cannot certify this uniform error.

## 6 · When does the hub first detect a loop?

Expand the active hub block at large $|z|$ as $\sum_{r\ge0}M_r/z^{r+1}$. The same coefficients give the derivatives $(-i)^r M_r$ at time zero of the ground-state anticommutator matrix $`\langle\{f_i(t),f_j^\dagger\}\rangle`$ on these two labels, in units $\hbar=1$. With $a=73/64$ the first four are
$$
 M_0=I_2,\qquad M_1=(a-1)I_2/2,\qquad M_2=(a^2+3/8+1)I_2/2,
$$
$$
 M_3=\tfrac12\big[(a^3+2a(3/8)+9/8-1)I_2+S/8\big].
$$
In three steps the added particle can leave the hub, cross the flux link and return through the other edge. The first and second time derivatives of the hub record are blind to that circuit. Probes on the outer vertices have different access.

## 7 · Independent occupation calculation and limits

Run [zero.py](zero.py) with Python and NumPy, with assertions enabled.

~~~console
python -B zero.py
~~~

The calculation constructs all 16, 120 and 560 occupation words in the one-, two- and three-particle sectors respectively. It evaluates $\gamma^\dagger M\gamma$ by pairing actual lowering amplitudes through each intermediate word. Outer fermion operations include the sign from every occupied earlier orbital, including the hub. The code separates connected components using exact zero entries in the assembled matrices. At the generic test flux the largest block has size 26.

The script diagonalises every block, obtains the ground vector and uses canonical insertion and removal to compute the full Lehmann sum. At fifteen flux settings it checks the ground state, sector lower bounds, summed canonical residues, $G(0)$, $G(i)$ and the four active moments to numerical tolerance $2\times10^{-11}$. These three sectors exhaust the single-particle response from the charge-two ground state. The proof in section 3 supplies the bound for all the other sectors.

As a separate numerical orientation check, take the six coordinate vertices on the sphere and an orthonormal frame for the three positive eigenvectors of the full $G(0)$ at each vertex. For an outward-oriented triangular face with frames $A,B,C$, sum the phases of $\det[(A^\dagger B)(B^\dagger C)(C^\dagger A)]$ over the eight faces and divide by $2\pi$. The results are $+1$ at the origin and $-1$ at $(\pi,0,0)$. The analytical degree calculation supplies the continuous-surface result.

The graph has a finite many-body gap and no zero-energy particle pole. Its response index comes from a zero. This example uses adjusted energies and charge transfer conditioned on a local many-body state. It leaves open the analogous question under a restriction to canonical bilinear hopping with only density interactions. It makes no inference about propagating particle species in space.

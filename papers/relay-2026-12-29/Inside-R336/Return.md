# A wave-speed ratio from what comes back

**Daniel John Murray · Bounded Observer · R336 · Mathematical draft for review**

[Study guide](README.md) · [Finite walk](Walk.md) · [Independent simulations](resonance.py) · [Results](resonance.txt)

## 1. Question and answer

A pulse can move between a link and either of its endpoints, or between the link and either of the triangular faces that touch it. Can a reader predict how quickly signals travel at long wavelengths using just the first step and what comes back?

There are no input site positions, angles, lengths or wavelengths in the reader. The **connectivity and topology** are supplied. Two conditions on the dynamics replace the reciprocal weights assumed in [R331](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Winding.md).

1. The two paths of length two from a vertex to an incident face cancel in amplitude.
2. At least one vertex has nonzero stationary weight.

Let $h_i,h_f,p_e$ be the stationary spectral weights at vertex $i$, face $f$ and edge $e$. They are diagonal entries of the orthogonal projection onto the zero eigenspace. They can be isolated by a coherent frequency filter. Ordinary time averages of return intensities give a different quantity. Let $s_{ei},s_{ef}$ be one-step transition probabilities of the finite walk between encoded ports. Equivalently one may use the coefficients of $t^2$ in the corresponding short-time transition probabilities with one common time unit.

On any edge choose either endpoint $i$ and either incident face $f$. Form

$$
L_e^2=p_e\sqrt{\frac{h_f s_{ef}}{h_i s_{ei}}}.
$$

For each triangular face put $a,b,c$ equal to its three **squared** readings $L_e^2$. Compute

$$
R=\frac14\sum_{\text{faces}}\sqrt{2(ab+bc+ca)-a^2-b^2-c^2}.
$$

**Theorem.** For the finite connected simplicial torus and incidence-only Hermitian dynamics below, both endpoint and face choices give the same answer. These readings are the squared edge lengths of a flat periodic triangulation. The dimensionless total $R$ is exactly the long-wavelength **face speed divided by vertex speed** in every common direction on the periodic cover. The same lengths determine the probabilities that local readings fall in the middle under the stationary isotropic probe of [Records](Records.md).

The two speeds agree precisely when $R=1$. Pooling the local readings to compute the total requires a network-wide record. The experiment needs time for a pulse to explore the network.

[Bands](Bands.md) weakens the second condition for periodic propagation. It also describes a route using just the one-step magnitudes, topology and the first condition when computation on a signed copy is allowed.

## 2. Recover the dynamics up to changes of phase

Each vertex, edge and face has one complex amplitude. The generator, in that order, is

```math
\mathcal H=
\begin{pmatrix}
0&X^\dagger&0\\
X&0&Y\\
0&Y^\dagger&0
\end{pmatrix}.
```

The entries of $X,Y$ are arbitrary nonzero complex numbers exactly on the stated incidences. All other entries vanish. The zero diagonal and absence of other couplings matter.

The first condition is $X^\dagger Y=0$. It can be tested through the vanishing two-step vertex-to-face block in the encoded walk. Since the column spaces of $X,Y$ are orthogonal, $Xu+Yv=0$ implies $Xu=Yv=0$. By the second condition a nonzero $u$ solves $Xu=0$. Each row connects two endpoints with nonzero coefficients. Connectivity propagates nonvanishing and implies uniqueness up to a scalar.

Choose vertex phases so $u_i=\sqrt{m_i}>0$. Orient edges arbitrarily and write $B$ for the edge-by-vertex difference matrix. The two entries of an edge row multiplied by their endpoint reference amplitudes are opposite. Rephase each edge so $X=C^{1/2}B M^{-1/2}$ for positive diagonal $M$ with entries $m_i$ and positive diagonal $C$ with entries $c_e$.

Let $D$ be the edge-by-face matrix of coherently oriented face boundaries, so $B^tD=0$. Cancellation at the three corners of each face $f$ forces $\sqrt{c_e}Y_{ef}$ to be one common nonzero complex number times $D_{ef}$. Rephase the face and write this number as $1/\sqrt{n_f}$. With $N$ diagonal this gives

$$
X=C^{1/2}B M^{-1/2},\qquad Y=C^{-1/2}D N^{-1/2}.
$$

The [single-face Lean proof](Inverse.lean) checks the local algebra. This proves reciprocity and a face reference at once.

Write $M_0=\sum_i m_i$, $N_0=\sum_f n_f$. The vertex and face zero modes have squared normalized amplitudes $h_i=m_i/M_0$ and $h_f=n_f/N_0$. On the edges the zero space is the orthogonal complement of the two column spaces. Its dimension is

$$
|E|-(|V|-1)-(|F|-1)=2-\chi.
$$

On a connected closed orientable surface this trace of the edge return projector counts twice the genus under our assumptions. The two-dimensional space used next comes from this count for a torus. The topological class remains a premise.

The first-step probabilities are $s_{ei}=c_e/(m_i\Lambda^2)$ and $s_{ef}=1/(c_e n_f\Lambda^2)$ for a common walk scale $\Lambda$. The products $h_i s_{ei}$ and $h_f s_{ef}$ are independent of the chosen endpoint and face. Their product is even independent of the edge. In particular

```math
L_e^2=\sqrt{M_0/N_0}\,p_e/c_e .
```

The freedom $C\mapsto qC$, $M\mapsto qM$, $N\mapsto N/q$ changes neither the generator nor this reading. [Speed.lean](Speed.lean) checks the cancellation and area scaling.

## 3. The stationary signal supplies a triangle

The proof uses periods as an intermediate construction. The reader needs none of them. Orient two generating loops with intersection one. Let the columns of $H$ be real edge differences of unit periods chosen to minimize $\sum c_e x_e^2$. Such representatives exist uniquely by adding a vertex gradient to any closed representatives and minimizing a positive quadratic form modulo constants. Then

$$
D^tH=0,\qquad B^t C H=0,\qquad G=H^t C H>0 .
$$

Put $Z=H G^{-1/2}$. In the real gauge the columns of $C^{1/2}Z$ are an orthonormal basis of the edge zero space. Hence

```math
\Pi_E=C^{1/2}ZZ^t C^{1/2},\qquad p_e=c_e\,|Z_e|^2 .
```

Reversing the gauge conjugates the projection by edge phases and preserves its diagonal. Every triangular boundary sums to zero in $Z$. Integrating along paths on the universal cover gives positions with two independent period translations, the rows of $G^{-1/2}$. Each vertex is a positive weighted average of its neighbours by the second equation. These triangles have consistent orientation without folds. Here we invoke [Luo, Wu and Zhu, Theorem 1.3](https://arxiv.org/pdf/2107.05159). Apply that result first to $H$ on the unit-period torus. The affine edge map is homotopic to the original marking by equivariant interpolation of the lifts and satisfies positive balance. Then the invertible linear map $G^{-1/2}$ preserves the embedding. This application needs the simplicial torus assumption. Total signed area alone would not justify using an unsigned sum on a folded map.

The fundamental area of this developed drawing is $1/\sqrt{\det G}$. The inferred lengths $L_e$ differ from $|Z_e|$ by the common factor $(M_0/N_0)^{1/4}$. The expression under the square root in the reader is sixteen times the squared area of its face. Therefore

$$
R=\sqrt{\frac{M_0}{N_0\det G}} .
$$

The drawing is a representation of stationary pulse data in the two-dimensional real signal space. Nothing requires the physical implementation to be laid out in that plane.

## 4. Why the area measures a speed ratio

Lift the same periodic couplings to the common covering space. For a small real two-vector $\theta$, translating by the two marked periods multiplies a wave by the phases $e^{i\theta_j}$. In the real gauge the vertex and face branches of $\mathcal H^2$ decouple. In a twisted sector use the same lift for both endpoint and face incidences at each edge. Corner cancellation persists because the short loops enclose no period. Shifts of individual cell representatives are changes of phase only.

On the dual graph let $`H_*`$ be the minimizing closed unit-period cochains in the same marking, with conductances $C^{-1}$. Align the dual edge from right to left across its primal edge. By intersection on the oriented torus,

```math
H^t H_* = J,\qquad
J=\pm\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
```

Indeed the crossing sum annihilates gradients against closed cochains. On integer classes it is the intersection of the corresponding transverse cycles, which on a marked torus has the displayed matrix. Now $CH$ is dual closed and dual balanced, so $`H_*=CH G^{-1}J`$. Hence

```math
G_*=H_*^t C^{-1} H_*=J^tG^{-1}J=G/\det G .
```

For detail on the pairing and the winding calculation see [R331](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Winding.md) and the related [discrete period work](https://arxiv.org/abs/2506.02317).

For example, in the vertex sector the lowest squared frequency minimizes the quotient of $\sum_e c_e|e^{i w_e\cdot\theta}x_j-x_i|^2$ by $\sum_i m_i|x_i|^2$, where $w_e$ is the cell displacement on the cover. At zero its minimizing mode is simple and constant by connectivity. Along a ray $\theta=t\xi$ the finite Hermitian eigenpair has a smooth branch near zero. Normalize the vector to start at one. Its first correction $t(a+i b)$ contributes at order $t^2$ the energy of $Ba$ plus that of $w\xi+Bb$. The minimum is $\xi^tG\xi$ by definition of $H$, attained to this order by taking $a=0$ and the minimizing $b$ as a trial vector. The same calculation on the dual gives

```math
\omega_v^2(t\xi)=t^2\xi^tG\xi/M_0+o(t^2),\qquad
\omega_f^2(t\xi)=t^2\xi^tG_*\xi/N_0+o(t^2).
```

For any common nonzero direction $\xi$ their positive linear slopes have ratio $R$, as claimed. The variable $t$ here scales wave number. A single finite room has discrete modes. The derivative is for its periodic continuation, or equivalently a family of boundary twists. The walk conversion multiplies both slopes by the same scale.

## 5. What this adds

Reciprocal couplings follow here from two amplitude conditions. The zero eigenspace, the inferred triangles, a test using rankings, and the two propagation speeds can now be discussed for **one device**. Earlier constructions of [balanced torus drawings](https://arxiv.org/abs/2203.03846) and [incidence Dirac dynamics](https://arxiv.org/abs/2106.02929) give relevant context. We claim no priority for their ingredients.

The finite matrix and unitary walk are admissible within the programme's finite quantum setting. It still takes a choice of connectivity, a common clock, coherent controls, a periodic continuation, and restrictions on the generator to get this theorem. The result permits unequal speeds. Taking $N$ to $9N$ preserves all stationary weights and divides $R$ by three. The onset measurements distinguish these dynamics. A [hidden phase](Bands.md) can even preserve the onsets and corner test while destroying the reference.

No observation of physical spacetime, universal propagation law, or derivation of that law from boundedness is asserted. For the numerical and formal scope see [Checks](Checks.md).

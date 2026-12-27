# How small a system can give those readings?

**R256 · Two explicit constructions for a dynamical probe**

[Probe](Probe.md) · [Spectral bounds](Tail.md) · [Chain code](chain.py) · [Bath code](bath.py) · [Guide](README.md)

Take distinct positive energies $t_i$ with weights $p_i>0$ satisfying $\sum p_i=\sum p_it_i^2=1$. These are exactly the finite $X$ spectra of the coupled probe in [the paper](Probe.md), in units with $\omega=1$. Necessity follows there. Here are two sufficiency proofs. The first minimizes the environment dimension under the parity assumption. The second imposes nearest-neighbour locality. They need not have the same many-body spectrum away from the measured transitions.

## 1 · A smallest parity-symmetric environment

For $n$ visible energies choose an environment of dimension $n$. Let $D=\mathrm{diag}(t_i)$, $\psi_i=\sqrt{p_i}$, $v=\psi^\dagger D\psi$, and

$$
w=(I+D)\psi,\quad P=-I+\frac{ww^\dagger}{1+v},\quad F=D-P/2,
\qquad A=(F+PFP)/2,\quad B=(PFP-F)/2.
$$

Since $w^\dagger w=2(1+v)$, $P$ is a Hermitian involution. It sends $\psi$ to $D\psi$. The matrices $A,B$ are even and odd under $P$. The Hamiltonian $H=I\otimes A-X\otimes B-Z\otimes I/2$ commutes with $Z\otimes P$.

To see each parity block explicitly let $P_\pm=(I\pm P)/2$. The isometries $V_\pm x=|\uparrow\rangle P_\pm x+|\downarrow\rangle P_\mp x$ identify the environment with the two parity spaces. Then $XV_+=V_-$, and $V_\pm^\dagger H V_\pm=F\mp P/2$. Hence

$$
H_-=D,\qquad H_+=I+D-\frac{ww^\dagger}{1+v}.
$$

The latter is a congruence of the orthogonal projector perpendicular to $(I+D)^{1/2}\psi$. Its kernel is precisely the line of $\psi$. The opposite block is positive definite. The unique ground state is $V_+\psi$, and $X$ maps it to $V_-\psi$ with precisely the desired weights. Because $X$ flips parity, a parity-symmetric environment of dimension $d$ can expose at most $d$ distinct energies from its opposite parity block. Thus $n$ is minimal in this class. [Dense verification](bath.txt) uses the full tensor-product Hamiltonian.

## 2 · A nearest-neighbour spin chain

On the measure with weights $p_i$ at $t_i^2$, orthonormalize $1,x,\ldots,x^{n-1}$ with alternating leading signs beginning with positive constant. Write $U_{ji}=\sqrt{p_i}q_{j-1}(t_i^2)$ for the evaluation matrix. Its rows are orthonormal. Multiplication by $x$ gives

$$
M=U\mathrm{diag}(t_i^2)U^T.
$$

Orthogonality and degree give tridiagonality and the alternating signs give strictly negative adjacent entries. The matrix is positive definite. Its Cholesky factor $L$ is lower bidiagonal with diagonal $h_j>0$ and subdiagonal $-J_j<0$. In particular $h_1^2=M_{11}=1$. The first bond, if present, satisfies $J_1^2=\sum p_it_i^4-1$ by squaring $M$.

Use an open transverse-field Ising chain

$$
H=-\tfrac12\sum_{j=1}^n h_j Z_j-\tfrac12\sum_{j=1}^{n-1}J_j X_j X_{j+1}.
$$

Its first spin is our probe. The parity is $\prod_j Z_j$. Introduce the Majorana operators $`a_j=(\prod_{k<j}Z_k)X_j`$ and $`b_j=(\prod_{k<j}Z_k)Y_j`$. Direct Pauli multiplication gives $ia_jb_j=-Z_j$ and $ib_ja_{j+1}=-X_jX_{j+1}$, hence $H=(i/2)a^TLb$. With $L=U\mathrm{diag}(t_i)V^T$ set $\alpha=U^Ta,\ \beta=V^Tb,\ c_i=(\alpha_i+i\beta_i)/2$. The canonical anticommutation relations give

$$
H=\sum_i t_i(c_i^\dagger c_i-1/2),\qquad
X_1|\Omega\rangle=\sum_i U_{1i}c_i^\dagger|\Omega\rangle .
$$

All $t_i$ are positive, so the vacuum is unique and the gap is $\min t_i$. The edge spectrum has exactly the required weights since $U_{1i}=\sqrt{p_i}$. Even accidental coincidences with many-particle energies add no weight. In this positive-field, positive-bond family the full measure determines the recurrence, then the unique Cholesky factor. A chain of length $n$ has at most $n$ visible frequencies, giving minimal length here. The entire distribution determines this particular chain. Two static readings generally leave multiple choices.

### Relation to known results

The constructions use established methods. See [Gesztesy and Simon](https://authors.library.caltech.edu/records/zvw7k-jcq35) on inverse Jacobi theory, [Pfeuty](https://doi.org/10.1016/0003-4916(70)90270-8) on the Ising solution, and [Karevski et al., §II](https://arxiv.org/pdf/cond-mat/9903388#page=3) for the surface correlation. We use the inverse map to show that the sharp bounds from static observations survive exact nearest-neighbour realization. [The check](chain.txt) reconstructs and diagonalizes the spin matrices independently. This construction allows nonuniform couplings. It does not assert sufficiency with fixed interaction strengths, a lower spectral gap or translation symmetry.

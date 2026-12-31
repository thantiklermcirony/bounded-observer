# R519 · How close are two clocks to one common qubit?

Four return measurements give a nonnegative score $W$ that vanishes precisely when the clocks act on one qubit and leave a common partner untouched **with the ideal relative angle**. It also determines how far the two principal angles depart from that target. Two shorter tests suffice on a strict branch. The numerical bound depends on whether the error measures the unitary lifts or the observable maps.

[NumPy check](near.py) · [Recorded output](near.txt)

## Assumptions and normal form

Let $A,B$ be positive trace-preserving real-linear maps of $H_4(\mathbb C)$, let $C=AB$, and put $`r(M)=\mathrm{Tr}_{\rm super}(M)/16`$ on this 16-dimensional real space. Assume exactly

$$
A^3=B^3=\mathrm{Id},\qquad r(A)=r(B)=1/4 .
$$

Each inverse is positive and trace preserving. On Hermitian matrices a positive trace-preserving map contracts the trace norm by decomposing the input into positive and negative parts. Applying the inverse gives equality. Extreme states map bijectively to extreme states. For rank-one state projectors the trace distance is $\sqrt{1-\mathrm{Tr}(pq)}$, so transition probabilities are preserved. [Wigner's theorem](https://arxiv.org/abs/0808.0779) gives a unitary or antiunitary implementation. The latter cannot cube to the identity on rays, since no conjugate-linear isometry in dimension above one fixes every ray. Pure projectors span the space.

For conjugation by $U$, complexification gives supertrace $`|\mathrm{Tr}\,U|^2`$. Up to phase the three possible eigenvalues are the cube roots of unity with multiplicities $n_j$. The equations $\sum n_j=4$ and $(3\sum n_j^2-16)/2=4$ give $(2,2,0)$ up to permutation. Choosing the unique phase giving trace two yields

$$
U=(I+i\sqrt3 P)/2,\qquad V=(I+i\sqrt3 Q)/2
$$

with balanced Hermitian involutions $P,Q$. The lifts cube to $-I$.

The [two-projection normal form](https://doi.org/10.1080/03081080600743338) splits the space into two orthogonal planes. In each plane

$$
P_j=Z,\qquad Q_j=R(\theta_j),\qquad
R(x)=\cos(x) Z+\sin(x)X,\qquad 0\le\theta_j\le\pi .
$$

Indeed the singular value decomposition of the overlap of orthonormal bases of the two positive eigenspaces gives paired vectors with overlaps $\cos(\theta_j/2)$. Completing the first vector of each pair by the normalized perpendicular component of the second gives the planes. For a coincident pair use a remaining orthogonal complement vector. The construction includes the endpoint angles.

## A score with no sign choice

Write $\mathbb E$ for the average over the two planes. The half trace of $UV$ on plane $j$ is

$$
t_j=(1-3\cos\theta_j)/4\in[-1/2,1],\quad
m=\mathbb E t,\quad \nu=\mathbb E t^2,\quad w=2\nu-m .
$$

All the plane lifts have determinant one. A word with plane half traces $h_j$ has return $(\mathbb E h)^2$. Global signs from replacing squares by inverses disappear upon squaring.

| Map | Plane half trace up to global sign | Return |
|---|---|---|
| $AB$ | $t$ | $m^2$ |
| $(AB)^2$ | $2t^2-1$ | $(2\nu-1)^2$ |
| $AB^2$ | $1/2-t$ | $(1/2-m)^2$ |
| $ABA^2B^2$ | $2t^2-t$ | $w^2$ |
| $AB^2AB$ | $1/2+t-2t^2$ | $(1/2-w)^2$ |

For half trace $h$ on a plane, Cayley–Hamilton gives $h(DE)+h(DE^{-1})=2h(D)h(E)$. Use $D=UV$ and $E=VU$ for the fourth row, where $h(DE)=h(U^2V^2)=t$. For the last row take $D=UV^{-1}$ and $E=UV$, where $h(DE^{-1})=-1/2$. Also $V+V^{-1}=I$ gives the third row.

Subtracting paired returns removes both square-root ambiguities. In particular

```math
\begin{aligned}
m &= 1/4+r(AB)-r(AB^2),\\
w &= 1/4+r(ABA^2B^2)-r(AB^2AB),\\
W &= m+w=t_1^2+t_2^2,\\
\{t_1,t_2\} &= \{m\pm\sqrt{W/2-m^2}\}.
\end{aligned}
```

The four readings determine the ordered pair of maps up to simultaneous unitary conjugation. The unused reading must satisfy $r(C^2)=(1-W)^2$. A negative radicand or a reconstructed $t$ outside the allowed interval rejects exact compatibility. At $W=0$ both planes have the ideal angle $\theta_0=\arccos(1/3)$ and $(UV)^2=-I$. Identifying the plane label with the partner gives $P=I_2\otimes Z$ and $Q=I_2\otimes R(\theta_0)$. Equal nonideal angles also leave a common partner untouched.

**Test for a partner alone.** Flipping the coefficient of $r(AB)$ gives a second linear score

$$
H=W-2r(AB)=\tfrac12(t_1-t_2)^2 .
$$

This vanishes precisely when a common qubit partner is untouched, irrespective of relative angle. Equality gives identical planes. Conversely a fixed full partner matrix algebra forces both lifts into its commutant $I_2\otimes M_2$, giving identical planes. The ideal target adds $r(AB)=0$.

If each of the four returns has absolute error at most $\epsilon$, each linear score has error at most $4\epsilon$. Under a common mixture of settings satisfying the exact assumptions separately, the two scores average their nonnegative values. Zero average forces the corresponding property almost surely. The choice of partner can still vary between settings.

## A shortcut with two readings

On the given interval $2t^2\le 1+t$, hence $2\nu-1\le m$. If $`r(C)<r(C^2)`$ the nonnegative branch $2\nu-1\ge0$ is impossible. Thus

$$
W=1-\sqrt{r(C^2)},\qquad
T=\max_j |t_j|=\sqrt{r(C)}+\sqrt{W/2-r(C)}\le\sqrt W,
$$

and $\max_j|\cos\theta_j-1/3|=4T/3$. With uncertain returns use the shortcut only when the whole interval for $r(C)$ lies below that for $r(C^2)$. A lower bound on $r(C^2)$ then gives an upper bound on $W$. Without separation the ambiguity can be real. Taking $m=5/8$ and $\nu=0.48$ or $0.52$ gives the same two returns but $W=0.96$ or $1.04$.

## Sharp distance to the target

Put $\Delta=\max_j|\theta_j-\theta_0|$. Use operator norm on the trace-two lifts and take the larger of the two errors.

**Keep $U$ fixed.** Replace each $Q_j$ by $R(\theta_0)$. The error is

$$
L_{\rm fixed}=\sqrt3\sin(\Delta/2)\le 2T\le 2\sqrt W .
$$

Indeed $|\cos\theta-\cos\theta_0|=2\sin((\theta+\theta_0)/2)\sin(|\theta-\theta_0|/2)$ and the first sine is at least $1/\sqrt3$. The pair $t=(-1/2,0)$ attains both bounds.

**Allow both clocks to move.** In plane $j$ take $d_j=(\theta_j-\theta_0)/2$ and set $`P'_j=R(d_j)`$ and $`Q'_j=R(d_j+\theta_0)`$. A plane-dependent change of basis aligns all the new axes. The partner then stays untouched. Both lift errors equal

```math
L_*=\sqrt3\sin(\Delta/4).
```

This is optimal even allowing arbitrary changes of the partner. For two positive eigenspaces $F,G$ write $`d(F,G)=\arcsin\|\Pi_F-\Pi_G\|`$. By the same two-plane calculation this is the largest principal angle and the Hausdorff distance between their ray sets in the angular metric $\arccos|\langle f,g\rangle|$ on unit vectors. The smallest principal angle is the minimum ray distance between sets. Both extrema change by at most the sum of the two Hausdorff displacements by the triangle inequality. For any ideal pair both extrema must equal $\theta_0/2$. Hence the sum of the displacements is at least $\Delta/2$. At least one is at least $\Delta/4$. The corresponding lift error is $\sqrt3\sin d$, proving optimality. With one displacement zero the same argument proves the fixed-clock optimum.

For a common partner alone, choose the mean of the two angles as the target. This minimizes the largest angular discrepancy. The optimal joint lift error becomes $\sqrt3\sin(|\theta_1-\theta_2|/8)$.

**Observable maps.** For the original ideal angle, in induced Hilbert–Schmidt norm the joint optimum is instead

```math
D_*=2L_*\sqrt{1-L_*^2/4}.
```

For a lift and its replacement the relative unitary splits into determinant-one planes with eigenphases $\pm\alpha_j$. With $\alpha=\max\alpha_j$ the lift error is $2\sin(\alpha/2)$ and $\alpha\le2\pi/3$. The map error is the largest chord between relative eigenvalues by diagonalization on matrix units, equally attained on Hermitian off-diagonal combinations. It is at least $2\sin\alpha$. For one of the clocks $`\alpha\ge\alpha_*=2\arcsin(L_*/2)`$. Since $`\cos\alpha_*\ge(1+\sqrt3)/4>1/2`$, the minimum of $\sin\alpha$ on $`[\alpha_*,2\pi/3]`$ occurs at $`\alpha_*`$. The midpoint construction attains this lower bound because all phases lie in $`[-\alpha_*,\alpha_*]`$.

At $t=(-1/2,0)$ the two-reading shortcut applies and $2\sqrt W=1$. The optimal map error is $\sqrt{9-2\sqrt6}/2\approx1.012549$. The lift bound would be false if read as a bound on these maps.

## Checks and limits

The script checks 961 ordered angle pairs and 128 random pairs of rank-two projections. It computes the real superoperators in a Pauli basis, checks the return identities and norms, and exhibits the common basis for the adjusted clocks. These are mathematical simulations.

The exact assumptions matter. Two commuting diagonal reflections with distinct single negative positions mimic all five ideal word scores and both individual scores while failing the cube laws. Conversely the permutation lifts $(123)$ and $(124)$ have exact cubes and the ideal two product returns, but both individual scores are $1/16$. The return-error bound above does not cover approximate cube laws, approximate balance, or an unknown ambient dimension.

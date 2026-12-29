# Four visits can identify a physical two-level rotation

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Working theorem**

[The question from R403](../Draft-R403/Mode.md) · [The third-level obstruction](Filter.md) · [Checks](four.py) · [Results](four.txt)

The terminal record in R403 forces an algebra in a positively normalized model. Even access to the probability of continuing at every round does not in general remove the normalization. There is a stronger experiment. Compare the internal states of two independent devices after chosen numbers of **successful continuations**, including comparison of two copies at the same count. Four counts suffice in the example below. The new information is substantial. Access only to the visible sign or to a reduced system does not justify the conclusion.

## 1. Inputs and ideal statement

Let $\mathcal T$ be a common completely positive trace-nonincreasing map on any finite Hilbert space. It is the operation conditioned on completing one round, including any hidden memory. Write $\rho_j$ for the normalized internal state on reaching the boundary after $j$ completions, with $\rho_0$ the launch. Write $`a_j=\mathrm{Tr}\,\mathcal T(\rho_j)>0`$, so $\mathcal T(\rho_j)=a_j\rho_{j+1}$. No terminal instrument, initial purity, rank bound or information about the generator within a round is assumed.

For each $0\le i\le j\le3$ take independent copies at the specified boundaries, preserving each full state. The mean of a calibrated swap of the two entire systems is $\mathrm{Tr}(\rho_i\rho_j)$ by expanding in a common basis. Distinct launch attempts must be independent and stored without uncontrolled evolution. Include the cost and frequency of all unsuccessful preparations. A correlated pair need not have the asserted swap expectation.

Set $\cos\theta=-1/3$, $0<\theta<\pi$, and define
$$
 G_{ij}=\cos^2((i-j)\theta/2).
$$
The four entries by absolute lag zero through three are $1,1/3,1/9,25/27$. Suppose $a_0=a_1=a_2=a>0$ and all ten swap means equal their target values.

**Theorem.** There is an actual two-dimensional subspace $P$ containing the launch and a unitary $U$ on it rotating real vectors by $\theta/2$ in a suitable orthonormal basis, such that
$$
 \mathcal T(X)=a U X U^\dagger\qquad(X=PXP).
$$
Here $P$ denotes both the space and its orthogonal projector. This holds for every input on the identified plane, with arbitrary entanglement to an inert reference. No change of the physical inner product is made. The behavior of failed rounds and the action on other degrees of freedom can differ.

## 2. Exact proof

The diagonal tests force pure states. Let $v_j=(\cos(j\theta/2),\sin(j\theta/2))$ and $\Pi_j=v_jv_j^\dagger$. Their trace Gram matrix is $G$. Directly,
$$
 3\Pi_0-\Pi_1+\Pi_2-3\Pi_3=0,\qquad
 v_0+v_2=(2/\sqrt3)v_1,\qquad v_1+v_3=(2/\sqrt3)v_2 .
$$
The measured Gram matrix therefore gives zero squared Hilbert–Schmidt norm for $3\rho_0-\rho_1+\rho_2-3\rho_3$. In particular the positive operators $3\rho_0+\rho_2$ and $\rho_1+3\rho_3$ are equal. Their support is the common plane $P$ because the two pure states on each side have overlap $1/9$.

Identify $v_0,v_2$ with unit representatives of $\rho_0,\rho_2$ choosing their relative phase to give inner product $-1/3$. This is an isometry onto $P$. On this plane
$$
 \Pi_1=2P-\tfrac32(\Pi_0+\Pi_2),\qquad
 \Pi_3=-\tfrac23P+\tfrac32\Pi_0+\tfrac56\Pi_2 .
$$
Inserting the measured inner products gives $`\mathrm{Tr}\,\Pi_1\rho_1=\mathrm{Tr}\,\Pi_3\rho_3=1`$, hence all four states agree with these representatives.

Stack Kraus operators of $\mathcal T$ into a contraction $V$ from the system into system times an environment. Purity gives $`Vv_j=\sqrt a\,v_{j+1}\otimes e_j`$ for $j=0,1,2$ with unit environment vectors. Applying the two displayed vector relations and using independence of $v_1,v_3$ forces $e_0=e_1=e_2$. On the whole input plane $V$ is therefore $`\sqrt a\,U`$ with a fixed environment vector. Tracing out that vector proves the theorem.

In fact, if the three continuation probabilities are not assumed equal, use environment vectors of norm $\sqrt{a_j}$ instead. The same argument forces equality. Measuring just $a_0$ then fixes the scale in the exact result.

**Three consecutive visits do not suffice for this test.** Even with known purity and a unitary between visits, a three-level device can realize all overlaps for the first three visits without their states fitting on a plane. Take three real unit vectors with successive inner products $1/\sqrt3$ and endpoint inner product $+1/3$. The amplitude Gram matrix has determinant $4/9>0$ and positive principal minors. The map taking the first two vectors to the last two preserves their Gram matrix and extends to an orthogonal transformation. The squared overlaps are exactly the targets. With a nonzero common continuation probability multiply the transformation by its square root. The comparison uses only these consecutive states and their pairwise swap means. Different tests could have different requirements.

## 3. Explicit stability independent of hidden dimension

Suppose the ten absolute swap errors are at most $\delta\le10^{-3}$. Take $`0<a\le1`$ and $\epsilon\ge\max_{j=0,1,2}|\sqrt{a_j}-\sqrt a|$. The following constants are conservative. Write
$$
 (d_0,d_1,d_2,d_3)=(1,240,6,9)\delta,\qquad
 h_j=\sqrt{2d_j}+\sqrt{2a_j d_{j+1}}+\epsilon .
$$
There is a choice of actual plane and ideal vectors as in section 2 with

```math
 1-\mathrm{Tr}\,\rho_j\Pi_j\le d_j.
```

For every density matrix on the plane, including a spectator reference, the trace norm of the difference of **unnormalized** continuation outputs is at most
$$
 (1+\sqrt a)\sqrt{\tfrac32}
 \left[\sqrt{h_0^2+h_2^2}+
 \sqrt{\tfrac32}\left(h_0+h_2+\tfrac{2}{\sqrt3}h_1\right)\right]. \tag{1}
$$
One may also cap this by $1+a$. Trace norm here has no factor of one half. No dimension enters. A small continuation probability can make a statement about normalized outputs much weaker. This bound requires high precision to be useful.

### Fitting the plane

Write $P_j=u_j u_j^\dagger$ for the principal pure state of $\rho_j$. Its eigenvalue is at least the purity, so at least $1-\delta$. The half trace distance to $P_j$ is at most $\delta$ and the Hilbert–Schmidt distance at most $\sqrt2\delta$. Thus the absolute error in each $\mathrm{Tr}(P_iP_j)$ relative to $G_{ij}$ is at most $3\delta$.

Take $P$ to be the plane through $u_0,u_2$ and $Q=I-P$. The norm of the signed sum of the four $\rho_j$ in section 2 is at most $8\sqrt\delta$ by its squared Gram expression, hence

```math
 \|3P_0-P_1+P_2-3P_3\|_{\rm HS}\le
 8(\sqrt\delta+\sqrt2\delta).
```

Let $W$ have columns $u_1,\sqrt3u_3$. Its smaller squared singular value is at least its Gram determinant divided by its Gram trace, at least $\tfrac34(1-1/9-3\delta)$. Since $QW W^\dagger=-Q(3P_0-P_1+P_2-3P_3)$, we have

```math
 \mathrm{Tr}(Q\rho_1)\le\delta+\|QW\|_{\rm HS}^2
 \le\delta+\frac{64(\sqrt\delta+\sqrt2\delta)^2}{(3/4)(8/9-3\delta)}\le112\delta .
```

The middle inequality follows by taking the trace with $W^\dagger W$ bounded below by its smallest eigenvalue.

Choose the phase of $u_2$ so its first coordinate in the basis starting at $u_0$ is $-\sqrt p$, $p=\mathrm{Tr}(P_0P_2)$. Choose the other basis vector to make the second coordinate positive. Since $|p-1/9|\le3\delta$, rationalizing both square roots gives component errors at most $4.54\delta,1.60\delta$ relative to $v_2=(-1/3,\sqrt{8/9})$. Thus $\Pi_0=P_0$ and $`\|\Pi_2-P_2\|_{\rm op}\le5\delta`$. For any $j$, the errors in $`\mathrm{Tr}\,\rho_j\Pi_i`$ relative to $G_{ji}$ for $i=0,2$ are at most $2\delta,7\delta$ respectively. In the formula for $\Pi_1$, the deviation in the identity term is at most $224\delta$. In the formula for $\Pi_3$, losing mass outside the plane only increases the negative identity term. These bounds give all the stated $d_j$.

### From fitted states to all inputs

Append a common inert reference large enough for purifications to the contraction $V$. For each $\rho_j$ separately choose a purification within vector distance $\sqrt{2d_j}$ of $v_j\otimes|0\rangle$. Indeed the component of any purification on $v_j$ has length at least $\sqrt{1-d_j}$ and its reference direction can be rotated to $|0\rangle$. The output on that purification has norm $\sqrt{a_j}$ and its normalized system state is $\rho_{j+1}$. Projecting onto $v_{j+1}$ gives a normalized environment and reference vector $e_j$ within the corresponding output error. Consequently, with the fixed extra input $|0\rangle$ suppressed,

```math
 \|Vv_j-\sqrt a\,v_{j+1}\otimes e_j\|\le h_j .
```

Only the comparison purifications were chosen separately. The contraction acting on the three ideal inputs is the same.

Using $v_0+v_2=(2/\sqrt3)v_1$ and its translate bounds the norm of
$$
 \sqrt a\left[v_1\otimes(e_0-e_1)+v_3\otimes(e_2-e_1)\right]
$$
by $h_0+h_2+2h_1/\sqrt3$. Both two-column matrices with columns $(v_1,v_3)$ and $(v_0,v_2)$ have smallest singular value $\sqrt{2/3}$. The first bounds the combined environment errors. Add the two original column errors in Euclidean norm, then use the second singular value to pass to operator norm on the plane. This gives the right side of (1) without its first factor. Finally expand the difference of the two output density operators, using operator norms at most one and $\sqrt a$ for the two contractions. Partial trace cannot increase trace norm of this Hermitian difference. Tensoring an identity reference preserves the operator norm estimates.

## 4. What this costs

Ten swap means are population quantities. Simultaneous confidence bounds and errors in the comparison operation belong inside $\delta$. The experiment has traded knowledge of the instrument and a bound on dimension for access to the entire persistent system in two independently prepared copies. That resource is a genuine assumption. The theorem does not authorize extrapolation from the observed subsystem alone, prove that the plane is in a particular particle, or show that whole systems can be copied from an unknown state. Each copy is a new independent launch under the same conditions.

The numerical examples and [the dimension counterexample](Filter.md) use no experimental data.

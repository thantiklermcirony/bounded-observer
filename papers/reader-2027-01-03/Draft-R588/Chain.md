# A relative orientation carried by a chain of comparisons

**Bounded Observer R588 · Written result for independent spins**  
[Two-spin design](Experiment.md) · [Exact probabilities and counterexamples](chain.py) · [Transcript](chain.txt)

There is a distinction between a path in the Hamiltonian and a path in the measuring apparatus. We can synchronize the signs of the generators of independent spins by comparisons along a chain. Some intermediate spins can relay the comparison even though no sign can be defined for them from the local data. With a particular tuning, the final product is deterministic for every finite chain length. The spins need no mutual interaction in their free evolution. The comparisons themselves have to be physically implemented.

## 1. Which signs are missing?

Assume a sum of independent fixed one-qubit generators, one calibrated sharp Z reading per qubit, and a set of available pairwise Z parity Lüders instruments. The reset is tracial or sampled uniformly from all starting Z strings. Call a spin active when its generator fails to commute with Z. For active spins write the traceless generator as $\omega n\cdot\sigma$ with $\omega>0$, $|n|=1$. Let $a(u)$ be the Heisenberg Z axis at time $u$, $z=a(0)$. A two-read mean product gives

$$
 g(u)=z\cdot a(u)=n_z^2+(1-n_z^2)\cos(2\omega u).
$$

Its exact function fixes the frequency and $|n_z|$. Indeed the ratio of fourth to second derivative at the origin is $-4\omega^2$. Azimuth is a basis convention. At sites with $n_z\ne0$, the missing sign of $n_z$ determines the sense of the triple product $D(t)=z\cdot(a(t)\times a(2t))$ for a sufficiently small common positive $t$. At an active site with $n_z=0$ all such triple products vanish. Inactive spins never leave their initial Z label and their diagonal energy splittings are invisible here.

**Theorem.** On the graph of available parity comparisons restricted to active spins, all nonzero signs in a connected component are identifiable up to one simultaneous reflection. Distinct components have independent reflection freedoms. This gives a complete answer in this independent-spin model. For arbitrary interacting motion the [universal reader criterion](Readers.md) is stronger.

## 2. The product that does it

Take a simple path of $d$ available comparisons on sites $0,\ldots,d$, $d\ge1$. Record all individual signs at time zero. At $t$ read just the $d$ edge parities, each preserving the coherence of its answer. These commute and may be read in either order in the ideal zero-duration model. At $2t$ record all individual signs again. Form $Y$ by multiplying the $2(d+1)$ individual answers and the $d$ middle answers. Then

$$
 \boxed{\mathbb E Y=(-1)^d D_0(t) D_d(t)\prod_{j=1}^{d-1}
 \big[g_j(t)^2-g_j(2t)\big].}
$$

Every interior factor is known from ordinary local readings. $D_j^2$ is the Gram determinant of the three local axes, also fixed by pair readings. Its sign reverses when the generator is reflected. In absolute value

$$
 |D_j|=|n_{z,j}|(1-n_{z,j}^2)|2\sin(2\omega_j t)-\sin(4\omega_j t)|.
$$

For small positive $t$ the last factor is positive before taking absolute value. Each interior factor is $4\omega_j^2(1-n_{z,j}^2)t^2+O(t^4)$, hence nonzero for sufficiently small positive $t$. This allows comparison through intermediate spins with zero triple product. The signal can be tiny.

**Proof of the product.** In the interaction picture let $a_j=a_j(t)$ and $b_j=a_j(2t)$. Each signed read acts by $Q\mapsto(PQ+QP)/2$ where $P$ is the measured sign. The initial signed operator on the mixed reset is the tensor of Z signs divided by the dimension. For a middle edge with axes $a,a'$ acting on two Pauli vectors $u,u'$, the signed map gives the scalar $(a\cdot u)(a'\cdot u')$ times the identity minus the tensor of vectors $a\times u$ and $a'\times u'$. Apply edges from left to right. At each step the scalar term leaves an identity on the last finished site. It makes zero contribution to the final correlation because the final sign there is traceless. Thus every edge supplies a minus and a cross product at each endpoint. At either terminal site $(a\times z)\cdot b=-D$. At each interior site the factor is

$$
 (a\times(a\times z))\cdot b=(z\cdot a)(a\cdot b)-z\cdot b=g(t)^2-g(2t).
$$

This proves the formula. For necessity, condition on the immobile Z values. Each parity touching such a site reduces to a signed individual reading or a constant. Remaining instruments are local to the active components. Complex conjugation of the whole branch on one component preserves all probabilities, including in adaptive protocols. It replaces that component's generator by its negative conjugate and flips all its nonzero axial signs. This proves the theorem.

## 3. Exact transmission and its price

Use $t=\pi/3$ and the [two-spin generators](Experiment.md) at the terminals with signs $s_0,s_d$. For every interior spin choose $(3/4)X$. The terminal triple products have magnitude one. Interior values are $g(t)=0$ and $g(2t)=-1$, giving

$$
 Y=(-1)^d s_0s_d\quad\text{with certainty}.
$$

This follows because a binary random variable of mean $+1$ or $-1$ is deterministic. Every launch occurs with positive probability under the reset, so the identity holds separately on each launch. Reading an individual bit in addition to all the middle parities resolves the entire middle string along a connected path and destroys the interference. At the design time the product mean becomes zero. If a required edge instrument is omitted and no other comparisons bridge the cut, no trial using the remaining instruments can associate the terminal signs.

This does not allow one end to send an instantaneous message to the other. For a connected path the middle record fixes a string only up to global complementation. Coherent measurements on the edges can prepare a superposition of the two possibilities. Collecting and comparing the full record requires communication. Individual measurements and post hoc comparisons have different disturbance. A network with one physical device per edge also has real length, calibration and timing costs, absent from the ideal instantaneous mathematical intervention.

For independent flips of the **stored** signs with probability $p$ the mean is reduced by $(1-2p)^{3d+2}$. This treats output corruption only. An unobserved Z disturbance on one site after the middle read reverses the ideal contrast, while a fully forgotten Z measurement erases it. A fixed readout error rate makes long uncorrected comparisons expensive. The [calculations](chain.txt) check these predictions and allow unequal generators away from the design point.

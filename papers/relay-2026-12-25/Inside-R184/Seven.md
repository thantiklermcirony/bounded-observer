# Seven positions, two readings of the same quantum question

**Daniel John Murray · Bounded Observer · R184 · Exact finite construction**

[Guide](README.md) · [Comparator](Main.md) · [Try it](index.html) · [Rational check](seven.py) · [Transcript](seven.txt)

There are two ways to ask the apparatus which order signal it contains. Wait for its carrier to reach the end and inspect a local bit. Or measure the energy of the closed device at any stage. In the model below the two procedures have the same outcome probabilities for **every** input. Even when the sign is certain, its value cannot be inferred in general from the first four moments of energy.

A measurement of energy to sufficient resolution is a substantial capability. This is an identity between observables on a specified preparation, rather than a way to compute an answer at zero physical cost.

## 1. A change at only three positions

Use the two gates of [Main §1](Main.md) on the first two bonds, with identities thereafter. Position is $k=0,\ldots,6$. Define $Z$ to be $+1$ on the plus output bit and $-1$ on the minus output. Let $H=H_0+K$. In units of energy $g>0$, the physical Hamiltonian $K/g$ has the following blocks.

* On bond $k-1$ to $k$, put $-a_kG_k$ and its adjoint on the reverse bond. The six squared strengths are $21/16,5/2,6,6,5/2,21/16$.
* At position $k$ put $(21/4)I+b_k Z$ with $b=(0,0,3/4,9/4,3/4,0,0)$.

Before the comparison finishes at position two the apparatus is insensitive to the output bit in its on-site energies. The three terms sensing $Z$ couple only to the order bit where it is already written. No term at launch uses the result of the comparison.

Use the same change of coordinates $\mathcal V$ as in Main. Write $F=G_2G_1$, $Y=F^\dagger Z F$ and $P_s=(I+sY)/2$ for $s=\pm1$. These are operators on the **full** input space, including the order qubit. In the new coordinates
$$
 \mathcal V^\dagger K\mathcal V/g = J_+\otimes P_+ + J_-\otimes P_- ,
$$
where $J_s$ has diagonal $21/4+s b_k$ and off-diagonals $-a_k$. All terms commute with $H_0$. On the launch order state $|+\rangle$ the compressed minus projection is the effect $D_j^\dagger D_j$ of Main. The compression need not itself be a projection.

## 2. Exact spectrum and simultaneous transfer

Write $X=J_+-(5/2)I$. Reflection about the middle position splits $X$ into even and odd blocks. In the normalized basis of mirrored pairs, the odd block has diagonal $(11/4,11/4,7/2)$ with squared links $21/16,5/2$. The even block appends diagonal 5 and squared link 12. The monic determinant recurrence
$$
 p_0=1,\qquad p_1=x-11/4,\qquad
 p_{r+1}=(x-d_r)p_r-a_r^2p_{r-1}
$$
with the indicated block coefficients gives
$$
 p_3=(x-1)(x-3)(x-5),\qquad p_4=x(x-2)(x-4)(x-8).
$$
The reflection parity on each eigenvector is therefore $(-1)^x$. If $D_{kk}=(-1)^k$, then $J_-=(21/2)I-DJ_+D$. The end positions have the same sign in $D$, which commutes with reflection. The two spectra and the spectral weights at position zero are

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $J_+$ | 5/2 | 7/2 | 9/2 | 11/2 | 13/2 | 15/2 | 21/2 |
| $J_-$ | 8 | 7 | 6 | 5 | 4 | 3 | 0 |
| Weight times 1024 | 21 | 120 | 280 | 336 | 210 | 56 | 1 |

The weights follow by taking residues of the first diagonal entry of $(xI-X)^{-1}$, the ratio of the trailing six-position determinant to $p_3 p_4$. The [exact replay](seven.py) uses rational coefficients. In particular $K\ge0$ and the energy origin is fixed at its minimum on the whole controller, not reset separately for each answer.

Put $u=gt/\hbar$. At $u=\pi$ every plus-sector energy has exponential $-i(-1)^x$ and every minus-sector energy has exponential $(-1)^x$. Thus both sectors transfer perfectly to position six at $T=\pi\hbar/g$, with known relative phase. The phase affects a subsequent coherent use and can be compensated by a diagonal gate. It does not affect the binary reading.

For any $u$, put $z=e^{-iu}$. The plus-sector transfer amplitude is
$$
 e^{-5iu/2}\sum_x w_x(-z)^x =
 \frac{e^{-5iu/2}}{1024}(1-z)^6(z^2+6z+21).
$$
The minus amplitude is the conjugate times $e^{-21iu/2}$. Consequently **both** sectors have the same arrival probability
$$
 \boxed{q(u)=(1-y)^6(1+3y/4+21y^2/16),\qquad y=\cos^2(u/2).}        \tag{1}
$$
The joint probability of arrival and answer $s$ is $q(u)$ times the launch probability of $P_s$. Any mixture of read times independent of the preparation and with positive average success gives the same conditional answer statistics. A uniform time over one probability period gives $\sum_x w_x^2=126687/524288$, about 24.16%. The latter follows from orthogonality of distinct integer frequencies. This works even after averaging over the entire global time orbit. The averaged state is stationary. It cannot be interpreted as a fresh uncorrelated launch.

For fixed initial bare energy $E$, the launch mean of $H$ is $E+21g/4$ and the controller contribution to the mean times $T$ is $21\pi\hbar/4$. The six-link unbiased construction in Main costs $3\pi\hbar$ in this product. The difference is the cost in these examples, without a claim of optimality.

## 3. The conserved reading

First take the bare energies to be integer multiples of $g$. This is possible with the ladder of Main by choosing $g=\delta$. Every total energy in the minus sector is an integer multiple of $g$ and every total energy in the plus sector is a half-odd-integer multiple. In fact the following is an operator identity on the whole device.
$$
 \boxed{ e^{-2\pi iH/g}= -\mathcal V(I\otimes Y)\mathcal V^\dagger . }        \tag{2}
$$
This follows by exponentiating the two spectra. The exponential here is Hermitian and squares to identity. The energy question at launch gives exactly $Y$ after the minus sign. At any position $k\ge2$ it gives the local output bit $Z$ after the same sign correction. It commutes with each position projector. A coarse projection retaining just the energy class can preserve subsequent arrival statistics. A measurement resolving individual energies generally erases the launch-time coherence and changes the subsequent arrival probability.

Energies with absolute readout error strictly below $g/4$ can be rounded to the nearer class, assuming the scale and origin are calibrated. A known common offset can be subtracted. For arbitrary bare energies, (2) still holds with $K$ in place of $H$. One can jointly measure the commuting $H$ and $H_0$ and subtract. Total energy alone need not then suffice. A spectator of energy 0 or $g/2$ can make opposite labels coincide.

For the R183 four-setting test, the separate bare-energy measurement must continue to refer to $H_0$. Substituting $H$ for $H_0$ would include the controller and change the experiment.

## 4. Exactly where the hidden answer appears

At launch the moments of $K/g$ conditioned on the two signs coincide for powers zero through four,
$$
 1,\quad 21/4,\quad 231/8,\quad 1323/8,\quad 3927/4 .
$$
A closed walk from position zero must travel two steps to the first sign-dependent energy, spend one diagonal step there and return two steps. The first difference therefore occurs at power five. Only one walk contributes to the difference,

```math
 (J_+^5)_{00}-(J_-^5)_{00}=2b_2a_1^2a_2^2=315/64 .
```

More generally if the first diagonal difference is at distance $r$ and all off-diagonal entries agree, the first difference is at $2r+1$ and equals the diagonal difference times the product of the first $r$ squared strengths. This statement needs only path incidence and multiplication of entries. A common bare energy cannot change the first differing order. The unconditioned fifth moment is the affine mixture of the two entries with weights $1-p,p$. It determines $p$ for a calibrated controller. Finite-sample estimation of a high moment can be poorly conditioned.

For instance choose $j=8$ on the nine-level ladders. Launching $v_1$ gives a minus sign and $v_2$ gives a plus sign. Both have bare energy $8\delta$. Their first four total energy moments and the entire marker arrival curve agree. Yet the allowed total energies are disjoint and the recorded answers disagree with certainty. [Scale](Scale.md) studies what happens when expansion responds to the means.

## 5. What if the Hamiltonian is imperfect?

Suppose $`\|\widetilde H-H\|\le\epsilon g`$ in operator norm, with the same input and energy scale. The bounds apply even if the perturbation breaks the exact block decomposition.

* At the intended time $T$ the evolved vector changes by at most $\pi\epsilon$ by integrating the difference of the unitary groups. The probability of any joint event differs by at most $\min(1,\pi\epsilon)$ by the pure-state trace distance bound and convexity. The probability of missing the end is at most $\pi^2\epsilon^2$ since the unperturbed missing component vanishes.
* For a definite ideal sign, the norm of the residual from its ideal exponential eigenvalue in (2) is at most $2\pi\epsilon$ with $\widetilde H$. If energy readout error is bounded by $\eta g$ with $\eta<1/4$, an erroneous nearest-class reading must have true perturbed energy at least $(1/4-\eta)g$ from every level of the correct infinite class. The chord distance on the unit circle is then at least $2\sin(\pi(1/4-\eta))$. Squaring and integrating over the spectral distribution bounds the probability of error by
$$
 \min\left(1,\frac{\pi^2\epsilon^2}{\sin^2(\pi(1/4-\eta))}\right).
$$
This assumes an ideal spectral measurement followed by bounded classical readout error.

A finite closed system cannot keep a newly written perfectly stable record indefinitely under the same analytic unitary group. If a specified record probability is one throughout an open time interval, analyticity makes it one at launch as well. This device instead supplies a reversible local record with a completion flag and a complementary conserved observable. The conserved answer was already a property of the joint initial state and interactions. A later observer gains access to it at a local contact.

## 6. Context and interpretation

The construction uses the elementary finite recurrence behind [Vinet and Zhedanov on perfect state transfer](https://arxiv.org/abs/1110.6474). The seven eigenvalues of $X$ can be found by deleting 6 and 7 from the grid 0 through 8 and checking the first two recurrence diagonals. Energy measurements as a way to read a computation have also been studied by [Janzing, Wocjan and Zhang](https://arxiv.org/abs/0710.1615).

The feature examined here is the coexistence, on a short path, of a time-insensitive conditional local answer, a conserved energy-class answer and a finite interval of moment blindness. The sign-dependent term is part of the device. Removing it restores the blindness of the entire launch spectrum in Main. No claim is made that nature must choose this coupling. The test can distinguish two proposed generators with the same coarse records. It does not distinguish the Bounded Observer programme from quantum mechanics.

## 7. Could a shorter path do both jobs?

**Seven positions are minimal for the two half-offset energy classes within this architecture.** Consider two real, mirror-symmetric tridiagonal paths of the same size with common nonzero link strengths, identical diagonals at the first two positions across the signs and perfect end-to-end transfer at a common positive time $T$. Require one spectrum to be contained in $g\mathbb Z$ and the other in $g(\mathbb Z+1/2)$ up to the same energy offset. This is stronger than requiring disjoint spectra.

Four or fewer positions allow no diagonal difference by reflection. With five positions only the central entry can change. The reflection-odd sector vanishes at the center and has an identical spectrum for both signs.

Suppose there are six. Subtract the common average of the first two diagonal entries and express all energies in units $\pi\hbar/T$. For each path separately, fold it into the reflection-even and reflection-odd blocks of dimension three. Their first two diagonal entries are $d,-d$, their last entries may differ and their links are identical. Their second elementary symmetric coefficients are equal, because the last diagonal multiplies the sum $d-d$.

Every eigenvector has nonzero endpoint overlap by the tridiagonal recurrence with nonzero links. Perfect transfer requires the phases in each parity to agree and the two parities to have opposite phases. Thus for some real $r$ the two spectra on a given path are
$$
 r+2m_i,\qquad r+2n_i+1,\qquad i=1,2,3
$$
with integer triples $m,n$. Write $M=\sum_i m_i$, $N=\sum_i n_i$ and $`e_2(m)=\sum_{i<j}m_i m_j`$. Equating the two second elementary coefficients gives
$$
 2r(2M-2N-3)=4(e_2(n)+N-e_2(m))+3 .
$$
Both the integer factor on the left and the right side are odd. Hence $2r$ is an odd integer divided by an odd integer. For the two paths the difference of the $r$ values has an odd denominator because the subtraction of the odd fractions supplies a factor of two. Every cross-path energy difference therefore has odd denominator in these units.

But a gap between opposite parities on one path is both an odd integer and an integer multiple of $h=gT/(\pi\hbar)$. Thus $h$ has odd numerator in reduced form. A cross-path gap must be an odd integer times $h/2$ by the stipulated energy classes, and so has even denominator. This contradiction excludes six positions. The construction in §1 attains seven.

## 8. Six positions if a more elaborate energy reading is allowed

Drop only the demand for the two half-offset classes. In units of $g$, take six sites with common diagonal $6061/2$, adding $1344s$ at the two middle positions. Use negative links of magnitudes
$$
 \sqrt{218405}/2,\quad\sqrt{87362},\quad3315/2,\quad
 \sqrt{87362},\quad\sqrt{218405}/2 .
$$
For the plus path subtract the common center, multiply by two and fold. The two parity blocks have characteristic roots $(-1045,-209,627)$ and $(-495,437,6061)$. Their sums are $-627,6003$, their second elementary coefficients are both $-567853$ and each product is $-218405$ times its sum. These are the determinant recurrence coefficients. Restoring the origin and units gives

| Sign | Energies in units of $g$ | Residues modulo 13 |
|---|---|---|
| Plus | 2508, 2783, 2926, 3249, 3344, 6061 | 1, 3, 12 |
| Minus | 0, 2717, 2812, 3135, 3278, 3553 | 0, 2, 4 |

The plus path has even energies on the even subspace and odd energies on the odd subspace. The two matrices are related by $J_-=6061I-DJ_+D$. Thus both transfer perfectly at $u=\pi$, with identical arrival probability curves. If bare energies are multiples of $13g$, the residues suffice to read the sign. This is much more expensive in energy units than the seven-position example. It establishes that six positions are minimal for disjoint spectra with the other stated conditions. Neither minimality statement covers devices with extra internal marker states, earlier sign sensing, unequal transfer times or different architectures.

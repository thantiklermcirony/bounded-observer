# Can an energy measurement force different kinds of matter to share geometry?

**Daniel John Murray · Bounded Observer · R193 · Main theorem**

[Study guide](README.md) · [Lean proof](Energy.lean) · [Proof report](Energy-log.txt) · [Calculations](energy.py) · [Transcript](energy.txt)

Count the energy gained or lost by each part of a closed experiment. Include the apparatus. Repeat the accounting as described by observers moving in opposite directions. An average cancels the unknown momentum. Performing two changes of frame in succession reveals how the directions fit together.

The earlier [transfer argument](Transfer.md) supplied a common space of energy and momentum. **Here only the clock units and labels of the comparisons are shared.** Each sector begins with its own spatial vector space. No sector needs to report a momentum to another. In three spatial dimensions 13 frame settings suffice for the exact theorem. There can be many individual readings at each setting.

## 1 · What each sector is allowed to know

Assume each sector has the finite free-frame behavior obtained under the [R192 hypotheses](README.md#free-sector-input) or directly tested as a property of its free incoming and outgoing modes. The required form is given below. We do not presume that those hypotheses hold for an interacting field inside a collision.

Use sectors $s=1,\ldots,N$ and resolved processes $x$. In the starting frame let $E_{xs}$ be the signed energy change of sector $s$, and let $p_{xs}$ be its own momentum change. The energy scales have fixed conversion factors across frames. A constant scalar offset in a sector cancels if the same offset applies on its two sides. All significant stores, fields, recoil, switching and readout costs must be included. The observables are differences between asymptotic or stationary channels.

Each named frame change $i=1,\ldots,d$ has its own sector-specific vector $b_{si}$, with $c_{si}=\sqrt{1+\langle b_{si},b_{si}\rangle_s}$. The directions are independent in each $d$-dimensional space. In each sector the transformation of differences is linear. With sector indices suppressed and sign $u=\pm1$,

$$
 E'=c_i E+u\langle b_i,p\rangle,\qquad
 p'=p+\frac{\langle b_i,p\rangle}{1+c_i}b_i+u E b_i . \tag{1}
$$

In that sector's own units $b_i$ is the unit direction times the hyperbolic sine of the rapidity. A negative sign means the inverse step. Which changes correspond is specified by the same experiments or descriptions. Their numerical rapidities and angles can start different. The same maps must apply on the successive steps in the stated order, including the identification of transported axes.

## 2 · Two conditions to check

**Energy balance.** In each of the following frame descriptions the sum of signed energy changes vanishes for every matched process.

* The starting frame.
* One step in each direction, separately with each sign.
* For every $`i<j`$, a step $i$ followed by $j$, once with both signs positive and once with both signs negative.

This last operation keeps the order fixed while reversing the signs. It is generally different from taking the inverse of the product. The count is $1+2d+2\binom d2=1+d+d^2$.

**Participation.** The matrix $E$ of starting energy changes has kernel consisting exactly of constant vectors. Equivalently, it has rank $N-1$ under starting balance. This means adding different fixed weights to the energy of different parts would spoil the account in some process. Two sectors need just one nonzero energy transfer. With more sectors, any connected network of nonzero pairwise exchanges suffices, since a zero weighted change makes the two endpoint weights equal on each edge. Joint many-body transfers work as well if the rank condition holds. Rank is a property of the chosen experiments. A stationary spectator or an omitted channel can matter.

The [clock calculation](Delay.md) gives one way to obtain and test these conditions with the whole interaction record. A local interaction alone need not provide them.

## 3 · What follows

**Theorem.** Every $c_{si}$ and every Gram entry $g_{sij}=\langle b_{si},b_{sj}\rangle_s$ is independent of sector. The measured directions determine a unique linear isometry identifying each sector with a chosen reference by $b_{si}\mapsto b_{1i}$. In these identifications every tested process conserves total momentum as well. All compositions of the identified frame maps preserve the same normalized energy–momentum quadratic form.

**Proof.** In one direction let $P_i=\langle b_i,p\rangle$. Averaging the two energies leaves $c_i E$. Their half difference is $P_i$. Summing over sectors and using balance gives, for every process,

$$
 \sum_s E_{xs} c_{si}=0,\qquad \sum_s P_{xsi}=0.
$$

Participation makes $c_{si}$ independent of $s$. In particular the diagonal $g_{sii}=c_{si}^2-1$ agrees.

For two successive changes the energy is

$$
 E_{ji}(u)=c_j(c_i E+uP_i)+u\left(P_j+\frac{g_{ij}P_i}{1+c_i}+u E g_{ij}\right).
$$

The even part is $(c_i c_j+g_{ij})E$. Balance and participation make that coefficient common. Subtract the already common product $c_i c_j$. Every off-diagonal entry agrees too. This is the central calculation in [energyToGeometry](Energy.lean). It allows completely different values of the unmeasured $P_{xsi}$ before testing the sums.

Matching bases with the same Gram matrix preserves every inner product by bilinearity. The sum of the transported momenta has zero pairing with each reference basis vector by the odd equations, hence vanishes. Formula (1) is intertwined term by term under the identification. Conversely a shared boost law and conservation of the full sum imply these energy balances by linearity.

## 4 · What is physically fixed?

The result identifies a common comparison of the tested directions. Without independent rods an arbitrary rescaling or change of coordinates in one sector can be absorbed into its isometry. To test a claimed difference in propagation speeds in already common units, compare the inferred identification with an independent spatial calibration. Agreement of just the energies cannot tell us that the spatial units of two instruments had been correctly matched in advance.

A pure momentum exchange can have $E=0$ in the chosen frame. If both sectors participate and one reports a nonzero exchanged momentum, some direction has nonzero pairing. The odd readings then exhibit energy exchange in another frame if balance holds. One can restart the test there, subject to the same comparison assumptions.

The input already includes the existence of corresponding observer changes and a closed energy account. The theorem supplies neither an interaction strength nor the existence of a material observer. A [different argument](Unidentified.md) allows the second sector's frame matrices to be unknown in the two-sector case.

## 5 · A resolution bound and a failure

Use one fixed list of processes. Suppose the true starting table is balanced and has rank $N-1$, with smallest nonzero singular value $\sigma$. Give the vector of total imbalances across processes at each named frame Euclidean norm at most $\epsilon$, including calibrated uncertainty. For any sector vector $f$ the distance to the constants is at most $`\|Ef\|/\sigma`$. The two even readings give this estimate both for $c_i$ and for $c_i c_j+g_{ij}$, with pointwise products. The difference of two entries has absolute value at most $\sqrt2$ times the distance. Therefore, with $C=\max c_{si}$ and $b=\sqrt2\epsilon/\sigma$,

$$
 |c_{si}-c_{ti}|\le b,\qquad
 |g_{sij}-g_{tij}|\le(1+2C)b .
$$

The odd projected momentum sums have norm at most $\epsilon$. Ordinary coordinate components can be poorly determined with a nearly dependent directional basis. A noisy starting table cannot simply be declared exactly balanced. If its measurement error norm is at most $\eta$, reduce the measured lower singular bound by $\eta$ and allow the corresponding $`\eta\|f\|`$ when bounding $`\|Ef\|`$ from a measured table. If the true table itself is unbalanced, projection onto the constant kernel is no longer justified without an added error model.

Take four sectors with independent exchanges within pairs 1–2 and 3–4 and no transfer between the pairs. Give each pair equal-length boost vectors $3/4$ in its own sector units, but set the cosine between two directions to zero for the first pair and $1/2$ for the second. Within each pair the laws match. Every balance passes despite a Gram difference of $9/32$. Introduce an energy transfer of size $w>0$ between sectors 2 and 3 with zero momentum change in this example. The largest imbalance among the 13 settings becomes $9w/32$. Mere connectedness has no positive uniform sensitivity. The [replay](energy.py) retains this failure.

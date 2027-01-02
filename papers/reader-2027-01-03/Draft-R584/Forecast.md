# How long can three imperfect readings predict a quantum process?

**Daniel John Murray · Bounded Observer R584 · Written stability theorem**  
[Energy estimate](Energy.md) · [Long-time lower bounds](Limits.md) · [Stress tests](forecast.py) · [Results](forecast.txt) · [R583 exact result](../Draft-R583/Repeat.md)

A highly improbable part of a machine can defeat reconstruction of its whole Hamiltonian. Can it also defeat every prediction? Under the assumptions below, the answer is quantitative. Three approximately optimal readings constrain **the complete distribution of any subsequent local experiment of bounded duration** started afresh. The observer can change the measurement, keep a quantum memory, intervene repeatedly and use earlier readings to choose later operations.

This is an error bound uniform over all finite hidden dimensions. It is an asymptotic result with conservative constants. It is very different from a prediction about a rare postselected branch.

## Assumptions and conclusion

Keep [R583's assumptions](../Draft-R583/Repeat.md). One exposed qubit starts at rest with probabilities $(1-q,q)$ independently of a finite hidden state $\sigma>0$. Write $r=q/(1-q)\in(0,1)$. The reference commutes with a fixed Hamiltonian. Joint unitary pulses on the ports of $m\ge2$ independent copies at rest, interspersed with common forward waits, can never extract work. Timing and mean energy are calibrated. Use $\hbar=1$ and take the reload delay $T$ as the unit of time, so $H$ below is the physical angular generator multiplied by $T$.

Set the port to one, wait one unit, and try for an empty port. Reload after a success, preserving the hidden system. Write $s_j$ for the probability of $j$ initial successes, $p=s_1$, $s_0=1$. Let $u=\mu T$ be the mean cost of a loaded port relative to an empty one in these units, with identical interior preparation. Choose the target $D\ge2$ and put

```math
 A=\sum_{j=0}^{D-1}r^{-j},\qquad K=1-1/A,\qquad
 u_*=\pi[m-1+(1+r)K/2].
```

The three readings are $p,e=s_D,u$. Define

```math
 \Delta=A(1-p)-1+e\ge0,\qquad \eta=e+\Delta,\qquad
 \gamma=|u-u_*|.
```

The comparison process has a $D$-level ladder, hidden probabilities proportional to $r^i$ from bottom $i=0$ to top $D-1$, and the following generator $`H_*`$. The empty bottom has energy zero and the occupied top has energy $(mD-1)\pi$. Each pair $|1,i-1\rangle,|0,i\rangle$ has equal diagonal $(mi-1/2)\pi$ and real coupling $\pi/2$.

For fixed $r,D,m$, the total variation distance between complete record laws, or half the trace norm distance of the final retained quantum states, satisfies

```math
 d_{\rm out}\le \min\{1,\ O_{r,D,m}(\eta)+O_{r,D,m}(\sqrt\eta+\gamma)\,t\}.
```

Here $t$ is elapsed free evolution in units of $T$. The bound is independent of the number of port interventions. Section 4 gives an explicit version. For fixed $D$, [two examples](Limits.md) show why a time scale of order $1/\sqrt\eta$ cannot generally be exceeded even at $\gamma=0$. No uniform claim as $D$ grows is intended.

The comparison allows any initial port and laboratory memory independent of the hidden system. Operations upon that port and memory are arbitrary trace-preserving quantum channels including instruments with outcomes retained. Use a finite schedule with stored outcomes as controls. Branches can choose different waiting times by taking the union of intervention times on a finite decision tree and idling after a final outcome is stored. Use the last time on that common schedule. If a continuing output qubit is needed at an earlier stopping time it must be swapped into the laboratory. No controlled time reversal or control over the hidden system is included. The conclusion compares **unconditional** outputs, including the probability of failure. Calibration trials and the predicted experiment each begin with a fresh resting interior.

## 1. Build a comparison map from an actual failed transfer

As justified in [Pool](../Draft-R583/Pool.md) and [Repeat, section 2](../Draft-R583/Repeat.md), use the direct sum of visible blocks. Trace out silent multiplicities and keep the block probabilities. This preserves every port experiment and the cost. In what follows labels are taken separately within each block. Include the block probability in $\sigma$. For a hidden eigenvalue $x$, put $z=\log x/\log r$. At total label $z+$ port occupation let $l,h$ denote the extreme energies.

Write $B=\langle0|e^{-iH}|1\rangle$, $L=I-B^\dagger B$, and $C=-e^{il}B$, with the phase evaluated on the total label of the transition. Then $\sigma C=rC\sigma$. The phases cancel from all success probabilities because each step shifts the hidden label by exactly one. Introduce

```math
 M=\sigma L,\qquad J_j=(C^\dagger)^j,\qquad
 d_j=\mathrm{tr}\, M(I-J_j^\dagger J_j).
```

These nonnegative deficits are increasing. Cyclicity gives $`s_j-s_{j+1}=r^{-j}\mathrm{tr}\, M J_j^\dagger J_j`$. Hence

```math
 \sum_{j<D}r^{-j}d_j=\Delta,\qquad d_{D-1}\le r^{D-1}\Delta,\qquad
 \mathrm{tr}\,M J_D^\dagger J_D\le r^D e .
```

For the last bound use $M\le\sigma$ and move $\sigma$ through $C^D$. A second useful estimate is

```math
 \mathrm{tr}\,\sigma L(I-L)\le r^{D-1}(\Delta+e).
```

Indeed split the trace using $Z=J_{D-1}^\dagger J_{D-1}$ and $I-Z$. The latter term is at most $d_{D-1}$. The former is at most $`\mathrm{tr}\,\sigma C^\dagger C Z=r^{D-1}e`$. This comparison uses $0\le L(I-L)\le L,I-L$ with weights commuting with $\sigma$. It needs no commutation of $Z$ with $L$.

Index the ideal ladder **downward from its top** by $j=0,\ldots,D-1$. The linear map $J$ sends $|j\rangle\otimes v$ to $J_jv$, acting trivially on the port and laboratory. It has norm at most $\sqrt D$. It need not be unitary or isometric. Give the ideal comparison the unnormalized additional state $A M$, on a copy of the real hidden space. Together the ideal initial hidden density is $\mathrm{diag}(r^{-j})\otimes M$. Applying $J$ gives

```math
 \sum_{j<D}r^{-j}J_j M J_j^\dagger
 =\sigma\sum_{j<D}(C^\dagger)^j L C^j
 =\sigma[I-(C^\dagger)^D C^D].
```

This differs from the true interior by a positive remainder of trace $e$. It is the first reason no bound on hidden dimension is needed.

## 2. Fit the phases and energies to the same map

Use the [energy estimate](Energy.md) with all generators in the units above. It supplies $R,G,V$ and a comparison operator $H_0$. Its occupied diagonal is $l_{z+1}+\pi X/2$, its empty diagonal is $h_z-\pi Y/2$, and its transition from occupied to empty is $\pi C/2$. Here $X$ is the spectral projector of $C^\dagger C$ at values at least $1/2$ and $Y$ the corresponding projector of $CC^\dagger$. Define $g_z=l_{z+1}-h_z$, $w_z=h_z-l_z$. The estimates are

```math
 \|(H-H_0)(I_2\otimes\sigma)\|_1\le R,\qquad
 \mathrm{tr}\,\sigma |g_z-(m-1)\pi|\le G,\qquad
 \mathrm{tr}\,\sigma X |w_{z+1}-\pi|\le V.
```

On the additional register use the scalar in each hidden eigenspace

```math
 F_z=l_{z+1}-(mD-1)\pi,\qquad H'=H_*\otimes I+I\otimes F.
```

It commutes with $M$. The role of $F$ is to cancel energy zeros which can be arbitrarily large. No estimate on them is required. Put $a=\sqrt{2r^{D-1}\eta}$. The following trace norms are ordinary unweighted norms after multiplication by $M$.

* For $j\ge1$, $`\|(I-X)J_j M\|_1\le a`$ and $`\|(CJ_j-J_{j-1})M\|_1\le a`$. For $j=0$, $`\|X M\|_1\le a`$ and $`\|C M\|_1\le a`$.
* For $`j<D-1`$, $`\|(I-Y)J_j M\|_1\le a`$ and $C^\dagger J_j=J_{j+1}$. For $j=D-1$, $`\|Y J_j M\|_1\le a`$ and $`\|C^\dagger J_j M\|_1\le a`$.

To see these, $`\|Z M\|_1^2\le\mathrm{tr}(M)\mathrm{tr}(M Z^\dagger Z)`$ by Hilbert–Schmidt Cauchy–Schwarz. For the interior steps use $I-X\le2(I-C^\dagger C)$ and $I-Y\le2(I-CC^\dagger)$. In the first case $J_j=C^\dagger J_{j-1}$ and $CC^\dagger-(CC^\dagger)^2\le I-CC^\dagger$. The squared errors are bounded by twice the successive differences of the $d_j$. At the ends use $X\le2C^\dagger C$, $Y\le2CC^\dagger$ and the two endpoint estimates in section 1.

For a column starting at hidden label $z$, the real hidden label after $J_j$ is $z-j$. Whenever this column is nonzero all intermediate labels exist. The occupied minimum has moved by

$$
 l_{z+1}-l_{z-j+1}=\sum_{i=1}^j(g_{z-i+1}+w_{z-i+1}).
$$

The ideal change is $jm\pi$. There is one additional gap $g_{z-j}$ to reach the empty maximum. Every charged gap error costs at most $G$ in trace norm. Indeed $J_i\sigma=r^i\sigma J_i$ and $J_j=J_{j-i}J_i$. A gap evaluated on the hidden label after $i$ steps can be inserted between these two contractions, giving a cost at most $r^i G$. For the width $w_{z-i+1}$, insert it after $i$ steps with $i\ge1$. Split the column at $X$ there. The active part costs at most $r^i V$, the other part at most $\pi a$ since every width is in $[0,3\pi/2]$ in the informative regime. Unoccupied labels can be assigned zero error as they do not contribute.

Consequently for each ideal ladder column, treating both port input states together,

```math
 \|(HJ-JH')_{:j}(I_2\otimes M)\|_1\le
 Q=R+2D(G+V+\pi a)+2\pi a.
```

Here $R$ follows again by moving $\sigma$ through $J_j$ and using contractivity. The two diagonal activation errors and the two off-diagonal errors cost at most $2\pi a$ in total. Matching the phase of $C$ is essential for this step.

## 3. Arbitrary later interventions

At every time in the ideal comparison, the normalized state $\omega$ of port, ladder and laboratory is tensored with $AM$. This holds even with feedback because $[F,M]=0$ and the laboratory never touches the extra register. Write $Z=HJ-JH'$. Then

```math
 \|Z(\omega\otimes AM)\|_1\le A\sqrt{2D}\,Q.
```

In detail, expand on the $2D$ port and ladder input basis vectors $i$. Each weighted column costs at most $Q$ by section 2. The remaining laboratory row of the joint state has trace norm $`\|(\langle i|\otimes I)\omega\|_1\le\sqrt{\mathrm{tr}(\omega\,|i\rangle\langle i|\otimes I)}`$, by factoring $\omega$ through its square root. The sum of the row bounds is at most $\sqrt{2D}$. This step avoids paying for the size of the laboratory.

During a wait compare the true state to $J(\omega\otimes AM)J^\dagger$. The derivative of the latter differs from its true commutator evolution by $i[Z(\omega\otimes AM)J^\dagger-J(\omega\otimes AM)Z^\dagger]$, with norm at most $`2\sqrt{2}\,DA Q`$. Equivalently integrate in the true interaction picture. Port and laboratory channels commute past the embedding and contract trace distance on Hermitian differences. Starting at error $e$ in trace norm, the accumulated trace norm discrepancy at time $t$ is at most $`e+2\sqrt2\,DAQt`$.

Finally discard the real hidden system. Cross terms in the mapped ideal state with $i\ne j$ ladder indices vanish because $\mathrm{tr}(J_i M J_j^\dagger)=0$ by the distinct label shifts. The remaining ideal diagonal contributions have weights $A(1-p-d_j)$. Their distance in trace norm from unit weighting is at most $|A(1-p)-1|+A r^{D-1}\Delta$. This comparison is made after summing every branch. Conditioning on a very rare event can make its own error much larger.

## 4. Explicit certificate and scaling

Use the scalar formulas in [Energy](Energy.md) to obtain $R,G,V$ or the trivial answer one. In the informative regime take $Q$ from section 2. For any specified future duration $t$ the conclusion is

```math
 \boxed{d_{\rm out}\le
 \min\left(1,\frac{e+|\Delta-e|+A r^{D-1}\Delta}{2}
                +\sqrt2\,D A Q\,t\right).}
```

The same inequality covers all admissible future experiments at once. No union bound over future choices is needed. If the calibration readings are intervals, one can use upper bounds on $e,\Delta,|p-K|,\gamma$ simultaneously and replace $|\Delta-e|$ by an upper bound on $A|p-K|$. The guarantee then holds with at least the joint coverage of those intervals, under the exact structural premises. Estimating $u$ from a derivative at zero without a bound on unresolved frequencies is a separate problem.

There is a sharper way to read the scaling. Put $\xi=r^{D-1}\eta$. Then $|p-K|\le\eta/A\le\xi$ and $A r^{D-1}\le1/(1-r)$. For fixed $m,r$ and sufficiently small $\xi,\gamma$ the constants in the energy estimate, including $1/\sqrt{c_0}$, are bounded uniformly in $D\ge2$ apart from the explicit error factors. Thus

```math
 d_{\rm out}\le \min\{1,\ O_r(\eta)+
 O_{m,r}(D^2 A)(\sqrt{\xi}+\gamma)t\}.
```

At zero tail with $`u=u_*`$, $\xi=(A r^{D-1})(K-p)$. The [late disagreement construction](Limits.md) shows that exponential dependence on the target ladder length at fixed $r$ is real. The polynomial factors and numerical constants in this upper bound are not claimed sharp. A separate [record test](Waiting.md) can falsify one of the structural assumptions using only local data.

The proof uses finite quantum theory, a trusted independent stationary preparation at the contact, and the work hypothesis. The observed near equality determines a time window in that class. It neither derives those assumptions nor states that nature optimizes the exchange. Compare [Burgarth and Yuasa on quantum system identification](https://arxiv.org/abs/1104.0583) for the wider question of what input and output experiments can determine.

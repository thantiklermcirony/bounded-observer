# Can an apparatus identify its interactions with the system?

**R166 · Two measurements of exchange symmetry**

[Overview](README.md) · [Checks](Checks.md) · [Matrix and graph replay](exchange.py) · [Results](exchange.txt)

Two registers meet twice. At each meeting ask a single yes-or-no question. Is their joint state symmetric under exchange? Keep both signs, including the first one. In between, let the apparatus and the system interact. How much of that joint motion can the observer recover?

**The first sign guarantees a usable part of the record for every incoming state.** With two calibrated control profiles on a known register, the two signs identify the support and magnitude of every interaction in the joint Hamiltonian. They also identify all odd-site signs. For even-site terms, joining corresponding sites of the two registers in the interaction graph gives the precise worst-case sign ambiguity. One common sign per resulting group containing an even term can remain hidden.

This is a separate experiment from the main R166 reading. Here the observer already knows the qubit factors, which sites correspond, and the control axes. No dimension or decomposition is inferred. The accompanying R165 study uses a full trace preparation and equal elapsed times to read products of coefficients around closed paths. Both requirements can be dropped here. The price is a repeatable first measurement of exchange symmetry, and for the joint result the controls must distinguish sites on **both** registers. Section 7 treats independent motion with controls on one register alone.

## 1. An unknown source and a repeatable question

Take two labelled registers of $n\ge 1$ qubits each, of dimension $d=2^n$ per register. The swap $S_j$ exchanges corresponding sites of pair $j$. The whole swap is $S=\prod_j S_j$. Measuring $S$ gives a sign. It is a joint measurement across the registers.

The incoming density operator can be arbitrary, even maximally mixed or entangled across the two registers. Let $\Omega_s$ be the positive, subnormalized state after the first sign $s=\pm1$, including its probability. Require

```math
S\Omega_s=s\Omega_s,\qquad \sum_s\mathrm{Tr}\,\Omega_s=1.
```

This is repeatability of the sign if immediately measured again. Changes of state within a sign sector are allowed. The mean $\Omega_s$ must be the same across the compared schedules. For example the schedule can be randomized independently after the first reading. Define $C=\Omega_+-\Omega_-$. Use the same schedule for either first outcome. After unitary motion $U$, the mean product of the two signs is

$$
f(U)=\mathrm{Tr}(S U C U^\dagger).
$$

One special case explains the relation to a trace reading. For incoming state $I/d^2$ and projection onto the measured sector without further disturbance, $C=S/d^2$. If $U=U_1\otimes U_2$, the swap identity gives

$$
f(U)=|\mathrm{Tr}(U_2^\dagger U_1)/d|^2 .
$$

Omit the first measurement on this same source and the final mean is always $1/d$, whatever unitary acts.

### A part of the signal that cannot vanish

Write $P$ for a Pauli string on one register, including identities. Its support is the set of nonidentity sites. Expand

$$
S=d^{-1}\sum_P P\otimes P,\qquad
2S_j-I=X_j\otimes X_j+Y_j\otimes Y_j+Z_j\otimes Z_j .
$$

Let $\Pi_N$ be the orthogonal projection on the **operator space** spanned by strings occupying every site of the joint register. It is used in the calculation. There is no extra physical projection. With the Hilbert–Schmidt inner product,

```math
\begin{aligned}
w&=\mathrm{Tr}\big(S\,\Pi_N(C)\big)\\
 &=d^{-1}\mathrm{Tr}\left(C\prod_j(2S_j-I)\right)\\
 &=d^{-1}\sum_s\mathrm{Tr}\left(\Omega_s\prod_j(2I-S_j)\right)
 \ \ge\ d^{-1}.
\end{aligned}
```

Indeed $\Pi_N(S)$ retains the terms $P\otimes P$ with full support on one register. Also $\prod_j(2S_j-I)=S\prod_j(2I-S_j)$. The last product has eigenvalues between $1$ and $3^n$ since its factors commute. This proves the bound even if one outcome never occurs. Projecting onto full support on the first register alone gives the same $w$, since it retains the same terms of $S$.

## 2. How to read words without matching clocks

For the joint experiment put $m=2n$. Take an arbitrary Hermitian drift $H$ on these $m$ labelled qubits, constant over the experiment, including any interactions between registers. The available settings are

$$
H,\quad H+F,\quad H+R,\qquad
F=\sum_{j=1}^m X_j,\qquad R=\sum_{j=1}^m j Z_j.
$$

The two profiles add in a common calibrated frame with $\hbar=1$. A dial $h$ gives a repeatable slot of positive duration $\delta(h)$ tending to zero. Require the same duration across settings, slot positions and schedule lengths for each dial value. Adjacent slots compose without extra motion at a switch. There is no second clock to synchronize. Even the function $\delta(h)$ can be unknown.

Write $G_A(Q)=-i[A,Q]$ and $\mathcal L(M)=\mathrm{Tr}(S M(C))$ for linear maps $M$ on operators. Taking the difference between a driven slot and a baseline slot inserts

$$
e^{\delta G_{H+A}}-e^{\delta G_H}=\delta G_A+O(\delta^2)
$$

for $A=F,R$. A baseline slot minus an omitted slot similarly inserts $\delta G_H+O(\delta^2)$. For a word $W$ of length $r$ in these generators, expand the product of the slot differences as a signed sum of readings. The earliest slot acts on the right. The result satisfies

$$
D_W(h)=\delta(h)^r\mathcal L(W)+O(\delta(h)^{r+1}).
$$

All comparisons are of forward histories. The omitted-slot operation is used only in the joint experiment.

### Local letters and matrix units

For $r=0,\ldots,m-1$ the repeated bracket gives

```math
\mathrm{ad}_{G_R}^{2r+1}G_F
=2(-4)^r\sum_{j=1}^m j^{2r+1}G_{Y_j}.
```

Inverting the matrix of powers of the distinct $j^2$ gives each $G_{Y_j}$. Bracketing with $G_R$ and $G_F$ gives $-2jG_{X_j}$ and $2G_{Z_j}$ respectively. Every monomial in these formulas contains $G_R$.

In the normalized single-site Pauli basis let $\Pi_j$ project onto the three traceless letters. Acting on the four basis elements verifies

$$
\Pi_j=-\frac18\sum_{a=X,Y,Z}G_{a_j}^2,\qquad
|b\rangle\langle a|=\tfrac14G_a G_b+\delta_{ab}\Pi_j
$$

for traceless local letters $a,b$. The identity-letter projector is $1-\Pi_j$. Products over sites yield every matrix unit between strings with **the same support**, and $\Pi_N=\prod_j\Pi_j$.

### Finding the length of a slot

A direct bracket gives $[G_F,[G_F,G_R]]=-4G_R$. Choose any word $W$ from the control expansion of $\Pi_N$ with $\mathcal L(W)\ne0$. Replace one $G_R$ by this double bracket and expand the result $W'$ linearly. Every resulting term has two extra slots. Then

$$
-\frac{D_{W'}(h)}{4D_W(h)}=\delta(h)^2(1+o(1)).
$$

There must be a usable word because $w>0$. To choose one without already knowing the duration, maximize $|D_W(h)|^{1/|W|}$ over the finite list of monomials. Divided by $\delta(h)$ each score tends to $|\mathcal L(W)|^{1/|W|}$. Thus every winner for small enough $h$ has a nonzero leading coefficient. The ratio works uniformly over that finite set. Its positive square root suffices to normalize every fixed word in the limit.

Time here is relative to the calibrated field strength. An unknown common scaling of energies against durations remains invisible if the field strength is also unknown. The cancellation of lower powers can demand very high precision.

## 3. From the two signs to individual entries

Use the orthonormal operator basis $e_Q=Q/d$ for Pauli strings $Q$ on $2n$ sites. Write $E_{B,A}=|e_B\rangle\langle e_A|$. A support is *mirrored* when it includes both sites or neither site of each pair. On any such support choose $B$ with equal letters on each pair. Then $\langle S,e_B\rangle=1$.

Let $Q_0$ have full support and $Q_1$ have the support of $B$. For any available polynomial $M$,

$$
\frac{1}{w}\sum_{P\ \mathrm{full}}
\mathcal L\big(E_{B,Q_1} M E_{Q_0,P\otimes P}\big)
=\langle e_{Q_1},M e_{Q_0}\rangle .
$$

The sum runs over full strings of one register. Both outer matrix units preserve support. Their contraction leaves the desired entry times $\sum_{P\ \mathrm{full}}\langle e_{P\otimes P},C\rangle=w$. This cancels every dependence on the unknown preparation in that reading.

Write $H=\sum_T h_T T$. If $T$ anticommutes with $Q$ and $Q'$ is the Pauli string proportional to $TQ$ with the phase removed, then

$$
\langle e_{Q'},G_H e_Q\rangle=\pm 2h_T.
$$

The sign follows from Pauli multiplication. No other coefficient enters since right multiplication by $Q$ is invertible. Regard such an entry as an edge between supports. One may select the letters afresh at each step. Insert a same-support matrix unit taking the desired output of one step to the desired input of the next. Multiplication now gives the product of the selected entries. The preceding identity reads any such product from full support to a mirrored support.

## 4. What the observer determines

Connect sites belonging to the same nonzero nonscalar term of $H$. The connected groups give the finest partition into separate drifts by independence of the Pauli basis. Call a term odd or even according to its number of occupied sites. Exclude the scalar throughout.

To use a term, make an odd number of occupied input letters differ from its own on their common support. This gives anticommutation. Equal letters disappear, different letters remain occupied, and a missing input letter under the term becomes occupied. All sites outside the term are unchanged.

1. **Every magnitude and zero.** From full support use an input differing on one site of the term and matching its other sites. Follow the edge by its reverse. The known product is $-4h_T^2$ because $G_H$ is skew-adjoint. This also works as a test for an absent term.
2. **Every odd sign.** Differ on every site of an odd term. Full support returns in one step.
3. **Relative even signs within a physical group.** An even term can remove one specified site by matching there and differing elsewhere on that term. An odd term can move one missing site to another on its support by matching at the destination and differing on the remaining occupied sites. The number of differences is the odd term size minus two. Thus two even terms sharing a site or connected by a chain of odd terms give a path from full support back to full support. Use the first even term to drop a site, move the defect along the odd chain, then reverse the drop of the last even term. Divide out the known nonzero odd coefficients and Pauli factors. A site path split at every intervening even term gives all these relative signs.

These paths already give the R165 sign guarantee. The second register supplies more endpoints.

## 5. Why matching sites can join sign information

Add one edge per corresponding pair to the physical interaction graph. This is a graph of what the comparison can relate. It does not assert an extra physical interaction.

**Claim.** Within each component of the augmented graph, every two nonzero even coefficients have a determined relative sign.

Contract the physical groups and choose a simple path of mirror edges between two groups containing even terms. Split at each intermediate group containing an even term. Consider one resulting interval. The intervening groups have only odd terms. Each selected mirror edge specifies two sites to leave missing at the end, one in each incident group.

* **Endpoint group.** Its one prescribed missing site can be reached from an even term by an odd-only path. Choose a shortest route to any site belonging to an even term. An even edge on that route would give a closer starting site. Drop that starting site using an even term and move the defect to the prescribed site. If the route has length zero, just use the drop.
* **Intermediate group.** Two distinct sites are prescribed since mirror edges are a matching and the group path is simple. Let $v_0,\ldots,v_\ell$ be a shortest path between these sites in the group and choose an odd term covering each successive pair. From full support in this group, use the first term to drop $v_0,v_1$ together by matching at both and differing on every other site of that term. This uses an odd number of differences. If $\ell>1$, keep $v_0$ absent and move the second defect from $v_1$ to $v_\ell$. No later chosen term contains $v_0$. Such a term would connect $v_0$ directly to a later path vertex, shortening the path. Thus the one-defect transport rule applies at each step despite the first missing site.
* **Other groups.** A term in the group being processed cannot touch any defect left by another group. A simple group path visits each group once. Every same-support connector preserves all missing sites.

The resulting support is mirrored because precisely the selected pairs are absent. The measured product contains one even coefficient at either end and only known nonzero odd coefficients in between. It therefore gives the desired relative sign after using the within-group comparisons of Section 4. This proves the claim.

For example, take paired sites $(1,3),(2,4)$ and separate physical terms $a X_1X_2$ and $b Z_3Z_4$. The first term can drop site 1 and the second can drop site 3. The remaining support is $(2,4)$. The product measures $ab$ up to a known factor, even though the two physical terms act on disjoint registers.

## 6. What can stay hidden

Suppose $c$ augmented components contain even terms. There are at most $2^c$ scalar-free candidates, and this bound is attained for an allowed preparation.

Use the maximally mixed input and ordinary projection onto swap sectors. Then $C=S/d^2$. For any augmented component, spin reversal is complex conjugation in the computational basis followed by $Y$ on every site of that component. As an antiunitary $J$ it negates $i$ and each local Pauli. Replacing the component drift by $-J H_{\mathrm{component}}J^{-1}$ preserves every odd term and reverses all its even terms. The two control profiles are unchanged as Hamiltonian additions.

The joint unitary and the swap both factor over augmented components, since each pair belongs to one component. The component swap is invariant under its spin reversal. Its contribution to $\mathrm{Tr}(S U S U^\dagger)$ is real as a trace of two Hermitian factors. Conjugating that contribution leaves it unchanged. This argument works independently on the factors and never applies a partial antiunitary to an entangled state.

For this source the full probability of signs $s,t$ is $(1+(s+t)/d+st f(U))/4$. Thus even retaining both signs individually cannot distinguish these $2^c$ choices. Particular sources may reveal more. An overall scalar is invisible for every source.

## 7. Independent motion with controls on only one register

If the arms do not interact, put $m=n$ and apply the two profiles only to the first arm, whose drift is $K$. In any fixed-length comparison require the motion $V_r(h)$ of the second arm to be independent of the settings chosen on the first. Require its conjugation to approach identity as the slots shrink. There is no constraint on its rate relative to the first arm. The initial state may still correlate the arms.

Use only differences with equal slot counts. A driven slot minus baseline supplies $G_A$. To obtain drift information use the order difference

$$
e^{\delta G_K}e^{\delta G_{K+A}}-e^{\delta G_{K+A}}e^{\delta G_K}
=\delta^2[G_K,G_A]+O(\delta^3).
$$

In every expanded product of differences the same second-arm conjugation factors out and tends to identity. This gives moments of first-arm letters and brackets against $\mathcal L_A(M)=\mathrm{Tr}[S(M\otimes 1)(C)]$. The slot calibration of Section 2 uses only driven-minus-baseline differences. It still applies.

A bracket with $G_K$ acts by the product rule, so $[G_K,G_a]$ for any local Pauli $a$ follows by replacing one profile letter at a time in its polynomial and summing. This bracket is $G_{-i[K,a]}$. For a target string $T$, choose a local $a$ anticommuting with its occupied letter at one site. The target becomes a known string of the same support with coefficient $\pm 2h_T$, now writing $h_T$ for its coefficient in $K$. No other term contributes to that string.

For clarity, the endpoint identity now uses the sum of **diagonal** entries. For full first-arm strings $Q_0,Q_1$ and first-arm units in the normalized basis $P/\sqrt d$,

```math
\sum_{P\ \mathrm{full}}\mathcal L_A(E_{P,Q_1} M E_{Q_0,P})
=w\,\langle Q_1|M|Q_0\rangle .
```

Indeed the sum of the composed maps is the matrix entry times the first-arm full-support projector. Thus the paths in Section 4 read the same coefficients by using the drift brackets instead of $G_H$. The guarantee is one possible overall even sign per **physical** group containing even terms. This is sharp for a maximally mixed source, ordinary swap projection and a static second register, since $|\mathrm{Tr}(U_1)/d|^2$ factors over those groups and is unchanged under each spin reversal.

## 8. Limits and checks

If the controls on the two registers are identical and the joint drift commutes with swap, then every history commutes with swap. The second sign always equals the first, regardless of the interaction strength. A repeatable first reading alone cannot reveal the dynamics.

The argument assumes complete specified qubit registers, a reproducible measurement, additive controls and access to ideal limiting probabilities. An unmodelled environment or setting-dependent motion on the independent reference can invalidate it. The lower bound on $w$ concerns a reconstructed combination of moments. It provides no lower bound on a raw probability difference or on the precision needed to extract many derivatives. The calculation identifies coefficients conditional on the model and leaves their physical values free.

The [replay](exchange.py) uses generated matrices and exact support calculations. It tests the first-sign bound, local generators, an uncalibrated clock example, a signed product between separate groups, unequal reference rates, independent sign reversals and the blind case. For all 2,048 choices of multisite supports on four qubits it compares the predicted sign freedom with the parity constraints from all reachable paths. A twelve-site route checks transport with other missing sites present. These are finite checks of the written arguments. There are no laboratory data.

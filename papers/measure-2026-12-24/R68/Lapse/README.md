# Can neighboring clocks choose their own order?

**R68 · Two tests of the continuous R67 link and a causal alternative**

[Baseline exchange](../../R67/Inside-ChargeTransfer/Autonomous.md) · [Phase calibration and residual](../../R67/Inside-ChargeTransfer/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Lapse.lean) · [Compiler output](Lean-log.txt)

A detector asks whether any site has changed charge. It need not know the names or positions of the sites. Two ways of advancing exactly the same initial clocks to the same readings give the following incompatible answers for a direct exchange requiring both packets at the gate.

| Probability of some charge transfer | One pair | 8192-site graph |
|---|---:|---:|
| Synchronized advance | $>0.8079$ | $>0.8079$ |
| Opposite 7% changes of rate, then reversed | $<2\times10^{-12}$ | $<3.2\times10^{-5}$ |

These are bounds for the specified model. The second row holds for **any bounded split with the joint gate support**. With a fixed split, a smaller spacelike deformation at 4% changes the expected fraction of affected sites from above 80% to below 25%. Spatial relabeling leaves the discrepancy intact. A common phase readout could conceal it. We give two alternatives, one recovering the entire synchronized unitary with a delocalized interaction, the other retaining the decision task with a carrier and a causal order.

## 1. Which clocks must agree?

Time $t_i$ is an embedding label attached to each fixed site. The quantum packet coordinate $y_i$ is a different variable. An independent lapse $N_i=\dot t_i$ specifies the rate of advance of the label along a cut through the graph. We ask if all allowed paths between two fixed cuts give the same physical state. A different experiment in which changing the rates changes the physical interaction need not obey this criterion.

Work first in one common memory branch with the baseline phase conjugation removed. There are charges $q_i=0,1,2$ and free terms

```math
 A_i=\sqrt{p_i^2+h^2q_i^2G(s_i)},\qquad p_i=-i\partial_{y_i},\qquad
 h=1/8,\quad 0<G\le2 .
```

The intended constraint equations are $(-i\partial_{t_i}+H_i)\Psi=0$, with $H_i=A_i+V_i(\mathbf t)$. The diagonal condition is that the sum of corrections at equal labels is exactly the R67 interaction
$$
 V=\lambda\sum_{\rm matched}g_i g_j J_{ij}+\tfrac18\sum_{\rm edges}g_i g_j I,\qquad
 \lambda=128\pi/35 .
$$
Here $g_i=g(u_i)$, $g(u)=\cos^4(2\pi u)$ for $|u|<1/4$ and zero elsewhere. For an isolated edge use both terms. On the pair let $v=|11\rangle$, $w=(|02\rangle+|20\rangle)/\sqrt2$ and $J=i(|w\rangle\langle v|-|v\rangle\langle w|)$. This transfers charge while preserving the sum. The baseline phase transformation commutes with $V$ because both shifts on an active edge are equal. Off the diagonal one can take the proposed generators to the same representation by fixed conjugation. It preserves the gate windows and charge projectors.

Independent time equations require compatibility. This question is related to the interaction-potential obstruction of [Petrat and Tumulka](https://arxiv.org/abs/1308.1065). We derive the estimates below for the square-root clock operators here. No general theorem about all interacting multi-time systems is used.

## 2. Finite test on the actual incoming packets

**Hypotheses.** Use the full interval $0\le t_i\le9$. Allow both paths below. Keep the stated free terms. Off-diagonal corrections are bounded self-adjoint operators, integrable along each path in the interaction picture. They must annihilate any state supported where no edge has both ends in the gate. This includes arbitrary matrix splittings, time-dependent weights and bounded kernels supported on the joint gate configurations. It imposes no uniform smallness of the interaction. The diagonal evolution is fixed as above.

**Proof.** For the baseline $`y=-3+\int_{-3}^u\sqrt{D(z)}\,dz`$ with $23/25\le D\le1$ and $D=1$ in the gate, write

```math
 u=y+c \quad\text{in the gate},\quad
 c=3-\int_{-3}^{0}\sqrt{D(z)}\,dz,\qquad 0\le c<0.13 .
```

All sites have the same $c$ for each tested law. Start each in level 1 with the baseline sine-cubed envelope on $[-4.54,-4.46]$ and carrier momentum $k=2^{39}$. A unit-speed translated packet intersects the open gate only for

```math
                 |t_i-T|<w_0,\qquad T=4.5-c,\quad w_0=0.29 .
```

Color the rectangular nearest-neighbor graph by parity. Give the two colors the paths
$$
 t_\pm(\tau)=\tau\pm\kappa\min(\tau,9-\tau),\quad 0\le\tau\le9,\qquad\kappa=0.07.
$$
The rates lie between 0.93 and 1.07. At $\tau=T$ the earlier color has already exited and the later color has yet to enter, since $\kappa T\ge0.3059>w_0$. Monotonicity excludes joint support at every cut. The minimum rate allowance for avoiding overlap is exactly $w_0/T$ for these packets at a fixed law. For any smaller allowance both colors must be in the intersection interval at $\tau=T$ because $|t_i(T)-T|\le\kappa T$. At equality the displayed paths suffice, with only a boundary touch. This threshold is for support of the comparison packets.

Let $\chi(\tau)$ be the product translated by $p_i t_i$ with unchanged charges and $U(\tau)$ the true skew propagator. It is the **comparison** on which every interaction vanishes. The true positive-energy evolution may have tails. With $b=3\pi/0.08$, define
$$
 \delta(d_1,d_2,d_3)
 =\frac{3d_2+8h^2+(d_3+8h^2d_1)/k}{k},\qquad
 \delta_0=\delta(b,b^2,b^3).
$$
The [one-site residual proof](../../R67/Inside-ChargeTransfer/README.md) bounds $`\|(A_i-p_i)\chi\|\le\delta_0`$. Duhamel comparison against the exact unitary gives

```math
 \|U(9)\chi(0)-\chi(9)\|
 \le \sum_i\int_0^9\dot t_i\,\delta_0\,d\tau=9n\delta_0=:d .
```

Equivalently, differentiate $`U(\tau)^*\chi(\tau)`$ in the free interaction picture. This only needs free-domain regularity of the comparison vector. A bound on operator norm times the tails of the exact wave is unnecessary.

Let $P$ detect $\sum_i(q_i-1)^2>0$. Then $P\chi(9)=0$, so the skew probability is at most $d^2$. On the diagonal, use the baseline comparison translating just the two packets of a specified matched pair. Their offset is at most $0.08$. Since $\int g^2=35/256$ and $\int(g')^2=5\pi^2/4$, the integrated rotation angle is between

```math
 \theta_0=\lambda(35/256-0.08^2\,5\pi^2/8)
 \quad\text{and}\quad \pi/2 .
```

The lower bound follows from $`\|g-g(\cdot+a)\|_2\le|a|\|g'\|_2`$. For the residual including gates, put

```math
 m_r=0.58\,C(8\pi)^r,\qquad
 d_1=b+m_1,\quad d_2=d_1^2+m_2,\quad
 d_3=d_1^3+3d_1m_2+m_3,\quad \Delta(C)=\delta(d_1,d_2,d_3).
```

These are the transported derivative bounds from [R67 §2](../../R67/Inside-ChargeTransfer/Autonomous.md), integrating over at most 0.58 local ticks. The intended transfer is contained in $P$. Thus for the synchronized output $x$,

```math
 \|Px\|\ge l:=\sin\theta_0-18\Delta(\lambda+6/8)>0,\qquad l^2>0.8079 .
```

The same conservative degree bound works for the isolated edge. The common angular conjugations leave all these probabilities unchanged. Assume as in R67 that evolution preserves each memory label. Their orthogonality gives the same bounds in a coherent superposition.

**How the discrepancy can stay hidden.** Even the skew comparison state finishes with every clock beyond the pulse, total site charge 8192 and no transfer at all. Restoring each angular shift therefore produces the same ideal calibrated phase vector. The true skew decision loss is bounded by $(d+1.32\times10^{-11})^2<3.2\times10^{-5}$ on the graph. The [synchronized loss bound](../../R67/Inside-ChargeTransfer/Autonomous.md) is below $1.69\times10^{-7}$. The decision can succeed along either path while the charge observable gives incompatible answers. This is why the extra observable matters.

### What would a repair have to do?

1. **Endpoint gauge.** Let $y$ denote the skew output and $R$ any unitary comparing the endpoint conventions. Then

```math
 \|x-Ry\|\ge l-d-\|PR\chi(9)\|.
```

For every relabeling, phase, position transport or other endpoint identification preserving the all-ones charge sector the last term vanishes. The norm gap exceeds 0.893 on the entire graph. A spatial constraint with only this action at the endpoint cannot turn the two results into one. A gauge theory where $P$ is itself unphysical, or that changes the generators or the set of admissible cuts, needs its own test.

2. **Interaction away from joint support.** Allow an arbitrary extra bounded generator $B(\tau)$ along the skew path, keeping the diagonal result. If the corrected output has transfer amplitude at least $l$, then

```math
 \int_0^9\|B(\tau)\chi(\tau)\|\,d\tau
             \ge \arcsin l - d > 1.11 .
```

Indeed the corrected $`U(\tau)^*\chi(\tau)`$ traces a unit-vector path of length at most $`d+\int\|B\chi\|`$. The endpoint overlap in modulus is at most $\sqrt{1-l^2}$ by projection, so even the shorter angle between rays is at least $\arcsin l$. The real unit-sphere angle bounds length from below. This is a necessary action in dimensionless units, independent of the norm of the original joint contact. The numerical bound holds for both graph sizes.

The finite test assumes the two paths really are admissible descriptions of one run. This can include strictly spacelike cuts on a fixed background. For example, put the graph at rest in flat space with unit light speed and lattice spacing $L=0.75$. Let $`C(x)=\max(-1,1-2\,{\rm dist}(x,S_+)/L)`$ where $S_+$ is the positive color. This gives $\pm1$ on the two colors and spatial Lipschitz constant $2/L$. The cuts $t(\tau,x)=\tau+0.07\min(\tau,9-\tau)C(x)$ have spatial slope at most $0.63/L<1$ and strictly increase in $\tau$. This example assumes a spacetime for testing order dependence. It makes no claim to derive the background.

### A smaller spacelike deformation, with clocks running equally during contact

What if neighboring sites are only $L=1/4$ apart? Keep joint support. For this test require the corrections also sum to the same instantaneous $V$ on the offset cuts during contact. This includes every fixed partition of the R67 Hamiltonian between clocks. Use the same interpolation $C$ and
$$
 t(\tau,x)=\tau+s(\tau)C(x),\qquad
 s(\tau)=0.04\min(\tau,3,9-\tau) .
$$
The spatial Lipschitz bound is $0.96<1$. Rates stay in $[0.96,1.04]$, and **every rate is exactly one** on $3<\tau<6$. All translated contacts fall within this plateau. Even granting the common instantaneous Hamiltonian there, the earlier differences in elapsed time have already changed the result.

Measure the mean charge defect $D_Q=n^{-1}\sum_i(q_i-1)^2$, a positive contraction invariant under any permutation of sites. On synchronized runs its expectation exceeds 0.8079 since each pair transfers with at least that probability. Compare the offset evolution to simultaneous translations at the stated local rates with $V$ retained. Call this comparison state $\zeta(\tau)$. It has the same translated position support. Outside the plateau both $V$ and the actual contact corrections annihilate it. Within the plateau the pair factors rotate by an angle $\lambda R(a)$, with

```math
 R(a)=\int g(z)g(z+a)\,dz,\qquad
                    0.16\le a\le0.32 .
```

The offset is $0.24$ plus the initial difference in $[-0.08,0.08]$. The overlap decreases on $[0,1/2]$ because writing each $g$ as an integral of its superlevel indicators reduces the overlap to that of centered intervals separated by $a$. For evaluation set $u=\pi(1-2a)$ and $b_a=\cos(2\pi a)$. Multiplying the cosines before taking the fourth power gives

```math
 R(a)=\frac1{32\pi}\int_0^u (b_a+\cos z)^4\,dz.
```

The script integrates the four powers by the reduction formula for $`\int\cos^j z\,dz`$. Scalar links only add phases on translated characteristics. The same integrated derivative estimates apply to each coordinate since all gate times occur at unit rate. Duhamel costs at most $9n\Delta(\lambda+6/8)$ in norm. Thus the actual offset expectation satisfies

```math
 \langle D_Q\rangle \le
 \left[\sin(\lambda R(0.16))+9n\Delta(\lambda+6/8)\right]^2
 <
 \begin{cases}
 0.207 & n=2,\\
 0.242 & n=8192 .
 \end{cases}
```

Taking the norm of $\sqrt{D_Q}$ applied to the output gives this bound without assuming any independence of actual transfers. To restore the synchronized expectation, extra terms in the path generator must therefore satisfy $`\int\|B(\tau)\zeta(\tau)\|\,d\tau>0.407`$ even on this smaller deformation. The conclusion follows by subtracting the bracketed bound from $l$. It applies to any correction that keeps the prepared state, the diagonal test and this charge observable.


## 3. Infinitesimal obstruction for any regular local potential

Take just two sites. Allow $V_A,V_B$ to be arbitrary bounded Hermitian matrix functions of both positions and both time labels, $C^1$ in time and $C^3$ in position with bounded derivatives. Drop joint support. For classical solutions on a dense regular domain, compatibility of the time equations for arbitrary local data requires
$$
 F=\partial_{t_A} V_B-\partial_{t_B} V_A+i[H_A,H_B]=0 .
$$
Path independence up to an overall phase allows $F$ to be scalar. The condition follows by differentiating the two equations in opposite orders. Commutator identities here can also be read as forms on compactly supported smooth packets.

**Proposition.** At a diagonal cut, if $F$ differs from a scalar by an operator of norm at most $e$, then
$$
                            e\ge\lambda+1/8 .
$$
The normalization is per unit of each of the two baseline time labels. It places a lower bound on the worst input, regardless of how the diagonal interaction is split.

**Proof.** Test a compact envelope times $\exp[ik(\sigma_A y_A+\sigma_B y_B)]$ for all four choices of signs. For fixed envelope and $k\to+\infty$,
$$
             (A_i-\sigma_i p_i)\psi=O(k^{-1})
$$
in norm. The one-site proof uses $(\sigma_i p_i)^2=p_i^2$ and the derivatives of the envelope through order three. It applies also to the envelope multiplied by either matrix correction. Removing the oscillation, the curvatures therefore approach the following multipliers on each envelope,
$$
 K+\sigma_A\partial_{y_A}V_B-\sigma_B\partial_{y_B}V_A,\qquad
 K=\partial_{t_A}V_B-\partial_{t_B}V_A+i[V_A,V_B] .
$$
The same scalar can be subtracted from all four. Flipping one sign at a time and localizing forces
$`\|\partial_{y_A}V_B\|,\|\partial_{y_B}V_A\|\le e`$ pointwise. In particular any cancellations involving time derivatives or noncommuting internal controls leave these bounds intact.

Evaluate the alternating sum over the four corners $`u_A,u_B\in\{0,1/4\}`$. The contribution of $V_A$ has norm at most $2e/4$ by differencing first in $y_B$, and similarly for $V_B$. On the diagonal their sum is the specified interaction with corner difference $\lambda J+I/8$. Its norm is $\lambda+1/8$, as claimed. Equivalently, take real expectations in a $+1$ eigenvector of $J$ throughout.

**A stronger selection rule.** Suppose projective flatness holds on an open domain, without prescribing the diagonal. The signs force $V_B$ independent of $y_A$ and $V_A$ independent of $y_B$. Take high momentum only in $A$. The term $[A_A,V_B]$ tends to zero on the oscillated packets, and the other terms are unchanged after removing the oscillation. Subtract from the original scalar curvature to get $[A_A,V_B]=0$ exactly. Interchanging sites gives $[A_B,V_A]=0$. Commutation on the core extends to the free domain by boundedness and graph closure, so $V_B$ commutes with $A_A^2$. Since $G>0$ and $V_B$ is independent of $y_A$, this implies $[q_A^2,V_B]=0$. The levels are nonnegative, so $[q_A,V_B]=0$ too. If each correction conserves total charge, each preserves both site charges separately. A signed spectrum with degeneracies of charge square would need a revised argument.

This result uses the full Hilbert space including both momentum signs. Section 2 instead starts with the particular finite, strongly right-moving packets. Neither test imposes the hypersurface deformation algebra of general relativity. In that algebra normal deformations may close on genuine tangential generators. A scalar curvature test alone cannot exclude them.

## 4. A flat extension and its price

One can keep **every** synchronized prediction if one releases the joint support requirement. Take an isolated pair, $H=A_A+A_B+V$, $s=(t_A+t_B)/2$, $r=(t_A-t_B)/2$ and define
$$
 Z(r)=e^{-ir(A_A-A_B)},\qquad
 U(t_A,t_B)=Z(r)e^{-isH}.
$$
The propagator between two cuts is $`U_{\rm end}U_{\rm start}^*`$. Direct differentiation on the common free domain gives

```math
             H_i=A_i+\tfrac12 Z(r)VZ(r)^* .
```

The free terms commute strongly and $H$ is a bounded perturbation of their positive sum. The group construction preserves the domain of that sum. This extension is forced for equal corrections $V_A=V_B$ on a strip with each constant-$`s`$ segment connected to the diagonal. The difference of the two time equations gives $i\partial_r\Psi=(A_A-A_B)\Psi$, and the diagonal fixes its initial data.

Independent times and charge conservation coexist in this construction. Section 2 forces the transported correction to act on configurations outside simultaneous gate contact. Section 3 excludes regular position multipliers. The construction provides no local mechanism for the dependence on both clock labels.

## 5. An ordered carrier instead of a simultaneous gate

For the **prepared input and decision task**, use a different interaction. Remove the direct links, including the scalar inter-pair terms. Give each pair one coherent three-level carrier $m$ initially in charge 1. It can meet $A$, travel forward in time, and then meet $B$. Assume coherent storage, no internal evolution in transit, a prescribed route and external contact availability. The two local operations are
$$
 H_A=A_A+\Lambda f(t_A)g_A J_{Am},\qquad
 H_B=A_B+\Lambda f(t_B)g_B S_{Bm},\qquad \Lambda=8\pi/3 ,
$$
where $S$ is the Hermitian swap and $J$ is as before. Take $0\le f\le1$, smooth, equal to 1 on $[4,4.9]$ and zero outside $(3.8,5.2)$. The external envelope permits interaction when the carrier is present. The packet position sets the rotation within this interval. Each term conserves joint charge locally. The original branch shifts on the free $A_i$ are restored below.

**Consistency on causal cuts.** Permit all monotone paths from $(0,0)$ to $(9,9)$ inside

```math
                \Omega=\{t_B\le3.8\}\ \cup\ \{t_A\ge5.2\} .
```

Thus every possible emission operation precedes every possible absorption operation. In the interaction picture of $A_A,A_B$, each contact depends only on its own time. At most one is active on any cut. If $U_i^I(t_i)$ is its single-contact propagator from zero, then
$$
                U^I(t_A,t_B)=U_B^I(t_B)U_A^I(t_A)
$$
solves both equations on this domain. When $A$ is active the factor on its left is identity. When $B$ is active $A$ has finished. No commutativity of successive operations on the carrier is needed. Disjoint pairs commute. This proves independence of all permitted reorderings, including paths with idle intervals. The internal carrier degree of freedom persists through the idle interval.

**An example of time available for flight.** Separately from reordering cuts, consider a fixed flat background with unit light speed. Place two resting stations $1/4$ apart. Let each running local clock advance between 0.93 and 1.07 label units per proper-time unit. When $t_A=3$, send a light signal starting the waiting $B$ register at $t_B=0$ on arrival. Release the carrier at $t_A=5.2$ and let it travel at speed $1/2$. At arrival, the $B$ reading is at most
$$
              1.07(2.2/0.93+1/2-1/4)<2.81<3.8 .
$$
The run can therefore keep the two contacts causally ordered even with these rate variations. This example supplies a consistent timing assignment. It assumes the starts, stops, coherent transport and available control. The clock rates here are physical rates on a supplied background. The skew paths of §2 would compare two orders of updating a single experiment.

**Branch protection.** For label $j$ let $`L_j^*`$ be its common angular shift in the gate and $M_j$ the two-site transformation of R67. Extend it by

```math
                  M'_j=M_j e^{i q_m L_j^*} .
```

On the $A$ support the two participating shifts coincide, so $J_{Am}$ commutes with the transformation there. The same applies to $S_{Bm}$ on the $B$ support. Thus conjugation removes the shifted free generators exactly. The incoming $`M_j^{\prime *}`$ contributes the phase $`e^{-iL_j^*}`$ from the carrier. On successful return to level 1 this cancels with its outgoing factor. A residual carrier charge $m'$ would contribute the phase error $`(m'-1)(L_j^*-L_j^{\rm out})`$ in the exponent on completed sites. This is why charge conservation alone is insufficient.

**Finite performance.** For the comparison translations all gate support lies within $[4,4.9]$, and $\Lambda\int g=\Lambda(3/16)=\pi/2$. The first contact creates $w$ between $A$ and $m$. The second implements $-i S_{Bm}$, leaving
$$
                   -i w_{AB}\otimes|1\rangle_m .
$$
On the transported state, differentiating in one packet position differentiates only one gate. The other contact is unitary and independent of this variable. The same derivative and Duhamel estimates as §2 give pair norm error
$$
         \epsilon=18\Delta(\Lambda)<5.96\times10^{-6}.
$$
The probability for failure of transfer or carrier reset is at most $\epsilon^2<3.6\times10^{-11}$ for one pair, without conditioning on a completed packet. The angular shifts preserve these charge projectors.

Before restoring the branch shifts the exact and ideal states are products over 4096 pairs. The modulus of each pair overlap is at least $1-\epsilon^2/2$. Their product has modulus at least $1-4096\epsilon^2/2$, giving norm error at most $64\epsilon$ after one common phase adjustment. The transformed evolution is independent of the memory label and the incoming carrier phases are scalar, so this adjustment is shared by all branches. Restoring the branch unitaries preserves the estimate. The ideal state has completed packets, returned carriers and total site charge 8192. The [baseline calibration](../../R67/Inside-ChargeTransfer/README.md) and its inverse distribution circuit then give
$$
          \Pr(\text{wrong decision})\le(64\epsilon+1.32\times10^{-11})^2
                <1.46\times10^{-7}.
$$

The ordered circuit realizes a particular prepared-state transfer. It does not implement the original two-site unitary on arbitrary inputs. It adds 4096 charged carriers and drops the scalar links. The internal record is protected within the model. The controller, momentum exchange, energy cost, geometric placement and gravitational dynamics of these devices remain external. No physical sign of a law is inferred.

## 6. What is checked

Run `python check.py` with NumPy and python-flint. Arb encloses the constants used in the estimates. The finite matrix tests check the carrier order, the two phase symmetries and an illustrative transported completion. All continuum arguments are written proofs. Run `lean -DwarningAsError=true Lapse.lean` with the project Mathlib environment. The 16 declarations cover sign extraction, corner differencing, charge selection, timing and spacelike inequalities, projection and gauge estimates, phase accounting, the group composition identity and overlap accumulation. The operator domains, curvature limits, Duhamel estimates and causal model are outside the Lean scope.

The key outstanding test is whether the complete relational system, with its spatial momentum generators and finite material reference included, admits the cut deformations used here. If it does, a direct contact with the stated support would have to change. The carrier example indicates which resource a more complete construction must account for.

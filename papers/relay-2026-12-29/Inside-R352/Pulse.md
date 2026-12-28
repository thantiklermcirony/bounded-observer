# Can short returns certify a common law of motion?

**R352 · From the original trace law to the network test of R351**

[Private observations](Share.md) · [Original graph criterion](../Load-R351/Recognize.md) · [Transfer with error](Drift.md) · [Exact switch calculations](switch.py)

The preceding study assumed a two-sector Hamiltonian and a control that scales just one coupling. Both can instead be tested. The price here is continuous timing, an experiment that changes settings in flight and one pooled reading of arrivals elsewhere. The total dimension can be unknown. This is an alternative to the finite private test.

## 1. The statement

Take the monoid, one-law functional and mutually exclusive rank-one ports of [the main paper](Share.md), allowing $m\ge1$ ports. Supply a finite list of settings $s$ with a baseline $0$. For each, assume a duration family $u_s(0)=1$, $u_s(t+r)=u_s(t)u_s(r)$ with real times, the two trace equalities of that paper for every duration and $F(u_s(t))\to F(1)$ at zero. Allow products with no extra gate on switching. A continuous semigroup of finite unitaries at nonnegative times also extends by inverses. Only forward runs are needed.

The original representation theorem and the trace tests put all these operations into a single finite space. Each evolution is unitary. Its squared Hilbert-Schmidt distance to identity is $`2d-2\mathrm{Re}\,F(u_s(t))`$, so it is continuous. For any one setting simultaneously diagonalize the commuting unitaries. Continuous circle characters of real addition are exponential, as follows by lifting their angles near zero and solving the continuous additive equation there. Thus $U_s(t)=\exp(-itH_s)$ for arbitrary Hermitian $H_s$. These may differ in every entry. No graph, sign pattern or control action has been imposed.

**Claim.** With positive launch losses and separating fitted profiles as defined below, the tests through fourth order are necessary and sufficient for the following actual structure on the jointly reachable space. Up to one real scalar shift per connected component per setting, every generator is

```math
H_s^\circ=\begin{pmatrix}0&A_s V^\ast\\V A_s&0\end{pmatrix},\qquad
A_s=\mathrm{diag}(a_{s1},\dots,a_{sm}),\quad A_0=I .
```

The first sector consists of the named rays. The second is spanned by the columns $v_i=V e_i$. Components are defined by paths of nonzero overlaps between these columns. The unused orthogonal complement can have arbitrary dynamics. The test establishes a structure, without determining every complex column. For a simple network the further test in Section 5 identifies the map.

## 2. What one change in flight tells us

Write $P_{si}(t)$ for the return to launch $e_i$ at setting $s$. Using the measured expansion and a two-part run define

```math
\begin{aligned}
P_{si}(t)&=1-g_{si}t^2+b_{si}t^4+O(t^6),\\
c_{si}&=\lim_{t\downarrow0}
\frac{1-|e_i^\ast U_s(t)U_0(t)e_i|^2}{t^2}.
\end{aligned}
```

Both segments last $t$, so total elapsed time is $2t$. Define $d_{si}=e_i^\ast H_s e_i$, $X_{si}=H_s-d_{si}I$, $x_{si}=X_{si} e_i$. Unitarity makes the loss the squared norm perpendicular to the launch. Its leading term gives $`g_{si}=\|x_{si}\|^2`$ and $`c_{si}=\|x_{si}+x_{0i}\|^2`$. Fit $a_{si}=\sqrt{g_{si}/g_{0i}}$ and require $g_{si}>0$. Every pair of distinct ports must have different fitted scales in some setting. Require for every setting and port, with $a=a_{si}$,

$$
D_{si}=(1+a)g_{si}+a(1+a)g_{0i}-a c_{si}=0 .
$$

The expression is exactly $`\|x_{si}-a x_{0i}\|^2`$. Thus the velocity away from the launch scales without turning. Hermiticity gives $(a_{si}-a_{sj}) e_j^\ast H_0 e_i=0$ for $j\ne i$. Separation forces the direct off-diagonal entries between ports to vanish first at baseline and then everywhere. Write $v_i=x_{0i}$ in the hidden orthogonal complement, $G=V^\ast V$ and $K_s$ for the hidden compression of $H_s$. Only the diagonal energies and $K_s$ remain to be tested.

## 3. A single pooled coefficient

Define $Y_{si}=(12 b_{si}-4g_{si}^2)/a_{si}^2$. For a centered Hermitian generator the amplitude has zero first derivative. Squaring its series gives $`12b_{si}=\|X_{si}^2e_i\|^2+3g_{si}^2`$. The component of $X_{si}^2e_i$ on its launch is $g_{si}$. Splitting the remainder between other ports and the hidden space now gives

```math
Y_{si}=\sum_{j\ne i}a_{sj}^2 |G_{ji}|^2+\|(K_s-d_{si}I)v_i\|^2 .
```

The observer needs one more number. At baseline launch each port and count arrivals at **any other named port**. Retain only the sum over launches. Uniform sampling and multiplication by $m$ gives the same expectation. Since direct couplings have vanished, the first possible cross amplitude is $-G_{ji}t^2/2$. Hence

$$
Z=4[t^4]\sum_i\sum_{j\ne i}|e_j^\ast U_0(t)e_i|^2
=\sum_i\sum_{j\ne i}|G_{ji}|^2 .
$$

The required equalities are

$$
\sum_iY_{0i}=Z,\qquad \sum_iY_{si}=\sum_j a_{sj}^2 Y_{0j}\quad\text{for each }s .
$$

The first makes all baseline hidden residuals vanish by nonnegativity. The second, after interchanging the indices using $|G_{ji}|=|G_{ij}|$, makes every other residual vanish. The [Lean proof](Block.lean) checks the vector splitting and this cancellation given the generator-column hypotheses.

## 4. Why the test controls later motion

Every $v_i$ now satisfies $K_s v_i=d_{si} v_i$. Self-adjointness makes $d_{si}=d_{sj}$ whenever $G_{ij}\ne0$. Thus on each overlap component, all its ports and their hidden columns span a common invariant space. Different components are orthogonal. Subtracting the common scalar on each gives exactly $H_s^\circ$. These scalars produce a phase which disappears in every named transition probability, including arbitrary switched words. Each hidden column is itself obtained from $H_0e_i-d_{0i}e_i$, so this accounts for the entire space generated by the launches. The reverse implication follows by substitution into the same identities.

To certify a setting as a single load at $f$, verify $a_{fi}=1$ for $i\ne f$ and $a_{ff}>1$. This checks its action on the observable sector. A simultaneous setting requires its own check. Nothing in the proof predicts the action of an untested button.

**Why the extra records matter.** Tensor the actual motions with an identity and launch $e_i\otimes b_i$ for unit labels $b_i$. Private returns for all switched words are unchanged. The pooled coefficient loses exactly $\sum_{i\ne j}|G_{ji}|^2(1-|\langle b_j,b_i\rangle|^2)$. For orthogonal labels no signal ever reaches a different port. Enough unused dimensions allow the same total size in both experiments.

Without the switch experiment, conjugate just one setting by a hidden sign reversal fixing every port. Every static transition probability stays the same at all times, yet that setting's departing velocities reverse. And order four really is needed in general. Add a nonzero hidden scalar energy to a real two-dimensional single-port example with nonzero coupling and zero original diagonal. For any fixed sequence of waits proportional to $t$, all probabilities are even under $t\mapsto-t$ by complex conjugation. The unchanged off-diagonal velocities give identical terms through third order, while the fourth-order residual detects the added energy. The example also works in a disjoint sum of such ports with separating controls.

## 5. A graph without simultaneous loads

Now suppose there is one certified load per port. Put $a_f=a_{ff}$, $h_f=a_f^2-1$. The diagonal of $G$ is $g_{0i}$. For $e\ne f$ the pair modulus follows from $Y_{fe}-Y_{0e}=h_f|G_{fe}|^2$.

For distinct $e,f,g$ use the return $p_{gf}$ at $e$ after setting $f$ for time $t$ followed by $g$ for time $t$. A zero index means baseline evolution for that segment, including its time. Then

```math
\begin{aligned}
[t^6]\,(p_{gf}-p_{g0}-p_{0f}+p_{00})
&=-2\,\mathrm{Re}(G_{eg}G_{gf}G_{fe})\,C,\\
C&=\frac{(a_g-1)h_f+(a_f-1)h_g}{48}
+\frac{h_f h_g}{36}>0 .
\end{aligned}
```

To verify it, remove the component shifts before expanding the amplitudes. For the action of powers on $e$, write $\Delta_f H^k e=((H_f^\circ)^k-(H_0^\circ)^k)e$. The first differences are zero for powers zero and one. Powers two and three give $(a_f-1)G_{fe}e_f$ and $h_f G_{fe}v_f$. The $g$ coordinate at power four is $h_f G_{gf}G_{fe}$. In the double difference of amplitudes take inner products of the corresponding differences on the left and right. Odd total powers vanish. The $(2,2)$ term vanishes by orthogonality. The three pairs $(2,4),(4,2),(3,3)$ give exactly the three terms above after multiplication by $(-i)^6$ and division by the factorials. Each single difference of amplitudes begins at order four or later. Consequently taking probabilities doubles the real part at the first mixed order. [Exact Gaussian-integer tests](switch.txt) include 240 complex cases.

The unloaded real amplitude after removing the offset is the power-series square root of the return with constant term one. Its term of order $2j$, multiplied by $(-1)^j(2j)!$, gives $`(G^j)_{ee}`$. Summing over launches and applying Newton identities through $j=m$ gives the rank. Apply [the R351 theorem](../Load-R351/Recognize.md) with $w_e=G_{ee}/2$ and normalized entries $G_{ef}/\sqrt{w_e w_f}$. The pair moduli, real triples and rank decide ordinary weighted simple incidence, and recover all endpoints without isolated vertices up to renaming. Overall complex conjugation still preserves probabilities, since every port-to-port term has even degree after the shifts are removed.

The required maximum order is $\max(4,2m)$, omitting triples for $m<3$. The worst-case $2m$ for $m\ge4$ persists under arbitrary switched private returns and the one pooled fourth-order reading. In a twisted $m$-cycle every monomial in a private amplitude is a closed alternating walk on the $2m$-cycle of bonds and sites. Time dependence changes its real weights, never its endpoints. No walk shorter than $2m$ winds, so every phase factor cancels before then. The ordinary baseline detects the twist at order $2m$. This statement concerns joint Taylor degree at zero. A long preselected gate word in [the finite test](Share.md) is a different resource.

## 6. Scope

The proof connects a trace representation to a restricted class of controlled motions, conditional on the data and the specified preparations, clocks and coherent composition. [Rotation](Rotation.md) proves that an ideal connected ordinary graph with these controls can supply the finite tests of the main paper. [Drift](Drift.md) treats imperfect control and [Intervals](Intervals.md) gives finite-wait error budgets. [Near](Near.md) and [Loop](Loop.md) address the separate graph and phase questions. None of these assumptions follows from finiteness alone.

[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Pair.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One shared control and the state space of two qubits

**Bounded Observer · 21 December 2026 · Conditional reconstruction for review**  
[Guide](README.md) · [Single-system derivation](Echo.md) · [Lean algebra](../../collection/Record-Law/Pair.lean) · [Checks](../../collection/Record-Law/pair.py) · [Results](../../collection/Record-Law/pair.txt)

## 1. What is being selected?

The [minimal active mixture result](Echo.md) gives a three-dimensional ball without stipulating an ambient physical distance. This note adds two such systems and **one** reversible pulse paired to one measurable correlation. In a common normalization, positivity forces the two local rotation rates to have equal magnitudes. The joint state space then consists of exactly the density matrices of two complex qubits in suitable coordinates. We do not assume a joint positive matrix cone.

The general subject has strong precedents. [Masanes, Müller, Pérez-García and Augusiak](https://arxiv.org/abs/1111.4060) classify bipartite ball models with locally accessible statistics and continuous reversible dynamics. [Krumm and Müller](https://arxiv.org/abs/1804.05736) study connected reversible circuit models. Our purpose is an explicit route from selected pooled readings to the generator, the rate calibration and an impossibility test using two forbidden outcomes. No priority claim is intended.

## 2. Extra inputs

Choose centred unit ball coordinates. The following are operational additions to the single-system shape result.

* Every unit direction $a$ permits an unbiased binary measurement with outcomes $\pm1$ and mean $a\cdot r$. Independent local rotations act on these readings in the ordinary way. Three axis pulses per side generate those rotations at common positive local rates $\alpha$ and $\beta$ per equal dose. The rates may initially differ between the sides. A reflection of a local coordinate chart fixes the sign convention.
* Product preparations and joint local measurements exist. Ordinary linearity under mixing, absence of signalling from the remote choice of direction, and local tomography are assumed. More explicitly the operational state is $(r,s,T)$, with $T$ a real $3\times3$ array of correlations and product probabilities

```math
p_{\epsilon\delta}(a,b)=\tfrac14(1+\epsilon a\cdot r+\delta b\cdot s+
\epsilon\delta a^TTb),\qquad \epsilon,\delta\in\{-1,1\}.
```

Here the extension of local readings to joint experiments is linear in the directions. The marginals and correlations determine the whole state. Products give $T=rs^T$. Independent rotations act as $r\mapsto Rr,\ s\mapsto Ss,\ T\mapsto RTS^T$. The state set $K$ is compact and convex with the product probabilities nonnegative. Products already affinely span the fifteen coordinates.
* Write $u=v=(0,0,1)^T$ in the two local charts. One control with generator $L$ is paired to the correlation $C=u^T T v$, the mean of a product of two signs. It is a reversible one-parameter affine flow preserving $K$. Its own reading and each fair pooling of that reading with one local axis reading are stationary to first order under the paired pulses, as in [Echo](Echo.md). Equal dose and equal mixing weights are part of the test. These conditions apply across the state set. Affinity means they can be checked ideally on an affine basis.

The correlation pulse is a real resource. Asking the correlation question does not imply the existence of this pulse. Nor does the ball shape alone imply access to its sharp measurements.

## 3. Six mixed tests fix how the marginals move

The local pulse paired to $a\cdot r$ acts on the first index of $T$ by $`\alpha[a]_\times T`$, where $`[a]_\times x=a\times x`$. The corresponding second pulse acts by $`\beta T[b]_\times^T`$. Polarizing stationary pooled readings gives $L(a\cdot r)=-X_a C$ and the corresponding second identity. Therefore
$$\dot r=\alpha u\times(Tv),\qquad
\dot s=\beta v\times(T^T u). \tag{1}$$
These conditions already require a nontrivial joint control.

## 4. The missing correlation derivatives

A pure product $(x,y,xy^T)$ has zero probability for the outcome opposite $x$ on the first system, jointly with either outcome along any second direction. Both derivatives of that probability must vanish because the flow exists for both signs of time. Interchanging systems gives
$$\dot T^T x=\dot s,\qquad \dot T y=\dot r.$$
A particular solution on all products is
$$\dot T_0=\alpha(u\times x)v^T+\beta u(v\times y)^T.$$
For the difference write $Z=A+B(x)+D(y)+M(xy^T)$ with constant, linear and bilinear terms, by affinity. The identities $Zy=0$ and $Z^Tx=0$ under independent sign reversals of unit $x,y$ split into their four parity components. In particular $Ay=B(x)y=0$ and $D(y)^T x=0$, so the first three terms vanish. The remaining tensor $M_{ij,kl}$ is antisymmetric in $j,l$ and in $i,k$, by polarizing the two quadratic vanishings. Thus it is **symmetric** under exchanging the index pairs $(i,j)$ and $(k,l)$.

Another symmetry gives the opposite conclusion. The centroid and covariance of uniform volume on $K$ are preserved by every affine automorphism. Independent local rotations fix only the zero vector, so the centroid is zero. The covariance has no cross blocks and is scalar within each of the three blocks $r,s,T$. For example, independent half-turns kill every cross term between unequal pairs of tensor indices, and quarter-turns equate the variances. A rotation on the other factor kills any covariance of a marginal with $T$. Positivity of the tensor block follows from the product span. Differentiating covariance preservation on that block therefore makes $M$ skew. Hence $M=0$. By affinity on the product span,
$$\boxed{\dot T=\alpha(u\times r)v^T+\beta u(v\times s)^T.} \tag{2}$$
In particular $L C=0$ as required.

## 5. A wrong pair of rates makes a negative probability

Prepare unit $x\perp u$ and $y\perp v$. Equations (1)–(2) give $r(t)=x\cos(\alpha t)$, $s(t)=y\cos(\beta t)$ and $x^T T(t)y=1$. For example $T(t)v=(u\times x)\sin(\alpha t)$ and $T(t)^Tu=(v\times y)\sin(\beta t)$. Measure along the starting axes $x,y$. The two initially forbidden outcomes now have probabilities
$$p_{+-}=\tfrac14[\cos(\alpha t)-\cos(\beta t)],\qquad p_{-+}=-p_{+-}.$$
Both must vanish at every small time. Their second derivatives require $\alpha^2=\beta^2$. The chosen orientations give $\alpha=\beta$. If the rate convention differs between devices, this fixes their relative calibration under the specified shared pulse. It does not supply a numerical value for Planck's constant.

At rates 1 and 2 and dose $\pi/3$, the putative pair would be $+1/4,-1/4$. This is a contradiction within the assumptions. It is not a prediction that nature returns negative frequencies. A failed calibration test could instead mean an unaccounted control channel or a failure of the tomography model.

## 6. Identify the cone only now

Introduce the Pauli matrices $\sigma_i$ as a representation of the real coordinates. Map the state to
$$\rho=\tfrac14[I\otimes I+r\cdot\sigma\otimes I+I\otimes s\cdot\sigma
+\sum_{ij}T_{ij}\sigma_i\otimes\sigma_j].$$
This is at first just a trace-one Hermitian matrix. Using $\sigma_i\sigma_j=\delta_{ij}I+i\epsilon_{ijk}\sigma_k$, equations (1)–(2) with equal rates are exactly $\dot\rho=-i(\alpha/2)[(u\cdot\sigma)\otimes(v\cdot\sigma),\rho]$. Local rotations likewise act by local conjugation. Conjugate the one shared pulse by local rotations to obtain all nine Pauli products. Along with the six local generators they span the traceless Hermitian matrices. Products of the fifteen one-parameter subgroups contain a neighbourhood of the identity by the inverse function theorem and so generate the connected group $SU(4)$.

A rank-one product preparation is present. Unitary conjugation reaches every rank-one projector, and convex combinations give every positive trace-one matrix. Conversely, a product rank-one effect is nonnegative on $K$. Applying the reversible controls before it tests every rank-one projector, excluding any matrix with a negative eigenvalue. Thus $K$ is exactly the two-qubit state space. If arbitrary random processing of a four-outcome product measurement is allowed, diagonalization and these controls also implement all binary effects $0\le E\le I$. Arbitrary instruments and preparation costs require separate assumptions.

## 7. Networks and their limits

For a connected network assume that all product statistics determine the state, independent products and product readouts exist, and that the affine pair operations leave each spectator's single-site marginal unchanged. Calibrate the pair operation with the other sites independently maximally mixed. Require a consistent choice of orientations at each site. A sign conflict around a loop or a hidden joint coordinate can obstruct this argument.

**The extension to correlations is then forced.** If a spectator has pure marginal $y$, fix a product measurement on all other sites. For each outcome the joint probabilities with a measurement along any spectator direction $n$ are $(p\pm n\cdot v)/2$. Positivity gives $|v|\le p$. The sums of the $p$ and $v$ over the other outcomes are 1 and $y$. Thus every $v=p y$, since $|y|=1$ saturates the triangle inequality. The spectator factorizes from all other statistics. The same holds at the output of a pair operation that preserves its marginal.

Apply this to an initially fully pure product. Hold all local inputs except one spectator fixed. The output expectation of any pair statistic is $a+b\cdot y$ by affinity. Its correlation with that spectator is the vector $(a+b\cdot y)y$ by the preceding factorization. This too must be affine in $y$. Averaging its values at $y$ and $-y$ would give the same vector for every unit $y$, forcing $(b\cdot y)y$ constant. Taking a perpendicular direction and then a parallel one forces $b=0$. Repeat for every spectator. The pair output therefore agrees with the calibrated mixed-spectator experiment and the joint output factorizes on all pure products. They span the entire product chart, so the action extends on all coordinates as the calibrated linear pair action with identity on the rest. This step needs no assumption that the unknown global state is already a positive matrix.

Under these conditions neighbouring pairs implement swaps up to a global phase, so any two sites can be brought together and restored. Arbitrary Pauli strings then follow by induction. Commuting a nonidentity string with a two-site Pauli term that anticommutes on exactly one occupied site and acts on a new site gives a nonzero multiple of a string with one more occupied site. Local rotations choose its axes. This generates all traceless Hermitian directions. The same product state and product effect orbit argument gives the full complex state space of any finite connected register. This identifies a circuit kinematics under the stated extension rule. It does not select a physical Hamiltonian or an error model.

[The replay](../../collection/Record-Law/pair.py) checks the linear generator, the linear constraints on the unknown tensor block, the failure of unequal rates, agreement with explicit matrix evolution, and the generated operator spans through four sites. [Lean](../../collection/Record-Law/Pair.lean) covers selected algebra including the equality of the rate magnitudes. The continuous group and state-space proofs are written arguments.

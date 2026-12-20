# Can a closed reader certify the work law?

[Joint law](JointLaw.md) · [Source jets](MatterInput.md) · [Memory](HiddenMode.md) · [Exact checks](WorkAccess.py) · [Output](WorkAccess.txt)

**Audit.** The work argument is correct for the complete conjugate pairing it assumes. A reversible reader can report a nonzero circulation in a passive apparatus if one control moves with another and escapes the meter. Even access to the entire 36-dimensional space of allowed stress gradient changes can miss a failure of the work law. We give a covariant example at the derivative orders in question.

**[P] A replacement for the work assumption.** Within the local ansatz of [JointLaw](JointLaw.md), access to two gravitational polarizations on five specified matter-null normals and 25 specified changes of stream density gradients forces the curvature derivative of material stress to be a nonzero multiple of the Einstein derivative. The test uses no off-shell strain cycles or upper bound on the gradient rank. It needs genuine independent access to these changes at **each** background. The gravitational probes are additional to the seven electromagnetic directions in that paper.

## 1. A missing work contribution

Let $y$ be a visible strain, $s$ a second coordinate locked to a command $x$, and

$$
 E(y,s)=\tfrac12[(y+s)^2+s^2],\qquad s=x .
$$

This positive storage supplies two calibrated forces. The meter counts only $`(y+x)\,dy`$. The other actuator contributes $`(y+2x)\,dx`$. Around the unit square, $x$ first, the visible work is $1$, the other work is $-1$ and the total is zero. Both signs reverse in the reverse order. The visible force vector $(0,y+x)$ has an asymmetric derivative. The full one is the gradient of $E(y,x)$. A free hidden coordinate at equilibrium would give $E_s=0$, which removes this mechanism.

**Finite implementation.** One packet moves around four sites. Its registers hold direction $d=\pm1$, phase $q$ indexing the four successive corners $(0,0),(1,0),(1,1),(0,1)$, a pointer modulo 17 and capacity 5 or 6. At a tick advance phase and position by $d$, add twice the visible work to the pointer and draw twice the change in $E$ from the battery. Battery content is capacity minus $2E$, always nonnegative. The two endpoint forces averaged on each edge give the exact integral. All control, signal and pointer data travel one edge per tick. There is no faster channel.

Direction reversal conjugates this permutation to its inverse. The mechanics and battery return after four ticks. The pointer records $+2$ or $-2$ in half units. After 68 ticks the entire state returns. The [calculation](WorkAccess.py) checks all 1,088 states. This is an autonomous finite counterexample to inferring completeness of the work meter from reversibility and zero net cycle work. It tests a common transport speed only. It supplies neither a relativistic dispersion law nor the continuum equations below. For comparison, [Scheibner and colleagues](https://doi.org/10.1038/s41567-020-0795-y) relate antisymmetric elastic response to cyclic work in active media.

## 2. What even unrestricted matter gradients can miss

Use the conventions of [JointLaw](JointLaw.md), with $S$ the electromagnetic stress and $M^\nu=\nabla_\mu F^{\mu\nu}$. Work in fixed units. Consider

$$
 I=\tfrac14 R_{abcd}F^{ab}F^{cd},\qquad
 P=G-(1-I)S,\qquad J=M .
$$

An appropriate constant carrying units can multiply $I$. The law is smooth, frame equivariant and passes the optical test. Its curvature derivative has the extra rank-one term $`S\,d_R I`$. For $F_{01}=1$ as the only independent nonzero entry, $I=R_{0101}$ and $2S=\mathrm{diag}(1,-1,1,1)$. On normal $k=(1,0,0,0)$, $d_R I[Q(k,h)]=h_{11}$. Take $u_{00}=u_{11}=1$ and $v_{00}=2$ with other entries zero. Then $x=h_{11}$, $y=S:h$ identify $u,v$ with the two axes of section 1. The extra term pairs as $`x\,dy`$. The term $`y\,dy`$ integrates to zero. The pure gauge $v$ gives zero curvature, yet $`v:S\,d_R I[Q(k,u)]=1`$. Thus the missing work has exactly the skew part required to conceal a failed metric test on this pair.

**Compatible derivatives.** Since $\nabla\cdot S=-FM$, material balance is equivalent to

```math
 S^{\mu\nu}\partial_\mu I= I F^\nu{}_\rho M^\rho .
```

Near the above field $S$ is invertible. This fixes the four entries of $dI$. For any target stress gradient $t$ with divergence $FM$, prescribe

$$
 \nabla G=t+(1-I)\nabla S-dI\otimes S .
$$

Its divergence contraction vanishes. Metric third derivatives can supply this $\nabla G$ and the specified $dI$ independently. Indeed the twenty normal cubes of [MatterInput](MatterInput.md) give gradient rank 36 for $G$. The Ricci-free waves in section 3 add four independent changes of $dR_{0101}$ with $\nabla G$ unchanged. The $F$ derivative part of $dI$ is fixed at given $R,F,H$. The nonzero minors persist on a neighbourhood. The unrestricted map to $\nabla P$ therefore has rank **40**, since the scalar term can supply arbitrary divergence. After imposing matter balance every allowed $t$ remains accessible.

**There is an open set of compatible jets.** Choose positive densities for the rank-14 stream catalogue in section 3. Choose $H_{abc}=(g_{ab}j_c-g_{ac}j_b)/3$ so the cyclic identity holds and $M=j$. Choose $G=T+S$ and $I=0$. The Ricci contraction is onto, and a Ricci-free change can set $I$ independently. Nearby triples $(R,F,H)$ still give attainable stress and current values by the density rank and positivity. Stream gradients obeying balance can then be matched as above. This covers exactly the differentiated stress equation and the value of the current equation. Higher compatibility, including integrability of the prescribed $dI$, and evolution on a spacetime neighbourhood are separate questions.

## 3. Five gravitational directions and 25 changes of matter

Fix the lower data $g,R,F,H$ throughout. Write $E_R$ for the derivative of the contravariant Einstein tensor with respect to algebraic curvature. All tests compare derivatives at the same event. For the following statement no particular form of $P_R$ is assumed.

**Waves.** Require changes $\delta\nabla R=k\otimes Q(k,h)$ at unchanged material stress gradient. Overall nonzero scales are immaterial. For $t=1,2,3,4,5$ take

```math
 \begin{aligned}
 k&=(1+t^2+t^4,2t,2t^2,1-t^2-t^4),\\
 e&=(0,1-t^2+t^4,-2t^3,-2t),\\
 f&=(0,-2t^3,1+t^2-t^4,-2t^2).
 \end{aligned}
```

Use $h=e\otimes e-f\otimes f$ and $h=e\otimes f+f\otimes e$. The covectors $k$ are null. The two equal-length spatial polarizations are transverse and orthogonal. These are the [usual transverse traceless amplitudes](https://arxiv.org/pdf/gr-qc/0501041#page=7). The ten $Q$ have zero Ricci contraction and rank ten by exact elimination. They span $\ker E_R$ since the algebraic curvature space has dimension twenty and $E_R$ has rank ten. Differencing the stress equation gives $P_R Q=0$ on each. Consequently $P_R=L E_R$ for a linear endomorphism $L$ of symmetric tensors.

The unchanged gradient has a physical interpretation for the massive cold streams. Across a weak front with continuous velocities and densities, let their first derivative jumps be $k\otimes V$ and $k r$. The force equation gives $(u\cdot k)V=0$. The continuity equation then gives $(u\cdot k)r=0$. A massive future velocity has $u\cdot k\ne0$, so the material stress gradient is continuous. Existence of both gravitational fronts with continuous lower fields, including $H$, is still an input. A speed measurement alone cannot replace it.

**Matter.** Require 25 changes of the form $\delta\nabla T=w\otimes uu^t$. For $i=1,\ldots,25$, set

```math
 \begin{aligned}
 (a,b,c,d,e,f)&=((i^j\bmod29)-14)_{j=1}^6,\quad s=a^2+b^2+c^2,\\
 u&=(1024+s,64a,64b,64c),\\
 w&=(-64(ad+be+cf),u^0d,u^0e,u^0f).
 \end{aligned}
```

Each $u$ is future timelike and $w(u)=0$. Use unit four-velocity $U=u/(1024-s)$ and absorb the normalization into a small density derivative change in one stream with its velocity derivatives fixed. This preserves the homogeneous balance and continuity conditions. Realizability in a coupled solution is required, as for the waves.

The same catalogue with unit mass and alternating charge $q=(-1)^{i-1}$ gives value rank 14 on $(UU^t,qU)$. Allowing all three density gradients per stream orthogonal to $u$ gives joint gradient rank 51 and stress gradient rank 36 by the method of [MatterInput](MatterInput.md). These are kinematic spans. The proof below needs only the single prescribed change per stream.

The tensors $uu^t$ span all ten output components. Thus $L$ is onto and $N=L^{-1}$ exists. Differencing at fixed lower data now gives $\delta\nabla G=w\otimes N(uu^t)$. The contracted Bianchi identity requires

$$
 \sum_\mu w_\mu [N(uu^t)]^{\mu\nu}=0,\qquad \nu=0,1,2,3 .
$$

These 100 homogeneous rows in 100 unknown entries have rank **99**. The identity is a solution, so $N$ is a nonzero scalar times the identity. The [script](WorkAccess.py) constructs each row on the ten independent symmetric entries and eliminates modulo the prime 1009. This proves a rational lower bound of 99, and the identity supplies the matching upper bound. The wave and source spans use the same minor argument.

We have proved $P_R=\alpha E_R$ with $\alpha\ne0$ pointwise. This gives transversality directly by Bianchi. It also gives reciprocity because contracting the Ricci symbol and subtracting half its trace times the metric is self-adjoint in the strain pairing. The remaining open-domain and electromagnetic arguments of [JointLaw](JointLaw.md) apply unchanged. The trial law in section 2 fails the wave requirement.

**Why five and 25?** These counts are sharp for unrestricted linear maps at one event with these two types of access. They make no minimality claim for an entire covariant theory.

* Fewer than ten tested Ricci-free amplitudes leave a functional $\ell$ nonzero on $\ker E_R$ that kills all those amplitudes. Then $P_R=E_R+g^{-1}\ell$ passes those waves. Some other null amplitude has $\ell(Q)\ne0$ by the span above. This persists over an open patch of null directions by continuous choice of polarization. Four independent normals in that patch can vary the four gradient slots of $\ell$ freely at fixed Einstein gradient. Thus all allowable source changes can be matched while transversality fails.
* After the wave reduction each single prescribed gradient change gives at most four constraints on $N$. With at most 24 changes the kernel has dimension at least four and contains nonscalar invertible matrices arbitrarily close to the identity. The corresponding Einstein gradient changes satisfy the divergence constraint and are attainable by the rank-36 calculation. If $L=N^{-1}$ gave full transversality, it would carry every divergence-free Einstein gradient to a divergence-free gradient. Applying the 25 tests to $L$ itself would force it to be scalar, a contradiction.

The [recorded numbers](WorkAccess.txt) are arithmetic checks. No physical access experiment was performed.

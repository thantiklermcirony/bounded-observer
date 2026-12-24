[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Access/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How far can the observer reach?

**R118 · Spatial and temporal access · Daniel John Murray · 25 December 2026**

[Which exact records are possible?](Records.md) · [A local two-speed device](../Collision/README.md) · [Sharp bounds](../Rates/README.md) · [Local calculations](../../../../papers/records-2026-12-25/Inside-R118/Access/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Access/check.txt) · [Energy test](../../../../papers/records-2026-12-25/Inside-R118/Access/cross.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Access/cross.txt) · [Four scalar lemmas](../../../../papers/records-2026-12-25/Inside-R118/Access/Access.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R118/Access/Access-log.txt)

The earlier two-speed device repairs a partially measured assignment inside one conserved energy shell. It can address both carriers at once. Here we make the packet locations explicit. We find two different obstructions. One concerns what is outside the observer's reach. The other concerns whether the supply of time coherence can implement a perfectly localized gate.

## 1. A sharp access law

Use two moving rails, slow and fast, with one excitation on each. Each excitation has a label A or B. The logical state rides on the slow rail. The two assignments are $L=(A,B)$ and $R=(B,A)$, with the same normalized joint position wavefunction $G(x,y)$ and logical input in both. The labels may equivalently denote the two R117 carriers. A reported branch changes the balanced assignment $|\beta\rangle=(|L\rangle+|R\rangle)/\sqrt2$ to $|\alpha\rangle=a|L\rangle+b|R\rangle$, where $a,b\ge0$ and $a^2+b^2=1$. We remove known branch phases. Define
$$
 \lambda=\langle\beta|\alpha\rangle=(a+b)/\sqrt2,\qquad
 q=\sum_{x,y\in I}|G(x,y)|^2 .
$$
The region $I$ contains the sites the observer can operate on at the recovery stage. A site either holds the corresponding rail with its label or the vacuum for that rail. This is a tensor factorization into accessible and inaccessible modes. Allow an arbitrary joint operation inside $I$, even with auxiliaries, leaving the exterior alone. The apparatus initially has no record correlated with the assignment. Require a deterministic return for the reported flag. The optimum squared fidelity with the whole original state in the free frame is
$$
                     \boxed{F_I=[q+(1-q)\lambda]^2.}
$$
This is an upper bound for any more restrictive local apparatus.

**Proof.** Sort the exterior into mutually orthogonal sectors. The vacuum sector has weight $q$ both before and in the target. In every nonvacuum sector, at least one exterior label identifies the assignment. The two remaining probabilities are $(1-q)a^2,(1-q)b^2$ at input and $(1-q)/2,(1-q)/2$ in the target. The observer cannot change these probabilities. Purify the operation. The overlap of its output with the target times any waste vector is bounded sector by sector by Cauchy–Schwarz. Summing gives $q+(1-q)\lambda$. Maximizing over the waste gives the bound on fidelity. This does not require a measurement of the exterior.

For attainment apply a single coherent label rotation $\alpha\mapsto\beta$ only on the subspace where both rails are inside. Act as identity otherwise, preserving all positions and the logical state. The overlap is exactly the bound even for entangled position wavefunctions. In particular the observer must not measure which of the two cases occurred. This construction allows spatially controlled gates without imposing the full free energy constraint.

For the two R117 branches $\lambda=\cos(\pi/12)$. With no joint access the best return probability is $0.933012702$. At $q=1/2$ it is $0.966216089$. Perfect return requires $q=1$ for nonblind positive filtering. If the packet centers separate at speed $|v_f-v_s|$, each support is within radius $r$ of its center and $I$ has diameter $D$, then $|v_f-v_s|t>D+2r$ implies $q=0$ for initially coincident centers under rigid translation on a line. This conclusion uses finite support and one region. Long tails, multiple laboratories, encounters on a ring and an observer who can redirect the carriers need separate treatment.

## 2. A perfectly selective location can be impossible even at full access

Now give the signal a finite-dimensional free evolution $T_t$ that translates the joint position state while leaving the label and logical factors untouched. Denote $G_s=T_s G$. Let $C_t$ be the evolution of an independent apparatus initially in pure state $c$. Include all supplies of time coherence and any independent stationary eigenstate auxiliaries. Demand a time-translation covariant isometric dilation, including its waste. A mixed input may be purified with an inert extra register.

Ask the **same** recovery with the same flag to obey two requirements.

* On the near packet $G\alpha$, restore $G\beta$ perfectly.
* On the translated remote packet $G_s\alpha$, leave $G_s\alpha$ untouched.

These are tests of a spatially selective device. A separate location record provided as input would change them. They do not require the same waste or the return of the clock. A strictly local operation on an empty region would ordinarily be expected to leave the remote packet alone. This formulation explicitly requires the exterior state and the local vacuum to survive in that test.

**Obstruction.** Put $p(t)=\langle G|T_t G\rangle$ and $\chi(t)=\langle c|C_t c\rangle$. If both tests succeed, the two pure outputs factor with respective waste vectors $u,v$. Preservation of the inner product of the near input with the time-translated remote input gives

```math
                 p(t+s)\chi(t)=\lambda\,p(t+s)\langle u|V_t v\rangle ,
```

where $V_t$ translates the waste. For a finite spectrum $p$ is a finite exponential sum with $p(0)=1$. Its zeros are isolated. Hence there are arbitrarily small $t$ with $p(t+s)\ne0$, **even if the near and remote sites are perfectly orthogonal**. For all such times $|\chi(t)|\le\lambda$. Continuity at zero contradicts $\chi(0)=1$ when $\lambda<1$. Only continuity of the clock orbit is needed. The same proof works whenever the packet overlap has no open interval of zeros about $s$.

This explains why granting both packets at one instant is still insufficient. A unitary rotating assignments everywhere commutes with the label-independent propagation and passes the near test, but acts also on the remote packet. A laboratory switched by an external drive need not satisfy the stated closed energy accounting. Locality of an interaction Hamiltonian alone does not imply the remote test for the full scattering map.

## 3. A finite error floor

Keep the remote test exact. Write $F$ for the near fidelity, $a_t=\lambda |p(t+s)|$ and $b_t=|p(t+s)\chi(t)|$. Project the translated remote output onto the near target times the full waste space. Its projected norm is $a_t$. The actual joint overlap is $b_t$. Cauchy–Schwarz on this projection and its complement yields
$$
 b_t\le a_t\sqrt F+\sqrt{1-a_t^2}\sqrt{1-F}.
$$
Consequently

```math
 1-F\ge\left[b_t\sqrt{1-a_t^2}-a_t\sqrt{1-b_t^2}\right]_+^2 .
```

The scalar step is in [Lean](../../../../papers/records-2026-12-25/Inside-R118/Access/Access.lean). If the apparatus energy occupies an interval of width $W$, centering that interval and taking the real part gives $|\chi(t)|\ge\cos(Wt/2)$ for $W|t|\le\pi$ in units $\hbar=1$. Use this lower bound for $b_t$ after multiplying by $|p(t+s)|$. The right side increases in $b_t$. A stationary apparatus with a pure energy input allows $t=-s$ and gives $F\le\lambda^2$, attained by doing nothing.

One can also allow both tests to be imperfect. If their fidelities are $F_0,F_s$, the two angles $\arccos\sqrt{F_0}$ and $\arccos\sqrt{F_s}$ must sum to at least $`[\arccos a_t-\arccos b_t]_+`$. Indeed project each actual pure output onto its desired signal times arbitrary waste and normalize. The two projected rays have absolute overlap at most $a_t$. Apply the triangle inequality for angles of rays via the two actual outputs. This inequality follows directly by splitting two unit vectors along a common third ray and bounding the perpendicular overlap by the product of the two sine lengths. A zero fidelity makes the bound immediate.

## 4. One tick versus the full time law

Take an 11-site ring. Each rail has momentum eigenvalues $2\pi k/11$, $0\le k<11$. Use free generator $P_s+2P_f$ with identity factors implicit. The one-tick unitary shifts the slow rail one site and the fast rail two. Start with both at site zero and take $s=1$. The joint return amplitude is the product of the two normalized Fourier sums. Its magnitude at one tick is zero. For width $W=0.25$, a test near $t=-0.998$ gives near error at least 0.01862 when the remote output is exact. For width 1 the same method still gives a positive bound, about 0.00000356. The [numerical search](../../../../papers/records-2026-12-25/Inside-R118/Access/cross.txt) gives witnesses, without claiming the best bound over all operations. The momentum generator here is a logarithm of a shift. It is not a derivation of local continuous field dynamics.

If one demands conservation only at integer ticks, the obstruction can disappear. Let $T$ be the joint shift and $V$ a localized unitary. Introduce an eleven-state marker shifted cyclically by $C$. Use
$$
          U=\sum_{j=0}^{10} T^j V T^{-j}\otimes |j\rangle\langle j| .
$$
This commutes with $T\otimes C$ and applies $V$ at marker zero. It works for a local conditional assignment rotation. The [matrix example](../../../../papers/records-2026-12-25/Inside-R118/Access/check.py) uses a phase reflection at the coincident site as a simple nonconstant local gate. It passes the integer test and fails the continuous generator test. This distinction matters if one tries to infer the full energy constraint from a sequence of discrete observations.

## Limits

The [simulation](../../../../papers/records-2026-12-25/Inside-R118/Access/check.txt) compares 212 local rotations with unconstrained singular-value optima. The four formal statements cover scalar algebra, not the tensor factorization or covariance proof. No physically realized moving laboratory has been modeled. The hard question now is what error is possible for an autonomous local interaction of finite duration, with the clock, scattering states and record region all specified. This result cannot force universal equal speeds by itself. [Continuous-time scattering](../Collision/README.md) gives an explicit arrival-triggered exception. [Transport](../Transport/README.md) separates fixed launches and horizon-dependent packets.

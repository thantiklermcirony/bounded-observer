# What can an observer rule out about the geometry of waves?

**Daniel John Murray · Bounded Observer · R466 · Mathematical study for review**

[The observation](Observation.md) · [Proof of the boundaries](Boundary.md) · [1,024-launch design](Trial.md) · [Reproduce](README.md)

An observer sees finite wave experiments. Could apparently different speeds become identical once all the weak paths are accounted for? Could an apparently shared geometry conceal a split? Both are possible. This study calculates exactly how much unaccounted response each explanation needs.

## The setting

Retain the [periodic incidence model](../Draft-R465/Main.md). There are three integer translation labels, period $N\ge4$, and $d\ge2$ calibrated real internal components. A finite list of ports has integer shifts $v_a$ and real matrices $B_a$. Unknown lifts of the same endpoint can make very different contributions. Write

```math
 A_a=B_a^\mathsf{T}B_a,\quad t_a=\mathrm{tr}\,A_a,\qquad
 T=\sum_a v_av_a^\mathsf{T}\otimes A_a,\quad
 Q(p)=\sum_a(p\cdot v_a)^2 A_a,\quad L=\mathrm{tr}\,T.
```

The known cap $B>0$ bounds $L=\sum_a |v_a|^2t_a$. Let $s=B-L$. These norms measure errors in the specified coordinates. A change of labels can change the cap. The physical wave metric is unknown. The model already assumes translations of rank three, linear reversible wave motion, a conserved norm, a rule for measuring probabilities and the ability to mark true boundary crossings.

A common geometry means $T=G\otimes I_d$ with $G$ positive definite. For decisions assume strictly positive acoustic response for every nonzero direction and polarization. Define the split size

```math
 \sigma(T)=\sup_{|p|=1}\|Q(p)-\mathrm{tr}\,Q(p) I_d/d\|_{\mathrm{op}}.
```

Measure full-law error by the same supremum of the operator error in $Q$. All positive results use independent one-tick launches with selectable finite dyadic phases and an edge detector. No upper frequency promise is required. All impossibility results allow the richer coherent queries of R465, with no extra device metadata. The number of padded channels is the same across alternatives. Exact knowledge of the active count changes the problem.

## The boundary theorem

Let $C$ consist of finite sums of $xx^\mathsf{T}\otimes A$, with $x\in\mathbb R^3$ and $A\succeq0$. Real directions occur as limits of integer directions. Define

```math
 \Lambda(T)=\min_{G\in\mathrm{Sym}_3}
 \left\{d\,\mathrm{tr}\,G : G\otimes I_d-T\in C\right\}.
```

A certificate must have probability at most $\alpha$ of ever issuing a wrong answer in any admissible world, for fixed $0<\alpha<1/3$. It can wait indefinitely on unresolved cases. The positive rules below stop almost surely on each world on the indicated side. For decisions use the promise common or $\sigma(T)\ge\epsilon$, with $\epsilon>0$. The split rejection test also works for any split against the common null.

| Result sought at the given world | Exact condition for such a rule |
|---|---|
| Estimate all of $Q$ to error at most $\epsilon$ | $s<2\epsilon$ |
| Certify a common geometry against the promised split | $`s<d\epsilon/(d-1)`$ |
| Reject common geometry at a split | $\Lambda(T)>B$ |

The table concerns a world with enough zero ports for the adverse alternatives. One is enough for the first two rows. At most $3d(d+1)$ suffice in the third. There is one trivial exception to the first row if the zero law is admitted, $L=0$ and $B=2\epsilon$. A fixed midpoint then already works everywhere. The boundary at equality matters. Each negative result rules out reliable pointwise termination even when there is no deadline.

**Why a single number matters.** Every possible limit of wave laws compatible with observations arbitrarily close to this world's lies in

```math
                 T+\{H\in C:\mathrm{tr}\,H\le s\}.
```

With enough spare ports every element of this set is approachable. Its radius in the requested error is exactly $s/2$, with center $T+(s/2)I_{3d}$. This center is an estimate and may itself exceed the physical cap. Measurements locate $T$ progressively from below. The cap tells us how much could still be missing. [Derivation and equality cases](Boundary.md)

## Three routes into the result

* [A finite experiment](Trial.md) tests a specified split using only two launch choices and 1,024 independent shots. The model predicts a false alarm probability below 3.88% and detection above 95.64%. No device was run.
* [Two ways to stop](Stop.md) use either one independently calibrated total or a census of active channels. The latter needs individually readable labels. A bound on how many labels might be active leaves the obstruction intact.
* [What a fixed deadline requires](Deadline.md) gives a necessary and sufficient tail criterion for classes closed under deleting remote ports. This distinguishes finite evidence in one world from a guaranteed cost over a family.

The central finding is about the limits of inference inside an assumed dynamics. It gives neither a derivation of that dynamics from boundedness nor evidence that nature follows this lattice model. [Scope of the proof checks](Formal.md)

# What equilibrium would have to do to give a common cone

**Bounded Observer R589 · A conditional link between finite thermodynamics and the arrival races**  
[Transport theorem](Common.md) · [Current tests](rings.py) · [Transcript](rings.txt) · [Prior loop questions](../Draft-R588/Law.md)

A two-way race around a moving triangle is a statement about macroscopic signals. Can one replace it by a condition on a finite Hamiltonian? Here is one sufficient route using the response of a thermal ensemble to a change of a link phase. It also exposes an important failure. **All equilibrium link currents can vanish at every temperature in a whole machine and still conceal a circulating phase.**

## 1. A finite criterion

In a labelled single-excitation sector let $H$ be any finite Hermitian matrix. There is one vertex per basis record. The graph has an edge for every nonzero off-diagonal entry. Give its oriented entry a phase increment $\theta$, with opposite increment on the reverse entry. Write

```math
 F_\beta(H)=-\beta^{-1}\log\mathrm{Tr}\, e^{-\beta H},\qquad
 J_{ij}=\frac{\partial F_\beta}{\partial \theta_{ij}}
       =-2\,\mathrm{Im}(H_{ij}(\rho_\beta)_{ji}),\qquad
 \rho_\beta=\frac{e^{-\beta H}}{\mathrm{Tr}\, e^{-\beta H}} .
```

This sign is a convention. The derivative identity follows by cyclicity under the trace. Fix **one** $0<\beta<\infty$. The following are equivalent.

1. A diagonal basis change makes $H$ real.
2. On every induced chordless ring, keep exactly the inherited matrix entries and diagonal, equilibrate that principal submatrix, and find zero slope on one chosen ring edge.
3. For all real diagonal potential shifts in any prescribed nonempty open set, every edge slope of the shifted full machine vanishes.

No translation coordinates or assignment of edge lengths appear in this criterion. Ring isolation is an intervention. It must preserve the other entries, including the flux. If only the untouched system is available, the criterion need not be accessible.

### The ring calculation

Consider a ring of $n\ge3$ vertices with nonzero product of hoppings $R e^{i\phi}$ around it, $R>0$. In $\det(\lambda I-H)$ only the two directed complete cycles carry the angle. All other permutations contributing to the determinant use fixed points and transpositions. Thus

$$
 p(\lambda)=q(\lambda)-2R\cos\phi.
$$

For $\sin\phi\ne0$ every eigenvalue is simple. Otherwise the matrix at a repeated root has nullity at least two and every cofactor vanishes, contradicting $\partial_\phi p=2R\sin\phi\ne0$. Differentiating the simple roots gives

$$
 J=-\frac{2R\sin\phi}{\sum_j e^{-\beta\lambda_j}}
      \sum_j\frac{e^{-\beta\lambda_j}}{p'(\lambda_j)} .
$$

The last sum is the highest coefficient of the degree at most $n-1$ polynomial interpolating the exponential at the eigenvalues, by Lagrange interpolation. Subtract this polynomial from the exponential and apply Rolle's theorem $n-1$ times. The coefficient is $(-\beta)^{n-1} e^{-\beta\xi}/(n-1)!$ for some $\xi$ in the spectral range. There is no cancellation to zero. With $W=\lambda_{\max}-\lambda_{\min}$ this gives

$$
 \frac{2R\beta^{n-1}}{n!}e^{-\beta W}|\sin\phi|
 \le |J|\le
 \frac{2R\beta^{n-1}}{n!}e^{\beta W}|\sin\phi|.
$$

At zero or $\pi$ flux the Hamiltonian is real after rephasing, so $J=0$ even at a degeneracy. This proves the exact test and also shows why long weak rings can be hard to test. A bound $|J|\le\epsilon$ constrains $|\sin\phi|$ only as far as the first inequality allows.

A cycle with a chord splits into two smaller cycles whose phase products multiply to its phase after dividing out the positive squared chord magnitude. Induction therefore makes every cycle product real when the chordless ones are real. Make the edges of a spanning forest real by successive rephasings. Each remaining edge is now real by its fundamental cycle. Conversely the same gauge works for every principal restriction and diagonal shift. This proves 1 and 2 equivalent and implies 3.

For the reverse implication from 3, the derivatives are real analytic in the diagonal entries with strictly positive partition denominator. Vanishing on an open set extends to all shifts. Give every site outside a chosen chordless ring a common potential $M\to+\infty$. The finite cluster of bounded eigenvalues and its matrix exponential converge on the ring to those of its principal block. Indeed on a fixed contour around that block's spectrum, the complement resolvent is $O(1/M)$ and the block inverse formula gives uniform convergence. The other eigenvalues tend to infinity by the bounded off-diagonal perturbation estimate. Their Gibbs weights vanish. Thus the ring inherits zero slope. This proves 2. Analytic continuation here is an exact identifiability argument. It would be ill-conditioned as an experimental recipe.

## 2. One physical candidate and two ways to defeat it

Suppose, in this single-excitation ensemble, the phases are actual adjustable variables with no additional energy cost or constraint. Hold the magnitudes and diagonal fixed. A **global minimum** of $F_\beta$ then makes every hopping negative real up to rephasing. To see this choose $c\ge\max_i H_{ii}$. Expand $`\mathrm{Tr}\,\exp(\beta(cI-H))`$ in powers. At fixed walk length, each closed walk contributes at most the product of its entry magnitudes to the real trace. A matrix with off-diagonals $-|H_{ij}|$ attains all bounds together. Conversely a maximizing trace must saturate each walk, so all cycle products of $-H$ are positive and the tree argument applies. This suffices without a separate test on each ring.

That is an **extra variational law**. A Gibbs state of fixed $H$ minimizes free energy over states and need not minimize over interactions. A many-fermion pressure can even prefer $\pi$ plaquette flux as in [R588](../Draft-R588/Metric.md). Both zero and $\pi$ are compatible with the weaker reality test. The above one-particle argument cannot be transferred unchanged to a many-body partition function.

* In the [calculation](rings.txt) a genuine thermal triangle has slope magnitude 0.18690233 and a directional transition gap of 0.46805005 at time 0.7. Thermal equilibrium alone permits this.
* Let $A_{jk}=i^{jk}/2$ for $j,k=0,1,2,3$ and $H$ have zero diagonal blocks and off-diagonal blocks $A,A^\dagger$. Then $H^2=I$ and the full Gibbs density is a real linear combination of $I,H$. All full-machine slopes vanish at every temperature. Yet the square on vertices $0,4,1,5$ has a non-real product and a slope of magnitude 0.00432382 at $\beta=1$. Even all free one-time transition probabilities of the unshifted machine are reciprocal. A diagonal potential in the example makes their asymmetry measurable. This is why the restriction or shift in section 1 matters.

## 3. From a finite machine to signal geometry

Make the following operational assumptions explicit.

* For each tested platform, including platforms in motion, the forward and reversed route are realizable as transposed experiments on the same finite, autonomous transport sector, or equally calibrated copies. The marked ports are diagonal subspaces. The two terminal ports are on the same station. Reversing a journey exchanges launch and receive ports. Conversions, packet shaping and delays either obey the same reversal rule or cost subleading time in the limit. The initial and final resource constraints must be closed under this exchange.
* In the basis of those ports the finite transport Hamiltonian meets one of the conditions in section 1. This is **a condition in each platform's own stationary description**. A real Hamiltonian in the lab alone does not establish it in a moving array. A bias-dependent or history-dependent medium need not satisfy it.
* A viable record is specified by a common transmission threshold on the whole route. The threshold times have leading affine, translation-invariant limits with the concatenation and availability properties in [Common](Common.md). The single-clock comparison must test actual direction-dependent leading flight times. An arbitrary delay inserted to make a slower path tie is excluded.

In the real gauge $e^{-itH}$ is symmetric under transpose. Thus exchanging terminals transposes the transmission block, preserving **all** singular values at each time. This also holds with a sequence of diagonal filters, if the reverse route reverses both the word and the durations. It applies to the maximal transmission and record decision rule of [Horizon](../Draft-R588/Horizon.md) when that model's encoder and decoder conditions hold on both ends. It need not apply to a directed dissipative amplifier or a receiver lacking the required preparation modes. In the specified class the threshold sets and their earliest times coincide, including any common detection losses. Taking the scaled limits gives the two race equalities of Common, without first prescribing a norm.

**Conditional implication.** Given the listed structure and semialgebraic signal cones, this microscopic test at rest and at a spanning set of drifts implies a common Lorentz cone. With fewer drifts the transverse freedom is exactly as in Common. This chain can fail at the thermodynamic hypothesis, the construction of stationary moving devices, the availability of the reciprocal port experiment, or the limiting description. In particular a background field that acts differently on moving bodies is a possible failure, even when every stationary signal is reliable. The two-port promise must be verified on the devices, not inferred from a rest-frame sign convention.

**A falsification order.** Test a protected ring first by changing its flux in both directions, checking that the other entries remain calibrated. Test port reciprocity independently by reversing the same finite transfer. Then compare whole-route arrivals including relays, and finally the [echo ratios](Common.md). A nonzero ring slope refutes the proposed microscopic sufficient condition. It need not refute a common macroscopic cone. A failed mixed race with individually successful triangles challenges universality between carriers.

For context see [time reversal in quantum walks](https://arxiv.org/abs/1405.6209), [complex phases and transport](https://arxiv.org/abs/1208.4049), [persistent currents and free energy](https://arxiv.org/abs/0804.1689), and [discrete magnetic heat flow](https://arxiv.org/abs/math/0312450). No historical priority is asserted. [The checks](rings.py) are synthetic and the proof above is on paper.

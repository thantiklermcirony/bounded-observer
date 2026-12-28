# Every test can agree and the speed can still change

**Daniel John Murray · Bounded Observer · R337 · Identification theorem and counterexample**

[Interactive comparison](index.html) · [Winding memory](Winding.md) · [Study](README.md) · [The finite observer](Inside.md) · [Exact replay](shadow.py) · [Results](shadow.txt)

An observer has access to an entire finite periodic network. Suppose the observer has unlimited time to repeat measurements, maintain memories, change the launch, and compare the results. Is that enough to establish how a wave would travel over distances far larger than the network?

**Even knowing the whole finite Hamiltonian leaves this question open unless the rule for extending it is constrained.** Here the alternative preserves corner cancellation and the wave sectors. It changes the range of the interactions. A way out is to track how the couplings cross the boundary.

## 1. A fifty-percent difference that no register on the original grid sees

Write $L=D^\dagger D$ for the face Laplacian of [Inside](Inside.md). In the extended network replace $D$ by

$$
\widetilde D=Dg(L),\qquad
g(x)=1+\frac{(6-x)(3-x)((3-x)^2-3)}{216}.
$$

Keep the Hermitian adjoint on the reverse block. All coefficients are real in position space. A polynomial in the Laplacian has finite interaction range. The identity $B^\dagger D=0$ gives $B^\dagger\widetilde D=0$. For $0\le x\le6$ the three numerator factors have absolute values at most 6, 3 and 6. Hence $1/2\le g(x)\le3/2$.

The side-three room has positive face Laplacian eigenvalues $6,3,3\pm\sqrt3$. The correction vanishes at all of them. On the kernel of $L$, $D$ already vanishes since $`\|Du\|^2=u^\dagger L u`$. Consequently

$$
\widetilde D=D\quad\text{on the whole side-three room}.
$$

This equality includes every phase-sensitive matrix entry. Tensoring with the same detector, clock and memory and adding the same interactions preserves equality. Any sequence of the same internal operations consequently gives the same joint record distribution, including adaptive operations by induction on their previous records. This argument covers operations on the folded matrices and their systems. Physically reopening a boundary or addressing previously identified paths separately supplies additional information.

On the periodic continuation, each positive face frequency at Laplacian value $x$ is multiplied by $g(x)$. The acoustic branch has $x\to0$. Since $g(0)=3/2$, the relative face speed increases by **50%**. A device that correctly classifies $R=1$ within the nearest-neighbour family will produce exactly the same distribution for this alternative with actual ratio $3/2$. In particular no decision between those two descriptions using those data alone has worst-case error below one half. A fair guess attains one half.

This is a failure of an extrapolation. The [observer proof](Guards.md) in the stated nearest-neighbour family survives.

## 2. A concrete way to split this pair

Repeat the experiment on a side-four grid. Use the mode with phases $(\pi,0)$ and choose the lower dual eigenvector, so $s=1$, $x=2$. At the original $R=1$ the face frequency is $\sqrt{12}$. For the alternative it is $(26/27)\sqrt{12}$. The same phase is accessible on side three with a true antiperiodic horizontal boundary, since $e^{3i\pi}=-1$. Apply the boundary change to the physical lifted paths, including the paths inside $g(L)$.

One can avoid comparing close frequency estimates. Prepare the normalized face mode without its edge partner and later test occupation in the face sector. Its amplitude there is the cosine of frequency times elapsed time by the two-level singular-vector dynamics. At the common time $13\pi/\sqrt{12}$ the original returns with certainty. The alternative returns with probability $\sin^2(\pi/54)$, about 0.00338. This assumes an independently calibrated time and mode preparation. It is a proposed comparison of specified finite models. It does not prove that either one occurs in nature.

## 3. Any finite list can be copied

Take **any finite menu** of finite periodic grids and twists, including any finite extra choices of size and boundary phase. Let $S$ contain all positive face Laplacian eigenvalues in that menu. Define

$$
p(x)=\prod_{\lambda\in S}(1-x/\lambda)^2,\qquad
g_r(x)=(1-p(x))^2+r p(x),\qquad r>0.
$$

We have $g_r(0)=r$, $g_r=1$ on $S$ and $g_r>0$ everywhere on the real line. The same argument gives a **single** translation-invariant finite-range rule matching every complete Hamiltonian on the menu while changing the face speed by any prescribed positive factor. See [Shadow.lean](Shadow.lean) for scalar checks. The construction retains the same regular lattice symmetry and eigenvectors. It permits extra couplings, a growing range and potentially large coefficients. It does not give a uniformly short-range alternative for all menus. The order of quantifiers matters. A single continuous symbol matching a dense union of phases agrees everywhere.

For an adaptive protocol with a finite tree of tests one can take the union of its branches before constructing the rival. An unknown continuously randomized twist taken from an interval is outside this finite-menu argument. So is a measurement of a derivative.

## 4. What is sufficient?

**Polynomial degree.** If $Dg(L)$ is the only permitted modification and $g$ has degree at most $m$, equality of the complete blocks forces $g(\lambda)=1$ at each observed positive eigenvalue. More than $m$ distinct values force $g=1$ identically. For $m$ or fewer, adding a sufficiently small nonzero multiple of $\prod_{\lambda\in S}(x-\lambda)$ preserves positivity on $[0,6]$ and changes $g(0)$. This gives a sharp threshold for this class. The side-three example has the smallest possible nonconstant degree in this class.

**Known interaction range.** For a translation-invariant Hermitian lattice generator write its symbol

$$
H(k)=\sum_z H_z e^{ik\cdot z},\qquad H_{-z}=H_z^\dagger.
$$

Here $z$ is an integer cell displacement in a fixed marking. A periodic side-$`n`$ cell identifies coefficients with the same displacement modulo $n$. The full matrix gives their sums. If every component of $z$ has magnitude at most $m$ and $n>2m$, no two such displacements fold together. This recovers the whole symbol. An analogous condition suffices for a general supplied support if it has distinct residues.

**Known tails.** For odd $n=2m+1$, let $\bar z$ be the centered representative of each residue. Form $\widehat H(k)$ by putting the folded sums at their centered representatives. At zero the matrices agree. For a direction $\xi$,

```math
\|H(t\xi)-\widehat H(t\xi)\|\le
 |t|\sum_{z\ne\bar z}\|H_z\|\,|\xi\cdot(z-\bar z)|.
```

This follows from $|e^{ia}-e^{ib}|\le|a-b|$. Each ordered eigenvalue obeys the same bound by the min-max principle. Thus the right-hand sum bounds the discrepancy of any corresponding one-sided linear slopes at zero that exist. For example if $\max_j|\xi_j|\le1$, twice the omitted first moment $`\sum \|H_z\|\sum_j |z_j|`$ over the tail suffices. Only a bound on what lies beyond the room justifies discarding it. No Euclidean norm on spatial positions is needed for this comparison.

**Response to winding.** Suppose the observer can impose a physical boundary phase $\theta$ in each periodic direction and coherently follow the Bloch block continuous from zero uniform translation. In a uniform gauge on the repeated side-$`n`$ lattice that block is $H(\theta/n)$. Its derivative with respect to the imposed phase along $\xi$, multiplied by $n$, therefore supplies the directional derivative of the full symbol at zero. If $P$ projects onto the zero eigenspace of $H(0)$, the first-order slopes are the eigenvalues of $P H'(0;\xi)P$ restricted to that space. To see this, solve the eigenvalue equation for the complementary component using the invertible complementary block. The component is of order $t$ for an eigenvalue near zero, so its feedback into the zero subspace is of order $t^2$ for a smooth symbol. The leading equation on the zero space is the displayed compression. Equivalently one can directly follow the near-zero frequency branches.

For approximate data, a forward difference with phase step $h>0$ in a calibrated common gauge incurs operator error at most

```math
\frac{h}{2n}\sum_z \|H_z\|\,|\xi\cdot z|^2+\frac{2n\sigma}{h}
```

when each of the two block readings has error at most $\sigma$. This uses the second-order exponential remainder. It assumes the zero projection and common gauge are known. A measured frequency at one very small phase is still only one more sample unless a remainder bound is justified.

The crucial distinction is operational. Rephasing a stored finite matrix according to chosen representatives cannot recover the paths already merged in its entries. A boundary that responds separately to the actual windings can. One candidate for the next physical principle is an internally realizable charge reference that tracks these windings with controlled errors.

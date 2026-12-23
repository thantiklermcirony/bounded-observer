# Six particles can move together and retain an internal correlation

**R49 · A two-cell quantum comparator without gravity**  
[Calculation](check.py) · [Enclosures and controls](results.txt)

In one finite example all six bosons start on the left. In **54.1546%** of repetitions all six arrive on the right, where their internal spins still violate a separable-pair bound. Even without selecting any arrival outcome the bound is violated. Hopping, local interactions and an ordinary time parameter suffice. This matters when interpreting a positive tilt in the gravitational calculation.

There is also a test that distinguishes the two specified generators at a matched clock setting. With a different, symmetric preparation of 32 particles, the dimensionless collective cross term exceeds **1.036** in the fast-hopping dimer and lies between **0.990 and 1.001** under the homogeneous gravitational prescription. The comparison assumes known material coefficients and ordering. It is a model calculation with no experimental data.

## 1. The local Hamiltonian

Use four modes $a_{rj}$ with cells $r=L,R$ and internal labels $j=0,1$. Put $n_r=n_{r0}+n_{r1}$, $q_r=(n_{r1}-n_{r0})/2$. In unit cells the dimensionless matter law is $f(z,q)=2z+(z+q)^2+\eta q^2$. With $\hbar=1$, interaction scale one, and the common $2N$ omitted, take
$$
 H=-J\sum_j(a^\dagger_{Lj}a_{Rj}+a^\dagger_{Rj}a_{Lj})
    +\sum_r[(n_r+q_r)^2+\eta q_r^2].
$$
Use literal number squares. For $\eta=1$ the onsite term is $n_r^2/2+2n_{r1}^2$. Each species total is conserved, while the hopping changes both local amounts. For instance $\dot n_{Lj}=iJ(a^\dagger_{Lj}a_{Rj}-a^\dagger_{Rj}a_{Lj})$. There is no gravitational square root, prescribed dilution or instantaneous long-range gate. The two cells share one link. This finite unitary model does not establish a relativistic propagation law or equilibration.

Prepare the normalized $N$-boson condensate of the orbital $`\sqrt p\,|L\rangle+\sqrt{1-p}\,|R\rangle`$ with every internal state $|+\rangle$. For total species-one count $k$, the evolution is exactly a matrix exponential of size $(N-k+1)(k+1)$. The occupation basis has hopping elements $-J\sqrt{n_{\rm src}(n_{\rm dst}+1)}$. Keep the relative phases **between** $k$ blocks. Measuring $k$ before the spin experiment would change the preparation. The two species must be coherent internal states with a common reference permitting preparation and readout rotations.

## 2. Observables and a finite transfer test

Use the R48 sign convention. For $A=\sum_r a^\dagger_{r1}a_{r0}$ and a known analysis angle $\theta$, define
$$
 S_X=e^{-i\theta}A+e^{i\theta}A^\dagger,\quad
 S_Y=i(e^{i\theta}A^\dagger-e^{-i\theta}A),\quad S_Z=2k-N .
$$
Write $P=(Y-2Z)/\sqrt5$, $Q=(2Y+Z)/\sqrt5$ and use the corresponding collective sums. Measure

```math
 C=\langle\{S_Y,S_Z\}\rangle/(2N)=(N-1)T_{yz},\qquad
 \mathcal R=\frac{\langle S_X^2+S_Q^2-S_P^2\rangle-N^2}{N}.
```

Here $T_{yz}$ averages distinct ordered particle pairs. A product pair contributes a dot product of Bloch vectors with one axis reflected, at most one. Summing distinct pairs and adding the diagonal terms gives $\mathcal R\le0$ if all internal particle pairs are separable. This test allows spatial entanglement and does not assume a fully symmetric **internal** state after tracing position. It concerns particle spin correlations. It is not a test of entanglement between cells.

Take $N=6,\eta=1,p=1,J=8$, $t=4\log(4/3)/7$, $\theta=7t$. These are exploratory parameters. Use the same reference axes for every arrival outcome.

| Outcome at readout | Probability | $C$ | $\mathcal R$ |
|---|---:|---:|---:|
| All preparations | 1 | 0.89530139 | 0.58848447 |
| At least four on right | 0.88573893 | 0.85260127 | 0.76980416 |
| All six on right | 0.54154594 | 0.85402794 | 0.97826330 |

The mean right fraction is $0.85276842$. The left composition $\langle q_L\rangle$ changes from zero to $0.20780379$ while the total mean remains zero. The two selected rows overlap. The cell-number cuts commute with every spin sum, so their conditional statistics can be collected at each axis on independent preparations. The last row needs only right-cell spin measurements after heralding all six. At $J=0$ no particle crosses, though a local tilt remains. A positive tilt by itself certifies neither transport nor gravity.

**Counterflow control.** Change only $\eta$ to 3, the [special case of the two-current test](../Flow/README.md). The onsite term now factors by species as $n_{r0}^2+3n_{r1}^2$. Still, $C=1.14689948$, $\mathcal R=0.20742117$, and all six arrive with probability $0.50690541$. Conditional on complete arrival, $\mathcal R=1.30997678$. Interactions within each species suffice for this internal signal. Matching an energy polynomial alone does not identify the continuum rates or stability of the lattice.

**Independent arithmetic check.** The script encloses ten quantities for each law to width $10^{-9}$. Use unnormalized creation monomials with norm squared $\prod n_{rj}!$. The initial polynomial is $(a^\dagger_{L0}+a^\dagger_{L1})^6/\sqrt{2^6 6!}$. Transfer entries in this basis are integers $n_{\rm src}$. Since $[H,k]=0$, incorporate the readout rotation into $H'=H-7k$ and use unrotated axes. In the physical norm $`\|H'\|\le108+48+42=198`$. Enclose $\log(4/3)=2\mathrm{atanh}(1/7)$ by 16 power terms and a geometric tail. Replacing $t$ by $164389755686732/10^{15}$ costs less than $2\cdot10^{-16}$ in time. The degree-140 exponential expansion has vector remainder at most $33^{141}/141!$ by unitarity and the integral remainder. The total vector error is below $4\cdot10^{-14}$. Even after a cut with probability above $0.50$, normalization costs a factor at most $2/\sqrt{0.50}$. The observable norms are bounded by $4N$ using $`\|S_i\|\le N`$. Thus each expectation error stays below $10^{-11}$, within the checked interval margins. The separate normalized Fock eigensolver agrees.

## 3. When is a single spatial mode justified?

Start instead at $p=1/2$ with all particles in the bonding mode. Let $M=k-N/2$. Projecting onto this mode gives, up to a constant,
$$
 H_{\rm bond}=(N+1)M+\tfrac{1+\eta}{2}M^2 .
$$
Indeed a species $j$ contributes the vector $v_j=(j+1/2,\sqrt\eta(j-1/2))$ to the two squares. Distinct particles share a site with probability $1/2$. The projected onsite energy is $(|\sum_i v_i|^2+\sum_i|v_i|^2)/2$, using particle indices $i$. The extra unit in the frequency comes from self terms. Normal ordering the onsite squares would give $N-1$ instead of $N+1$. The choice matters.

With $\theta=(N+1)t$ and $\phi=(1+\eta)t/2$ the projection is one-axis twisting. Flipping one spin changes the residual phase by $\phi$ times the sum of the other spin signs. Each fair spectator gives a factor $\cos\phi$, and a spectator weighted by its sign gives $i\sin\phi$. Flipping two spins in the same direction produces spectator factors $\cos(2\phi)$. Thus

```math
 T_{yz}=\sin\phi\,\cos^{N-2}\phi,\quad
 T_{yy}=[1-\cos^{N-2}(2\phi)]/2,\quad
 \mathcal R=(N-1)(1.6T_{yz}-0.4T_{yy}).
```

The last identity uses internal permutation symmetry of the projected state. In the full dimer the script uses the three-axis definition.

**Analytic control at $\eta=1$.** With $J=0$, condition on a tagged particle's cell, whose probability is $r=p$ or $1-p$. Each other particle is in that cell and species one with probability $r/2$. A flip of the tag changes the energy by $2+4k_{\rm other,1}$ there. Therefore, with $u=e^{4it}-1$,

```math
 C=(N-1)\mathrm{Im}\!\left[e^{-i(N-1)t}\sum_{r=p,1-p}
 \frac{r^2u}{2}(1+ru/2)^{N-2}\right]
```

where both sites enter even at equal weights. For $N=6,p=1/2,t=\pi/4$, the exact answer is $-5\sqrt2/64$, while the projection predicts $+5\sqrt2/8$. The sign itself fails. At $J=4096$ the full numerical answer is $+0.884264$. Fast hopping is useful only with an appropriate initial orbital. In the all-left transfer example the final probability outside the bonding subspace exceeds $`98\%`$.

**Finite error bound for the bonding input.** In a fixed species string, use spatial signs $D_i=\pm1$ for the two cells. Subtract the projected energy and bonding hopping energy. The remaining generator is

```math
 2J n_-+W,\quad W=\sum_{i<j}(v_i\cdot v_j)D_iD_j
 \ge-\tfrac12\sum_i |v_i|^2
```

where $n_-$ counts antibonding excitations. This labeled-particle representation restricts to the bosonic dynamics by simultaneous symmetrization. Each sign flips a bonding mode. From the bonding vector $b$, the pair flips are orthogonal. Thus $\langle b|W|b\rangle=0$ and $`\|Wb\|\le\beta=(5/2)\sqrt{\binom N2}`$ at $\eta=1$. Parity of $n_-$ is conserved. On the even complement of $b$ the compressed generator is at least $\gamma=4J-5N/4$.

Write the evolved vector as $a b+e$, $e\perp b$. With $\gamma>0$, conservation of the zero energy expectation implies $`\gamma\|e\|^2\le2\beta\|e\|`$. The equation for $a$ gives $|a-1|\le2t\beta^2/\gamma$. Orthogonality of the species strings yields the uniform state error
$$
 \Delta\le (2\beta/\gamma)\sqrt{1+t^2\beta^2}.
$$
The error in $C$ is at most $(N+2)\Delta$. Indeed $`\pm\{S_Y,S_Z\}\le S_Y^2+S_Z^2\le N(N+2)I`$, since each pairwise Pauli dot product is twice swap minus identity and at most one.

## 4. A matched clock without gravity

Set $\eta=1$ and match the calibrated linear phase, $\theta=4\log[2/(1+z_f)]$, by choosing $t=\theta/(N+1)$. This matches a rotation parameter, not the entire state. The dimer has no expansion. In the homogeneous gravitational comparator with the same density polynomial, set $x=k/N$, $y=(k+1)/N$ and

```math
 h(z,x)^2=1+2z+z^2(2x^2+1/2),\qquad
 \delta_k=8\int_{z_f}^1\frac{x+y}{h(z,x)+h(z,y)}\,dz.
```

This phase step follows by rationalizing $4N[h(z,y)-h(z,x)]/z^2$ in the positive-root prescription. With $j\sim\mathrm{Bin}(N-2,1/2)$ the gravitational $C$ is $(N-1)E[\sin(\delta_{j+1}-\theta)-\sin(\delta_j-\theta)]/2$.

At $N=32,z_f=1/2$, the projected dimer gives $1.06123039$. For $J\ge10^5$ the state bound above puts the full result above $1.036$. The script checks the projection exceeds $1.058$ with elementary small-angle lower bounds and the correction is below $0.022$. For gravity it encloses each decreasing integrand by 16,384 left and right rectangles with integer square-root bounds. All residuals lie inside $[-1.5,1.5]$, so sine is monotone. Degree-37 Taylor bounds then give $`0.990<C<1.001`$. The numerical estimate is $0.99636569$. This is a finite separation with the stated high hopping cost. The ordering of the two predictions actually reverses between $N=8$ and $10$.

In the large-$`N`$ projection, $C\to\theta$. For the gravitational comparator the binomial weight concentrates at $1/2$. Taking the derivative of the phase step there and dividing by two gives

```math
 C\longrightarrow\theta-2\int_{z_f}^1\frac{z^2}{(1+z)^3}\,dz .
```

The integrand is the correction from differentiating the square root a second time. This limit for the projected dimer transfers to the full bonding input if $(N+2)\Delta\to0$, for example $J/N^2\to\infty$ at fixed $\theta$. No fixed-hopping thermodynamic limit is claimed. Changing the interaction strength, adding a calibrated internal field, or changing how density is quantized can shift the comparison. Independent calibrations are essential.

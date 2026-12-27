# How long must an observer look?

[Reading guide](README.md) · [Adjacent measurements](Neighbors.md) · [Other experiments](Experiments.md) · [Exact thresholds](globaltest.txt)

## 1. The comparison

At each contact a fresh input supplies exactly one unit of charge. In the R283 model this is energy four and the two particles needed for one pair. Between releases the entire apparatus has charge in an interval of width $D$, an integer. Include all energy-bearing drives, loss ports and discarded particles. Assume exact conservation, a fresh definite input each time, and permanent release of each output. Allow arbitrary neutral memory, degeneracy and programmed controls. The reader may store the outputs coherently. There is no assumed spatial metric here.

Each raw output has two possible pairs of fermionic modes. Each pair contains one A orbital of energy one and one B orbital of energy three. In paired occupation bits the ideal vector is

$$
 g(z)=\frac{|00\rangle+z|01\rangle+z|10\rangle+z^2|11\rangle}{2},
 \qquad |z|=1.
$$

For the R282 middle input this is forced on each nonzero pure Gaussian branch before the energy ceiling. The two crossed one-pair amplitudes are equal, say $b$, and the same-side low pair is absent. The Gaussian minor identity makes the product of empty and full amplitudes equal to $b^2$. Each branch costs at least $4|b|^2$ in probability. The Bell weight is one half, so these bounds exhaust the unit budget. The four magnitudes must agree. **Sharing the phase across contacts is an additional hypothesis.** This is a particular source comparison.

Without an absolute phase reference the common-phase product on $N$ contacts is represented by

$$
 \rho_N=4^{-N}\sum_{k=0}^{2N}\binom{2N}{k}|D_k\rangle\langle D_k|.
$$

Here $D_k$ is the normalized equal sum of strings with $k$ occupied pair bits. They span the same space as the products $g(z)^{\otimes N}$ by Fourier inversion. Its projector $P_N$ acts as zero outside the paired code. The rival may emit odd and unpaired outcomes. Use **raw releases** throughout, before any upper filter or postselection.

We ask for the smallest worst-case probability that a width-limited apparatus escapes detection, requiring zero flags on the ideal state. A flag effect with zero expectation on $\rho_N$ kills every $D_k$ by positivity. The largest allowed flag is therefore $I-P_N$.

## 2. Exact optimum for arbitrary initial states

Let $A$ be the $(D+1)$-site tridiagonal matrix with diagonal two and adjacent entries one. Put

```math
 \boxed{M_D(N)=\max_{\substack{0\le a,b\le D\\ |a-b|\le N}}
       \frac{(A^N)_{ab}}{\binom{2N}{N+a-b}}.}
```

**Theorem.** The minimum worst-case miss probability is exactly $M_D(N)$. The bound applies to every closed apparatus above, including a stationary stream. Attainment here allows a prepared initial state and a device designed for the chosen horizon.

**Upper bound.** Condition on initial apparatus charge $a$. Coherences between different initial charges make no contribution because the projection commutes with total charge and the final memory is traced. On the paired code the apparatus moves one, zero or minus one with multiplicities one, two and one. For spectra finer than one unit each contributing history in a fixed starting sector still uses one residue class with at most $D+1$ consecutive positions. Fill missing levels to enlarge the allowed set.

At final charge $b$, total emitted count is $k=N+a-b$. A paired string whose partial charges leave the ladder has zero amplitude by conservation and permanent release. Exactly $`(A^N)_{ab}`$ strings stay in range out of $\binom{2N}{k}$ possibilities. The squared norm of the uniform ray restricted to the legal strings is their fraction. Cauchy–Schwarz bounds each conditional overlap by that fraction times the conditional weight. Sum over the remaining register labels. Other emitted modes can only reduce the overlap.

**Attainment.** Fix maximizing $a,b$. Put $`v_r(x)=(A^r)_{xb}`$. Start at $a$. With $r$ contacts left and current charge $x$, give each individual string leading to $y$ amplitude

$$
 \sqrt{v_{r-1}(y)/v_r(x)}.
$$

Take unavailable terms as zero and specify only columns with positive denominators. The recursion normalizes the map. Different input charges occupy distinct total sectors, so the columns extend to conserving unitaries. A neutral countdown can implement the controls. The factors cancel along legal paths. The output is the normalized equal sum of legal strings ending at $b$. Its squared overlap is the displayed ratio. [Sequential checks](globaltest.py)

R283 asked how often ideal counts could disprove a closed-device explanation. Here we ask how often a closed device could pass a phase comparison always passed by the ideal source. The direction of the test changes.

## 3. A passive implementation close to the optimum

Set $m=2N$. Route all like-energy A modes through a Haar-random $m$-port unitary $U$, and matching B modes through its complex conjugate. Count the occupied subsets. Flag unequal subsets. This requires mode alignment, coherent storage and control of fermionic modes. Choose the rotation independently of the prepared batch. There is no mixing of different energies.

If $R$ is the probability of a mismatch and $p=1-\mathrm{Tr}(P_N\rho)$, then

$$
 \frac{m}{m+1}p\le R\le p.
$$

The worst miss is therefore at most $M_D(N)+(1-M_D(N))/(2N+1)$. The coefficient $m/(m+1)$ is optimal among distributions of conjugate rotations with this mismatch rule on the full output space.

**Proof.** Different total A and B counts always flag. At $k$ of each, group A before B. Reordering the occupied pairs gives a common sign in the ideal sum. Regard amplitudes as matrices on the $k$-particle exterior power of the $m$ orbitals. Matching projects onto diagonal matrices after conjugation by the exterior power of $U$. The uniform ray is the normalized identity. This Haar mean match effect $Q$ is the particle-number-preserving measurement channel studied by Low. See theorem 3 for the inverse eigenvalues on diagonal differences. [Low, 2022, equations 41–42](https://arxiv.org/pdf/2208.08964#page=5)

Here is a direct dimension proof. Take an eigenspace $W$ of $Q$ in the traceless sector, of dimension $s$, eigenvalue $t$. It is invariant under all orbital rotations because the average commutes with them. Averaging over diagonal orbital phases projects onto the diagonal part of $W$, say of dimension $z$. By invariance every rotated match projector has the same trace on $W$, so $st=z$.

On the diagonal part the transposition $\tau_{ij}$ exchanges orbital labels. The commutator with the one-body matrix unit moving $j$ to $i$ has rank equal to the dimension of the minus-one space of this transposition. Its kernel consists of diagonal entries equal across that exchange. The image is inside $W$ by differentiation and complex linearity. Images for distinct ordered moves have different phase weights. Both orientations count. Thus $s-z$ is at least the trace on that diagonal part of

```math
 \sum_{i<j}(I-\tau_{ij}).
```

On traceless functions of $k$-subsets this operator is at least $m I$. Filter by the spans of indicators $f_B$ that a prescribed $r$-subset $B$ is contained in the observed set. The spaces nest by summing over extensions and span everything at $r=k$. Counting exchanges gives $r(m-r+1) f_B$ minus $`(k-r+1)\sum_{i\in B}f_{B\setminus\{i\}}`$. By self-adjointness the scalar on each nonconstant increment is $r(m-r+1)\ge m$. Hence $s\ge(m+1)z$. In the one-particle sector every setting has match trace $m-1$ off the identity in dimension $m^2-1$. No mixture has smaller maximum eigenvalue there than $1/(m+1)$.

## 4. The large-store constant

Put $L=D+2$. If $N/L^2\to c\ge3/2$, then

$$
 M_D(N)\longrightarrow G(c)=2\sqrt{\pi c}
 \sum_{j\ge1,\ j\ {\rm odd}} e^{-\pi^2 j^2 c/4}.
$$

**Derivation.** For $x=(a+1)/L$, $y=(b+1)/L$, the numerator divided by $4^N$ is

$$
 \frac{2}{L}\sum_{j=1}^{L-1}\sin(\pi jx)\sin(\pi jy)
       \cos^{2N}\left(\frac{\pi j}{2L}\right).
$$

Substitute the sine eigenvectors. After removing the prefactor the summands have a summable Gaussian majorant since $\cos v\le e^{-v^2/2}$ here. The denominator divided by $4^N$ is uniformly $(1+o(1)) e^{-(x-y)^2/c}/(L\sqrt{\pi c})$. Apply Stirling at the central coefficient and take logarithms of at most $L$ successive ratios. The log ratio to the center is $-(a-b)^2/N+O(L^3/N^2)$. Uniform convergence and density give the maximum of the limiting function on the closed unit square.

To locate it put $u=x-1/2$, $v=y-1/2$, $s=u^2+v^2$. Divide the limiting sine sum by its first exponential and call the result $B$, with central value $C$. The first term loses at least $2s$ from its central value. Write $1-\cos(\pi u)\cos(\pi v)$ as the sum of squared sines at $\pi(u\pm v)/2$ and use $\sin(\pi |w|/2)\ge |w|$ on $[-1,1]$. Higher odd terms cannot increase. Even terms together are bounded above by

$$
 \frac{\pi^2 s}{2}\sum_{j\ge2}j^2 e^{-(j^2-1)\pi^2 c/4}\le s/10 .
$$

The first exponential is below $1/20000$ and the ratio of consecutive weighted terms below $1/1000$ at $c\ge3/2$. The same bounds give $C<1.001$. Consequently $B\le C(1-4s/3)\le C\exp(-(x-y)^2/c)$. The maximum is central. This argument requires no assumption about the maximizing grid points at finite size.

**Five percent.** The strictly decreasing function $G$ on this range crosses $0.05$ at $`c_*\approx1.8518865155`$. The threshold for the best zero-false-alarm measurement and the sufficient passive threshold both grow as

```math
 N_{95}\sim c_* (D+2)^2 .
```

The exact worst miss is nonincreasing by discarding the last release, since the longer ideal support lies in the shorter one tensored with the extra site. The passive upper bound is also nonincreasing. Bracket the crossing on both sides. [Finite exact comparisons and numerical root](globaltest.txt)

## 5. What if the device must be stationary?

The upper guarantees still hold. For the converse let $K=A/4$, choose the positive unit vector $h_i\propto\sin(\pi(i+1)/L)$, and set $\lambda=\cos^2(\pi/(2L))$. Give each microstring from $i$ to $j$ amplitude $\sqrt{h_j/(4\lambda h_i)}$. This is one fixed isometry because $Kh=\lambda h$. Detailed balance gives stationary charge law $h_i^2$.

Purify the initial diagonal store with an inert label $i$. The resulting amplitude on a legal length-$`N`$ string ending at $j$ is $2^{-N}\sqrt{h_i h_j}\lambda^{-N/2}$. For each total count $k$ compare this with amplitudes $2^{-N}\sqrt{h_i h_j}$ on **all** strings with that count and endpoints $j=i+N-k$ in the ladder, ignoring intermediate exits. The squared label norm after factoring out $2^{-N}$ is $\sum_i h_i h_{i+N-k}\le1$ by Cauchy–Schwarz and zero extension. Complete each label vector to unit norm in an orthogonal auxiliary direction, separately per count. Different counts have disjoint label supports. This purifies the ideal common-phase average. The overlap is exactly

$$
 \lambda^{-N/2} h^T K^N h = \lambda^{N/2}.
$$

Trace distance is at most $\sqrt{1-\lambda^N}$ after discarding labels. Hence even allowing 5% errors in both directions, any test against every stationary device needs at least $\lceil\log(0.19)/\log(\lambda)\rceil$ outputs. Its outcome probabilities must differ by at least 0.9. The quadratic order survives. The exact leading constant for the stationary minimax problem remains open. [Stationary checks](bound.py)

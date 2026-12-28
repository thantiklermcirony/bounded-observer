# Does an extra boundary label lower the energy?

**Daniel John Murray · The Bounded Observer · R325 · Finite construction for review**

[Guide](README.md) · [Calculation](actuate.py) · [Results](actuate.txt) · [Algebra](Actuate.lean)

Give a boundary a new place to write a symbol. The free energy of the larger room can fall even though a coherent switch measures zero energy difference. In this example an observer can measure both effects separately. A third measurement tests whether the symbols can be copied while the writer runs back to its starting point.

**The small example.** Start with one hidden binary memory in the maximally mixed state. Give the writer two blank sites. The two output bits can finish in exactly the state of two independent fair bits, including every quantum test on those bits. Leave them alone and the writer returns with certainty. Copy the two bits out and the chance of returning to blank falls to **one half**. With six sites instead, every sequence of six ordinary bit readings is equally likely, but the chance of returning after a complete copy is only **one in 32**. The same memory is used throughout a run.

These are consequences of a specified closed finite Hamiltonian. Treating the sites as the excess squares of R324 requires additional physical input. No gravitational field is used.

## 1. Separate three prices

Suppose the position of a switch is $j=0,\ldots,N$. Each advance makes another $D$-valued label available, with $D\ge2$. The room at position $j$ is

$$
 \mathcal H_j=(\mathbb C^D)^{\otimes j}\otimes C,\qquad \dim C=c .
$$

The joint space is their direct sum. Equivalently use $N$ sites with a blank and $D$ possible letters at each, restricted to configurations with all letters before all blanks. The hidden register $C$ stays present at every position. All these degrees of freedom are supplied at the outset. No Hilbert space grows during the experiment.

In units $\hbar=k_B=1$, the energy with the switch pinned by restriction to room $j$ is $j\delta I$. In a reference equilibrium at inverse temperature $\beta>0$ each pinned room has a uniform state. Its partition function is $c D^j e^{-\beta j\delta}$. For the change from 0 to $N$ put $M=D^N$,

$$
 \Delta E=N\delta,\qquad
 \Delta F=N\delta-\beta^{-1}\log M .
$$

The energy of an individual state, the free energy of the pinned room and the work stored by a battery are different questions. The pinned calculation uses the Hamiltonian restricted before taking its exponential. It need not describe conditioning the Gibbs state of a coupled apparatus on switch position.

For instance $\delta=0$ gives $\Delta F=-N\log D/\beta$. No battery gains this energy in the process below. With a separate battery, a strictly energy-conserving operation between isolated endpoints with all other energies restored and no heat source must change the battery mean by $-N\delta$. That bookkeeping assumes the interaction energy has the same mean at the endpoints. A complete cycle returning all other degrees of freedom and couplings has zero net battery gain under those assumptions. The reference Gibbs calculation is not a mechanism for extracting work.

## 2. A single Hamiltonian for writing and return

Let $V_j:\mathcal H_j\to\mathcal H_{j+1}$ be any isometry, extended by zero outside its source. Let $J$ be the position operator and set

$$
 K=\delta J+G,\qquad
 G=g\sum_{j=0}^{N-1}\sqrt{(j+1)(N-j)}(V_j+V_j^\dagger),\qquad g>0.
$$

The couplings are always present. Set $W_0=I_C$ into the initial room and $W_{j+1}=V_jW_j$. The direct sum of the ranges of $W_j$ is invariant. Indeed $V_j^\dagger W_{j+1}=W_j$. On this subspace the Hamiltonian acts on the position as the symmetric part of $N$ identical two-state systems with one-site matrix

```math
 h=\begin{pmatrix}0&g\\g&\delta\end{pmatrix}.
```

The normalized symmetric state with $j$ excitations has $N-j$ possible raises per string. Normalizing both sums gives the displayed square root. The register vector being carried along does not enter this position calculation.

At time $t$, starting from position 0, the distribution of $J$ is binomial with parameters $N$ and

$$
 q(t)=\frac{g^2}{\Omega^2}\sin^2(\Omega t),\qquad
 \Omega^2=g^2+\delta^2/4 .
$$

The endpoint transfer block is

```math
 [e^{-itK}]_{N0}
 =\left(-i e^{-i\delta t/2}\frac{g}{\Omega}\sin(\Omega t)\right)^N W_N .
```

The reverse block has the same scalar multiplying $W_N^\dagger$, by taking the adjoint at $-t$. These formulas also cover complex isometries. No time reversal symmetry of the matrix entries was assumed.

**The switch alone misses the count.** Every position statistic from the initial end is independent of $D,c$ and the $V_j$. Even interventions acting only as scalar functions of position, including coherent controls on a separate register conditioned on position, preserve this equivalence. Restricted to the invariant subspace they act in the same position model. Taking $\delta=0$ changes the pinned free energy by varying $D$ while leaving every such observation fixed.

**Two ways to read the energy.** The prepared switch has $\langle K\rangle=0$ and energy variance $Ng^2$. It is a resource, with no claim of a free preparation or of passivity. Energy conservation gives $\delta=-\langle G\rangle/\langle J\rangle$ whenever $\langle J\rangle>0$. Direct measurement of $G$ may require access to the hidden couplings.

There is also a reconstruction using only positions, if a calibrated linear bias $bJ$ can be added on separate runs. At each of $b=-\lambda,0,+\lambda$ observe $q_b=\langle J\rangle_b/N$ at $t$ and $2t$, with $q_b(t)>0$. For known $\lambda>0$ define

$$
 R_b=\frac{1-q_b(2t)/(4q_b(t))}{q_b(t)}
 =1+\frac{(\delta+b)^2}{4g^2}.
$$

This is the double-angle identity. Put $L=R_{+\lambda}+R_{-\lambda}-2R_0$. Then

$$
 \boxed{\displaystyle g=\lambda/\sqrt{2L},\qquad
 \delta=\lambda\frac{R_{+\lambda}-R_{-\lambda}}{2L}.}
$$

Exact repeated-time ratios remove even the unknown time scale. The sign and magnitude can be recovered after many oscillations. The reconstruction needs $L>0$, a common $g$, constant bias within each run and identical elapsed times across bias settings. Near a revival or small $L$ the use of ratios can make errors large. The fit should also satisfy the unused equation $R_0=1+\delta^2/(4g^2)$.

**Where the count appears.** At the same bias and duration use separate launches from uniform states of the two pinned endpoints. Let $p_\to,p_\leftarrow$ be the probabilities of reaching the opposite end. The transfer formulas give

$$
 p_\to=q_b(t)^N,\qquad p_\leftarrow=q_b(t)^N/M.
$$

When the transfer is nonzero,

$$
 \boxed{\displaystyle
 \Delta F=N\delta-\beta^{-1}\log(p_\to/p_\leftarrow).}
$$

The displayed free energy refers to zero bias. The transfer ratio is independent of the common bias. A reverse launch requires the full uniform endpoint state **including its independent register**. This preparation may be much harder than the forward experiment. At best the reverse success probability is $1/M$. An absence of observed reverse successes in a small sample cannot establish an infinite count. The ratio depends on the specified path structure. In a general unitary on three or more rooms the two opposite transition blocks need not have equal squared norms.

At $\delta=0$ and $T=\pi/(2g)$ the forward write succeeds with certainty. After a second interval $T$ it returns the entire original register up to a common phase. If the norm of each link is bounded by $`g_*`$ then $`g\max_j\sqrt{(j+1)(N-j)}\le g_*`$. In that case the write time grows at least linearly in $N$ for this construction.

## 3. Reading the record can prevent the return

Take $\delta=0$ and use the perfect write. Write $W=W_N$ and decompose by words $x$ of length $N$,

$$
 W=\sum_x |x\rangle\otimes A_x,\quad
 B_x=A_x^\dagger A_x,\quad
 \sum_x B_x=I_C .
$$

Launch the register in $I_C/c$. Suppose the ordinary word probabilities $q_x=\mathrm{tr}(B_x)/c$ are uniform over all $M$ words. The state after writing is $\Pi/c$ with $\Pi=WW^\dagger$. The probability that an arbitrary endpoint state returns to the blank room under the second interval is precisely its expectation of $\Pi$. This reset test checks the position, without requiring that the original memory also be restored.

Imagine a separate initially blank pointer. It copies the word exactly in the letter basis, with no other action on the writer, then stops interacting. Ignoring the pointer dephases the words. The chance of successful return is therefore

$$
 f_{\rm copy}=\frac1c\sum_x\mathrm{tr}(B_x^2)
 \le \min\left(1,\frac{c}{M}\right).
$$

Indeed every $B_x$ is positive and has trace $c/M$. Its sum of squared eigenvalues is at most the square of this sum. For nonuniform words the same proof gives $f_{\rm copy}\le c\sum_x q_x^2$.

The reciprocal transfer test gives a second expression for the uniform bound,

```math
 \boxed{\displaystyle f_{\rm copy}\le c\,\frac{p_\leftarrow}{p_\to}
       =c\,e^{-\beta(N\delta-\Delta F)} .}
```

The copy test here uses zero detuning. The count ratio can be measured separately at any common detuning with nonzero transfer. Replacing the uniform reverse launch by the correlated state the writer produced would give the wrong count.

**Exact optimum when $M$ does not divide $c$.** Put $c=hM+r$ with $`0\le r<M`$. The largest sum of squared eigenvalues in $[0,1]$ of prescribed sum $h+r/M$ is $h+(r/M)^2$, since moving weight from the smaller of two fractional entries to the larger increases their sum of squares until one hits a boundary. Hence the exact maximum is

$$
 \frac M c\left(h+(r/M)^2\right).
$$

It can be attained. Give each word an orthogonal block of $h$ directions on which its $B_x$ is identity. In the remaining $r$ directions, add $(r/M)|v_x\rangle\langle v_x|$ with $v_x$ the first $r$ entries of Fourier column $x$, normalized. Omit this part if $r=0$. These operators sum to identity by orthogonality of Fourier rows. Set $A_x=\sqrt{B_x}$. The register marginal is then restored as well. Any such final isometry is attainable in the path model since each prefix embedding can be extended on its orthogonal complement to the next larger space.

### An imperfect pointer

Let $p$ be the probability that a pointer measurement correctly identifies the word, and $f$ the blank return probability on separate trials of the same marked state. The pointer stays isolated throughout the return. The word for scoring is the letter basis at the marked endpoint. For a nondisturbing copy of basis states it is also the original word. The following necessary condition uses the **unmarked** forward word probabilities,

$$
 \boxed{\displaystyle
 \left[\max\left(0,\sqrt{pf}-\sqrt{(1-p)(1-f)}\right)\right]^2
 \le \min(1,c\max_x q_x).}
$$

To prove this, realize the pointer measurement by orthogonal projections $P_x$ on a possibly enlarged pointer. Let $R=\sum_x |x\rangle\langle x|\otimes I_C\otimes P_x$ be success and $S=\Pi\otimes I$ be the return test. In $RSR$ only diagonal word blocks survive, as the $P_x$ are orthogonal. Its norm is at most $`\max_x\|B_x\|\le c\max_x q_x`$. Thus the squared overlap of any unit vectors in the two success subspaces is bounded by this number. Purify the marked state to $z$ and extend both tests by identity. For $p,f>0$ the normalized successful vectors $Rz/\sqrt p$ and $Sz/\sqrt f$ have projections $\sqrt p$ and $\sqrt f$ on $z$. Resolving each along $z$ and perpendicular to $z$ gives the lower bound on their overlap by Cauchy–Schwarz. A zero success probability gives a trivial bound.

For uniform words the left side multiplied by $M$ lower-bounds the dimension needed in the blank room. At $p=1$ this reproduces $f\le c/M$. At $f=1$ it gives $p\le c/M$. A good reset and a good copy simultaneously require room in the original apparatus. This argument uses a fixed inverse test. A pointer that feeds back into the return or an extra uncounted reset workspace changes the hypotheses.

## 4. A finite writer attaining the tradeoff

Let $c=D^m$ with $m\ge1$. Cycle through the $m$ memory digits. On the selected digit the local isometry copies its current value to the next site and Fourier rotates that digit,

$$
 |a\rangle_C\longmapsto
 |a\rangle_{\rm new}\otimes D^{-1/2}\sum_{b=0}^{D-1}
 \omega^{ab}|b\rangle_C ,\qquad \omega=e^{2\pi i/D}.
$$

Leave all previous letters unchanged. The register alone remains maximally mixed at the end of any prefix. Each word has probability $1/M$.

For one memory digit used $L$ times, an input value fixes its first output. Every subsequent transition has modulus $D^{-1/2}$. After tracing the register the output matrix element for words $x,y$ is

```math
 D^{-L}\,\mathbf1_{x_1=y_1}\,\mathbf1_{x_L=y_L}
 \omega^{\sum_{j=1}^{L-1}(x_jx_{j+1}-y_jy_{j+1})}.
```

For $L=1$ there are $D$ equal eigenvalues. For $L\ge2$ each fixed pair of ends gives a rank-one block of trace $D^{-2}$. The interleaved digit paths factor after reordering the outputs. Consequently the written tape has a flat nonzero spectrum of rank $D^{\min(N,2m)}$. Its trace distance from the completely mixed tape is

$$
 1-\frac{D^{\min(N,2m)}}{D^N}.
$$

This distance is minimal for any isometric writer from a $c$-state register to the tape and the same register with a maximally mixed launch. The joint state has rank $c$, so its tape marginal has rank at most $c^2$. Projecting onto its support proves the lower bound. For this writer, the tape entropy is exactly the mutual information between tape and register since the joint and register entropies are both $\log c$. Restoring a marginal can thus conceal a substantial record in correlations.

The first $2m$ letters pass every quantum test of independent uniform outputs. At letter $2m+1$ a direct test becomes available. Put $Z|a\rangle=\omega^a|a\rangle$ and $X|a\rangle=|a+1\bmod D\rangle$. Then

$$
 \langle Z_1 X_{m+1} Z_{2m+1}\rangle=1
$$

by the phase formula on the first digit path. A completely mixed tape gives zero. This can be tested by multiplying the three measured eigenvalues in their respective bases. Ordinary letter readings miss the difference at every length.

**The return detects it sooner.** Write $`K_*=D^{\max(N-m,0)}`$ for the number of suffixes per occupied prefix of length $\min(m,N)$. For $N>m$ each prefix specifies the initial register value and the corresponding $B_x$ is $`1/K_*`$ times that rank-one projection. For $N\le m$ it is a projection onto all compatible memory values. A complete copy gives $`f_{\rm copy}=1/K_*`$. More generally, copying only a subset $A$ of positions gives

```math
 f_A=D^{-|\{j\in A:j>m\}|}.
```

Indeed a projection onto a partial word combines the $B_x$ of all compatible words. Within each initial memory value the suffix is uniform, so these projections contribute the collision probability for exactly the copied suffix letters. Copying the first $m$ positions alone has no effect. Copying one more reduces the return by a factor $D$ even while the entire tape is maximally mixed.

**Imperfect reading can be optimal.** Copy the prefix to the pointer exactly. For $`K_*>1`$, write a chosen suffix $y$ into the pointer as the normalized vector

```math
 |\eta_y\rangle=\sqrt f\,|u\rangle+
 \sqrt{\frac{K_*(1-f)}{K_*-1}}
 \left(|y\rangle-\frac{|u\rangle}{\sqrt{K_*}}\right),\qquad
 |u\rangle=K_*^{-1/2}\sum_y |y\rangle .
```

The memory-resolved coherent return averages these vectors over the suffixes, giving squared norm $f$. Reading the pointer basis gives

```math
 p=\frac{(\sqrt f+\sqrt{(K_*-1)(1-f)})^2}{K_*}.
```

For $`1/K_*\le f\le1`$ this saturates the imperfect-pointer bound. The two endpoint cases are a perfect complete copy and an undisturbed return with only the prefix known.

## 5. Who operates the pointer?

The copy between the two intervals is an intervention. At the ideal writing time the system is entirely in the last room. A label-controlled pointer operation leaves the mean of $K$ unchanged there. When $f<1$ this operation cannot commute with $K$ extended by the identity on the pointer. If it did, it would preserve the perfect return on the promised inputs, assuming the copy acts as identity on the blank room. Zero mean change does not imply conservation for arbitrary states.

One can include the intervention in a larger constant Hamiltonian at an explicit cost. Take the three unitaries $U_1=e^{-iKT}$, $U_2$ the controlled pointer write, and $U_3=e^{-iKT}$ on the tape, register and pointer, with the two evolutions acting trivially on the pointer. Add a four-position control. For $\chi>0$ use

$$
 H_{\rm program}=\chi\sum_{j=1}^3\sqrt{j(4-j)}
 \left(|j\rangle\langle j-1|\otimes U_j+
 |j-1\rangle\langle j|\otimes U_j^\dagger\right).
$$

This is the same path calculation with three steps. A launch at control position zero reaches position three after $\pi/(2\chi)$, applying the desired product up to phase. A second equal interval runs the product backward and erases the entire program output, pointer included. In the two-site binary example this construction uses 224 dimensions, including the pointer and control. The replay obtains a half chance of reaching the blank tape at the first completion, a uniform pointer word, and an exact full reset at the end.

The conserved generator of this implementation is $H_{\rm program}$. Its energy variance at launch is $3\chi^2$. It hardwires unitaries that can be highly nonlocal. This is an existence construction for a closed controller. It does not supply the original energy $K$ during the larger program, allow a permanent copy through its reset or derive the switch couplings from the allowed physics of a gauge theory.

## 6. Scope and previous work

The [calculation](actuate.py) diagonalizes the full prefix spaces, including directions outside the forward path. It checks bidirectional transition probabilities, detuning reconstruction, the tape spectrum, all subsets of copied sites in the small examples, the three-site test, saturation of the reading tradeoff and the larger controller. [Actuate.lean](Actuate.lean) checks the scalar bias inversion and transfer ratio, the eigenvalue estimate for a perfect copy and the real inner-product inequality used in the imperfect pointer proof. The complex vector argument uses the real part of the inner product. The implementation, reductions and general physical conclusions are paper arguments.

The weighted path uses the established [perfect-transfer chain](https://arxiv.org/abs/quant-ph/0309131). Repeated copying and basis rotation are related to [sequential cluster-state generation](https://arxiv.org/abs/0810.2587). The capacity of a finite mixed catalyst to supply randomness through correlations has been studied in [Catalytic quantum randomness](https://arxiv.org/abs/1804.03027) and [Correlational Resource Theory of Catalytic Quantum Randomness under Conservation Law](https://arxiv.org/abs/2104.00300). The overlap argument is of [Landau–Pollak type](https://arxiv.org/abs/0707.4450), related to [multipath duality](https://arxiv.org/abs/1512.09081). No priority claim is made.

The central diagnostic here is whether the count inferred from equilibrium and reverse launches predicts how much of a record can be copied without preventing the return. This rests on specified Hilbert spaces, a uniform launch, a controlled schedule or a larger programmed controller, the permitted measurements and the precise meaning of reset. The model supplies a counterexample to inferring a real-time energy shift from degeneracy alone. It leaves open which of these operations a physical observer inside any proposed microscopic geometry can implement.

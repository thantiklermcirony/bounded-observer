# A detector that starts in one corner

**Daniel John Murray · Bounded Observer · R386 · 29 December 2026 · Mathematical research draft**

[Study guide](README.md) · [Why these weights?](Count.md) · [Calculation](corner.py) · [Output](corner.txt) · [Selected formal steps](Corner.lean) · [Second construction](Fold.md) · [Preparation cost](Preparing.md)

Imagine a square of unused sensors. Nothing in the instrument moves. Someone changes a single memory at the corner. A growing region of the instrument begins to interact with a field, then shrinks to the corner again. The two ways the instrument could have crossed the square interfere. A memory there can now register a difference. A finite line carries away the excitation that wrote the record, delaying its erasure.

We give an explicit closed quantum model for this operation. The [earlier construction](../Draft-R385/Local.md) needed clocks set in advance and a growing number of energy levels at every sensor. The square uses a fixed number of levels and bounded local interactions. We pay for specially patterned couplings, a particular field preparation and a geometry supplied in advance.

## 1. Statement

Use the fast and slow alternatives of [R384](../Draft-R384/Scale.md) with **zero orienting field**, an even side $L\ge256$, $N=L^3$, $S=512$ and $a=S(S+1)$. The fast preparation is the normalized ground projector of the cubic antiferromagnet, the slow one the half-filled symmetric ground state of nearest-neighbour exchange. Keep their calibrated local operators $C_i$ and the same ideal meaning of a root event. On the fast side $C_i=\eta_i X_i$, the staggered transverse spin. The slow sign operators have Gram norm at most $1/2$ in the preparation.

Put $s=0.003$, $\omega=20\pi/s$ and $T=\pi L/\omega=0.00015L$. The common apparatus has the following properties.

* On-site and nearest-neighbour terms of a time-independent Hamiltonian suffice. The bond budget is $10^6$ in the units of R385. On-site norms and the number of levels per site are also bounded independently of $L$.
* Until a single local launch, the apparatus is in a stationary product state. No pulse, phase reference shared between sites, jump process or change in couplings is used during operation. At most $L^2$ sites can contact the field, with local operator norm multiplying $C_i$ at most $80/N$.
* At any one chosen time in $[T+1/\omega,5T/4]$, the probability $P$ of a distinguished **local memory state** satisfies

$$
 \sqrt{P_{\rm fast}}>0.020,\qquad \sqrt{P_{\rm slow}}<0.000030.
$$

The contrast exceeds the R385 criterion of $0.009$. Under a cap of $L^2$ contacts the time is optimal up to constants by the integrated exposure bound of R385. The same bound makes the contact count optimal in order at this elapsed time. The budgets concern observation after launch. Preparing the field, building the device and reading its output are distinct operations.

For example, with 15,000 independent preparations, call fast if at least one record appears. The two error bounds are $e^{-6}<0.0025$ and $15000(0.00003)^2<0.000014$. This is a small but size-independent signal in an ideal decision problem. A single trial does not give a reliable diagnosis. Repeated looks on the same trial have not been included.

## 2. How to cross the square without a running clock

Take an $L$ by $L$ array of cells $(i,j)$ with indices starting at 1. A filled cell requires its neighbours immediately above and to its left to be filled when present. Thus every allowed shape has row lengths $L\ge\lambda_1\ge\cdots\ge\lambda_L\ge0$. Give the origin a register with states idle, plus, minus and recorded. Start the experiment by changing idle to the equal sum of plus and minus, normalized. All cell registers are blank. In a branch of sign $\sigma=\pm1$, a filled cell carries $\sigma$.

Allow a reversible transition between blank and sign at each cell if its existing predecessors have that sign and its existing successors are blank. The first cell requires the matching sign at the origin. Give this matrix element the real value

$$
 \frac{\omega}{L}\sqrt{x(2L-x)},\qquad x=L+j-i.
$$

The sign blocks on allowed shapes are identical. Idle and recorded sectors with blank cells are stationary under these moves. A local coupling to the field is diagonal in the cell flags, so it cannot create an illegal shape.

**Physical placement.** Colour the grid vertices $(p,q)$ with $0\le p,q\le L$ black when $p+q$ is even. Store the same flag of a cell at its two black corners. Update both together, checking one copy of each neighbouring flag. Every pair of adjacent cells shares one black corner. The transition exchanges the two blank copies with the two signed copies and includes its adjoint. Conditions select at most one sign. It acts on only the two black vertices. Starting from blank copies, equality is invariant.

Place each black vertex at

$$
 \big((p+q)/2,\ (p-q)/2,\ 0\big)\pmod L .
$$

Black corners of a cell are now physical neighbours. Coincident vertices use separate registers. A collision requires both differences to be multiples of $L$ of the same parity in units of $L$, hence occurs only for opposite extreme corners. There are at most two vertices per site, four flags per vertex and at most four cell terms per bond. Put the origin register at $(0,0,0)$. The smaller-$`q`$ black corner of each cell supplies its sensing term $-b\sigma C_i$ if filled, with $i$ here denoting the physical site and $b=40/N$. There are at most two such terms per site because $`q<L`$ for these corners and each is used by at most two cells. Their sum respects the prescribed channel. The same local device is used in the two alternatives.

**Free motion.** Ordered occupied positions $x_i=\lambda_i+L+1-i$ are distinct sites on a chain of length $2L$. Adding cell $(i,j)$ moves one particle from $L+j-i$ to its right neighbour if empty. In an ordered exterior product each allowed nearest-neighbour hop has positive reordering sign. The generator in scaled time $u=\omega t$ is the exterior-power lift of $2J_x/L$ for spin $(2L-1)/2$, in the $J_z$ basis. The packed initial state is the unique lowest weight vector of total $J_z$ with weight $-L^2/2$. The lowering operator kills it, so rotations stay in its spin-$`L^2/2`$ copy. Equivalently that copy is the symmetric power of $M=L^2$ two-level spins. The filled count is the increase in total $J_z$.

Writing $\phi(u)$ for the free shape state, this proves

$$
 A\sim{\rm Binomial}(M,\sin^2(u/L)),\quad
 \langle\emptyset|\phi(u)\rangle=p(u)=\cos(u/L)^M .
$$

The square is full at $u=\pi L/2$ and empty again at $U=\pi L$. The clock is quantum throughout. These are distributional identities for an unmeasured state. No sequence of measurements of area is performed.

This uses the engineered spin rotation of [Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131) and a shape description related to the quantum walk in the [space-time circuit construction of Gosset, Terhal and Vershynina](https://arxiv.org/abs/1409.7745). The specific question here is how this walk performs in contact with a dynamical field while writing a record.

## 3. Turning the return into a record

Put $n=4L$. In scaled time use a line Hamiltonian $J$ on $2n-1$ sites, with energies $2j/n$ and first-site spectral weights $(n-|j|)/n^2$ for integers $`|j|<n`$. This line exists by Gram–Schmidt on $1,x,x^2,\ldots$ in that finite measure. Multiplication by $x$ is tridiagonal by orthogonality and self-adjointness, with zero diagonal by symmetry and norm at most two. Its first-site return is

$$
 F(u)=\langle 1|e^{-iuJ}|1\rangle
 =\left|\frac1n\sum_{j=0}^{n-1}e^{2iju/n}\right|^2
 =\left(\frac{\sin u}{n\sin(u/n)}\right)^2 .
$$

Values at removable singularities are one. In particular $0\le F\le1$ and $`\int_0^{\pi n/2} F(u)\,du=\pi/2`$ by symmetry and the constant Fourier coefficient. The design uses a finite positive return kernel, avoiding an assumption of irreversible absorption. For context on finite quantum walks see [Bessen](https://arxiv.org/abs/quant-ph/0609128).

Use a qubit at each line position and excitation hopping with matrix $\omega J$. Wind the line up to eight times along the periodic third coordinate from the root, using separate registers. The aggregate bond norm including the field and all clock and line terms is at most $a+20\omega<10^6$. No line excitation is present initially.

At the root define the dark state as the normalized **difference** of plus and minus. Only when the first cell is blank, couple dark with an empty first line site to recorded with a filled first line site, and back, with amplitude $c\omega$, $c=0.08$. This is a local term. In the allowed subspace the first cell is blank exactly when the square is empty. While recorded, the square stays empty. The accessible subspace is therefore just two signed shape spaces with an empty line and a recorded sector with a single excitation somewhere on the line. Read only the local recorded flag.

If we remove the field contacts, both signs follow the same evolution, so the dark amplitude vanishes throughout. The device cannot mark itself from free timing alone.

## 4. A comparison evolution with the field present

Let $\Omega$ purify the ground preparation, $K=H-E_0\ge0$ on the field, $X_s=\sum_i C_i/\sqrt N$ on the fast side. Write $\bar A(t)=M\sin^2(\omega t/L)$ and

```math
 \theta(t)=\frac b{\sqrt N}\int_0^t\bar A(v)\,dv,\qquad
 z_\pm(t)=e^{\pm i\theta(t) X_s}\Omega,\qquad w(t)=(z_+(t)-z_-(t))/2 .
```

In the two signed sectors take the free shape vector with its matching flags, tensor $z_\pm$, with amplitudes $1/\sqrt2$. Call their sum $a_0(t)$. At $T$, $\theta(T)=s/\sqrt N$. By rotational invariance at zero selection and the staggered second-moment estimate of [R384, section 4](../Draft-R384/Scale.md),

```math
 \|X_s\Omega\|^2>0.98 NS^2/3,\qquad
 \|w(T)\|=\|\sin(sX_s/\sqrt N)\Omega\|
 \ge \sin(sS)\sqrt{0.98/3}>0.56 .
```

Indeed the sine lies above its chord from zero to $sS=1.536$. There is no choice of broken-symmetry ground state in this argument.

In the recorded sector include the response to the dark part of this comparison vector. At $u=\omega t$ it is

```math
 \ell(u)=-ic\int_0^u p(v)\ e^{-i(u-v)J}|1\rangle
 \otimes e^{-i(u-v)K/\omega} w(v/\omega)\,dv .
```

The comparison is $a_0(t)+\ell(\omega t)$. It need not be normalized. We account for the back-action from the line in the error bound below. Simply counting the outgoing amplitude as a measurement probability without this step would be unjustified.

### Size of the comparison signal

Throughout $U+1\le u\le 5U/4$, project the line onto the unit vector $e^{-i(u-U)J}|1\rangle$. The integrand then contains $F(U-v)$, a real nonnegative factor. Remove the common final field evolution from $U$ to $u$. In the half-interval $v\le U/2$, $`\|w(v/\omega)\|\le v/L`$ since $2sS/\pi<1$ and $\bar A\le M$. Here $p(v)\le e^{-v^2/2}$ by the cosine bound. On $v\ge U/2$ put $x=v-U$, so $0\le p(v)\le e^{-x^2/2}$. Replace the remaining field vector by $w(T)$. There are two errors.

* Variation of $w$ costs at most $|x|/L$ pointwise by the same derivative bound.
* The free field factor costs at most $`\sqrt{2|x|/\omega}\|K^{1/2}w(T)\|`$. The double commutator bound in [R384, section 5](../Draft-R384/Scale.md) gives $`\|K^{1/2}w(T)\|\le\sqrt{13a/2}\,s/\sqrt N`$.

The first half and both errors together, before multiplication by $c$, are bounded by

```math
 3/L+\sqrt{13a}\,s\sqrt{2\pi}/\sqrt{\omega N}<0.013 .
```

We used the standard normal moment $\mathbb E\sqrt{|x|}\le1$. In the remaining integral keep $|x|\le1$ only. There $p(U+x)\ge1-x^2/2$ by Bernoulli's inequality, and $F(x)\ge(\sin x/x)^2\ge1-x^2/3$. The product of the polynomial bounds integrates to $68/45>1.51$. Hence

```math
 \|\ell(u)\|\ge c(1.51\cdot0.56-0.013).
```

### Return from the record

The amplitude on the first site of the line drives the dark state back. Its integrated contribution to the norm error is at most

```math
 c^2\int_0^u p(v)\|w(v/\omega)\|\int_0^{u-v} F(y)\,dy\,dv
 \le c^2(\pi/2)(\sqrt{2\pi}+1/L)<0.0254 .
```

Here $u\le5U/4<\pi n/2$. We used the early bound $v/L$ and the late bound one. A permanent record is not asserted.

## 5. Does the interaction spoil the clock?

Let $\Psi$ be the exact joint evolution and $`d(t)=\|\Psi-a_0-\ell\|`$. Differentiate the comparison. The line source cancels exactly. Apart from its return, the residual consists of $K a_0$ and the discrepancy between the actual sensing operator and the mean uniform rotation on $a_0$.

In a shape with $A$ cells filled let $n_i$ count the flags contributing at site $i$. Then $\sum_i n_i=A$ and $\sum_i n_i^2\le2M$. The zero-mean part of $n_i$ has the ground-state Gram bound $231L$ from [R383](../Draft-R383/Volume.md). All $C_i$ commute with the ideal rotation. The remaining constant term is controlled by $\sqrt{{\rm Var}(A)}\le L/2$ in the free shape state. Orthogonality of the flag states and the triangle inequality give a total discrepancy at most

$$
 W=b\left(\sqrt{462LM}+SL/2\right)
$$

in vector norm. No independence between the clock and field is assumed for the exact evolution.

Let $V$ be the signed contact operator. It is diagonal in the flag basis. On each legal shape the bond estimate of R384 gives $`\|[V,[K,V]]\|\le13a b^2(2M)`$, also valid in the recorded sector since the interaction there is zero. All other apparatus terms commute with $K$. Nonnegativity of energy after any rotation by $V$ and the quadratic Taylor upper bound give

```math
 \left|\frac{d}{dt}\langle K\rangle_\Psi\right|
 \le \sqrt{2\|[V,[K,V]]\|\,\langle K\rangle_\Psi},\qquad
 \|K^{1/2}\Psi\|\le\sqrt{13a M}\,b t .
```

By the uniform rotation estimate $`\|K^{1/2}a_0\|\le\sqrt{13a/2}\, bMt/\sqrt N`$. Only the imaginary part of the inner product with $K a_0$ enters $d d'$. The contribution from $a_0$ itself is real, and the recorded sector is orthogonal. Thus, with $r(t)$ the physical-time norm of the line return term,

```math
 d d'\le (W+r(t))d+
 \frac{13a\sqrt2}{2}\, b^2 M^{3/2}N^{-1/2}t^2.
```

Comparison at positive distance gives

```math
 d(t)\le Wt+\int_0^t r(y)\,dy+
 \sqrt{13a\sqrt2/3}\,b M^{3/4}N^{-1/4}t^{3/2}.
```

For instance, integrate the inequality up to the comparison curve. On any region strictly above it, the positive term $Ct^{3/2}$ in the curve bounds the denominator of $d'$ from below, so the difference cannot increase. The [formal check](Corner.lean) uses $t=x^2$ to make that term a cubic in $x$.

For $t\le 5T/4$, the three terms are below $0.0176$, $0.0254$ and $0.0021$. The first is at most $0.0075(\sqrt{462/L}+256/L)$. The third is at most $`0.0075\sqrt{13a\sqrt2/3}\sqrt{0.0001875}\,L^{-3/4}`$. Subtracting the full error from the comparison signal leaves a fast root probability above $0.020$.

On the slow side compare directly with no field contact. A free branch has squared norm of the contact on that state bounded by $b^2 M$ by the slow Gram bound. Free evolution never writes a record, so Duhamel gives $\sqrt{P_{\rm slow}}\le b\sqrt M(5T/4)=0.0075/L<0.000030$. This completes the written bound.

## 6. The limit of this explanation

This is a way to build a clock out of local physical change. It does not select the clock's couplings or explain how the device is made. In particular the patterned exchange amplitudes and the finite line are engineered, and the contacts still need size-dependent calibration. The medium has been supplied in an exceptionally ordered state. The square can exploit the state's correlations. It cannot carry a signal faster than the model's finite propagation bound.

The difference between a system's state and what its observers can infer matters here. [Preparing](Preparing.md) shows that the two specified physical states are expensive to prepare from independent parts, while one has much cheaper imitations for the restricted experiment. [Fold](Fold.md) explores a second closed recording mechanism. [Jumps](Jumps.md) treats broader field strengths in an open system with independent random delays and specifies how information leaking into the surroundings can defeat the device.

[The numerical check](corner.txt) compares the entire count distribution for small shape spaces, reconstructs the finite line and evolves both mechanisms together with a toy qubit. It also removes each of the two required couplings in turn. The large antiferromagnet has not been simulated. [The Lean file](Corner.lean) treats five selected scalar steps. The spin estimates, Hamiltonian realization, continuum-time evolution and physical interpretation require review as written work.

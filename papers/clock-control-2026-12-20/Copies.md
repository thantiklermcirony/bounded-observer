# How many readings share one reference?

[Illustrated guide](One-Reference-Many-Readers.pdf) · [One use](Question.md) · [A field memory](ChargeMemory.md) · [Calculation](Copies.py) · [Output](Copies.txt) · [Selected Lean proofs](Copies.lean)

**21 December 2026.** A single quantum device can supply individually optimal one-bit answers to arbitrarily many readers in a joint measurement using a reference with just four number levels. For a sufficiently large batch, four is minimal. Yet its outputs cannot behave as independent repetitions. The price of a shared reference can appear in the **combinations** of answers even when every separate accuracy check passes.

We give an explicit finite Hamiltonian for the read window. We assume finite quantum mechanics, the input states, the number symmetry and the opportunity to couple the inputs. This is a test of resource accounting within the proposed framework. Neither the reference nor the field theory in the companion calculation is derived from boundedness alone.

## 1. Specify who gets to see what

Use the [26-site path at tick three](Question.md). Prepare $m$ independent input systems conditional on a common unknown frame. The $i$-th input in that frame is $(5,z_i)/\sqrt{26}$, $|z_i|=1$. Give these basis states number 0 and 1. The relative phases may all be different. Supply one finite reference independent of the chosen phases in this frame, transforming with integer labels $j$ as $e^{ij\phi}$. The common frame may be averaged out. No other phase-bearing object is supplied. A blank or an auxiliary state invariant under this rotation is allowed.

Permit **any joint measurement** with effects commuting with total number, returning $m$ classical bits. This includes any sequential device whose final effects have that property. It allows collecting the inputs before processing. It does not require the reference to be returned. Each reader gets just its own bit, a fixed decoder and private randomness. A decoder must give a probability distribution over left, gap and right. It cannot see anyone else's bit or measurement setting. Neither a phase estimate nor a common seed is sent separately. A reference spanning $N$ means its largest and smallest occupied number labels differ by $N$. Its dimension can be smaller than $N+1$ when labels are skipped.

The target is the distribution of regions on another identically prepared system. Write $`v_i=(\mathrm{Re}\,z_i,\mathrm{Im}\,z_i)`$ and $n=(-170,200)/\sqrt{68900}$. Take $\theta_i$ measured from $n$, so $n\cdot v_i=\cos\theta_i$. Table units are $1/4160$. The constants are $(1925,490,1745)$ and the rows multiplying $v_i$ are $(-5,-40),(-170,200),(175,-160)$.

Demand that the maximum error across all input settings and unions of regions for each reader attain the one-bit optimum $3/(16\sqrt{689})$. The [equality argument](Question.md) fixes the decoded distribution to the projection of each $v_i$ onto $n$. To apply it, freeze all other phases. The bit probability is affine in the two coordinates of $v_i$. A nonconstant decoded distribution forces distinct decoder columns, so the bit probability giving that projected distribution is unique for this decoder. It is independent of all other phases. Relabel the outcomes of each bit if necessary. Thus the marginal probability of reporting one has the form

$$
 q_i=\alpha_i+\beta_i\cos\theta_i,\qquad \beta_i>0.
$$

Decoder positivity at the gap and right yields

$$
 \alpha_i\le g\beta_i,\qquad 1-\alpha_i\le r\beta_i,\qquad
 g=\frac{490}{\sqrt{68900}}<1.87,\quad
 r=\frac{1745\sqrt{68900}}{61750}<7.42.
$$

In particular $\beta_i>100/929$. This equality analysis excludes extra labels or deliberately different decoders for different trials of the same reader. Different readers can have different fixed decoders. A weaker requirement such as accuracy averaged over other input settings needs its own argument.

## 2. Four levels serve any finite batch

**[P] Construction.** Supply one token with amplitudes $(1,2,2,1)/\sqrt{10}$ on levels 0 through 3. Put $\nu=n_x+i n_y$. Let $F$ project onto $(1,2\nu)/\sqrt5$. Put $F_1=F$ and $F_0=I-F$. For each output word $b$ start with

$$
 |\mathbf1\rangle\langle\mathbf1|\ \otimes \bigotimes_{i=1}^m F_{b_i},
 \qquad |\mathbf1\rangle=\sum_{j=0}^3|j\rangle .
$$

Delete entries joining different total numbers. This is a sum of positive diagonal blocks. The effects sum to the identity because the unnormalized first factor has diagonal ones. They commute with the rotation. The choice of $\nu$ fixes a relative coupling within a number sector. It needs calibration.

Equivalently average the entire seed effect over common rotations. The joint law can then be evaluated as a mixture of independent bit draws given one common integration variable $\phi$. With normalized angular measure $d\phi/(2\pi)$ its density is

$$
 p(\phi)=|1+2e^{i\phi}+2e^{2i\phi}+e^{3i\phi}|^2/10.
$$

The conditional probabilities are $29/130+(2/13)\cos(\theta_i-\phi)$. No one learns $\phi$. The first three cosine moments of $p$ are $4/5,2/5,1/10$. Thus the marginal has

$$
 \alpha=29/130,\qquad \beta=8/65.
$$

Decode by substituting $-(29/16)n$ and $(101/16)n$ for the two input vectors in the region table of section 1. These are extrapolated vectors. Direct substitution gives nonnegative probabilities, since $`29/16<g`$, $`101/16<r`$ and the left row is less restrictive. The rows sum to zero. The resulting mean vector is $n\cos\theta_i$, as required.

**What changes together?** At equal angles with $x=\cos\theta$ and $y=\sin\theta$, any distinct pair of bits has covariance

$$
 C(x,y)=\frac{6x^2+30y^2}{4225}.
$$

This follows by subtracting the square of the mean from the second conditional moment. At a quarter turn, the variance of the average bit is

$$
 \frac{\alpha(1-\alpha)}m+\left(1-\frac1m\right)\frac6{845}.
$$

It tends to $6/845$. In the same calculation with independent fresh tokens only the first term remains. At 1,024 inputs the variance ratio is about 43. That factor concerns this design and raw bit averages. A batch measurement can have other uses. The device is not a phase reference returned intact for the next batch.

## 3. Three levels cannot serve every batch

**[P] Finite cutoff.** Even allowing arbitrary joint effects and unequal fixed decoders, a token supported on at most three distinct numbers cannot give all the optimal marginals for $m\ge725$. This is a sufficient cutoff for impossibility. We have not located the earliest failing batch. Together with section 2 it proves the minimum dimension is exactly four from that cutoff onward. The earlier one-input minimum is three.

Here is a proof which does not assume independent errors, permutation symmetry or a particular update of the reference. Average each input phase independently. Each input then has density $\rho=\mathrm{diag}(25,1)/26$. For the proof alone purify it with a witness qubit as $(5|00\rangle+|11\rangle)/\sqrt{26}$. Leave the witnesses alone. For each bit string $b$ the measurement gives a subnormalized positive matrix $X_b$ on the witnesses. Their sum is $\rho^{\otimes m}$. They are just a way of organizing matrix elements. No extra reference is provided to the device.

Write $a$ and $d$ for the averages over readers of $\alpha_i$ and $\beta_i$. If $k$ is the number of ones in $b$, the mean of $k$ is $ma$. Let $S_b$ be the number of excited witnesses among the yes positions and define $mx=\sum_b\mathrm{tr}(X_b S_b)$. The complementary mean count is $m(1/26-x)$. Let $L_b$ be the sum of $|0\rangle\langle1|$ on the yes positions. Then

$$
 2\mathrm{Re}\sum_b\mathrm{tr}(X_b L_b)=md .
$$

Indeed, in the basis rotated to make $n$ the zero angle, if the induced yes effect on input $i$ is $E_i$ after averaging the others, its witness matrix is $\sqrt\rho E_i^t\sqrt\rho$. Twice the real off-diagonal is exactly its cosine coefficient. Summing over positions proves the formula. For the no positions the sign is reversed because the unconditioned witness has zero coherence.

**Where the dimension enters.** Split each joint effect into positive blocks of fixed total number before contracting with the token. The contribution of each block to $X_b$ is positive. It has support only on witness excitation counts equal to that block number minus one of the occupied token labels. This follows by expanding the purification in matching bit strings on inputs and witnesses. It works for mixed tokens and degenerate number spaces. Decompose each contribution into vectors, and for the yes calculation further project on the number of excitations in the no positions. Those projections preserve the expectation of $L_b$ and all its count statistics. Each resulting vector has at most **three** possible yes counts $s$.

For one such vector let $v_s$ be the norm of its component of count $s$. The lowering block from $s+1$ to $s$ has norm at most $\sqrt{(s+1)(k-s)}$. The zero-one incidence matrix has $s+1$ entries per column and $k-s$ per row. Cauchy–Schwarz on rows gives the bound, also with the other positions present. Set $D_s=\sqrt{(s+1)(k-s+1)}$. The block norm is at most $\sqrt{D_sD_{s+1}}$. Thus with $u_s=\sqrt{D_s}v_s$,

$$
 2|\langle L_b\rangle|\le 2\sum_s u_s u_{s+1}
 \le \sqrt2\sum_s u_s^2 .
$$

The last inequality is the three-vertex path bound $2y(x+z)\le\sqrt2(x^2+y^2+z^2)$. Missing adjacencies only decrease the sum. This is why a widely spaced choice of three levels does not evade the bound.

Average over all the decompositions and outcomes. Cauchy–Schwarz applied to the two factors under $D_s$ gives, with $e=1/m$,

$$
 d\le\sqrt{2(x+e)(a-x+e)},\qquad
 d\le\sqrt{2(1/26-x+e)(25/26-a+x+e)} .
$$

The second estimate uses the no positions with the roles exchanged. Both count means refer to the same original matrices. Bound $\sqrt{2XY}$ by $cY+X/(2c)$, with $c=3/10$ in the first and $1/16$ in the second. Take weights $1905/2233$ and $328/2233$ respectively. The unknown $x$ cancels. We obtain

$$
 d\le\frac{19}{77}a+\frac{6273}{116116}+\frac{83}{29m}.
$$

Substitute $a\le1.87d$ and $d\ge100/929$. This gives $m\le308736428/426059<725$. The [Lean file](Copies.lean) checks the underlying scalar inequalities and final contradiction. The reduction from joint measurements is a written proof. The [replay](Copies.py) independently forms 45 incidence blocks through nine positions and checks their largest singular values.

## 4. When does agreement become misleading?

**[P] A variance bound for every apparatus.** Give every input the same relative angle $\theta$, with independent systems in the common frame. At $\theta=\pi/2$ define

$$
 X=\frac1m\sum_i\frac{b_i-\alpha_i}{\beta_i}.
$$

Its mean as a function of the common angle is $\cos\theta$, with slope $-1$ at the test setting. Invariance lets us transfer the entire rotation to the token with the opposite sign. For any statistic $X$ the squared slope of its mean is bounded by $`4\,\mathrm{Var}(J)\mathrm{Var}(X)`$, where $J$ generates this token rotation. To see this, purify the state without rotating the purification system. Apply the isometry with blocks given by the square roots of the joint effects. Multiplication by the classical statistic on the output labels then gives its first two moments. In differentiating the expectation subtract its mean from the statistic and the generator mean from the generator. These scalar terms contribute zero to the derivative. Cauchy–Schwarz bounds it by twice the product of the two standard deviations. This is the usual local precision argument in [quantum metrology](https://iopscience.iop.org/article/10.1088/1751-8113/47/42/424006).

The generator has variance at most $N^2/4$ by measuring deviations about the midpoint of its range. Therefore $\mathrm{Var}(X)\ge1/N^2$ for nonzero span. If every pair has nonpositive covariance after orienting the bits, the variance is at most $gr/m$ by section 1. Hence $m\le N^2gr$. For **any reference spanning three units**, at least one positive pair covariance is compulsory at 125 or more optimal readings. For the particular rates $29/130,8/65$, the bound becomes $m\le26361/256$, so at 103 it is compulsory. These are sufficient counts, not sharp transition claims. The construction of section 2 already has positive correlations at two.

**A directly measurable inequality.** If real marginals miss their target, use the achieved slope instead. For a fixed statistic $X$ and span at most three, at any common phase,

```math
 |\partial_\theta \mathbb E X|^2\le9\,\mathrm{Var}(X).
```

The slope is taken while rotating all signals relative to the token. Each word probability in this scan is a trigonometric polynomial with harmonics at most three, since moving the rotation to the token gives only differences of occupied labels. Seven equally spaced phases identify that polynomial under the model. Additional phases test the cutoff. A common lab clock which also rotates part of the measurement apparatus can invalidate this inference.

**[P] Full independence costs more.** If all $m$ bits are independent at every common phase, the expectation of the parity statistic $\prod_i(2b_i-1)$ is a product of $m$ affine cosines. Its highest cosine coefficient is $2\prod_i\beta_i$. It follows that $N\ge m$. This bound uses span, not dimension. When $`N<m`$, the alternating mean at the $2m$ angles $j\pi/m$ vanishes for the actual parity and equals $2\prod_i\beta_i$ for the independent target. At one or more settings the total variation distance between the word laws must be at least $\prod_i\beta_i$, because a statistic in $[-1,1]$ changes by at most twice that distance. This particular witness becomes small for long batches. The variance test is more useful there.

A matching **order of growth** is available with span $2m$. Take the product of the three-level tokens from [the earlier paper](Question.md) and measure separately. It can be supplied as one nondegenerate ladder of length $2m+1$. Give label $j$ amplitude $\sqrt{c_j/3^m}$, where $c_j$ is the coefficient of $x^j$ in $(1+x+x^2)^m$. With blank registers, map level $j$ to the equal superposition of the $c_j$ strings of that total number with the original ladder left at zero. This is an isometry in each number sector, extendible to a number-preserving unitary. It reproduces the product. The supplied mean number is $m$ and its variance $2m/3$. Number has no assigned energy price here. Making an energy statement would require a physical Hamiltonian for that charge.

## 5. An internal dial and a reset

**[P] Finite implementation with a supplied interaction.** Every joint effect family above gives an isometry $|\psi\rangle\mapsto\sum_b |b\rangle\sqrt{E_b}|\psi\rangle$. Take a neutral output register with a fixed blank. Extend this action on the blank subspace to a unitary $V$ sector by sector. The observable word is the output register in the given basis. Retaining or copying that record is a separate operation from estimating a phase.

Choose an internal dial with $L$ labels. A Hamiltonian $K$ with frequencies $2\pi j/L$ in Fourier modes $e^{2\pi i jt/L}/\sqrt L$ translates a localized dial one place per unit time. Program a unitary $V_t$ for each **dial label** $t$. Use identity at label zero, $V$ throughout a read interval of labels, and identity again afterward. Put

$$
 D=\sum_{t=0}^{L-1}|t\rangle\langle t|\otimes V_t,\qquad
 H=D(K\otimes I)D^\dagger .
$$

This time-independent Hamiltonian commutes with total number. Starting localized at zero with the blank, at integer time $j$ the joint state is the dial at $j$ modulo $L$ with the corresponding operation applied. Even between integers, conditional on any read label with positive probability, the state on the other registers is the desired output. With no intervening interrogation, the energy distribution is uniform on the dial frequencies independently of the input. The spectrum lies in $[0,2\pi)$ in the chosen tick units. A finite read window is counted in dial labels. The device uses exponentially many word states, an engineered collective coupling, a localized initial dial and coherent access to all inputs. Bounded spectral width places no bound on the complexity or locality of this interaction.

After one period the isolated system returns **including erasure of the internal word** by inverse evolution. This does not reset the token while saving the word elsewhere. Leaving orthogonal copies outside generally prevents coherent return. Indeed if a unitary left each of two nonorthogonal pure inputs unchanged while producing separate pure records, preservation of the inner product would force the records to coincide up to the same phase convention. If the one-use resource could be restored for arbitrary inputs with no relevant correlations while completed words remained available, the procedure would generate independent batches of unbounded length in conflict with section 4. Resetting by replacement needs new coherence or a larger system already carrying it. The continuous symmetry case is related to [Marvian and Spekkens](https://arxiv.org/abs/1812.08766). Compare [Bartlett and colleagues](https://arxiv.org/abs/quant-ph/0602069) on repeated measurement and [Vaccaro, Croke and Barnett](https://arxiv.org/abs/1804.05154) on correlations in reuse. The thresholds here refer to this particular path, decoder and access rule.

The [matrix check](Copies.txt) tests one 16-label dial with read labels 4 through 11, four reference levels, one signal and one bit. This is a 256-dimensional system. Nine phases and 65 times per phase check the conditional window and the coherent return. The separate joint test forms all effects for one to four inputs and checks positivity, completeness, rotations, the dilation, joint probabilities, the marginals and the missing fourth harmonic. Matrix checks are numerical, not hardware tests. The compiler checks 21 selected algebraic statements across the two notes.

## 6. A small experiment that could disagree

For the specified four-level measurement only two inputs are needed. Prepare them both at a quarter turn relative to the gap direction. Compare the joint apparatus with two independently prepared tokens and the same single-reader effects. The ideal marginals agree. The predicted difference of the probabilities of two yes bits is $6/845$ at a quarter turn and $6/4225$ along the gap axis. A recalibrated marginal may mimic part of the effect. Measure the covariance within each arm too. Randomize the arms and phases in time blocks. The independent units are freshly prepared batches. Freeze acceptance, missing-read rules, setting errors and drift checks. A reproducible discrepancy beyond those allowances rejects that implementation model. Correlation alone has ordinary classical explanations including the mixture in section 2.

For planning under independent ideal batches, at a quarter turn the joint and fresh two-yes probabilities are $p_1=(29/130)^2+6/845$ and $p_0=(29/130)^2$. The sampling standard deviation of their difference for $n$ batches per arm is $\sqrt{(p_1(1-p_1)+p_0(1-p_0))/n}$. At 100,000 per arm this is about 0.0010 before drift and other uncertainties. These are planning calculations. No new experimental data have been taken.

The stronger general test is the slope inequality in section 4. A verified violation with the actual number span, state independence and invariant apparatus established would contradict a premise or the calculation. A hidden reference is a rival explanation. Testing a number symmetry assigned to this input interface would not by itself establish that the same symmetry governs the [gravitating field laboratory](ChargeMemory.md).

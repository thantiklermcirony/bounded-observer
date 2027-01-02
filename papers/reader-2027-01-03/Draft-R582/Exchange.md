# Can an interaction choose a common clock rate?

**R582 · Bounded Observer · Research draft**  
[Source calculation](exchange.py) · [Results](exchange.txt) · [Individual clocks](../Draft-R581/Clock.md) · [Transport slopes](../Draft-R581/Transport.md)

Three finite cells exchange excitations under one fixed Hamiltonian. They need no agreed duration to record **which changes occur**. Two different observed changes can fix the only possible additive gap ratio at $1:1:2$. In the example below 35 independent trials suffice to see both with more than 99% probability. A second test asks whether the local record weights give these same ratios. A correlation invisible in every one-cell and two-cell density matrix can make the answer wrong. Reassembling the cells from independent preparations exposes the difference in a directional count.

The chosen quantity is a conserved sum of single-cell observables. To turn it into a statement about physical time requires a separate comparison to local free motion. The interaction itself can generate motion invisible to that sum.

## 1. Finding the conserved directions from single-cell readings

Assume a known finite tensor product of cells, total dimension $d$, a fixed closed contact $U_t=\exp(-itH)$ and a readout time drawn independently of the preparation. Its distribution need not be known. Assume its support has a finite accumulation point. A distribution covering any interval suffices. Preparation and readout are supplied. Only the motion during contact is autonomous.

Let $\mathcal L$ consist of sums of traceless Hermitian single-cell operators. Choose a basis $F_a$ orthonormal for $\langle A,B\rangle=\mathrm{tr}(AB)/d$. Its dimension is $\sum_i(d_i^2-1)$. For each $a$ prepare $(I+\eta_a F_a)/d$, with a known nonzero perturbation small enough for positivity. Only one cell differs from the uniform state. Read one-cell observables $F_b$ after contact. Dividing each mean by $\eta_a$ gives the entries of

$$
 T_{ba}=\mathbb E_t\langle F_b,U_t F_a U_t^\dagger\rangle,
 \qquad L=I-(T+T^\mathsf{T})/2 .
$$

For $A=\sum_a u_aF_a$,

```math
 u^\mathsf{T}Lu=\frac1{2d}\mathbb E_t\|U_tAU_t^\dagger-A\|_F^2 .
```

Consequently $L\ge0$ and its kernel is exactly the set of $A\in\mathcal L$ commuting with $H$. Indeed a continuous nonnegative integrand of zero mean vanishes on the support. The matrix entries are analytic in $t$, so equality on that support implies equality everywhere. Differentiate at zero. A single fixed delay could instead be a revival and hide all changes.

This reconstructs the **space of conserved sums** from the one-cell response. It assumes no prior single-cell eigenbasis, coupling strengths or numerically calibrated duration. A kernel of dimension one identifies a single nonzero direction $Q=\sum_i Q_i$ up to scale and sign. A positive second-smallest eigenvalue proves there is at most one such direction. Exact existence of a null direction can require an independent physical premise.

## 2. When do the local record weights select the same direction?

Take a separately supplied faithful product $\rho=\bigotimes_i\rho_i$. Set $A=-\log\rho$ up to a scalar chosen for zero trace. Then $A$ is a sum of the centered $A_i=-\log\rho_i$. Write $`\rho'_i`$ for the averaged final marginals and define

```math
 e=\sum_i\mathrm{tr}\big[A_i(\rho'_i-\rho_i)\big]
 =\mathbb E_t D(U_t\rho U_t^\dagger\Vert\rho)\ge0.
```

The equality uses invariance of entropy under each unitary. Only the population changes in the eigenbases of the initial marginals are needed for the left side. The relative entropy vanishes only for equal states. By the support argument, **one zero scalar $e$ is equivalent to $[H,A]=0$**. In particular unchanged one-cell marginals suffice. A nonzero current at one cell need not separately be measured at every duration.

If the first experiment finds only one conserved direction, this gives exactly

$$
 \rho_i=\frac{\exp(-\beta Q_i)}{\mathrm{tr}\exp(-\beta Q_i)}
$$

with one common real $\beta$. Conversely all these product states are stationary. This neither assumes nor proves complete passivity. It leaves $\beta$ and its sign undetermined. Flat weights give no moving modular clock. The Gibbs form here concerns $Q$, while the generator of the interacting system is $H$.

**Stability.** Let $`p_*`$ be the smallest eigenvalue of the product $\rho$ and $\gamma$ the least strictly positive eigenvalue of $L$. In the above normalized Hilbert–Schmidt norm,

```math
 \mathrm{dist}(A,\ker L)^2 \le \frac{e}{d\,p_*\,\gamma}.
```

To see this, work in the eigenbasis of $\rho$ and write $`M_{jk}=|(U_t)_{jk}|^2`$. The relative entropy is the sum with weights $M_{jk}$ of $p_k\log(p_k/p_j)-p_k+p_j$. Each term is at least $`p_*(\log p_k-\log p_j)^2/2`$ by the Taylor remainder of the exponential between the two logs. The resulting average is at least $`d p_* u^\mathsf{T}Lu`$. The eigenvalue bound follows. This estimate degrades for rare preparation weights or weak mixing. A small measured change alone can therefore be inconclusive.

**Physical interpretation to test.** Let $G_i$ generate the independently calibrated free motion of the $`i`$th cell in its local time $\tau_i$. Suppose the selected $Q_i$ are proportional to $G_i$ up to offsets, $Q_i=N_i G_i+c_iI$ with all $N_i>0$. If these factors really are the relative rates in $\tau_i=N_i s+\theta_i$, the arrival-interval slopes in [R581](../Draft-R581/Transport.md) must be $a_{ij}=N_j/N_i$. In a stationary thermal interpretation the local inverse temperatures are $\beta_i=\beta N_i$, giving $N_i T_i$ constant for positive temperature in units with $k_B=1$. This comparison can fail. A conserved population count alone determines neither the rates of free motion nor the delays of messages, and cannot establish a spacetime metric.

## 3. An exact finite alternative when the axes are known

For qubits with chosen number axes $`n_i=|1\rangle\langle1|_i`$, consider a diagonal candidate $Q=\sum_i h_i n_i$ modulo constants. A product basis string $x$ has assigned value $h\cdot x$. Prepare an arbitrary basis string $x$ and measure $y$ after the contact. Every observed transition gives the exact equation

$$
 (y-x)\cdot h=0
$$

for every conserved diagonal sum. This statement assumes noiseless preparations and readouts. Each row has entries in $`\{-1,0,1\}`$. If a nonzero such sum is independently guaranteed, $n-1$ linearly independent observed rows identify it up to scale in $n$ cells. The records by themselves cannot certify the existence premise. A new row outside that span instead refutes it. Without the premise, finite observed rows give an upper bound on the dimension of the allowed space.

With all input strings accessible and the stated support of readout times, the row space of all possible transitions is also the span of $y-x$ for which $H_{yx}\ne0$. For those pairs the derivative of the amplitude at zero is nonzero, so their probability is positive somewhere on the support. Conversely if a diagonal sum respects each matrix element of $H$, it commutes with the whole evolution and respects every possible transition.

This yields a stringent obstruction. **Unique diagonal selection forces every nonzero gap ratio to be rational.** Indeed a one-dimensional kernel of an integer matrix is generated by a vector of integers. If the frequencies span $r$ independent real numbers over the rationals, expanding in that rational basis gives at least $r$ linearly independent conserved directions. For arbitrary finite cell dimensions apply the argument in local eigenbases of a selected conserved sum, using an occupation indicator per excited level relative to a chosen reference level. Thus a unique conserved direction in the full one-cell space also requires commensurate nonzero gaps. This constrains the gaps of the conserved sum, not all possible physical frequencies. A redshift ratio need only be rational under this test if the calibrated local gaps have rational ratio.

## 4. One fixed three-cell contact

Write strings with the first cell first. Set $Q=n_1+n_2+2n_3$. For a pair $x,y$ let $S_{xy}=|x\rangle\langle y|+|y\rangle\langle x|$. Use the time-independent Hamiltonian

$$
 H=Q+g(S_{100,010}+S_{101,011}+S_{110,001}),\qquad g=1/3.
$$

The first two terms in parentheses together swap the first two excitations independently of the third. The last term converts two lower excitations to one higher excitation. All three blocks are disjoint. Each connected pair switches with probability $\sin^2(gt)$ at time $t$. The swap imposes $h_1=h_2$, the conversion imposes $h_1+h_2=h_3$. These are the only constraints in the diagonal subspace. The spectrum of $H$ consists of the distinct numbers $0,2,4,5,7,8,10,12$ divided by three. Every operator commuting with $H$ therefore commutes with $Q$. A one-cell sum commuting with $Q$ has no off-diagonal terms since all local gaps are nonzero. Thus the full traceless one-cell kernel has dimension one.

For an illustrative dwell uniform on $[0,3\pi]$, the mean switch probability is $1/2$. Under uniform initial strings, swaps and conversions are seen with probabilities $1/4$ and $1/8$. The chance of failing to see both in $m$ independent trials is

$$
 (3/4)^m+(7/8)^m-(5/8)^m .
$$

This falls from 0.0107291 at 34 trials to **0.0093809 at 35**. These probabilities are conditional on the stated dwell distribution. If the dwell distribution is unknown the constraints still hold, but accumulating both types may take far longer.

For uncalibrated axes, the full nine-dimensional response in the Pauli basis has defect eigenvalues $0,3/4,1,1,1,1,1,1,1$. The [script](exchange.py) integrates the unitary contacts in the spectral basis. For one conservative measurement budget use nine perturbed inputs, each measured with all three cells along X, then Y, then Z on independent samples. Choose $\eta_a=1$. For 12,116 trials per group, a union bound on 81 bounded means gives maximum entry error at most 0.04 with probability at least 99%, using $`162\exp(-m\,0.04^2/2)`$. This is 327,132 trials and yields operator error at most 0.36. An observed second-smallest eigenvalue above 0.36 rules out two conserved directions at that confidence under these assumptions. It cannot establish an exact zero from finite noisy readings.

**Degenerate control.** Remove the conversion and add $0.1 n_1n_3$ to the remaining Hamiltonian. The third cell still interacts through a conditional phase. Both $n_1+n_2$ and $n_3$ are separately conserved. Stationarity of faithful diagonal products with matching first two marginals now allows any third log odds. An interacting network need not choose one relative rate.

## 5. When every pairwise check is fooled

For excitation probability $p=2/5$, let $P(x)=p^{|x|}(1-p)^{3-|x|}$ and put

$$
 C(x)=P(x)+\frac3{125}(-1)^{|x|}.
$$

Use both distributions as diagonal density matrices. All eight entries are strictly positive. Summing out any one bit kills the added term, so all proper reduced states agree. At the two conversion strings the original weights $18/125$ for $001$ and $12/125$ for $110$ become $15/125$ each. The swap partners also have equal weights. Hence $C$ is stationary under the full contact, despite all three local log odds being the same nonzero $\log(3/2)$. Their ratio $1:1:1$ disagrees with $1:1:2$. This failure survives measuring every local marginal at any time on the correlated source.

There are two separate measurement claims here. The initial one- and two-cell marginals are identical. After contact they can distinguish the sources. Even the total number of swaps and the total number of conversions, pooled separately over directions and unobserved spectator values, have identical laws for the two sources on independent trials. Conditioning a swap on the third bit also breaks the equality. Keeping the direction of a conversion gives a particularly simple test.

Reassemble one trial from cells 1 and 2 of one preparation and cell 3 of a second **independent** preparation. This produces $P$ from $C$ since the first pair is already independent. More generally a fresh copy per cell prepares the product of the marginal states. This operation costs extra preparations and requires preserving the intended contact after reassembly.

| Quantity with the stated random dwell | Original correlated source | Reassembled source |
|---|---:|---:|
| Conversion on a trial | 0.12 | 0.12 |
| Forward $001\to110$ given a conversion | 0.50 | 0.60 |
| Mean change in excitation of cell 3 | 0 | −0.024 |

For the two prespecified laws take at most 5,500 independent trials. Keep the first 550 conversions, calling a shortfall inconclusive. Flag excess forward flow if at least 303 go forward. The probability of enough conversions is $\Pr(\mathrm{Bin}(5500,0.12)\ge550)=0.99999869$. The directions are independent of the waiting times under each stated law. Multiplying by the corresponding binomial tail for 550 directions gives **0.94674% false alarms and 99.13835% detection**. These exact binomial calculations compare the two specified models. Do not restart after a shortfall. An ideal positive-temperature product with excitation probabilities $1/3,1/3,1/5$ is a separate stationary control. A direction test by itself cannot rule out all correlations.

## 6. Resource cost of selecting a large ratio

Let each term of the Hamiltonian act on at most $k$ qubits. The rank criterion uses matrix elements of $H$, whose nonzero transitions touch at most $k$ bits. With a one-dimensional diagonal kernel, choose $n-1$ independent rows. A null vector is given by the signed maximal minors. Each minor has modulus at most $k^{(n-1)/2}$ by the determinant bound using row lengths. A selected ratio $p/q$ in positive lowest terms therefore obeys

$$
 \max(p,q)\le k^{(n-1)/2}.
$$

For positive qubit gaps, two-cell terms only exchange equal gaps. Three-cell terms already suffice to select every positive rational ratio with a logarithmic number of cells.

Start with two unit gaps linked by a swap. For each required integer, start from the leading binary digit one. To double the current gap, make a new equal gap by an exchange if a duplicate is needed. Convert one excitation from each of the two equal cells to a single excitation of a new cell. For a one bit add the unit gap with one more conversion. Do this for $p$ and $q$ sharing the two starting cells. Every newly introduced variable comes with one independent equation fixing it. The count is at most $2+3(\lfloor\log_2 p\rfloor+\lfloor\log_2 q\rfloor)$ cells.

Use a **single** Hamiltonian $H=Q+gV$ where $V$ sums all the swap and conversion operators on their two or three cells, with identity on spectators. All commute with $Q$ and each changes a distinct set of bits. Therefore matrix elements cannot cancel each other. If desired, scale $g$ small enough that different $Q$ sectors have disjoint spectra. For the integer normalization, $2|g|(n-1)<1$ suffices. Then a one-cell sum commuting with $H$ commutes with $Q$ and must be diagonal, making the full one-cell kernel one-dimensional as well. This gives matching logarithmic growth in cell count for three-cell contacts. The bound charges neither total energy width nor precision of manufacturing those integer gaps.

Even if the terms overlap there is a conservative finite observation bound. Write $m=n-1$. In a basis input $x$, at most $m$ distinct outputs are reached by $V$ with amplitude one, so $`\|V|x\rangle\|\le\sqrt m`$. For any intended direct transition $x\to y$ the amplitude under $\exp(-izV)$ differs from $-iz$ by at most $mz^2/2$, by the integral Taylor remainder and the same norm bound on $y$. The commuting $Q$ contributes only a phase. For $z=gt\in[1/(2m),1/m]$ the magnitude is at least $3/(8m)$. A uniform starting string enables each chosen term with probability at least $1/4$. Thus each required row up to sign appears with probability at least $9/(256m^2)$ per trial. At least $(256m^2/9)\log(m/\delta)$ independent repetitions suffice for all rows with failure probability at most $\delta$, rounding up. This sufficient budget assumes control of a duration window in coupling units. The exact row equations require no such timing precision.

## 7. Scope and prior work

Earlier programme work in *One contact, two progressions* established a special three-level contact and the logarithm argument for stationary products. [Zhan et al.](https://arxiv.org/abs/2309.00774) study conservation-law discovery from quantum dynamics. [Brunner et al.](https://arxiv.org/abs/1106.2138) discuss virtual transitions. [Skrzypczyk, Silva and Brunner](https://arxiv.org/abs/1412.5485) discuss the stronger requirement of complete passivity. [Menicucci, Olson and Milburn](https://arxiv.org/abs/1108.0883) connect consistency of thermal clocks to the Tolman–Ehrenfest relation. No priority claim is made.

The point here is to separate an observable rank test, a product preparation test and a comparison with physical clock transport. A failure can arise in any of the three. No argument above explains why all observers must possess this contact or why nature must offer a unique additive conserved direction. The examples are mathematical predictions and simulations. Run **python exchange.py** with Python 3 and NumPy to reproduce the [transcript](exchange.txt).

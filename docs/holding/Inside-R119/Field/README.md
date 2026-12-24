[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Field/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many colors can one finite clock read?

**R119 · A noisy phase test of common propagation**

[Clock rate and proof](Rate.md) · [Finite precision](Precision.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R119/Field/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R119/Field/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R119/Field/Entropy-log.txt)

Choose between two traveling polarizations. Put a hidden plus or minus sign between them. Choose the wavelength **after** the reader has prepared its clock. The reader need only report the sign. It may consume the clock, destroy the wave and use a different decoder for every announced setting.

**Even that modest task is expensive if the two polarizations travel at different speeds.** Under the assumptions below, eight settings within a single octave and a 90% correct answer at each require at least 71 distinct occupied clock energies. Sixteen settings at that accuracy require at least 4,518. The requirements concern initial energy populations, including every available timing reference. These lower bounds include the extra digit calculated in section 3. Sufficiency at those counts is open.

If the energies are equal, one fixed measurement of relative phase in the degenerate pair succeeds perfectly, without a clock. A physical experiment must control preparation and resolution to distinguish these cases.

## 1. The contract

Work in a frozen band in units $\hbar=1$. On one ray of momentum covectors, two orthogonal modes have positive energies $p v_0,p v_1$ for $p>0$. Take $v_1\ge v_0$ and $\Delta=v_1-v_0$. The source chooses the equally likely alternatives
$$
                  (|0,p\rangle\pm|1,p\rangle)/\sqrt2 .
$$
Their calibrated relative phase is at the input of the reader. The source does not supply any additional coherent copy, sign tag or timing signal. The setting label alone can be supplied. A signal with a sign already erased before launch is a different test.

The initial clock state $\rho$ and internal Hamiltonian $Q$ are independent of both choices. Let $r_E=\mathrm{tr}(\rho\Pi_E)$ be its actual energy probabilities, with $D$ distinct occupied energies. Degeneracy is unrestricted. Assume ordinary quantum probabilities. Require the binary measurement effect on signal and clock to commute with their sum energy. A conserving interaction, independent stationary auxiliary and invariant pointer suffice, since averaging the induced effect over that auxiliary preserves this commutation. Any coherent drive, motion or memory accessible as a time standard belongs in the resource account. Count every trial, including failed delivery. For finite errors in the symmetry, use [the quantitative version](Precision.md).

For $m$ settings take $`p_*>0`$ and

```math
             p_i=p_*(1+2^{i-m}),\qquad 0\le i<m .
```

Thus $`p_*<p_i\le 3p_*/2`$. For $\Delta>0$ the gaps are $h(2^m+2^i)$ with $`h=p_*\Delta/2^m`$. An unknown nonzero $\Delta$ causes no difficulty for the lower bounds. The proof uses the true gaps even if the reader is given them. The same count holds for dyadic gaps $h2^i$.

For an arbitrarily narrow band one can instead use $`p_i=p_*(1+2^{i-m}/L)`$ with integer $L\ge1$. The common gap unit becomes $`p_*\Delta/(L2^m)`$ and the high part of every integer gap is $L2^m$. The low bits and the phase in the translated-clock proof are unchanged. Replacing the high-digit shift by $L2^m$ in the attaining construction also leaves the asymptotic rate unchanged. The cost in frequency resolution grows with $L$.

This is a test of one sign on one trial. The earlier R117 repair experiment tested return after an announced disturbance, with the original relative phase prescribed. Here the reader is asked to *learn* a phase unknown to it. The two accuracy guarantees have different costs.

## 2. Reading a sign from energy differences

For any positive gap $g$, optimum correct probability at fixed clock populations is
$$
 P_{\rm right}=\frac{1+J_g(r)}2,\qquad J_g(r)=\sum_E\sqrt{r_E r_{E+g}} .
$$
This is the two-level restriction from energy conservation. See [Navascués and Popescu](https://arxiv.org/abs/1211.2101). For a given mixed clock it is an upper bound. To see this, give the reader an inert purification. In each total energy there are two orthogonal directions, carrying the two possible signal levels with their corresponding clock energies. The difference of the two restricted density matrices has zero diagonal and off-diagonal magnitude $\sqrt{r_Er_{E+g}}$. Its eigenvalues are that magnitude and its negative, giving the formula by projecting on the positive eigenvectors. A pure clock with amplitudes $\sqrt{r_E}$ attains the bound. Equal weight plus and minus directions work independent of the positive amplitudes. Empty directions supply no advantage.

For orthogonal conserved setting labels, all these measurements are restrictions of **one** effect. In every matched pair of basis states of equal total energy rotate by 45 degrees and read the two output ports. Any unpaired state may give a fair guess. All such pairs in one setting are disjoint and settings form a direct sum. A single projector on the chosen minus modes can condition a degenerate pointer flip, with Hamiltonian $I\otimes Q_{\rm total}+\gamma X_{\rm pointer}\otimes\Pi_{\rm minus}$. Run for $\pi/(2\gamma)$ and use a fixed guess on unpaired directions. This describes control within energy sectors, including arbitrary recognition of the matched pairs. It gives no guarantee that a simple field interaction supplies the requisite couplings. The lower bounds also apply if such control is unavailable.

## 3. How to count the cost

Set $c=2P-1$, where the required success $P$ is between $1/2$ and $1$. For every tested gap we need $J_g(r)\ge c$. Let $H$ be Shannon entropy in bits, $h_2$ binary entropy in bits and

```math
 f(c)=h_2\left(\frac{1-\sqrt{1-c^2}}2\right),\qquad
 k(c)=\min\left\{\frac{f'(c)}{3+c},\frac1{3\ln2}\right\}.
```

Our explicit lower bound is

```math
 \boxed{\log_2 D\ \ge\ H(r)\ \ge\
 m f(c)+\lfloor m/2\rfloor\, k(c)c(1-c).}
```

The first term alone also applies to an average success $P$ over uniformly random settings. The second term assumes the guarantee separately at each setting. It is strictly positive for $m\ge2$, $`0<c<1`$.

Here is the counting idea. Divide clock energies by $h$ and round down to integers. Changing a clock energy by the $`i`$th gap flips bit $i$ while leaving lower bits alone. Conditional on lower bits, if the two chances for bit $i$ are $a,1-a$, its two opposed distributions overlap by at most $2\sqrt{a(1-a)}$. Their entropy is $f(2\sqrt{a(1-a)})$. Convexity and the chain rule give the first term. The two-bit improvement prices the extra restriction from a carry into the next bit. The [full proof](Rate.md) gives a convergent variational answer for the exact exponential cost. It checks that using a narrow range of wave numbers preserves this asymptotic rate.

### An additional digit above the menu

There is a stricter finite bound. The preceding count uses only the lowest $m$ digits of the binned energy. Let $g$ be the largest gap. For the unit vector $v_E=\sqrt{r_E}$ extended by zero and the translation $U$ by $g$, the vectors $Uv$ and $U^{-1}v$ have the same inner product $J_g$ with $v$. Cauchy–Schwarz applied to their sum gives

```math
 2+2J_{2g}=\|Uv+U^{-1}v\|^2\ \ge\ 4J_g^2 .
```

Consequently $J_{2g}\ge c_1=\max(0,2c^2-1)$. No second trial or measurement at twice the gap has been requested. This is a property of the *same prepared clock*.

For each menu above $2g/h$ is an odd multiple of $2^m$. Translation by that amount preserves the first $m$ digits and flips digit $m$, counting from zero. The one-bit argument conditioned on all the previous digits now contributes **another $f(c_1)$ bits**, in addition to the displayed lower bound. One can repeat at successively doubled shifts, using $c_{j+1}=\max(0,2c_j^2-1)$ until zero. For fixed $c<1$ this changes a finite bound while preserving the exponential rate.

At $c=4/5$, $c_1=7/25$ and $c_2=0$. With even $m$, the strengthened exponent is
$$
 m(\log_2 5-448/285)+\log_2 50-\tfrac{49}{50}\log_2 49 .
$$
The first term alone gives 64 and 4,096 levels after rounding for $m=8,16$. Including the last digit gives 71 and 4,518. See the [exact comparisons](../../../../papers/records-2026-12-25/Inside-R119/Field/extra.py) and [output](../../../../papers/records-2026-12-25/Inside-R119/Field/extra.txt). These counts require success separately at each setting.

**This is a cost in distinct levels even at bounded energy width.** For the basic octave menu the largest integer gap is $3\cdot2^{m-1}$. A uniform coherent ladder with $N=\lceil3\cdot2^{m-1}/(1-c)\rceil$ energies at spacing $h$ attains at least the required accuracy because $J_g=1-g/(Nh)$ for each requested gap. Its occupied energy width $(N-1)h$ is below $`3p_*\Delta/(2(1-c))`$, independent of $m$. At eight settings and 90% accuracy this gives a sufficient count of 1,920 at the calibrated spacing. Increasing the menu demands finer levels even when it need not demand an ever larger energy range.

There is a second, complementary obstruction. If $C=S(\rho_{\rm energy\ dephased})-S(\rho)$ in bits, a uniform error $\epsilon$ requires $C\ge m[1-h_2(\epsilon)]$. A clock with many populated energies and no time coherence still fails. [The proof](Precision.md) turns the reader into a decoder of bits from a single translated clock and gives a finite bound on a possible speed difference.

## 4. From one ray to a field

Fix one traveling sign at one background and test enough pairs to connect all its polarizations. If the success guarantee exceeds the resource bound for a split on each pair, the speeds within that sign agree. The test uses no high-dimensional protected code, mandatory perfect recovery, large ratio of wave numbers or long-time access to separating packets. It requires physically available *uncompensated* superpositions. At a fixed setting count the implication is exact only with exact symmetry and a calibrated resource cap.

For clarity the six-ray implication in the scalar model is as follows. Let $A$ be positive and constant across directions, $B_e$ linear and $C_e$ quadratic in a spatial covector $e$. Assume

```math
 K_e=\begin{pmatrix}C_e&B_e^\top\\ B_e&A\end{pmatrix}>0,\qquad
 M_e=\begin{pmatrix}B_e&A\\ C_e&B_e^\top\end{pmatrix}.
```

Then $M_e$ is similar to the symmetric matrix obtained by sandwiching block exchange between two $K_e^{1/2}$ factors. Its eigenvalues are real, nonzero, half positive and half negative. Assume the traveling energies are $p$ times the magnitudes of those eigenvalues. Set $`u=\mathrm{tr}\, M_e/(2n)`$ for $n$ fields and $g=\mathrm{tr}((M_e-uI)^2)/(2n)$.

Equality within each sign implies $(M_e-uI)^2=gI$ at that ray. The upper two blocks of the residual are homogeneous quadratic and linear in $e$. In three translation dimensions a basis of covectors and the three pairwise sums determine them by polarization. The lower-right block is the transpose of the upper-left block. Commutation with $M_e-uI$ and invertibility of $A$ then kill the remaining lower-left block. Thus the characteristic cone $(\lambda-u)^2=g$ is shared on every ray, allowing tilt. No spatial inner product equating momenta with velocities was chosen. Dispersion or additional degrees of freedom require a new argument.

## 5. What can escape

* **Relational encoding.** Two matched carriers at the same momentum can use $(|01\rangle\pm|10\rangle)/\sqrt2$. Both assignments have exactly the same total energy. One swap measurement distinguishes their signs for all speeds and settings, with no external clock. If nature only demands this comparison, unequal speeds survive.
* **Retuning.** With a two-level clock supplied after the setting, tune its single gap to the chosen one. Equal populations give 75% correct for any setting. The clock has changed. An apparatus whose spectrum tracks the incident momentum for free is outside the theorem.
* **Consecutive harmonics.** For $m$ gaps $1,\ldots,m$ in common units, a uniform clock on $L>m$ consecutive levels gives $J_i=1-i/L$. Linear growth in $m$ suffices for fixed accuracy. The pattern of separations matters.
* **Resolution.** One octave saves dynamic range at a cost. The smallest gap between momenta is of order $`p_*2^{-m}`$. Periodic-box realizations need that spacing or finer. Finite interaction time, finite frequency resolution and nonzero symmetry defects can erase the inference.

These bounds do not imply that any observer must be able to receive such a phase sign. Reliable classical labels, a compensating reference or a different task can be compatible with several propagation speeds. The contribution is a conditional test and its resource cost. No experiment or independent validation is claimed.

# What separate scans can miss when two controls meet

**Daniel John Murray · The Bounded Observer · R191 · Calibration and falsification**

[Guide](README.md) · [Exact calculations](calibration.py)

Can we trust the predicted effect of switching the order of two operations? The same 150 readings in the R190 example admit three answers if we drop different hypotheses.

| Explanation | A followed by B | B followed by A |
|---|---:|---:|
| R190 reference model | $1/57122$ | $57121/57122$ |
| Unnoticed change of input alignment for B | $57121/57122$ | $1/57122$ |
| Extra levels between the sampled settings | within $0.001$ of $1/2$ | within $0.001$ of $1/2$ |

These are exact synthetic data. Every explanation preserves all the individual detector settings. The two alternatives identify where the common input map and the degree bound enter the R190 conclusion. Each has a different experimental check.

## 1. The reference experiment

For a label $z$ the launched state is proportional to $Vz$. For each control the spectral scan returns a fixed invertible fractional-linear function of

```math
F_z(s)=\frac{\langle Vz,(X-sI)^{-1}Vz\rangle}{\|Vz\|^2}.
```

Each control and mixture can have its own detector. The example uses

```math
 V=\begin{pmatrix}1&1+i\\1&2\end{pmatrix},\quad
 A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 B=\frac1{169}\begin{pmatrix}119&120\\120&-119\end{pmatrix}.
```

Take $X_U=(25/8)I-(15/8)U$ for $U=A,B$. Its two levels are $5/4,5$, with splitting $\Delta=15/4$. Evolution for time $\pi/\Delta$ implements $U$ up to phase for either sign of the time exponent. We use this dynamical law throughout. Each scan samples $s=6,7,8,9,10$ at each of the 15 labels $z=(1,t+iu)$ with nonnegative integers $t+u\le4$. The script uses the R190 fixtures.

The ordered experiment launches the ray $a$ of $V(2,-1)$ and tests for the ray $b$ of $V(3+i,-2)$. Representatives are $a=(1,0)$ and $b=(1,-1)/\sqrt2$. Write $P_q=|q\rangle\langle q|$ for a unit ray projector. We use $p_{AB}=|\langle b|BA|a\rangle|^2$, with the first subscript naming the first operation.

## 2. Equal reconstructed input metrics can still give opposite answers

Hold A fixed. Replace the B scan by $`X'_B=WX_BW^\dagger`$, $`V'_B=WV`$ for any unitary $W$. The Gram matrix stays $V^\dagger V$. Every individual response stays fixed for all detunings and every complex mixture. Even perfect agreement of the reconstructed metrics leaves the relative alignment open.

Keep the physical launch, junction and readout fixed in the A frame in the ordered experiment. With $W=A$ the second operation becomes $B'=ABA$. Now $B'A=AB$ and $AB'=BA$. The two predictions exchange places exactly. If the junction itself undoes the rotation, this example no longer applies. The issue is which physical process the scan characterizes.

Allowing unrestricted detector changes within a scan is even less identifiable. At every finite sample one can add a different constant to any finite raw value to reproduce the desired reading. For a fixed proposed raw model a quick falsification uses any four distinct raw values. A fixed invertible fractional-linear detector must preserve their cross ratio. The first three distinct input and output pairs fix the detector, so agreeing cross ratios against that triple suffice for consistency on the remaining distinct values. Repeated inputs must give repeated outputs. Passing this test cannot exclude a detector programmed to mimic the fixed one.

## 3. Two physical loads can certify the ordered effect

Assume a common two-state system for the sequence, $A=2P_a-I$ and $|\langle a|b\rangle|^2=1/2$. Let B be any traceless Hermitian involution. Put $u_q=\langle q|B|q\rangle$. In the displayed basis

```math
 B=\begin{pmatrix}t&x-iy\\x+iy&-t\end{pmatrix},\qquad
 t^2+x^2+y^2=1,\qquad u_a=t,\quad u_b=-x.
```

The identities $BP_aB=I-P_a+u_aB$ and $ABA=2u_a A-B$ give

$$
 p_{AB}=\tfrac12+u_a u_b,\qquad p_{BA}=\tfrac12-u_a u_b.
$$

Perturb the **physical B used at the junction** by $X_B\mapsto X_B\pm\eta_q P_q$ up to arbitrary scalar offsets. In the convention $X=EI-h$, adding $\eta_q(I-P_q)$ or $\eta_qP_q$ to $h$ produces respectively the plus or minus case up to a scalar. These loads must address the actual launch and readout rays independently of the B preparation electronics. A load that rotates along with the B inputs reproduces the ambiguity.

Assume $\eta_q>0$ stays fixed within the pair, the signs are known, and the measured gap uses a common positive gain $g_q$ within the pair. Gains and strengths can differ between rays. The required measurements are **energy splittings**, for instance from two independently resolved spectral lines using R190's hypotheses in each scan. Raw detector peak distances do not automatically measure them. A degenerate splitting requires separate certification.

Subtracting half the trace and squaring the resulting matrix gives the squared measured splittings and contrasts

$$
 d_{q,\pm}=g_q^2(\Delta^2+\eta_q^2\mp2\Delta\eta_q u_q),\qquad
 c_q=\frac{d_{q,-}-d_{q,+}}{d_{q,-}+d_{q,+}}
     =\frac{2\Delta\eta_q}{\Delta^2+\eta_q^2}u_q.
$$

**Exact consistency check.** For nonnegative measured squares with positive pair sums, some such two-state B and free positive gains and strengths exist exactly when

$$
 c_a^2+c_b^2\le 1 .
$$

The multiplier belongs to $(0,1]$, proving necessity. For sufficiency choose $t=c_a$, $x=-c_b$, $y=\sqrt{1-t^2-x^2}$, both strengths $\Delta$, and fit the sums with the two gains. These conditions concern the four squared gaps alone. The original B spectra and other held-out experiments may impose additional restrictions.

**Sharp remaining freedom.** The sign of $p_{AB}-1/2$ is the sign of $c_ac_b$. If either contrast vanishes the effect vanishes. Otherwise set $\tau=\max(|c_a|,|c_b|)$. The attainable magnitude $|p_{AB}-1/2|$ ranges from $|c_a c_b|$ to

```math
 M=\begin{cases}
 1/2 & \tau\le1/\sqrt2,\\
 \tau\sqrt{1-\tau^2} & \tau>1/\sqrt2 .
 \end{cases}
```

Indeed $|u_a|,|u_b|$ range over the unit quarter disk above their respective lower bounds $|c_a|,|c_b|$. Every reduction factor is available by varying $\eta_q/\Delta$ and fitting the gain. The product is smallest at the lower corner and largest on the circular boundary as close as possible to equal coordinates. Continuity on this connected set fills the interval.

In the example $c_a=119/169$ and $c_b=-120/169$ at $\eta_q=\Delta$. Their squares sum to one. The four gaps therefore fix the two ordered probabilities even without the gains or strengths. The rotated explanation preserves the first contrast and reverses the second. This distinguishes the order prediction without reconstructing an entire complex frame.

**Error bound.** Suppose $|\hat d-d|\le\rho d$ for every squared gap with $0\le\rho<1$. Form $\hat c$ from the measured pair. When $|\hat c|>\rho$, the true contrast has the same sign and

$$
 |u_q|\ge |c_q|\ge\frac{|\hat c_q|-\rho}{1-\rho|\hat c_q|}.
$$

To see this, divide the larger measured square by the smaller. The corresponding true ratio is at least the measured ratio times $(1-\rho)/(1+\rho)$. Convert back by $r\mapsto(r-1)/(r+1)$, using limits at zero splitting. For measurements at the displayed contrasts and $\rho=0.01$, we obtain $p_{AB}<0.00712$ and $p_{BA}>0.99288$.

If $C=|\langle a|b\rangle|^2$ is imperfectly known but the loads still target the actual rays, the same two matrix identities give

$$
 p_{AB}=1-C+u_a u_b,\qquad
 p_{BA}=1-C+2(2C-1)u_a^2-u_a u_b .
$$

The deviations from the two half-overlap formulas are at most $|C-1/2|$ and $3|C-1/2|$. For $|C-1/2|\le0.0005$ and the same one-percent errors, $p_{AB}<0.008$ and $p_{BA}>0.991$. The exact disk test above assumed $C=1/2$. The probability bounds leave errors in the time evolution, A alignment and physical targeting outside their scope.

## 4. Exact finite agreement with a different number of modes

Now keep the common preparation map and the detectors stable. Allow more physical states. Consider any distinct real samples $`s_1<\dots<s_m`$ all above the old spectrum. Choose $c$ strictly between the highest old level and $s_1$. Set $y_0=c$, $y_i=s_i+\epsilon$, where $\epsilon>0$ is smaller than every consecutive sample spacing.

For each old level $x$ define

$$
 C_x=-\frac{\prod_{\ell=0}^m(x-y_\ell)}{\prod_{i=1}^m(x-s_i)},\qquad
 p_{x,\ell}=C_x\frac{\prod_i(y_\ell-s_i)}
 {(y_\ell-x)\prod_{k\ne\ell}(y_\ell-y_k)}.
$$

Strict interlacing $`x<y_0<s_1<y_1<\cdots<s_m<y_m`$ makes $C_x$ and every weight positive. The residues at $x$ and at all $y_\ell$ give

$$
 \sum_\ell\frac{p_{x,\ell}}{s-y_\ell}-\frac1{s-x}
 =C_x\frac{\prod_i(s-s_i)}{(s-x)\prod_\ell(s-y_\ell)} .
$$

Both sides vanish at infinity, so matching residues suffices. The right side decays as $s^{-2}$, forcing $\sum_\ell p_{x,\ell}=1$. It vanishes at every sample. Reversing the overall sign gives exactly the $1/(x-s)$ convention of the original scan.

For each $x$ take a unitary $W_x$ with first row $`(\sqrt{p_{x,\ell}})_\ell`$. Write $P_{U,x}$ for the spectral projector of the old $X_U$. Use the new operators and the same embedding for both controls

```math
 X'_U=\sum_x P_{U,x}\otimes W_x\,\mathrm{diag}(y_\ell)\,W_x^\dagger,
 \qquad V'z=Vz\otimes |0\rangle .
```

The compressed resolvent agrees at every sampled detuning for **every** label, before detector transformation. All $m+1$ new levels are visible. In this full-rank example each new spectral projection of the input range has rank two since every weight is positive. There is no invisible direct summand.

The first weight equals

$$
 p_{x,0}=\prod_i\left(1-\frac{\epsilon(c-x)}
 {(s_i-x)(s_i+\epsilon-c)}\right)\longrightarrow1 .
$$

Set $T=\max_x(1-p_{x,0})$. Every launched unit state has squared norm at most $T$ outside the $c$ eigenspace of either operator. For any duration, evolution therefore differs on that input from multiplication by the phase of $c$ by at most $2\sqrt T$ in vector norm. Apply the triangle inequality at the intermediate ideal phase state. Unitarity preserves the first error, so two steps cost at most $4\sqrt T$. Any projector probability changes by at most this norm distance. Indeed for unit vectors $v,w$ the difference of their projectors has at most one positive and one negative eigenvalue, both of magnitude $\sqrt{1-|\langle v,w\rangle|^2}$, bounded by $`\|v-w\|`$.

For $c=11/2$, $\epsilon=10^{-8}$ and the five settings above the new clock has twelve states. Exact arithmetic gives $16T<10^{-6}$. Testing for $b\otimes|0\rangle$ after either sequence now gives a probability within $0.001$ of $|\langle a,b\rangle|^2=1/2$. All 30 curves differ at the held-out setting 11. Refitting the construction to include 11 makes even that reading agree.

## 5. A finite check with no supplied mode count

There is a way to replace the assumed degree bound by different physical information. For one fixed mixture choose six detunings $`s_1<s_2<s_3<t_1<t_2<t_3`$ in an interval **independently known to contain no visible poles of the raw resolvent**. For example, an independent upper bound on $X$ allows choosing all six above the bound. A smooth detector output does not certify this gap. The detector may map raw poles to finite values.

For finite readings $Y$ from a fixed invertible fractional-linear detector form

$$
 L_{ij}=\frac{Y(s_i)-Y(t_j)}{s_i-t_j}.
$$

**Claim.** For a positive finite spectral measure on finitely many distinct levels, $\det L=0$ exactly when at most two levels are visible to this mixture.

**Proof.** Writing the detector as $(aF+b)/(cF+d)$ multiplies each raw divided difference by

$$
 \frac{ad-bc}{(cF(s_i)+d)(cF(t_j)+d)} .
$$

The determinant changes by a nonzero factor. For the raw signal the matrix entries are $\sum_x p_x/[(x-s_i)(x-t_j)]$. Expanding its determinant by Cauchy–Binet gives a sum over ordered triples $`x_1<x_2<x_3`$ of distinct visible levels. Each term is

```math
 p_{x_1}p_{x_2}p_{x_3}
 \det[1/(x_k-s_i)]_{i,k}\,\det[1/(x_k-t_j)]_{j,k}.
```

Both determinants have the same nonzero sign. A linear dependence of the three columns at any three distinct settings in the gap would give a rational combination with numerator of degree at most two vanishing at three points. Its residues would all vanish. Now move the three settings continuously in order from the first triple to the second inside the gap. The determinant never vanishes or meets a pole. Every term is strictly positive, proving the claim. The same proof with $r+1$ settings on each side tests the bound of $r$ visible levels.

**How to use the check.** At exact zero, the bound is local to that mixture. To recover the two-level R190 geometry, also check the fitted degree is two, the common visible spectrum, the different compression directions, and the coherent input hypotheses. Counting visible energies alone does not establish that the launched rays span the physical system. Nor does this procedure align different controls.

For errors of magnitude at most $\eta$ per reading and exact detunings, let $d=\min_{ij}|s_i-t_j|$, $\delta=2\eta/d$ and $M=\max_{ij}|\hat L_{ij}|$. Expanding the six determinant products gives

$$
 |\det L-\det\hat L|\le6[(M+\delta)^3-M^3].
$$

A measured determinant larger in magnitude than that bound falsifies the two-level fixed-detector model. A small determinant alone supplies no robust upper count. An arbitrarily weak third level can pass any positive tolerance.

**Practical conclusion.** Separate scans can establish a precise prediction only within stated assumptions about the spectra and the physical identity of the inputs. The gap test addresses the first issue. The independently applied loads address the second for a particular ordered observable. Reserve the actual ordered measurements for the final comparison.

## Reproduce

Run **python calibration.py** with assertions enabled. The standard-library script checks the 150 readings under both alternative explanations, the swapped probabilities, 585 independently scaled load pairs, the finite error bounds, the six-point test and its failure after refitting without a spectral gap. All comparisons use exact fractions. Decimal printing is for readability.

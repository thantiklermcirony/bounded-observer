# When each cell is blind but the whole reader can answer

**R596 · Collective phase information and the resolution of a gravity record**

[Integer check](collective.py) · [Transcript](collective.txt) · [R595 spectrum](../Draft-R595/Spectrum.md) · [Earlier level leakage bound](../Draft-R595/Leak.md)

Suppose something outside the reader keeps a record of the **sum** of its levels. Does that erase the six gas labels? It depends on which distinctions that record preserves. Consider two ideal ways of keeping incomplete information about the sum.

* Recording which **pair of consecutive integers** contains it makes each cell blind. Even the full reader then scores below 16.713% for six equal priors under the linear phase law.
* Recording only its **remainder on division by 131** also makes each cell blind. Yet a fixed measurement on 20 cells recovers the gas label with probability above 99.99999% under the same law. With additional Gaussian dephasing and a quadratic phase, section 5 still gives high success using single-cell operations and classical messages.

These tags are stress tests of the channel. The homogeneous metric calculation does not predict a modulo meter. The two tags have different costs and different information content. Equal local failure alone cannot decide the fate of the joint record.

## 1. Shared generator

Use the printed, normalized, symmetric 31-level [populations](../Draft-R595/spectrum.txt). In units of a million, each frequency is $u n$ with $u=17.56406/10000$ and $n$ an integer from $-10000$ to $10000$ in the specified support. Put $h=u/320$, so the centered pressure coefficient on a cell is $x=hn$. Using the [six actions](../Draft-R595/fluid.txt), define

$$
\theta_j=10^6 u S_j,\qquad
|\psi(\theta)\rangle=\sum_n \sqrt{p_n}e^{-i n\theta}|n\rangle,\qquad
T=\sum_{a=1}^N n_a,\quad X=hT.
$$

Before any tags, the linear law produces $|\psi(\theta_j)\rangle^{\otimes N}$. More generally allow a source-dependent factor on matrix elements between totals $X,Y$,

$$
K_j(X,Y)=\exp[-C_j(X-Y)^2/N+i\Lambda_j(X^2-Y^2)/N].
$$

Here $C_j\ge0$. This factor acts as a shared random rotation by a centered normal variable of variance $2C_j/N$ conjugate to $X$, and a deterministic phase quadratic in $X$. Either can be zero. The optional tag copies a function of $T$ to orthogonal external states which the receiver cannot access. The receiver knows the calibration and has access to the cells. No access to a physical gas label, a realization of the noise or the copy of the sum is assumed.

**Exact total.** An exact copy of $T$ removes all matrix elements between different totals. On any fixed-total subspace both the encoding and the quadratic phase are scalar, and the Gaussian factor is one. The resulting density matrix is the same for every gas. No receiver on all the cells can do better than $1/6$ for uniform priors, for any $N$. This uses identical initial states and a signal carried only by the total. A degeneracy inside a total cannot store this phase. A scheme with distinct local couplings could behave differently.

## 2. Ordinary resolution and a necessary width

First take the linear law. Partition the integer totals into bins of diameter at most $B$ and copy the bin. The probability of each bin is source independent. Within a bin the normalized reader states are pure. For two angles separated by $d$, their overlap is a convex combination of unit phases on an arc of length at most $Bd$. Rotating the midpoint to angle zero gives trace distance at most $\sin(\min(\pi/2,Bd/2))$, using the trivial bound one for the long arc. The same bound holds after averaging orthogonal bins.

Order the six angles increasingly. For any measurement effects $E_j$ summing to the identity, telescope $\sum_j \mathrm{Tr}(E_j\rho_j)$ from $\rho_1$. The coefficient of each successive difference $\rho_{i+1}-\rho_i$ is the effect $\sum_{j>i}E_j$. Each term is bounded by trace distance, giving

$$
P_{\rm gas}\le\frac{1+\sum_{i=1}^{5}\sin(\min(\pi/2,B(\theta_{i+1}-\theta_i)/2))}{6}
\le \frac16+\frac{B(\theta_6-\theta_1)}{12}.
$$

The minimum difference between distinct occupied one-cell integers is two. Hence $B=1$ erases every one-cell off-diagonal term, since tracing out the rest equates the remaining indices. The bound on all-cell success is then below 0.167124.

For **perfect** readout each occupied bin must itself separate all six states. Its conditional distribution over $uT$ would solve the R595 Fourier zero equations with half span at most $Bu/2$. By the [spectral lower certificate](../Draft-R595/Spectrum.md#2-why-no-smaller-band-can-work), $Bu/2>17.56404$, hence integer $B\ge20000$. This necessary diameter is sharp over choices of cell count and populations. One cell, a single full-width bin and the exact corrected R595 weights attain it. It need not suffice for a fixed larger product state or fixed bin edges.

These upper bounds on success survive any common subsequent channel, including a common quadratic phase and common Gaussian dephasing. For different $K_j$, that reasoning alone cannot bound the additional information in the response.

## 3. A finite tag with the opposite effect

Copy $T\bmod q$ with $q=131$. All 31 occupied integers have different residues. Holding the other cells fixed, every change of local level changes the tag. Consequently **all** single-cell reduced states are the same diagonal matrix for every gas, even for different $K_j$.

Averaging the $q$ phase shifts $2\pi k/q$ kills exactly those matrix elements whose totals have different residues, by the finite geometric sum. With no additional noise or quadratic phase, any $M\le N$ cells therefore have the mixture of $q$ product states

$$
\frac1q\sum_{k=0}^{q-1}
\left(|\psi(\theta_j+2\pi k/q)\rangle
\langle\psi(\theta_j+2\pi k/q)|\right)^{\otimes M}.
$$

The common shift is shared by every cell. This is an equivalent decomposition of the density operator. It does not require a physical hidden random integer accessible to the observer.

Use the six **midpoint** angles for calibration. There are $6q=786$ candidate one-cell vectors $v_a$ including all shifts. Set $V_a=v_a^{\otimes M}$, let $V$ collect these columns, and let $G=V^\dagger V$. Use the isometric polar factor $Q$ in $V=Q\sqrt G$, extending the partial isometry if necessary. The dimension $31^M$ is sufficient here. Measure in the orthonormal columns of $Q$, complete the measurement on the complement and retain the gas label. For each candidate $a$ the failure of the full pair decision obeys

```math
1-|\langle Q_a,V_a\rangle|^2
\le \|V_a-Q_a\|^2
=[(\sqrt G-I)^2]_{aa}
\le [(G-I)^2]_{aa}
=\sum_{b\ne a}|\langle v_b,v_a\rangle|^{2M}.
```

The matrix inequality follows from the scalar inequality on each nonnegative eigenvalue. The [check](collective.py) bounds each distinct one-cell overlap by 0.66 and sums the individual powers for a tighter certificate. With $M=20$ every midpoint pair fails with probability below $6.76\times10^{-8}$. Using the true action changes the product vector by norm at most $10000 M \max_j|\theta_j-\theta_j^{\rm mid}|$, below $3\times10^{-12}$ for 20 cells. This adds to the square root of the failure bound. Already this beats 99.99999% for every gas, though the collective measurement may be demanding.

## 4. A receiver using only local measurements

Here is a different construction for $M=1024$. Fix the order of all 786 calibrated candidates. On fresh cells, test the current one-cell projector until a no outcome eliminates that candidate. Then move to the next. Report the current candidate after the last cell. On an ideal product component the true candidate never gets eliminated.

For each wrong candidate $b$ in front of the true one $a$, the number of yes outcomes before elimination is geometric with probabilities $(1-r_b)r_b^t$ for $t\ge0$, with $r_b=|\langle v_b,v_a\rangle|^2$. Imagine an unlimited sequence of cells. These counts are independent because the state conditional on the common shift is a product. At most 785 no outcomes are needed. Failure on 1024 cells requires at least 239 yes outcomes on wrong candidates, a conservative threshold.

Summing over all $q$ shifts at any fixed gas gives $q\sum_n p_n^2$ for the sum of squared overlaps, by orthogonality of the distinct residues. Thus $\sum_{b\ne a}r_b=6q\sum_n p_n^2-1$. For $s=3/2$ the generating function of the total wrong yes count is bounded by

```math
\prod_b\frac{1-r_b}{1-sr_b}
\le \exp\left(\frac{s-1}{1-s(0.66)^2}(6q\sum_n p_n^2-1)\right)<e^{54}.
```

The product runs over earlier wrong candidates. Use $1+x\le e^x$ and the all-candidate sum to bound it. Markov's inequality gives failure below $(11/4)^{54}/s^{239}<10^{-18}$ on the ideal midpoint components. This algorithm uses individual projectors and a classical candidate counter. For the actual noisy state the independent-trials argument is used only on the ideal comparison vector.

## 5. Returning the geometry response to the calculation

Keep $M$ cells with total centered coefficient $Z$. Measure the other $N-M$ cells in their level bases and sum the results in centered coefficient units to obtain $R$. The outcome probabilities are the original independent populations, since all interactions so far preserve the diagonal. Conditioned on them the initial amplitudes on the kept cells still factor, before application of the diagonal phases.

**Exact reduction.** A desired correction $\exp[-i\Lambda_0 X^2/N]$ followed by discarding the other cells has the same effect as measuring their levels first and applying

$$
\exp[-i\Lambda_0(Z^2+2RZ)/N]
$$

to the kept cells, then averaging. The scalar phase from $R^2$ cancels in each diagonal block of the partial trace. This identity holds for arbitrary joint states. For one kept cell it needs only a level measurement on the others and a one-cell phase operation.

**Simpler experiment.** Keep only the linear correction $\exp[-2i\Lambda_0 RZ/N]$, a product of local operations. Equivalently rotate the subsequent local measurement bases. Allow the residue tag and the Gaussian and quadratic response from section 1. Conditional on $R$, a residue shift and a standard normal variable $g$, the leftover phase on the kept cells relative to the true, noiseless shifted product is

```math
\phi=\sqrt{2C_j/N}\,gZ+\Lambda_j Z^2/N+
2(\Lambda_j-\Lambda_0)RZ/N.
```

Scalar phases have been suppressed. Write $v=\mathbb E x^2$ and $w=\mathbb E x^4$ under the actual symmetric populations. Then $Z,R$ are independent sums of zero-mean variables in diagonal expectations, with $\mathbb E Z^4=Mw+3M(M-1)v^2$. Since $|e^{it}-1|\le|t|$, the mean squared norm change is at most

$$
B_j=\mathbb E\phi^2=
\frac{2 C_j M v}{N}
+\frac{\Lambda_j^2}{N^2}(Mw+3M(M-1)v^2)
+\frac{4(\Lambda_j-\Lambda_0)^2 M(N-M)v^2}{N^2}.
$$

For the full correction replace $\Lambda_j^2$ in the middle term by $(\Lambda_j-\Lambda_0)^2$. The linear correction alone suffices below. For a fixed decision test with ideal midpoint failure at most $f$, apply its failure effect's square root to the compared vectors. The triangle inequality in mean square gives

$$
P_{\rm fail}(j)\le
\left(\sqrt f+10000 M\max_i|\theta_i-\theta_i^{\rm mid}|+\sqrt{B_j}\right)^2 .
$$

This comparison allows different responses by gas and does not treat the noisy cells as independent. Take $\Lambda_0=51034$ and assume $C_j\le504$, $|\Lambda_j-\Lambda_0|\le7$ throughout. These are rounded **conditions** on the Gaussian model. The integer script checks the implications without certifying that geometry produces those coefficients.

| Total cells | Kept cells | Readout after linear correction | Failure below |
|---:|---:|---|---:|
| 200,000 | 20 | Collective polar | 0.000094 |
| 15,431,327 | 20 | Collective polar | 0.00000133 |
| 15,431,327 | 1,024 | Local elimination | 0.000053 |

The larger count comes from the [earlier pressure benchmark](../Draft-R595/readout.txt). These sufficient counts have no claim to optimality. The price includes measuring the other cells, communicating their sum, a shared phase reference and calibrated local tests. Recording every cell's level **before** choosing which cells to retain would erase the result. With exact total dephasing the section 1 obstruction remains absolute.

## 6. A limit for shared Gaussian noise

If the quadratic phase is common, a collective receiver can remove it. Write $\sigma_j=h\sqrt{2C_j/N}$ in angle units. For the residue tag use period $L=2\pi/q$, or take $q=1$ for no tag. Conditional on the random angle modulo $L$, the remaining uniform choice among shifts and the quantum product state carry no further gas information. Therefore even an arbitrary joint measurement cannot beat the classical optimum

$$
P_{\rm gas}\le\frac16\int_0^L\max_j\left[
\sum_{k\in\mathbb Z} \frac{\exp(-(t+kL-\theta_j)^2/(2\sigma_j^2))}
{\sqrt{2\pi}\sigma_j}\right]dt .
$$

This formula assumes positive variances. In the equal-width case $\sigma_j=\sigma$, disclosing the unwrapped angle can only help. Nearest-mean discrimination on the line gives the simpler upper bound $1-\frac13\sum_{i=1}^5\Phi(-(\theta_{i+1}-\theta_i)/(2\sigma))$, where $\Phi$ is the standard normal cumulative distribution.

For fixed positive angular widths as the copy count grows, the wrapped bound is asymptotically tight. The one-cell pure-state density matrix determines the actual angle modulo $2\pi$, since the occupied integers include zero and have greatest common divisor one. Conditional on the actual angle, independent tomography on the copies consistently estimates that density matrix. The inverse on the compact image is continuous. Reduce the resulting angle modulo $L$ and choose the largest wrapped density. Continuity of the finitely many densities makes the expected loss relative to the optimum vanish, even across ties. Fixed widths require $C_j$ increasing with $N$. The earlier finite bounds instead keep the coefficients bounded. A gas-dependent quadratic phase can convey additional information and invalidates this particular classical upper bound.

## Reproduction

The script reads two pinned R595 transcripts and uses only the Python standard library. It normalizes the printed 15-decimal combined populations exactly and splits nonzero levels equally. The symmetric characteristic function is a cosine sum. Each input angle is rounded to the nearest multiple of $10^{-20}$. The calculation brackets $\pi$ by alternating arctangent series in Machin's identity. It first takes the exact residue of the shift index times the level, then reduces the sum to a half turn. In units of $10^{-20}$, rounding the difference of the two input angles costs at most 10,000 after multiplication by a level. Rounding the residue angle costs at most three including the error of $\pi$, and reduction by at most ten turns costs at most 20 more. The cosine recurrence rounds both ways through degree 38. The degree-39 Taylor remainder is below one unit on this interval. The script pads by 10,030 units, then uses integer powers, rational sums and exact comparisons. Values printed in decimal are for orientation.

# When consistency erases the observable difference

**R560 · Microscopic limit · Written proof with local matrix checks**  
[Source action](reference/stack_holds_it.py) · [Checks](microscopic.py) · [Transcript](microscopic.txt) · [Finite observer comparison](Finite.md)

This calculation returns to the five unitaries before assuming that the phases commute or integrating out their fluctuations. It predicts a failure of the short tests at equilibrium in a particular limit. The scale at which a finite run would see it is open.

## 1. What is being tested

Assume five links $U_i\in U(q)$ with independent Haar reference measure, $q\ge3$ **fixed**, a fixed finite stack of $L$ layers, the whole determinant, one species, identical links in all layers and the unmarked spin tables. Use the equilibrium density proportional to

```math
 e^{-\beta S(U)}w(U),\qquad
 S=\sum_{i<j<k}\left(q-\mathrm{Re}\,\mathrm{tr}\,
 U_i U_j^\dagger U_k U_i^\dagger U_j U_k^\dagger\right),
 \qquad w=|\det W_L(U)|.
```

The full matrix $W_L(U)$ is the direct stack in the function row. It replaces the phases in the [pair construction](Crossover.md) by $U_i\otimes\bar U_i$. The shift of $10q$ in $S$ only removes a configuration-independent factor $e^{10q\beta}$ from the original partition function. Here $\beta$ is the total coefficient of the ring sum, including the code's multiplier $q$.

**Claim.** As $\beta\to\infty$, the shifted partition function is asymptotic to $C\beta^{-(q^2-1)}$ with $`0<C<\infty`$. Every relative door $U_iU_k^\dagger$ approaches the set of scalar unitaries in probability. In particular

$$
 q^{-2}|\mathrm{tr}(U_iU_k^\dagger)|^2\to1,\qquad
 q^{-2}|\mathrm{tr}((U_iU_k^\dagger)^2)|^2\to1.
$$

The acceptance rule for the room requires small versions of these two scores. Its probability tends to zero. The six-step consistency score itself approaches one. The return operators become scalar multiples of each other, so the limiting operator Gram matrix has rank one. At finite precision this matters even if exact ranks at finite $\beta$ stay high. Relative scalar phases could still be read against a coherent reference. This conclusion concerns the tested overlaps.

**A second prediction.** At equilibrium $\beta S$ converges in law to a Gamma random variable with shape $q^2-1$ and unit scale. The limiting means are 35 for six records and 63 for eight. A test should use the distribution across equilibrated samples. Short chains or arbitrary starting configurations do not measure this law.

## 2. The matter weight cannot exclude the scalar configurations

Use $r\ge0$ and $b=1-\text{rest}>0$. The norm of the sum of five unitary link actions is at most five. Thus $B\ge bI$ even for noncommuting links. The same elimination as in [the transfer calculation](Crossover.md) expresses the determinant modulus as

```math
 (\det B)^L \det (T^L)_{22},\qquad
 (u,v)^\dagger T (u,v)=(u-Cv)^\dagger B^{-1}(u-Cv)+v^\dagger Bv.
```

Both factors are strictly positive. Consequently $w$ is continuous and bounded above and below by positive constants at fixed $q,L$. No lower bound uniform in $L$ is asserted.

Changing the two site bases multiplies every door on the left and right by common unitaries. The ring traces and determinant are invariant. One can set $U_5=I$ by replacing the other doors with $V_i=U_iU_5^\dagger$ and integrating out $U_5$. The four $V_i$ have product Haar reference measure. Put $V_5=I$. Each summand of $S$ is half the squared Frobenius norm of the commutator of $V_i V_j^\dagger$ and $V_k V_j^\dagger$, by multiplying the difference by unitaries. Triples containing 5 alone give

```math
 S\ge\tfrac12\sum_{1\le i<j\le4}\|[V_i,V_j]\|_F^2 .
```

This bound uses the actual five-link loops, including their orientation.

## 3. Why coincident relative phases dominate

The key external input is the [Austing–Wheater convergence theorem](https://arxiv.org/abs/hep-th/0101071). For four traceless Hermitian $q$ by $q$ matrices with $q\ge3$, the integral of $`\exp(-c\sum_{i<j}\|[Y_i,Y_j]\|_F^2)`$ over the full real vector space is finite for every $c>0$. Scaling removes $c$. Four matrices and the exclusion of $q=2$ matter here.

For each unitary one can choose an angular branch cut separated from its finite spectrum. Compactness gives finitely many charts, with spectra inside arcs of lengths bounded strictly below $2\pi$ on the supports of a smooth partition of unity. Write $V_i=e^{iH_i}$ in each chart. For Hermitian $H$ in such a chart and any matrix $A$,

```math
 \|[e^{iH},A]\|_F\ge c_0\|[H,A]\|_F .
```

Diagonalize $H$ and compare each chord with the corresponding angular difference. A positive ratio bound holds up to the chosen arc length. Apply this inequality twice to get $`\|[V_i,V_j]\|_F\ge c_0^2\|[H_i,H_j]\|_F`$. Volume densities in these coordinates are smooth and bounded on the supports.

Now put $H_i=\phi_i I+\beta^{-1/4}Y_i$ with $`\mathrm{tr}\,Y_i=0`$ and $Y_5=0$. The scalar coordinates have bounded ranges. The Jacobian from scaling four traceless matrices is $\beta^{-(q^2-1)}$. After removing that factor the integrands, extended by zero outside their charts, are bounded by a constant times the integrable density just cited. For every fixed $Y$ the limiting exponent is

```math
 \beta S\ \to\ P(Y)=\frac12\sum_{i<j<k}
 \|[Y_i-Y_j,Y_k-Y_j]\|_F^2 .
```

This follows by expanding each of the two relative factors to first order before taking their commutator. The scalar phases drop out. The limiting weight and volume density are evaluated on scalar matrices. Summing the charts and applying dominated convergence proves the partition asymptotic. Its coefficient is positive since the scalar locus is covered, the weight is positive there, and a bounded neighborhood of $Y=0$ contributes positively.

Inserting any bounded continuous observable into the same calculation proves concentration on the scalar locus. In particular the typical angular deviations in local logarithm coordinates are of order $\beta^{-1/4}$ at fixed size. The rescaled traceless variables have limiting density proportional to $e^{-P(Y)}$.

For $t\ge0$ the Laplace transform of $\beta S$ is $Z((1+t)\beta)/Z(\beta)\to(1+t)^{-(q^2-1)}$. This is the stated Gamma law. The same ratio at $`-1<t<0`$ controls exponential moments, hence also the mean. This is an equilibrium theorem under the displayed measure. It does not certify mixing of the simulation.

## 4. Where the pair calculation remains correct

Keep all five links for this local calculation. At a regular commuting configuration write $U_i=A D_i B^\dagger$ with diagonal $D_i$ and $D_5=I$. The joint record phases are distinct. The common stabilizer is a torus, with an additional finite labeling convention. In left-trivialized tangent coordinates each unordered record pair has a complex five-vector $u$. Write $z_i$ for the phase difference of that pair on link $i$.

The two basis variations span $u_i=a-z_i b$. Their complex Gram determinant is $K=25-|\sum z_i|^2$, hence the real volume Jacobian is $K$. The diagonal phase and basis coordinates contribute phase-independent constants. This can be computed in local sections of the simultaneous diagonal stabilizer, with the same orbit volume convention in both comparisons.

Differentiating a six-step loop gives the three-row minor from [the gauge calculation](tail-review/TailReview.md#1-the-gauge-term-is-exact), up to a phase. Thus the leading ring cost per pair is $`K\|u_\perp\|^2`$ on the three complex directions orthogonal to that span. There are no other normal directions. The total codimension is $6\binom q2$ since the regular flat locus has dimension $2q^2-q+4q$. Triples involving door 5 imply commutation after fixing that door, so this parametrizes the local zero set.

Integrating the transverse Gaussian contributes a constant times $\beta^{-3}K^{-3}$ per pair. Including the basis Jacobian leaves $\beta^{-3}K^{-2}$. The stack on the flat configuration splits into ordered difference sectors, including constant diagonal sectors. For each unordered pair its weight is the product of the two determinants at opposite phases. Consequently the leading local density per unordered pair, apart from constants and the common power of $\beta$, is exactly

```math
 K^{-2}\,|\det W_L(\theta)|\,|\det W_L(-\theta)|
   =\exp\left[-\frac{V_L(\theta)+V_L(-\theta)}{2}\right].
```

The local asymptotic holds on compact regular patches with a positive separation floor at fixed $q,L$. To see this, use smooth normal coordinates and rescale by $\beta^{-1/2}$. The positive minimum normal curvature on the patch gives a Gaussian majorant on a sufficiently small tube. Taylor expansion and dominated convergence give the displayed density. The [numerical check](microscopic.py) tests 40 transverse quadratic forms and orbit Jacobians, as well as the direct determinant and quartic expansion. It does not sample the full measure.

This gives a microscopic interpretation to the [two finite configurations](Finite.md). Fix their size first. The lower-cost configuration has larger leading local weight per unit phase volume by the exponential of half the ordered cost difference summed over pairs. Small equal-volume phase patches retain the strict ordering by continuity, and sufficiently large finite $\beta$ retains it by the local asymptotic. Both patches have vanishing global probability as $\beta$ tends to infinity. Their common power is $\beta^{-3q(q-1)/2}$, which decays faster than the total mass by the exponent $(q-1)(q-2)/2$.

## 5. Even some growing stacks fail

There is a useful uniform extension at fixed $q\ge3$. Keep the reference $r=5,b=1/2$ and permit $L=L(\beta)$. At scalar relative doors the adjoint actions are the identity, $C=0$, and the common reference weight is

$$
 w_0=(21/4)^{4Lq^2}.
$$

Indeed $B$ has eigenvalues $1/2$ and $21/2$ each $2q^2$ times, and both hands are triangular. At arbitrary links $`\|W_L\|\le 10.5+1+5=16.5`$. The change in $W_L$ from the scalar value in the log charts is bounded by $`C_q\beta^{-1/4}\|Y\|`$ uniformly in $L$, since the link-dependent blocks are simply repeated along the stack. For matrices of size $n=8Lq^2$, multilinearity by columns and Hadamard's inequality bound the absolute determinant change by $`n(16.5)^{n-1}\|\Delta W_L\|`$. Thus

```math
 |w/w_0-1|\le C'_q L\,\exp(A_q L)\,\beta^{-1/4}\|Y\|,
 \qquad A_q=4q^2\log\!\left(\frac{16.5^2}{21/4}\right).
```

The dominating bosonic density in section 3 has a finite second moment by [Austing and Wheater, equation 2.38](https://arxiv.org/pdf/hep-th/0103159#page=10) since the critical degree at four matrices is $4(q-2)>2$. Its first absolute moment is therefore finite. Integrating the last inequality in the same charts and dividing by the pure-ring partition function shows convergence in total variation to the pure-ring probability law whenever

```math
 L\,e^{A_qL}\beta^{-1/4}\longrightarrow0 .
```

In particular this holds for **every** $L=o(\log\beta)$ at fixed $q$. The same concentration and Gamma distribution limit follow. This is a conservative sufficient condition. It does not give the critical multiplier of $\log\beta$, or guarantee protection if more layers are added. The constant deteriorates rapidly with $q$. The partition function in this moving-height regime must include the changing factor $w_0$.

## 6. Direction for the project

Increasing the ring penalty indefinitely at fixed resources cannot protect these records. The mechanism is explicit. Near scalar configurations the loop error begins at fourth order in displacements, leaving more volume for fluctuations. The finite stack gives those configurations a positive weight. Even a very small positive weight can matter in this limit.

A surviving proposal needs a justified finite operating range, a growing number of records or layers with a controlled order of limits, a changed weight, or another physical readout. A growing sequence is a new mathematical question. The constants used in the domination argument can deteriorate with size. The present proof gives no practical critical value of $\beta$, no observation of a transition in the reference chains, and no conclusion about the universe itself.

Related context includes [convergence of bosonic matrix integrals](https://arxiv.org/abs/hep-th/0101071), [weak-coupling calculations with adjoint matter](https://arxiv.org/abs/1305.1279) and [limitations of the commuting approximation](https://arxiv.org/pdf/1006.0717#page=11). The new application here is to the specific local stack calculation. No priority claim is intended.

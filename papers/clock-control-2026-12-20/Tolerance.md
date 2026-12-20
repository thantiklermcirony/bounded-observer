# Can a noisy measurement exclude a local preparation?

[Illustrated guide](What-the-Sensor-Keeps.pdf) · [Exact range proof](Range.md) · [Probe conventions](LocalTensor.md) · [Wave vacuum](Quiet.md) · [Exact checks](Tolerance.py) · [Results](Tolerance.txt)

A detector will usually give an upper limit on a quiet fluctuation, even when a model predicts zero. Can such limits suffice? **Yes, conditionally.** A single spatial pulse pattern and upper bounds on idle fluctuations can exclude a short preparation. The argument requires no limit on how far one tick propagates. It concerns the preparation branch of Range. It makes no assumption about how the allowed states are encoded.

## 1. A worked test

Take a periodic cube of side 24. Use cell addresses and the six calibrated Hermitian probes of LocalTensor. Test the 11 diagonal component with wave number $\kappa=\pi/12$ along axis 2. Use cosine and sine patterns separately, with the same pattern for the kick and readout. Divide each coefficient by the square root of the total cell count. Add the two first-tick slopes, each taken at zero kick. Call the sum $\chi$.

On undriven copies, measure the 11 probe summed over a plane of fixed second coordinate, divided by the square root of the plane size. Subtract each plane's mean and average its variance over planes. Suppose the square root of this average is at most **0.70**. Also measure the elementary gradient probes and the trace. The gradient probes are the responses to unit vector fields at a single address through the map $G$ of LocalTensor. Here their **idle variances** are required. The trace is the sum of the three diagonal probes at a single cell.

**[P]** Assume a stationary state and the calibrated unitary kick and readout rule of Quiet. Suppose the state can be prepared from independent cells by a circuit of radius $h$, allowing a local purification. The physical probes have radius $r$. If $r+h\le2$, either row of the table suffices to imply the indicated bound.

| Additional idle data | Each gradient RMS at most | Trace RMS at most | Required upper bound on $|\chi|$ |
| --- | ---: | ---: | ---: |
| Local readings | 0.0004 | 0.001 | 0.000452524 |
| Sums over the slices in section 4 | 0.001 | 0.005 | 0.000465370 |

RMS means the square root of a spatially averaged **connected** variance. Local readings are taken one site at a time. Slices are normalized sums of the same controls and require separate measurements. The two rows are alternatives. Every bound must hold simultaneously, with uncertainty in gains, preparation, slope estimation and variance estimation included.

Thus a lower confidence bound of **0.00050** on the magnitude of the slope sum would exclude every such preparation. For radius-one probes, for example, this excludes a preparation from independent cells with at most one layer of nearest-neighbour gates. It leaves the physical tick unrestricted. A smaller observed slope alone would give no verdict.

The model vacuum in [Quiet](Quiet.md) has zero gradient and trace variances. For $m=2-2\cos\kappa$ it predicts
$$
 \chi=m^2/8=0.000580524657\ldots .
$$
Its normalized axial 11 variance is $m^2/(16\sin\theta)$ with $\cos\theta=1-m/8$, or equivalently $m^{3/2}/(8\sqrt{1-m/16})$, with value zero at the uniform mode. This follows from the oscillator variance and the calibrated first reply. Averaging this expression over the 24 wave numbers gives the variance of the specified plane sum by Fourier orthogonality. Its square root is between 0.68938 and 0.68940. These are calculated values. No laboratory precision or measured data are claimed.

## 2. What the idle readings constrain

Let $N=L^3$ for a general periodic cube of side $L$. For a translated family $X(x)$, write $S$ for a subset of coordinate indices to **keep**. Define
$$
 \sigma_S(X)^2=\frac1N\sum_{x_S}\mathrm{Var}\left(\sum_{x_{\bar S}} X(x)\right).
$$
For $`S=\{1,2,3\}`$ this is the average local variance. Keeping just one coordinate gives the mean variance of normalized plane sums. Keeping two gives lines. The family can have different means and fluctuations at different cells. For $B=B_{11}$ the plane RMS used above is $`b=\sigma_{\{2\}}(B)`$.

For $B_c,B_s$ the normalized cosine and sine probes, stationarity and the expected commutator bound give

```math
 |\chi|\le2\left(\mathrm{Var}\, B_c+\mathrm{Var}\, B_s\right).
```

Indeed a kick $\exp(i\lambda X)$ has slope $i\langle[X(1),X]\rangle$. Its magnitude is at most twice the product of the input and output standard deviations, which are equal in the stationary state. The proof only needs equal variances for the two patterns at the two times. Using the full stationary assumption is convenient.

**Local amplitudes.** Choose a tested upper bound $u\ge r+h$ and require $L\ge2u+2$. Pull each centred probe back through the preparation circuit, acting trivially on any additional systems, and apply it to the initial product vector. Expand in a product basis that begins at this vector. A coefficient labelled by a nonempty excitation string $\alpha$ can be nonzero only if all its excited cells lie inside the radius $u$ cube about the probe centre. The empty coefficient vanishes by centring.

Choose one excited site per string as anchor. In these relative coordinates each probe profile lives in the cell cube $Y^3$, where $`Y=\{-u,\ldots,u\}`$. In a mixed slot $ij$ add $(e_i+e_j)/2$ to the address of the cell. For an elementary gradient $G_j$, the coordinates in the $j$ direction lie in $H=I-1/2$ and the other coordinates in $`I=\{-u,\ldots,u+1\}`$. This follows from the half steps in section 3. The size assumption makes each of these arrays unambiguous on the torus.

**A weighting rule.** Write $a_\alpha^X(x)$ for a centred amplitude of the observable family $X$ relative to this anchor. Let weights $w$ depend only on coordinates in $S$. For weights covering the support of the amplitudes,

```math
 \left(\frac1N\sum_\alpha \left|\sum_x w(x_S)a_\alpha^X(x)\right|^2\right)^{1/2}
 \le \|w\|_2\,\sigma_S(X) .
```

Here $`\|w\|_2`$ is the ordinary square root of the sum of squared magnitudes on the **kept** coordinates of the finite table. First sum over all other coordinates. Then use Cauchy–Schwarz over kept coordinates. Summing the resulting squares over $\alpha$ and the kept positions gives the stated variance by completeness of the product basis. The anchor shift permutes the positions separately for each string. It therefore leaves that sum of squares unchanged. Weights can be complex.

For $X=B$ and weights $\exp(\pm i\kappa y)$ with $y$ the second coordinate, the anchor contributes only a phase at a sampled wave number. The mean of the two squared left sides is exactly $`\mathrm{Var}\, B_c+\mathrm{Var}\, B_s`$, by expanding the cosine and sine parts. It suffices to bound each left side by a common number $E$. Then $|\chi|\le2E^2$.

## 3. Fitting the pattern within a finite radius

Approximate the sinusoid on $Y$ by a quadratic $P(y)=A+i B_1 y+C y^2$ with real coefficients. It has a special property in three dimensions. The diagonal control with this polynomial in slot 11 and zero in all other slots is exactly a gradient plus a scalar trace on the cube. This is why small gradient and trace variances restrict a pulse response.

Here are explicit fields. Use coordinates $(x,y,z)$ in full cell units. Put $\mu$ equal to the mean square on $Y$, $d$ equal to the mean square on $I$, and $t=-\mu/2$. Define
$$
 T=C\big[(x^2+y^2-z^2)/2+t\big],
$$
$$
 \xi_1=x\big[A/2+i B_1 y/2+C((y^2+z^2)/4-x^2/12+1/48-t/2)\big],
$$
$$
 \xi_2=-i B_1(x^2-d)/4+C y\big[(-x^2+z^2)/4-y^2/12+1/48-t/2\big],
$$
$$
 \xi_3=C z\big[(-x^2-y^2)/4+z^2/12-1/48-t/2\big].
$$
The scalar field $T$ weights the trace probe $B_{\rm tr}$. Evaluate it on $Y^3$ and each $\xi_j$ on the gradient table described above. Let $D_j f(q)=f(q+e_j/2)-f(q-e_j/2)$. Direct substitution gives
$$
 D_i\xi_j+D_j\xi_i+\delta_{ij}T=\delta_{i1}\delta_{j1}P(y)
$$
at every relevant slot position. For example, $D_1 x^3=3x^2+1/4$, which explains the linear corrections with denominator 48. The off-diagonal terms cancel. The field only needs to work on this finite support. It is used in a proof about each amplitude and need not be applied throughout the physical box.

Let $R(y)=\exp(i\kappa y)-P(y)$, and use complex conjugates for the opposite wave number. Apply the weighting rule to the remainder, to each elementary gradient with weights $\xi_j$ and to the trace with weights $T$. The identity works on centred amplitudes by linearity. The triangle inequality gives a common upper bound

```math
 E=\|R\|_2 b+\sum_{j=1}^3\|\xi_j\|_2\,\sigma_{\{1,2,3\}}(G_j)
          +\|T\|_2\,\sigma_{\{1,2,3\}}(B_{\rm tr}).
```

The remainder norm uses $Y$ alone. The other norms in this formula use the full three-dimensional tables.

For the period 24 example choose $u=2$, $A=1$, $B_1=0.252$, $C=-1/30$. These simple rational coefficients approximate a least squares fit on the five sites. The checker bounds the three costs by

```math
 \|R\|_2<0.01127,\qquad \sum_j\|\xi_j\|_2<16.53,\qquad \|T\|_2<0.541 .
```

The resulting response bound for the first row is $2(0.01127\cdot0.70+16.53\cdot0.0004+0.541\cdot0.001)^2=0.000452523528$.

**An example without the plane reading.** For $u=1$ and any even $L\ge4$, take $\kappa=\pi$. The polynomial $1-2y^2$ is exact on all three sites. Now $`\sum_j\|\xi_j\|_2<35.1`$ and $`\|T\|_2<4.25`$. If every local gradient and trace RMS is at most $0.02$, then $|\chi|<1.238738$. The model predicts two. This version uses no upper bound on ordinary probe noise and needs only the cosine pattern.

## 4. A version using sums over lines and planes

Measure $`\sigma_{\{j\}}(G_j)`$ and $`\sigma_{\{j,k\}}(G_j)`$ for each $j$ and each $k\ne j$. Also measure $`\sigma_{\{j\}}(B_{\rm tr})`$ for each $j$. These are the slice RMS values in the second row of section 1.

To see the improved coefficients, let $M_S$ denote averaging a table over the coordinates outside $S$. Each monomial of $\xi_j$ involves coordinate $j$ and at most one other coordinate, or depends solely on one other coordinate, or is constant. Hence

```math
 \xi_j=M_{\{j\}}\xi_j+
 \sum_{k\ne j}\left(M_{\{j,k\}}\xi_j-M_{\{j\}}\xi_j\right).
```

Each difference on the right is interpreted on the pair of coordinates. Likewise $`T=\sum_j M_{\{j\}}T`$ because $T$ is additive in single coordinates and has zero mean. Apply the weighting rule separately to each table and add the results. The sum of gradient costs falls below $6.425$ and the sum of trace costs below $0.188$. These coefficients refer to different measurements from the local calculation. Small local variances alone do not justify the same bounds on normalized sums.

The second row gives $2(0.01127\cdot0.70+6.425\cdot0.001+0.188\cdot0.005)^2=0.000465369032$. [The checker](Tolerance.py) verifies the two polynomial identities on every staggered site, the decompositions, the costs, the vacuum numbers and both error comparisons with rational arithmetic and outward square-root brackets. The general preparation argument is a written proof. A violation excludes the specified short preparation conditional on the measurement assumptions. It does not identify the microscopic system.


## 5. Can shared randomness evade the test?

A mixture of locally prepared states can share a classical variable across the entire system. The components need not be stationary. There is a test for this larger class using a later reply and one more idle statistic.

Suppose $\rho=\sum_\lambda p_\lambda \rho_\lambda$ is stationary. Each component admits a purification with the same upper bound on $r+h$. The circuits, inputs and local auxiliary systems may depend on the shared variable. Measure

```math
 V=\mathrm{Var}_\rho B_c+\mathrm{Var}_\rho B_s .
```

Use $E$ from either table calculation, with all RMS values taken in the **full** state. For any tick $n$, using the same two patterns for kicks and readout,
$$
 |\chi(n)|\le 2 E\sqrt V.
$$

**Proof.** Let $V_\lambda$ be the two-pattern variance on the input component and let $W_\lambda$ be the corresponding variance of the evolved readout operators in that component. The local argument through section 4 bounds $\sqrt{V_\lambda}$ by the same linear combination of component RMS values. That step concerns only input amplitudes. Take the weighted root mean square over $\lambda$ and use the triangle inequality. Each component RMS has weighted mean square at most the full state's corresponding mean square by the law of total variance, applied also to the normalized slices. Thus $\sum p_\lambda V_\lambda\le E^2$. The same variance law and stationarity of the full state give $\sum p_\lambda W_\lambda\le V$. Bound the expected commutator within each component, then apply Cauchy–Schwarz across components and quadratures. This proves the estimate.

At period 24, either budget in section 1 implies $2E^2<0.00047$. A simultaneous measurement of $V\le0.0025$ therefore forces $|\chi(n)|<0.00154$ at **every tick**. The model vacuum has $V=0.002228537\ldots$ and predicts $\chi(12)=0.0044570489\ldots$. The latter follows from $\chi(0)=0$, the first response above and
$$
 \chi(n+1)=2(1-m/8)\chi(n)-\chi(n-1).
$$
A measured lower bound of 0.003 at tick twelve would suffice for exclusion with these idle budgets. This would also exclude fully separable states over cells for probes of radius at most two. It would not locate an entangled pair or identify the physical mechanism. [The exact calculation](Tolerance.py) brackets the variance and the twelfth reply by rational intervals.

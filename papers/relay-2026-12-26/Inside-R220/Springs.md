# The energy of seeing one more spring

**Daniel John Murray · The Bounded Observer · R220 · Analytical draft for review**

[Guide](README.md)

A moving recorder can acquire information even when no deliberate pulse is launched. Connecting one more oscillator changes the variance of its momentum. Spending energy on the recorder's initial fluctuations as well as on its displacement changes the power of time in the best possible energy cost.

We quantize the finite reciprocal spring chain, keeping both position and momentum. We read only the **recorder oscillator at the deadline**. The continuous storage string of R219 is omitted. Its displacement norm, the position of a single oscillator and a quantum measurement on that oscillator are different records. We make no assertion that the string's classical error allowance equals a quantum vacuum fluctuation.

## 1 · A precise comparison

In units with $\hbar=1$ and unit masses let

$$
 H_s=\tfrac12(P^TP+Q^TA_sQ),\qquad [Q_i,P_j]=i\delta_{ij},\qquad 0\le s\le1 .
$$

Sites are $0,\ldots,n$ with $n\ge1$. Site zero is the recorder. The real symmetric tridiagonal $A_s$ has fixed diagonal $\omega_j^2$ and successive off-diagonal entries $-k_1,\ldots,-k_{n-1},-s k_n$. All $k_j$ are nonzero. Assume $A_1>0$. Cutting the last coupling gives $A_0>0$ by principal compression, hence the entire interpolation is positive. We hold the diagonal fixed, as in a change of a bilinear coupling with compensation of any local stiffness shift. Simply removing an ordinary spring can also change the two diagonal terms and reveal the change sooner.

The hypotheses $s=1$ and $s=0$ have equal prior probability. Each trial uses the same initial state in both cases. The hidden oscillators $1,\ldots,n$ are independently prepared in fixed centred Gaussian states with finite covariance, uncorrelated with the recorder or any retained reference. The experiment consists of this preparation, free evolution for $t$, and a final measurement on the recorder and any retained reference. There is no access to the other oscillators, no control during the wait and no record of the switching work. A reference may be arbitrarily entangled with the recorder initially. Define the charged launch energy by

$$
 E=\tfrac12\langle P_0^2+\omega_0^2 Q_0^2\rangle .
$$

The mean energy of the full system adds a fixed hidden contribution to $E$ because all initial link expectations vanish. Energies of control, preparation hardware, timing, the reference and the final measurement are outside this budget. In particular the product preparation can entail a quench. It must be distinguished from preparing the equilibrium state of the interacting system.

**Theorem.** For any fixed target success strictly between one half and one, the infimum launch energy required in one trial satisfies

$$
 \boxed{\qquad E_{\rm req}(t)=\Theta(t^{-(8n-6)})\quad(t\downarrow0).\qquad} \tag{1}
$$

The two-sided order is for fixed chain parameters and hidden states. The lower bound permits **arbitrary recorder states and a retained reference**, charging only the mean launch energy. A squeezed Gaussian launch and one quadrature measurement suffice for the upper bound. No assertion of the best constant is made. At $n=3$ the exponent is 18. The readout and optimization are different from the classical displacement-memory experiment in R219.

There is also a result at fixed input. For a fixed Gaussian launch without an entangled reference the best advantage over guessing has order $t^{4n-2}$. Section 3 gives an exact leading coefficient for an independently prepared pure recorder. Section 7 shows why changing the preparation can yield information already at $t=0$.

## 2 · The shortest return and the first quantum fluctuation

The Heisenberg equations follow from the displayed commutators. Their solution is

$$
 Q(t)=C_s Q+S_s P,\qquad P(t)=C_s P-A_s S_s Q,
 \qquad C_s=\cos(t\sqrt{A_s}),\quad S_s=\frac{\sin(t\sqrt{A_s})}{\sqrt{A_s}} .
$$

Write the output pair as $X_s(Q_0,P_0)^T+Z_s R_h$ in interlaced order, with $R_h=(Q_1,P_1,\ldots,Q_n,P_n)^T$. Denote the $`j`$th two-column block by $Z_{sj}$. Let $K=\prod_{j=1}^n k_j^2$ and $\Delta$ denote full minus cut. Each matrix power entry is a sum over walks. The shortest walk from zero to $j$ using the last link goes to $n$ and back to $j$, of length $2n-j$. For $j=0$ this gives

```math
 \Delta X=
 K\begin{pmatrix}
 t^{4n}/(4n)! & t^{4n+1}/(4n+1)!\\
 t^{4n-1}/(4n-1)! & t^{4n}/(4n)!
 \end{pmatrix}
```

to leading order, with two additional powers in each remainder. The minus signs in the matrix powers cancel those from the time series. This explains why a pure initial momentum launch and a position readout reproduce the classical power $4n+1$ at the level of the mean.

Put $x_j=\mathrm{Var}(Q_j)>0$. For any fixed Gaussian recorder the covariance of the output is $X_s V_0 X_s^T+Z_s V_h Z_s^T$. The first difference is

```math
 \Delta V(t)=t^{4n-2} B_n
 \begin{pmatrix}0&0\\0&1\end{pmatrix}+O(t^{4n-1}),
```

$$
 B_n=K\left[\frac{x_n}{((2n-1)!)^2}
        +2\sum_{j=1}^{n-1}\frac{x_j}{(2j-1)!(4n-2j-1)!}\right]>0 . \tag{2}
$$

Indeed in $P_0(t)$ the direct coefficient of $Q_j$ starts with $(\prod_{i=1}^j k_i)t^{2j-1}/(2j-1)!$. For $`j<n`$ its change starts with $(\prod_{i=1}^j k_i)(\prod_{i=j+1}^n k_i^2)t^{4n-2j-1}/(4n-2j-1)!$. The product of these two contributions enters twice. For $j=n$ the cut contribution is zero, so one squares the direct term. Momentum inputs and position outputs cost further powers. Independence excludes initial covariance terms between sites. The mean shift for a fixed launch is only $O(t^{4n-1})$.

When all $x_j=x$ the odd binomial sum gives $`B_n=Kx\,2^{4n-3}/(4n-2)!`$. The leading effect in (2) includes the changed transmission of fluctuations from common sites. Counting only the newly connected oscillator would miss those terms.

## 3 · What one local measurement can resolve

For two states $\rho_1,\rho_0$ write $`D=\|\rho_1-\rho_0\|_1/2`$. The optimal equal-prior success is $(1+D)/2$, since the largest probability difference over effects between zero and the identity is attained by the positive spectral subspace of the traceless difference.

For a fixed Gaussian launch with initial state $\rho$, the output state difference in trace norm is

$$
 \Delta\rho(t)= B_n t^{4n-2}\mathcal L(\rho)+o(t^{4n-2}),
 \qquad \mathcal L(\rho)=-\tfrac12[Q_0,[Q_0,\rho]] . \tag{3}
$$

Here is a justification including the pure-state boundary. The symmetric characteristic function $`\mathrm{tr}\,\rho\,e^{i(aQ_0+bP_0)}`$ of a Gaussian is $\exp(i m^T y-y^TVy/2)$ for $y=(a,b)^T$. Linear evolution preserves this expression by substitution. The mean and covariance differences above give the leading change by multiplying the original characteristic function by $-b^2 B_n t^{4n-2}/2$. This is the characteristic function of (3) by the commutator. Convergence of the scaled remainder to zero holds with all polynomially weighted derivatives because the real covariance matrices stay uniformly positive definite near zero time. Fourier inversion and a linear change of arguments carry this convergence to the position-space kernels. For a kernel operator $L$, the trace norm is at most the product of the Hilbert-Schmidt norms of $(1+N)^{-1}$ and $(1+N)L$, with $N=(Q_0^2+P_0^2-1)/2$. The first norm is finite by $\sum_{j\ge0}(1+j)^{-2}<\infty$ and the second tends to zero for the scaled remainder by kernel convergence. This proves trace-norm control without dividing by small eigenvalues of the reduced state.

For a pure Gaussian $|\psi\rangle$ put $q=Q_0-\langle Q_0\rangle$, $x_0=\langle q^2\rangle$. The normalized vectors along $\psi,q\psi,(q^2-x_0)\psi$ are orthogonal by the Gaussian moments. In that basis the only nonzero block of $\mathcal L$ is

```math
 x_0\begin{pmatrix}
 -1&0&-1/\sqrt2\\
 0&1&0\\
 -1/\sqrt2&0&0
 \end{pmatrix}.
```

The sum of positive eigenvalues is $x_0(1+\sqrt3)/2$. Consequently

```math
 P_{\rm best}=\tfrac12+
 \frac{1+\sqrt3}{4}x_0 B_n\,t^{4n-2}+o(t^{4n-2}). \tag{4}
```

A projection on the initial state versus its orthogonal complement already gives advantage $x_0 B_n t^{4n-2}/2$ to leading order. For an initial local ground state this only asks whether the local oscillator is still in its ground state. Common excitations can be much more frequent than their difference. The single-shot advantage is small even if the initial coherent signal vanishes.

For fixed mixed Gaussian inputs the nonzero characteristic function change in (3) also guarantees the same order of advantage. These statements for fixed launches are distinct from optimizing the launch as time decreases.

## 4 · A bound against all finite-energy probes

This section rules out an improvement in the exponent of (1) by non-Gaussian tails, entanglement with a retained reference or a more complicated final measurement. We keep the hidden state fixed.

**One link.** The full and cut Hamiltonians differ by $-k_1Q_0Q_1$. Purify all initial states. The difference of the full evolved vectors has norm bounded by the integral of the norm of this perturbation on the cut evolution. This follows by differentiating the product of the backward full and forward cut evolutions. In the cut evolution the two sites are independent and their position second moments are bounded by constants times $E$ and one respectively, using the separate oscillator energies. Thus $D\le C t\sqrt E$, since restriction to a subsystem cannot increase the largest difference of outcome probabilities and the distance of pure states is at most their vector separation. This gives the required $t^{-2}$ energy bound.

**At least two links.** Bounding the difference of the two global state vectors by the perturbation on the last site is now too loose. Instead we exhibit an infinitesimal quadratic transformation which produces the exact change of the **recorder's observables** and contains no recorder-only quadratic term. This is a comparison tool for the proof. It is never applied to the apparatus.

Use $`J_0=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)`$ and $J_h$ the direct sum of $n$ such matrices. Suppress the subscript $s$ and use a dot for $\partial_s$ at fixed $t$. The recorder rows $U=(X,Z)$ satisfy

$$
 XJ_0 X^T+ZJ_h Z^T=J_0 .
$$

Define the row scaling

```math
 R=\begin{pmatrix} t^{-3}&-t^{-2}/2\\0&t^{-1}\end{pmatrix}.
```

From the shortest walks in §2, uniformly for $0\le s\le1$,

```math
 \|R\dot X\|=O(t^{4n-3}),\qquad
 \|R\dot Z\|=O(t^{2n-3}),\qquad
 \|RX\|=O(t^{-3}) .
```

In fact the differentiated block for hidden site $j$ after scaling costs at most $O(t^{4n-2j-3})$. A differentiated matrix power must visit the last link. These bounds follow termwise from the absolutely convergent series, with bounded remainders on the compact parameter interval. Most importantly,

```math
 RZ_1\longrightarrow
 \begin{pmatrix}0&-k_1/12\\k_1&0\end{pmatrix}.
```

The first row cancels the leading position term of the first hidden oscillator and retains its momentum term $k_1(1/6-1/4)$. All other scaled blocks stay bounded. The first link is present throughout the interpolation since $n\ge2$.

Set $C=RZJ_h$. The limit just computed gives a uniformly bounded right inverse $F=C^T(CC^T)^{-1}$ at all sufficiently small positive times. Define

$$
 L=F R\dot X,\quad N_1=R\dot Z-RXJ_0L^T,\qquad
 H=FN_1+N_1^TF^T-F(N_1 C^T)F^T .
$$

We have $\dot X=ZJ_h L$. The product $N_1 C^T=-R(\dot ZJ_h Z^T+XJ_0\dot X^T)R^T$ is symmetric by differentiating the recorder commutation identity. Thus $H$ is symmetric and $CH=N_1$ by $CF=I$. This gives the desired generator

```math
 \dot U=UJG,\qquad
 J=J_0\oplus J_h,\qquad
 G=\begin{pmatrix}0&L^T\\L&H\end{pmatrix}.
```

The bounds are

```math
 \|L\|=O(t^{4n-3}),\qquad
 \|H\|=O(t^{2n-3}+t^{4n-6})=O(t^{2n-3}).
```

To see why this implies a state discrimination bound, write $\mathcal R$ for all initial quadratures and $\mathcal G=\mathcal R^TG\mathcal R/2$ with symmetric ordering. Any recorder observable $O$ pulled back to the initial variables is denoted $O_s$. Its derivative for the above change of rows satisfies $\dot O_s=i[\mathcal G,O_s]$ in matrix elements. Indeed $i[\mathcal G,\mathcal R]=JG\mathcal R$ by the canonical commutators, giving the formula first for the linear rows and then for their Weyl exponentials by differentiating the exponent. Equivalently the Weyl multiplication rule for two real coefficient vectors $a,b$ multiplies $e^{i(a+b)^T\mathcal R}$ by $e^{-ia^TJb/2}$, from which one obtains the same identity by differentiating in the two vectors. A reference operator commutes with $\mathcal G$.

For clarity one can begin on finite oscillator-state superpositions, test finite matrices in oscillator and reference bases, and pass to the limit. A rank-one recorder test between oscillator basis states has a rapidly decreasing smooth kernel. Fourier inversion in its midpoint coordinate represents it as an integral of Weyl tests with rapidly decreasing coefficients, using $(e^{i(aQ+bP)}f)(x)=e^{ia(x+b/2)}f(x+b)$. Thus the matrix-element differentiation is justified by polynomial bounds on the derivatives under the integral. Bounded effects can be approximated in expectation by their finite matrix compressions without increasing the norm. Initial finite-energy vectors may be truncated in the local oscillator energy basis and purified with a reference, converging in norm with convergence of the charged second moments. Fixed Gaussian hidden states have finite fourth moments and admit the same approximation with bounded fourth moments. These observations also justify the one-link vector estimate.

For an input purification $\Psi$ and any output effect of norm at most one,

```math
 |\partial_s\langle O_s\rangle|\le2\|\mathcal G\Psi\|
 \le C_1\big(\|L\|\sqrt E+\|H\|\big).
```

The zero in the upper left block is essential. Each mixed term uses only one recorder quadrature, with the hidden factor independent. The hidden quadratic terms use only the fixed fourth moments. No fourth-moment condition is imposed on the recorder or its reference. Integrating in $s$ and taking the supremum over effects proves

$$
 \boxed{D\le C_2\big(t^{4n-3}\sqrt E+t^{2n-3}\big),\qquad n\ge2.} \tag{5}
$$

For a fixed target advantage the second term eventually falls below half that target. This proves the necessary energy order in (1). The inequality is designed for fixed target success. It does not give the sharp decay rate for every fixed non-Gaussian energy budget.

## 5 · A probe that reaches the bound

**One link.** Read $P_0(t)$. Squeeze the initial quadrature along the unit vector proportional to the second row of $X_0$ to standard deviation $\varepsilon t$, using a centred pure Gaussian with conjugate standard deviation $1/(2\varepsilon t)$. The energy is $O_\varepsilon(t^{-2})$. In the cut world $P_0(t)/t$ tends in distribution to a centred normal of variance $\varepsilon^2$. In the connected world the recorder row changes by $O(t^3)$, whose effect on this rescaled readout vanishes even with the anti-squeezing. The extra term is $k_1Q_1$ in the limit, giving variance $\varepsilon^2+k_1^2 x_1$. Taking the event $|P_0(t)/t|>\sqrt\varepsilon$ as evidence for connection gives success tending to one as $\varepsilon$ decreases after the small-time limit. Choose a fixed positive $\varepsilon$ for the desired success. The experiment detects extra fluctuations.

**Two or more links.** Here the first hidden oscillator is present in both chains. Read the row $r=(1,-t/2)$ on the final recorder. Its common hidden uncertainty is smaller than for a position or momentum test alone. The first hidden block is

$$
 r Z_{s1}=\left(O(t^4),-k_1t^3/12+O(t^5)\right),
$$

and every remaining hidden block is $O(t^4)$. Choose a pure Gaussian with standard deviation $t^4/\sqrt2$ along the initial unit quadrature proportional to $r X_0$, and conjugate standard deviation $1/(\sqrt2 t^4)$. Give it mean $(\xi t^{-(4n-3)},0)^T$. The angle and displacement depend only on the two proposed hypotheses and the trial duration. This is the same input whichever chain is present.

Since $r\Delta X=O(t^{4n})$, even the larger conjugate uncertainty contributes only $O(t^{4n-4})=O(t^4)$ in the connected world. In either world the output standard deviation divided by $t^3$ tends to $|k_1|\sqrt{y_1}/12$, where $y_1=\mathrm{Var}(P_1)$. The difference of the two means divided by $t^3$ tends to $K\xi(1-2n)/(4n)!$. The predicted midpoint threshold, with orientation chosen for the sign, therefore has success tending to

```math
 \Phi\!\left(\frac{6(2n-1)K|\xi|}{(4n)!\,|k_1|\sqrt{y_1}}\right),
```

where $\Phi$ is the standard normal distribution function. The energy is $\omega_0^2\xi^2t^{-(8n-6)}/2+O(t^{-8})$. Any fixed success below one can be reached asymptotically with a suitable finite $\xi$, proving sufficiency in (1).

**Sensitivity to control.** This construction requires calibrated quadrature orientation and a good reference for a small difference on a large common displacement. For the displayed squeezing an angular mismatch $\delta$ introduces noise of order $|\delta|t^{-4}$. To preserve the displayed leading coefficient a sufficient angular accuracy is $o(t^7)$. A bias in the common mean must be $o(t^3)$ in the readout units, a fractional requirement of order $o(t^{4n})$ relative to the launch displacement for this protocol. Fixed fractional detector error would defeat it. No autonomous phase or timing reference has been derived.

## 6 · The launch convention changes the experimental question

If we allow only displacements of one fixed Gaussian recorder state, the advantage from covariance changes goes to zero and both quadrature noise scales stay bounded below. A fixed success requires a mean separation bounded away from zero. Indeed one can first undo a common displacement. The trace distance from the centred covariance change tends to zero by §3 and the extra displacement has distance bounded by a constant times its size by the same kernel estimate when the size is small. The leading matrix in §2 bounds the available mean change, and a momentum measurement attains its order. The energy exponents for a fixed target are thus

| Allowed launch at site zero | Required energy order |
|---|---|
| Momentum displacement only, fixed covariance | $t^{-8n}$ |
| Either displacement, fixed covariance | $t^{-(8n-2)}$ |
| Any state under the mean energy constraint, reference allowed | $t^{-(8n-6)}$ |

All three rows use the same **final oscillator** and known two-hypothesis test. The extra power in R219 came from reading a displacement over the length of a growing string with a fixed deterministic norm tolerance. A quantum noise law on that string would require a separate state and mode analysis. Likewise replacing the spring Hamiltonian by number-conserving hopping changes the equations and need not preserve these exponents.

## 7 · The preparation can already contain the answer

Suppose instead each chain has relaxed to its own global ground state. Orthogonally diagonalizing $A_s$ gives independent oscillator frequencies $\sqrt{\lambda_j}$, so the initial position variance is $`(A_s^{-1/2})_{00}/2`$. Spectral integration gives

```math
 \langle Q_0^2\rangle_s=\frac1\pi\int_0^\infty
       [(A_s+r^2 I)^{-1}]_{00}\,dr.
```

The integrand is strictly larger in the connected world. Starting at the end of the chain, each backward elimination has form $a\mapsto1/(\omega_j^2+r^2-k_{j+1}^2 a)$ with positive denominator. Including the last coupling increases the penultimate inverse, and each earlier step is strictly increasing. Hence a measurement of $Q_0$ can distinguish the two preparations with positive advantage already at time zero. This information was written during preparation. It cannot be credited to a new trial of vanishing duration.

## 8 · A reproducible numerical target

Choose $n=3$, $A_{jj}=3$, all $k_j=1$ and independent hidden covariance $I_2/2$ in the stated units. These are oscillator reference states prepared independently of the coupling. For the fixed pure launch with covariance $I_2/2$ and zero mean, (2) gives $B_3=1/14175$ and (4) gives leading success advantage $(1+\sqrt3)t^{10}/113400$. For the squeezed protocol take $\xi=12!/(30\sqrt2)$, so its limiting success is $\Phi(1)$.

| $t$ | Fixed launch, $\Delta\mathrm{Var}(P_0)/t^{10}$ | Squeezed readout, midpoint success |
|---:|---:|---:|
| 0.1 | 0.000070120288378 | 0.73544925 |
| 0.01 | 0.000070542461765 | 0.83952281 |
| 0.001 | 0.000070546694458 | 0.84132639 |
| Limit | 0.000070546737213 | 0.84134475 |

To reproduce the table, use at least 70 decimal digits. Compute $`\exp(t\left(\begin{smallmatrix}0&I\\-A_s&0\end{smallmatrix}\right))`$ and retain the first position and first momentum rows. Group their columns by site to get $X_s,Z_s$. Let $v$ be the normalized column $(rX_0)^T$ and set $V=(t^8 vv^T+t^{-8}(J_0v)(J_0v)^T)/2$. For the last column use $\sigma_s^2=r(X_s V X_s^T+Z_s Z_s^T/2)r^T$ and $d=|r\Delta X(\xi t^{-9},0)^T|$. The midpoint success is $(\Phi(d/(2\sigma_0))+\Phi(d/(2\sigma_1)))/2$. For the variance column replace $V$ by $I_2/2$ and use the second diagonal entry of the full covariance. Ground-state preparation in §7 instead gives a position variance difference of about $0.00015518904447$ before launch.

The numbers were calculated from the finite Hamiltonian model. The required coherent displacements and squeezing rapidly become enormous. These checks give no evidence that an actual material remains harmonic or a measurement reference remains adequate at those scales.

# Can one choice of zero make every empty room cost the same?

**R330 · Finite theorem and wave example for review · [Calculation](offset.py) · [Results](offset.txt)**

An observer can compare the energy of two arrangements by letting them interfere. The observer learns their **total difference**. Even a perfect experiment cannot assign part of that difference to matter and the rest to geometry if the two assignments leave every Hamiltonian unchanged.

There is a stronger test. Change the two ends of a chain, separately and together. Use the first three readings to set the baseline and the price of each change. **The fourth reading can still disagree.** In the two models below it must disagree at every finite separation. A sum of purely local scalar corrections cannot make the reference energies equal on all four arrangements. The disagreement can be very small.

## 1. What the switch measures

Set $\hbar=1$. On a direct sum of rooms let the diagonal blocks of a fixed Hamiltonian be

$$
K_g=M_g+(\gamma_g+s_g)I .
$$

Here $M_g$ describes the matter spectrum in a declared convention, $s_g$ is an added scalar assigned to matter and $\gamma_g$ is the bare geometric cost. Hold all off-diagonal couplings fixed. Take one normalized reference vector $v_g$ in each room. A mixed reference may be represented by a purification with an idle auxiliary system, if coherent access to the purification is available. Write $e_g=\langle v_g,K_g v_g\rangle$.

On an available comparison $g,h$, prepare $(v_g+v_h)/\sqrt2$ and read

$$
Y=i(|v_h\rangle\langle v_g|-|v_g\rangle\langle v_h|).
$$

Then $d\langle Y\rangle/dt$ at zero is $e_g-e_h$. Indeed, compress $i[K,Y]$ to this pair and take its expectation in the launch. The off-diagonal matrix elements cancel. This requires phase-calibrated preparation, timing and readout. It is a slope identity, with no claim of reconstruction from a single sampled transition.

**Exact freedom.** The slopes determine the reference energies up to one additive constant per connected component of the comparison graph. Sum the differences along a path. Conversely a common shift on a component is invisible to all internal experiments if no preparation, evolution or readout compares it coherently with another component. On top of that freedom, the change

$$
s_g\longmapsto s_g+u_g,\qquad\gamma_g\longmapsto\gamma_g-u_g
$$

leaves the whole operator identical for arbitrary $u_g$. This survives any accuracy, observation time and choice of readout. To separate the terms one needs a further physical relation. For example, if a calibrated control really multiplies the **whole** matter block including its scalar by a known strength while leaving geometry and the reference vectors fixed, subtracting slopes at two strengths isolates the matter contrast. Changing only the excitation gaps need not implement that control.

This complements [R323 on the calibrated switch](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/relay-2026-12-28b/Inside-R323/Two.md) and [R324 on the transfer coefficient](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/relay-2026-12-28b/Inside-R324/Clock.md). R329's variance and occupied width within a room are unchanged by a scalar shift.

## 2. A common rule and its limits

**Candidate rule.** For every allowed deformation, a balanced comparison of the declared empty references has zero initial phase slope. This says that $e_g$ is constant on each connected component. It does not follow from reversibility.

For a spatial square one can choose a reference with zero turn. For a wave one can choose a thermal reference at a specified inverse period $\beta>0$. The first choice concerns the energy of a particular configuration. For the second, let $`Z=\mathrm{tr}\,e^{-\beta M}`$, $\rho=e^{-\beta M}/Z$ and $U=\mathrm{tr}(\rho M)$. Taking the expectation of $-\log\rho$ gives

$$
S=\log Z+\beta U.
$$

Adding $sI$ preserves $\rho$ and $S$, changes $U$ to $U+s$ and changes $\log Z$ to $\log Z-\beta s$. Thus matching **differences** of $\log Z$ to differences of $S$ requires equal shifted means. Matching their absolute values additionally chooses the common mean zero. Identifying an angular generator with a switch energy requires a shared time calibration and dynamics. A weight per square in a path sum alone supplies neither.

There is a direct obstruction if both proposals refer to **one and the same nonconstant cost**. If zero turn is a minimum and is assigned zero, the cost is positive semidefinite with some positive eigenvalue. A finite-temperature Gibbs state gives that eigenvalue positive probability, so its mean cannot vanish. Distinct charge and wave terms evade this objection, but a zero of their sum need not fix their individual zeros.

Suppose the proposed scalar is $\alpha N_g+\lambda L_g$ for two specified local counts. Once the remaining costs and reference states are independently fixed, the rule becomes linear equations

```math
 \alpha\,\Delta N+\lambda\,\Delta L=-\Delta(\gamma+\langle M\rangle)
```

on the comparison edges. A unique pair exists precisely when the two contrast columns have rank two and the right side belongs to their span. If the counts co-vary, even perfect agreement may leave a free combination. If the right side is unrestricted, any pair can be hidden in it. Separate calibration on isolated sectors becomes a prediction only when the same terms work after joining them.

**Changing the period is a further test.** In a finite room $`\partial_\beta U=-\mathrm{Var}_\rho(M)`$ by direct differentiation. One fixed shift can set a nonconstant spectrum's mean to zero at only one finite period. Requiring two rooms' shifted means to agree over an open interval forces their shifted energy levels to coincide with proportional multiplicities. Indeed $-\partial_\beta\log Z$ agrees, so the partition sums are proportional. For $d$ distinct energies in their union, differentiating that equality at one interior point through order $d-1$ gives a Vandermonde system with distinct nodes. Thus each exponential has the same proportionality. The converse is immediate. This extra test requires varying the period of a fixed generator.

## 3. A fourth reading that cannot be fitted locally

Take two binary changes $a,b$ separated by more than twice the proposed correction radius. Keep the underlying sites and the comparison convention fixed. For any quantity $F$ put

$$
\mathcal D F=F_{11}-F_{10}-F_{01}+F_{00}.
$$

Every sum of scalar terms inspecting at most that radius has $\mathcal D F=0$, since each summand sees at most one change. This applies to any fixed number of such counts. The residual is the difference between the two switch slopes for changing $a$ at fixed $b$. It is unaffected by a common bias on those slopes.

Even allowing an arbitrary baseline and a separate price for each end, the **smallest worst error** over the four energies is $|\mathcal D F|/4$. The triangle inequality gives the lower bound. To attain it, leave residuals $(-1)^{a+b}\mathcal D F/4$. The remaining table has zero mixed difference and hence is a constant plus two single-end terms. A pair of measured slopes with absolute error bounds $\epsilon_0,\epsilon_1$ rules out zero contrast if their difference exceeds $\epsilon_0+\epsilon_1$ in magnitude.

**Finite example.** For $n\ge2$ spins $\sigma_i=\pm1$ take the diagonal energy

$$
 M_{ab}=-J\sum_{i=1}^{n-1}\sigma_i\sigma_{i+1}
        -h(a\sigma_1+b\sigma_n),\qquad J,h>0.
$$

With both fields off, the first spin is fair and the bond signs $\sigma_i\sigma_{i+1}$ are independent with mean $y=\tanh(\beta J)$. Thus the end correlation is $y^{n-1}$. Expand each field factor as $\cosh(\beta h)(1+x\sigma)$ when present, with $x=\tanh(\beta h)$. Single-end factors cancel in the mixed difference, giving

$$
\mathcal D\log Z=\log(1+x^2y^{n-1}),\qquad
\mathcal D U=-\partial_\beta\log(1+x^2y^{n-1})<0.
$$

Both $x$ and $y$ are positive and strictly increasing for finite $\beta>0$. This proves the strict sign at every distance. For five spins with $J=1.1,h=0.8,\beta=1.3$, after fitting the first three sectors to zero, the fourth costs **−0.504517047**. The replay independently evolves the comparison pairs with real hopping and checks the same residual. Its pure vectors have amplitudes $\sqrt{p_i}$ in the energy basis, sufficient to reproduce the thermal mean in this slope test.

## 4. Even free waves have a residual

Consider finitely many harmonic modes with the full oscillator ladders. This example goes beyond a finite state space. Let the positive definite spring matrix be

$$
 M(u,v)=M_0+u|i\rangle\langle i|+v|j\rangle\langle j|,\qquad u,v\ge0,
$$

where $M_0$ is real symmetric with nonpositive off-diagonals and connected coupling graph. The changes turn on two positive local springs. Each eigenvalue $x$ contributes levels $(k+1/2)\sqrt{x}$, $k\ge0$. Summing the geometric series gives the mean energy

```math
 U_\beta=\mathrm{tr}\, f_\beta(M),\qquad
 f_\beta(x)=\frac{\sqrt{x}}2\coth\frac{\beta\sqrt{x}}2
 =\frac1\beta+\frac2\beta\sum_{q=1}^{\infty}\frac{x}{x+(2\pi q/\beta)^2}.
```

For the last identity expand $`\cosh(\sqrt{x}\,t)`$ periodically on $[-\beta/2,\beta/2]$. Integrating the exponentials gives Fourier coefficient $2(-1)^q\sqrt{x}\sinh(\beta\sqrt{x}/2)/[\beta(x+(2\pi q/\beta)^2)]$. The continuous piecewise smooth extension has an absolutely convergent series. Evaluate at the endpoint. At zero temperature use instead

```math
 f_\infty(x)=\sqrt{x}/2=\frac1\pi\int_0^\infty \frac{x}{x+w^2}\,dw .
```

For $w>0$ put $R=(M+w^2 I)^{-1}$. Every entry of $R$ is positive. Indeed take $c$ larger than the largest eigenvalue of $M+w^2 I$ and sum the geometric series in $I-(M+w^2 I)/c$. It is entrywise nonnegative, has spectral radius below one, and some power connects each pair. Differentiating the inverse twice yields

```math
\partial_u\partial_v\,\mathrm{tr}[M(M+w^2 I)^{-1}]
=-2w^2 R_{ij}(R^2)_{ij}<0.
```

Integrate over the rectangle of the two spring changes. Each summand or integrand has a strictly negative mixed difference. The convergent positive-weight formulas therefore give **$\mathcal D U_\beta<0$ at every positive temperature and for the ground energy**. No differentiation of an infinite sum is required. Disconnecting the ends into separate components makes the contrast exactly zero.

## What this settles

An exact cancellation for all shapes would require something beyond scalar terms of bounded range in these models. An explicit interaction, a compensating geometric response or a geometry-dependent nonlocal subtraction can change the result. The examples leave open a leading local approximation, a cancellation in a more constrained field theory and the value of any gravitational coupling. The spring changes model local deformations. No equivalence to a particular spacetime construction is assumed.

Run `python -B offset.py` with NumPy. The examples are synthetic. The derivations above are on paper.

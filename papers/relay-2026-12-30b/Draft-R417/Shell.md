# What a hidden wait forces

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Research draft**

[Guide](README.md) · [Simulation precedents](Context.md) · [Machine](Machine.md) · [Inverse problem](Echo.md) · [Checks](shell.py) · [Output](shell.txt)

An observer gets the same result twice in immediate succession. After randomly chosen delays the agreement falls to one chance in $m$. When does this force a whole clock law and even the energy levels of the battery that ran the test?

## 1. What is allowed

The measured system has $m\ge2$ distinct energies $E_b$ with spectral projections $\Pi_b$, extended by identities on other registers. Use $\hbar=1$. Start the battery at a definite energy $B_0$. All other registers are neutral, including any environment used to represent the instruments. Initial system preparations are energy eigenstates, or a specified mixture of them. Every control conserves $H_S+H_B$.

The first operation makes a record. During the hidden wait the only evolution is $U_t=\sum_b e^{-iE_b t}\Pi_b$. The final test of agreement is fixed. No meter, program or ancillary device receives the waiting time by any other route. Free evolution of the **whole** conserved sum would give a scalar in each energy shell and hence no contrast. An independently programmed delay is also a different experiment, as [Context](Context.md) explains.

To define a finite random wait, for each distinct positive gap $g$ independently add either zero or $\pi/g$ with equal probabilities. Then $\mathbb E e^{-i(E_b-E_c)t}=0$ whenever $b\ne c$ because one factor vanishes. For equally spaced levels, sampling $m$ equally spaced phases around a full period suffices. This calibration presumes a gap list or another certified means of averaging out all the relevant cross terms.

## 2. A lower bound that sees the battery

Fix input energy $E_a$. Only the system energies in

```math
 S_a=\{b:B_0+E_a-E_b\text{ is an available battery energy}\}
```

can occur during the wait. Let $k_a=|S_a|$. Write $\sigma$ for the normalized state after the first operation with all first records included and $F$ for the final agreement effect. A direct sum includes classical conditioning. With the Hilbert–Schmidt norm put

```math
 X_b=F^{1/2}\Pi_b\sigma^{1/2},\quad y=\sum_bX_b,\quad
 P(t)=\left\|\sum_b e^{-iE_b t}X_b\right\|^2 .
```

The probability formula follows by taking the trace. At most $k_a$ vectors can be nonzero. Consequently

```math
 \bar P=\mathbb E P(t)=\sum_b\|X_b\|^2,\qquad P(0)=\|y\|^2\le k_a\bar P. \tag{1}
```

**Necessity.** If $P(0)=1$ and $\bar P=1/m$ for each input then $k_a=m$ for every $a$. Even a single mixture covering every energy suffices. Unit immediate agreement forces it in each component, and each mean is at least $1/m$, so every component saturates. Thus the battery must contain

```math
 B_0+\{E_a-E_b:a,b=1,\ldots,m\}. \tag{2}
```

Its width is at least twice the system width. An equally spaced system needs $2m-1$ distinct battery energies. If every positive gap is different the count is $m(m-1)+1$. Degeneracy at a missing energy cannot be replaced by degeneracy elsewhere.

**Sufficiency.** In each launch shell take one representative per system energy paired with battery energy $B_0+E_a-E_b$. The logical space is a copy of all $m$ levels. A projective measurement in a discrete Fourier basis, followed by a repeat in the same basis, gives the stated test. The first result is uniform on an energy-basis input. Each repeat amplitude is the mean of the $m$ phases. If the input levels have multiplicities, carry a neutral label for the starting multiplicity and use a separate copy of the construction, choosing its own starting representative. End operations can restore that energy in each shell with sufficient fresh memory. These simulations have [known precedents](Context.md). The lower bound concerns the specific hidden wait and two observed probabilities.

## 3. Saturation determines the untested times

Define $\phi(t)=m^{-1}\sum_b e^{-iE_b t}$. Append zero vectors for inaccessible levels. The exact variance identity is

```math
 V=\bar P-P(0)/m=\sum_b\|X_b-y/m\|^2.
```

At equality all $X_b=y/m$. This forces
$$
 \boxed{P(t)=P(0)|\phi(t)|^2\quad\text{at every time}.}
$$
Time translation, the levels and the wait mechanism were specified. No assumption of a Fourier measurement was needed in the inference. Even away from equality, subtract the mean phase in the residual sum and apply Cauchy–Schwarz to obtain
$$
 \left|\sqrt{P(t)}-|\phi(t)|\sqrt{P(0)}\right|
 \le\sqrt{m(1-|\phi(t)|^2)V}.
$$
[Shell.lean](Shell.lean) verifies (1)'s vector inequality, the variance identity and its zero case over a real inner product space. Complex matrices can be viewed with the real part of their Hilbert–Schmidt product. [Compiler report](Shell-log.txt).

There is a further operational consequence. If $F$ is a **projection**, $P(0)=1$ implies $F\sigma^{1/2}=\sigma^{1/2}$. At saturation, $F U_t\sigma^{1/2}=\phi(t)\sigma^{1/2}$. If one can apply $I-2F$ in the middle of two equal waits, the final projected amplitude acting on $\sigma^{1/2}$ is
$$
 F U_t(I-2F)U_t\sigma^{1/2}=(\phi(2t)-2\phi(t)^2)\sigma^{1/2}.
$$
Thus the [spectral echo experiment](Echo.md) extends to mixed launches and higher-rank agreement spaces under this saturation test. A black box returning a classical bit need not expose the coherent reflection. The intervention is a new resource.

## 4. Rejection with imperfect measurements

For a tested input, a lower bound on $P(0)$ exceeding $(m-1)$ times an upper bound on $\bar P$ already forces all $m$ levels. For a full mixture with smallest component weight $w$, exact immediate agreement and even one incomplete shell force $\bar P\ge 1/m+w/[m(m-1)]$. These are strict experimental margins.

If the magnitude of every residual cross-phase average is at most $\eta$, the measured mean is at least $`(1-(k_a-1)\eta)\sum_b\|X_b\|^2`$, by bounding each off-diagonal pair by its two squared norms. Use (1) with this factor only when it is positive. The exact saturation argument requires the certified dephasing average. Uncontrolled timing errors are not measured by the variance identity alone.

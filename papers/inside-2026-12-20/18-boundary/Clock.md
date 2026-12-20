# When the least room has no single clock

**Bounded Observer · 20 December 2026 · A closed three-site example**

[Formal implications](Clock.lean) · [Calculation](clock.py) · [Record](clock.json) · [Radius test](Radii.md)

A pure closed world can conserve its energy and still change the least entropy across a gap. It can do so without changing **any** record accessible inside the region. At another state the least entropy even has a corner. Three claims need separate proofs.

1. For a specified room, a first variation of its entropy is the expectation of its modular generator under the usual differentiability and support conditions.
2. The minimum over rooms has one such derivative, calibrated by the same physical clock.
3. When matter changes, the geometry responds so as to keep the total entropy stationary.

The first statement alone supplies neither of the other two. For fixed full-rank density matrix $\rho$, differentiating $`-\mathrm{Tr}\,\rho\log\rho`$ in a trace-zero direction $X$ gives $`-\mathrm{Tr}\,X\log\rho`$. This identifies a state-dependent operator. It does not identify a physical time evolution. In the local Join draft, the lemma on differentiating the minimum in Room.lean assumes both derivatives exist. The counterexample here is to dropping that premise.

## 1. An exact minimum

Use one qubit each for the inside $A$, strip $S$ and outside $B$. Write $a,b>0$, $c=1-a-b>0$ and choose
$$
    |\psi\rangle=\sqrt a|100\rangle+\sqrt c|010\rangle+\sqrt b|001\rangle .
$$
Use the unrestricted entanglement of purification of the reduced state on $AB$, defined in [Room §2](Room.md). Then, with binary entropy $h$ in bits,
$$
                        E_P(A:B)=h(\min(a,b)).                              \tag{1}
$$
The two whole-site choices already suffice here. A more general purification cannot do better.

To prove the lower bound let $a\le b$. The joint support on $AB$ is the image of an isometry from a single qubit,
$$
        V|0\rangle=|00\rangle,\quad
 V|1\rangle=\sqrt{a/(a+b)}|10\rangle+\sqrt{b/(a+b)}|01\rangle .
$$
Any purification has this form on its first factor, since its squared projection outside the support is zero. The two marginal channels from this input, even with a reference, have the form

```math
 D_r\begin{pmatrix}u&v\\w&x\end{pmatrix}
   =\begin{pmatrix}u+(1-r^2)x&rv\\rw&r^2x\end{pmatrix}
```

with survival amplitudes $r_A=\sqrt{a/(a+b)}$, $r_B=\sqrt{b/(a+b)}$. Applying $D_s$ after $D_r$ gives $D_{sr}$. Hence $D_{r_A}=D_{\sqrt{a/b}}\circ D_{r_B}$. The output on $A$ can be obtained by processing the output on $B$ with the reference untouched.

For a pure extension to $AA'BB'$, data processing gives $S(A'|A)\ge S(A'|B)$. Weak monotonicity gives $S(A'|A)+S(A'|B)\ge0$. Hence $S(AA')\ge S(A)=h(a)$. Assigning the original strip entirely to the outside achieves equality. Exchanging the two sides proves (1). At the symmetric point this is the symmetric-support result of [Christandl and Winter](https://arxiv.org/abs/quant-ph/0501090). The direct argument also handles unequal weights. We make no priority claim.

## 2. A change of optimal side

Take $a=1/4+t$, $b=1/4-t$, $|t|<1/4$. The full state changes smoothly and stays pure throughout. The minimum is $h(1/4-|t|)$. Its left and right slopes at zero are $+\log_2 3$ and $-\log_2 3$. No single linear expectation value can have both slopes along a smooth state curve. There is a maximum at the corner. A maximum by itself need not yield the differentiable equilibrium equation.

This path has a local dynamical counterpart. In the one-excitation basis write $|A\rangle, |S\rangle, |B\rangle$ for the excitation locations. Take the time-independent Hermitian hopping generator
$$
 H=i\big(|A\rangle\langle S|-|S\rangle\langle A|
                 +|S\rangle\langle B|-|B\rangle\langle S|\big).
$$
It is the restriction of a sum of adjacent excitation-exchange terms. The unitary $e^{-iH\tau}$ preserves the excitation number, the energy distribution of $H$ and purity. At the symmetric point above, $da/d\tau=1/\sqrt2$, $db/d\tau=-1/\sqrt2$ and $dc/d\tau=0$. Thus the slopes in time are the earlier slopes divided by $\sqrt2$. Adding an energy offset to make the generator positive changes no reading. No differentiable geometrical term can cancel both opposite one-sided derivatives on this trajectory.

## 3. An unchanged inside with a changing room

Choose $a=1/2$, $b=c=1/4$. Replace $H$ by a single link $i(|B\rangle\langle S|-|S\rangle\langle B|)$. Its unitary acts entirely outside $A$, so **the complete inside density operator is constant**, even for arbitrary inside measurements. Here $b'=2\sqrt{bc}=1/2$. By (1), the derivative of the minimum is $\frac12\log_2 3$ bits per unit time. No choice of an observable confined to $A$ can represent that derivative on every such change. This makes no prediction of a detectable signal in $A$. A room that includes some of the strip has access to different information.

## 4. What would rescue the clock premise?

The [trajectory check](motion.py) follows both closed evolutions above. Its [saved record](motion.json) includes the numerical conservation checks.

For clarity, suppose a finite collection of candidate rooms has differentiable entropies $S_i(\theta)$ in a common finite parameter space. Take an interior parameter with an active set of minimizers. In a sufficiently small neighbourhood all inactive rooms stay above the minimum by continuity and finiteness. Along any direction $v$ the right derivative of the minimum is the **smallest** active derivative $dS_i(v)$, the left derivative the **largest**. This follows by taking the minimum of the finitely many first-order expansions. Hence the minimum is differentiable precisely when all active differentials agree. The same uniform first-order remainder proves sufficiency in all directions together. On a subspace of allowed state variations only agreement there is required. For an infinite optimization an additional compactness or uniformity argument is needed.

The example therefore suggests a physical test. Specify the allowed state changes first. Check for ties, compare both signs of each perturbation, measure the proposed physical time generator independently and compare it to the derivative for the same state, gap and geometry. Then check separately whether the geometry compensates it. Purity, conservation and isolation are insufficient in this finite model. This leaves particular vacuum and geometric hypotheses, including the [fixed-volume equilibrium proposal](https://arxiv.org/abs/1505.04753), to be tested on their own domains.

The [numerical check](clock.py) examines 3,021 purified states and channel identities including generic amplitudes, with the values in [clock.json](clock.json). [Clock.lean](Clock.lean) checks channel algebra, conditional inequalities and genuine nondifferentiability of the binary entropy curve. The quantum entropy inequalities and the identification of the optimization with (1) are written arguments.

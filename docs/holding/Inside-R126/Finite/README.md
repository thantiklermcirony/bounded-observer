[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R126/Finite/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How often can a finite clock report the useful time?

**Daniel John Murray · Bounded Observer R126 · Research draft · 25 December 2026**

[Main question](../README.md) · [Positive-volume propagation](../Packet/README.md) · [Tests](../../../../papers/records-2026-12-25/Inside-R126/Finite/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R126/Finite/check.txt) · [Formal steps](../../../../papers/records-2026-12-25/Inside-R126/Finite/Window.lean)

A successful readout at a particular time answers one question. How often a clock inside the system can actually show that time is another. In the example below the first success can be almost certain while the second probability is **below 3.572%**, for any accurate clock measuring the specified stationary history. The percentage depends on the experiment. It is not a universal constant.

## 1. A finite physical state satisfying the constraint exactly

Take the positive-volume experiment with a second reflecting Dirichlet wall at $a=128$. Its comparison packet does not reach that wall through $T=76$. The same error proof holds. The Hamiltonian $H$ on the finite interval has compact resolvent because the Dirichlet kinetic operator has compact resolvent and the bounded finite-matrix potential preserves this property. The band $[-1024,1024]$ contains finitely many eigenvalues, even with degeneracies. The launch estimate proves its projection is nonzero.

Write the normalized projected launch as $\psi=\sum_{j=1}^N\psi_j$ with $H\psi_j=E_j\psi_j$, grouping equal energies. Use one clock level per distinct occupied eigenvalue, with offset $q_j=-E_j$. A common level shift is included in the positive radiation background. The exact finite history is
$$
 |\Omega\rangle=\sum_j |j\rangle_C\otimes\psi_j,\qquad
 (Q_C+H)|\Omega\rangle=0.
$$
No clock state carries a predetermined experimental outcome. The design uses the spectrum of the apparatus. For several input vectors with the same Hamiltonian one can include their whole band in advance. This is a finite-level realization of the constraint and its conditional predictions. It assumes access to the needed levels and initial correlations. There is no canonical time operator on the finite clock. The continuous scale coordinate and the prescribed matter law remain in the construction.

For a proposed label $t$ put $v_j(t)=\exp(iE_j t)$. A clock effect $w_t |v(t)\rangle\langle v(t)|$ with $w_t\ge0$ occurs with probability $w_t$ and leaves the conditional state $\psi(t)=e^{-iHt}\psi$ on the other side. This follows by contraction, using orthogonality of the $\psi_j$. For a single chosen label $w_t\le1/N$, attainable with an additional failure outcome. For a list of times, a remainder effect exists exactly when
$$
 \sum_t w_t |v(t)\rangle\langle v(t)|\le I .
$$
The bound is also necessary on the occupied levels for *any* clock-only effect giving the exact pure conditional state with probability $w_t$. Indeed its transposed matrix entries multiply $|\psi_j\rangle\langle\psi_k|$. Matching the pure target determines every entry. These effects describe joint statistics on the constrained state. A physical implementation of a clock measurement that mixes energies would have to account for its own reference or use an invariant joint comparison. This calculation does not build such a verifier for free.

## 2. Exact finite labels even for irrational frequency ratios

For each distinct positive energy gap $\Delta$ independently choose either 0 or $\pi/\Delta$ with probability one half. Use the sum of these shifts as the time label. Repeated values can be merged. The characteristic function of the resulting finite law vanishes at every nonzero spectral difference, since one factor is $(1+e^{\pm i\pi})/2$. Its value at zero is one. Thus the clock effects sum to the identity exactly. No common period or rational approximation is required.

With $d$ distinct positive gaps the naive list has at most $2^d$ entries. The weighted vector of cosines and sines at those $d$ gaps averages to zero in $\mathbb R^{2d}$. Removing affinely dependent points while preserving the mean and nonnegative weights gives at most $2d+1$ labels, all in the original interval. These times may be spread over an enormous range. Translating the whole label set preserves normalization. Splitting an effect into repeated labels gives no extra probability.

More generally the largest total probability of exact labels in a compact window $J$, allowing other outcomes to fail, is

```math
 W(J)=\left[\min_{\mu\ {\rm probability\ on}\ J}
 \lambda_{\max}\left(\int_J v(t)v(t)^\dagger\,d\mu(t)\right)\right]^{-1}.
```

Divide the successful effects by their total weight, then rescale until the largest eigenvalue is one. The same finite-dimensional convex argument gives a finite optimizing list. For two levels and a window of length $L$ with gap $\Delta$, this gives $1/[1+\cos(\Delta L/2)]$ until $L=\pi/\Delta$, and one thereafter. On the shorter arc, rotating the midpoint to zero makes all real parts at least $\cos(\Delta L/2)$. Equal weights on the endpoints attain this. For a longer window two antipodal points suffice.

A useful exact check for $N\ge2$ equally spaced levels of step $\Delta$ is the shortest window for deterministic labels,
$$
 L_{\min}=\frac{2\pi}{\Delta}\left(1-\frac1N\right).
$$
The $N$ equally spaced clock phases attain this. To prove necessity, place a hypothetical empty complementary arc of length greater than $2\pi/N$ around angle zero. On the remaining support $\cos\theta\le c<\cos(\pi/N)$. For the polynomial $P(z)=\sum_{j=1}^{N-1}\sin(j\pi/N)z^{j-1}$, the mean of $(\cos\theta-c)|P(e^{i\theta})|^2$ must therefore be nonpositive. Its degree uses only differences up to $N-1$, whose expectations vanish. Its mean is the constant coefficient, equal to $(\cos(\pi/N)-c)\sum_{j=1}^{N-1}\sin^2(j\pi/N)>0$ by the sine addition formula with zero endpoints. Contradiction. This equally spaced check is not assumed for the apparatus spectrum.

For related clock constructions see [Favalli and Smerzi, Time Observables in a Timeless Universe](https://arxiv.org/abs/2003.09042). The finite cancellation argument here addresses an arbitrary prescribed finite spectrum and makes no claim of priority.

## 3. A stronger limit that needs no spectral calculation

Let the reduced state $\rho$ of a system be stationary under $U(t)$ and let a measurement on the other side produce labels $i$ with probabilities $p_i$ and conditional states $\rho_i$. Hence $\sum_i p_i\rho_i=\rho$. Use a subset of labels $J$ of total weight $w$. Suppose there are $M$ disjoint alternatives represented by effects $B_r$ summing to at most identity, and shifts $s_r$, such that for every accepted label

```math
 {\rm Tr}\, B_r U(s_r)\rho_i U(s_r)^\dagger \ge 1-\epsilon .
```

By stationarity the marginal mass of $B_r$ is at least $w(1-\epsilon)$. Sum over disjoint alternatives to obtain
$$
 \boxed{M(1-\epsilon)w\le1.}
$$
If the actual conditional states differ from the intended ones by trace distances $e_i$, the right side becomes $1+M\sum_{i\in J}p_i e_i$. This survives arbitrary refinements, irregular clock spectra and mixed effects. The shifts are used in the proof. The apparatus need not be run backwards. A feedback operation on the other system that changes its unconditioned state invalidates the hypothesis.

### Applying the limit to the same reader

The constraint makes the reduced state stationary. In the [packet construction](../Packet/README.md) the exact state through time 76 lies, except for probability below $(5\times10^{-9})^2$, in the moving strip

```math
 |a-1-\sqrt2\,t|\le 0.501 .
```

This includes partial pulses. Accept **all** accurate labels with $74\le t\le76$. Use $r=0,\ldots,27$, $s_r=-74r/27$. The entire accepted window shifted by each $s_r$ fits between times 0 and 76. Its spatial union is the interval
$$
 B_r=[1+\sqrt2(74+s_r)-0.501,\ 1+\sqrt2(76+s_r)+0.501].
$$
These 28 intervals are pairwise disjoint since $\sqrt2(74/27-2)>1.002$. Hence
$$
 w\le\frac1{28(1-25\times10^{-18})}<0.035715.
$$
This is an upper bound, with no claim of attainability. A single exact time could be even rarer. Conversely a selected exact time is possible, with the single-label probability given above.

There is a useful consequence for clock size. At the 107 times $t=0,76/106,\ldots,76$ the strips are disjoint since $\sqrt2(76/106)>1.002$. Every pure time state lies in the same $N$-dimensional span of occupied energy components. The projection on this span dominates each pure state. Taking traces against the disjoint strip effects gives $N\ge107(1-\epsilon)$ and hence $N\ge107$. Thus one prescribed perfect label has probability at most $1/107$.

## 4. The physical meaning of the limit

The restriction concerns a clock label corresponding to a complete specified history in a narrow window. It does not say that the register is wrong on the other trials, nor that an observer who waits for a trigger experiences a random external selection of the universe's age. Other times may contain the same answer. The probability of a late label is a different quantity from the probability of a correct answer given that label. In a finite closed system global stationarity, a moving record and a guarantee of always seeing one particular part of that record cannot all hold together.

A credible experiment must state whether it asks for a conditional record, a randomly sampled clock label or a first trigger with a retained memory. A first-trigger instrument and its reset have yet to be implemented in the constrained matter model.

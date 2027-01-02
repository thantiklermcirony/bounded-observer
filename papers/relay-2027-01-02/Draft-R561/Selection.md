# What would force the reflection?

**R561 · Conditional selection inside the two-block walk**  
[Noncommuting test](select_phase.py) · [Results](select_phase.txt) · [Return operator](Walk.md)

A rule was assumed in the preceding calculation. Here is the exact extent to which the demand for an observable signal selects it.

**Assumptions.** Two blocks are connected by $D$ ports. At each block a fixed elastic unitary mixes one amplitude per port, identically on the internal signal space. The scatterer commutes with every permutation of ports. Both blocks use the same rule up to a scalar phase. There is no coupling-dependent retuning. Start with the uniform port state $s$. The readout is the probability to leave that ray in port space at a return, summed over the internal states. The weak links approach identical transport in operator norm, so the width operator $W_A$ tends to zero.

**Result.** If this probability must stay bounded away from zero for some sequence of initial internal states and some observation times, the common scatterer must be $2ss^\dagger-I$ up to a scalar. This necessity is uniform in the number of cycles, even if the reader waits longer than the usual resolution scale. Conversely, if some width is positive and tends to zero, that reflection permits order-one transfer at an appropriate return time. In the generic weak-move model the time is of order $1/\epsilon$.

## 1. Keep both phases free

As every diagonal entry is equal and every off-diagonal entry is equal, the two scatterers, up to separate overall phases, take the form $I+(a-1)ss^\dagger$ and $I+(b-1)ss^\dagger$ with $a=e^{i\alpha}$, $b=e^{i\beta}$. Here $\beta$ denotes an angle, separate from the ring penalty in R560. With the two projections in [Walk](Walk.md), the cycle is

$$
 C=(I+(b-1)p')(I+(a-1)p).
$$

For a normalized internal eigenstate of width $`0<w<1`$, let $u$ be that state in the uniform port subspace. Then $pp'p u=(1-w)u$. The vector $p'u-(1-w)u$ has squared length $w(1-w)$ and lies in the perpendicular port space. Together with $u$ its normalization gives a two-dimensional invariant plane with

```math
 p=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 p'=\begin{pmatrix}1-w&\sqrt{w(1-w)}\\\sqrt{w(1-w)}&w\end{pmatrix}.
```

Different orthogonal eigenvectors generate mutually orthogonal planes by the projection identity. At $w=0,1$ there is no transfer. This uses no simultaneous diagonalization of the individual links.

Removing $e^{i(\alpha+\beta)/2}$ from the cycle gives determinant one and half-trace

$$
 \cos\gamma=(1-w)\cos((\alpha+\beta)/2)+w\cos((\alpha-\beta)/2).
$$

By the two-dimensional characteristic equation the off-diagonal matrix element at power $n$ is the single-step value times $\sin(n\gamma)/\sin\gamma$, up to a phase. Use its continuous polynomial extension at a repeated root. Thus

```math
 P_{\perp}(n)=4\sin^2(\beta/2)\,w(1-w)\,
 \frac{\sin^2(n\gamma)}{\sin^2\gamma}.
```

For fixed phases with $ab\ne1$ the denominator stays uniformly away from zero as $w\to0$. Every width then gives at most $O(w)$ transfer, even after optimizing the number of cycles. Superpositions give convex combinations of those probabilities.

## 2. The selection and the counterexample

For equal rules set $a=b$. If $a=1$ nothing mixes. Otherwise, for $`0<w<1`$,

```math
 P_{\perp}(n)=
 \frac{w}{\cos^2(\alpha/2)+w\sin^2(\alpha/2)}\,\sin^2(n\gamma).
```

A fixed nonzero transfer therefore requires $a=-1$. At that value the prefactor is one and $P_{\perp}(n)=\sin^2(2n\arcsin\sqrt w)$. For positive widths tending to zero, taking the nearest integer to $\pi/(4\arcsin\sqrt w)$ gives transfer tending to one. Choosing that time requires knowledge of the scale. A perfectly transported invariant state has zero width and never leaves the uniform port.

If the two rules can differ, $a=i,b=-i$ also realizes order-one transfer. With $R\epsilon=1$ at 1,024 cycles the example gives 0.928064 for these opposite phases, 0.260944 for equal reflections and less than $10^{-7}$ for two equal $i$ phases. The [software](select_phase.py) checks the exact expression on 360 noncommuting mode cases.

## 3. What retuning would look like

Suppose the common phase varies as $\alpha=\pi+\epsilon m+o(\epsilon)$ and $w=\epsilon^2 v+o(\epsilon^2)$ with $v>0$. Then $\pi-\gamma=\epsilon\sqrt{m^2+4v}+o(\epsilon)$. At $n\epsilon\to T$,

$$
 P_\perp(n)\longrightarrow
 \frac{4v}{m^2+4v}\sin^2(T\sqrt{m^2+4v}).
$$

This separates the shift of the frequency from the reduction in visible contrast. It is a detuning in a specified scattering law. No particle mass has been derived.

## 4. What is still assumed

The readout selects a relative phase only within a specific family. Distinguishing visits to the two sides, allowing a different internal action at a port, adding a phase reference, introducing another readout or dropping the requirement of nonvanishing transfer changes the question. In particular the meter in [Carrier](Carrier.md) is an extra device. This theorem applies to the unmodified walk before any such intervention. It does not establish that bounded observation requires this walk. The spectral reduction follows the established two-projection approach of [Szegedy](https://arxiv.org/abs/quant-ph/0401053).
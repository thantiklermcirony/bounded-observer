[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Certificate.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite clock, full radial evolution and a certified stored bit

[Guide](README.md) · [Three-level criterion](Three.md) · [Exact calculation](../../collection/Expanding-Clock/certify.py) · [Output](../../collection/Expanding-Clock/certify.txt) · [Gentler asymptotic pulse](Readout.md)

**Finite result.** One field group, a three-level clock, a passive reference qubit and a two-state memory suffice in the chosen homogeneous dynamics. After a prescribed interaction the probability of a one in the memory is **at least 0.5019666646**. If the reference and clock are separable immediately before the same calibrated readout, the probability is **at most 0.5003500000**, under the incoming energy bound below. The calculation includes the writing pulse in the gravitational constraint and bounds leakage to every omitted oscillator level.

The signal is small. The pulse is extremely expensive and assumes access to global expansion. This is an existence and verification example within a reduced model. It is not an experimental result or a proposal for near-term cosmological measurement.

## 1. Choose the input and observable once

Use [Signal (1)](Signal.md) with $N=1$, $\eta=1$, $g=3/4$. Use the clock spectrum of [Three §2](Three.md) with $\delta=12$ and initial amplitudes $1/\sqrt3$. The reference has no energy splitting. Start the field and reference in $(|+\rangle\psi_++|-\rangle\psi_-)/\sqrt2$. For the two field states $z=\pm1/2$, take the initial radial coefficients
$$
 c_n^{\pm}=\sqrt{(n+1)(n+2)/2}\ (1-w^2)^{3/2}(\pm i w)^n,\qquad w=\sqrt5-2 .
$$
This fixes the relative phase by positive radial vacuum coefficients. There is no sign-specific adjustment to the readout. At $A=3$, trace the field to obtain the six-by-six reference and clock state $\rho$, in order $+,0$ through $+,2$ followed by $-,0$ through $-,2$. Define
$$
 v=(1717,\ -3033-3721i,\ 881-1227i,\ -4388+383i,\ -524-1670i,\ -5582-4255i)^T ,
$$

```math
 O=(vv^\dagger/\|v\|^2)^{\Gamma},\qquad F=(I-O)/2,\qquad q=\mathrm{tr}(O\rho).
```

The transpose $\Gamma$ acts on the reference. The vector was chosen by rounding a numerical eigenvector for this model, before the independent integer check. Its optimality is immaterial. For a separable state $q\ge0$ by the partial-transpose criterion. The Hilbert–Schmidt norm of $O$ equals one, so $F$ is a valid binary effect. The exact integer procedure below gives
$$
 -0.0046334000\le q\le-0.0046333293 .
$$
The negativity concerns the state before writing. The measurement will act jointly on reference and clock. It is trusted and calibrated, and need not preserve their entanglement.

## 2. Certify the full radial state with a finite polynomial

The [program](../../collection/Expanding-Clock/certify.py) uses only integers and rational arithmetic. Its decimal scale is $S=10^{24}$. It fits a finite vector to the infinite equation, then bounds the residual in that same equation. Unitarity gives a norm bound from the integrated residual even when a cutoff affects high levels substantially.

Use $M=128$ retained radial entries and pad by zero. The script brackets $w$ by integer square roots and recursively rounds its powers outwards. The square of the displayed coefficient is a product of nonnegative factors. Separate bounds on $(1-w^2)^3$ and $w^{2n}$ give the initial amplitude enclosure. Use its lower magnitude with the exact phase, and sum the interval widths. The omitted tail in norm is bounded above by $\sum_{n\ge M}(n+2)4^{-n}\le2(M+2)4^{-M}$.

Put $L=56$, $a=(j+x)/L$, $L\le j<3L$ integral and $0\le x\le1$. For each of the six branches the equation on this step is

```math
 (j+x)\partial_x v=Gv-i f(x)v,\quad
 (Gv)_n=g_{n-1}v_{n-1}-g_n v_{n+1},\quad g_n=\sqrt{(n+1)(n+3)} ,
```

$$
 f_n(x)=4(j+x)\sqrt{P_0+P_1 x}/L,\qquad
 P_0+P_1 x=3+2n+a E_i(a).
$$
For retained entries $`0<P_1/P_0\le1/L`$ and $P_0\le324$. For the square root start with the integer part of $S\sqrt{P_0}$ and form the next coefficient by multiplying the last by $(P_1/P_0)(1-2k)/(2k+2)$ and rounding down. Every coefficient error is at most $2/S$ by contraction. After multiplying by $4(j+x)/L$, the error per retained coefficient is below $40/S$. With $D=21$ the tail of $f$ after degree $D$ is at most $216/[(L-1)L^D]<1/S$, by bounding the coefficient at index $k\ge1$ by $216 L^{-k}$. The two neighboring square roots in $G$ each have rounding error below $1/S$.

For the resulting approximate coefficients $\tilde G,\tilde f$, construct $p(x)=\sum_{k=0}^D p_k x^k$ from the previous endpoint. Round each real and imaginary component down to the grid after the recurrence
$$
 p_{k+1}=\frac{-k p_k+\tilde G p_k-i\sum_{\ell=0}^k\tilde f_\ell p_{k-\ell}}{j(k+1)}.
$$
The next endpoint is the exact sum of the rounded coefficients. For clarity the script's error counts are in units $1/S$. Write $`m_k=S\sum_{n<M}(|\Re p_{kn}|+|\Im p_{kn}|)`$. Bound the residual multiplied by $j+x$ as follows.

* Orders below $D$ cost at most $M jD(D+1)$ units from the two component roundings.
* At orders $D$ and higher the derivative and links cost at most $(D+2(M+2))m_D$. The frequency products cost at most $`\sum_k m_k\sum_{\ell\ge D-k}\|\tilde f_\ell\|_\infty`$, rounded up. Include only retained frequency coefficients here.
* Multiplier rounding and the frequency tail cost at most $[40(D+1)+3]\sum m_k/S$ units.
* The sole new entry beyond the last retained row costs at most $(M+2)S\sum_k(|\Re p_{k,M-1}|+|\Im p_{k,M-1}|)$. This term tests the infinite equation.

Divide the sum by $j$ and round up to bound the integrated derivative residual on a step of unit $x$ length. The component sum dominates the Hilbert norm. The [six resulting norm errors](../../collection/Expanding-Clock/certify.txt) are each below $`1.8\,10^{-8}`$. Since the six labels are orthogonal and carry equal weights the error of the complete normalized input evolution is at most the largest branch bound $e$. On the computed vector the observable expectation differs by at most $2e+e^2$, without renormalizing. Exact integer inner products and this allowance give the enclosure in §1.

## 3. Pay for the binary record

Here we use a different pulse from [Readout](Readout.md) to give a fully explicit finite bound. The memory begins in zero. On the reference and clock with the two memory blocks set

```math
 J=\begin{pmatrix}\sqrt{I-F}&\sqrt F\\\sqrt F&-\sqrt{I-F}\end{pmatrix},
 \quad P=(I-J)/2 .
```

$J$ is a Hermitian involution, $P$ a projector. The ideal gate $e^{-i\pi P}=J$ would give one with probability $(1-q)/2$. Choose $\Delta=10^{-5}$, $B=A+\Delta$ and $u=(a-A)/\Delta$. On this interval use
$$
 \theta=\pi u-\tfrac12\sin(2\pi u),\qquad W(a)=\frac{\theta'(a)^2}{16a}P,
$$
zero outside. The prime here is with respect to scale. The interaction is positive, continuously switched, and depends on scale and the finite apparatus only. The actual generator is $\sqrt{16a}\sqrt{H_1(a)+E(a)+W(a)}$ and the comparison generator $\sqrt{16a}\sqrt W=\theta'P$. Supplying the comparison dynamics is not assumed physically.

Suppose the incoming field energy at $A$ obeys $\langle H_1(A)\rangle\le11$. This holds for the test input. Initially it is $3\sqrt{5/4}$. Before the pulse the generator commutes instantaneously with $H_1$, and $\partial_a H_1\le H_1/a$ in forms. Gronwall yields $\langle H_1(3)\rangle\le9\sqrt{5/4}<11$. During the comparison evolution only the finite apparatus moves. Thus the expectation of $H_1(a)$ on that vector is at most $11a/A$ by form comparison.

At fixed field energy $h$, the free clock satisfies $0\le E\le13 I$ throughout writing. Square-root monotonicity gives
$$
 0\le\sqrt{W+hI+E}-\sqrt W\le\sqrt{W+(h+13)I}-\sqrt W\le\sqrt{h+13}\ I .
$$
This does not require commutation of $P$ with $E$. Integrate over the field spectral measure and apply Duhamel's inequality to the comparison solution. The norm error, hence every memory probability error, is at most
$$
 \Delta \sqrt{16B(11B/A+13)}<35\Delta=0.00035 .
$$
One may purify mixed inputs for the same bound. After $B$ the memory decouples and that probability is constant. A separable initial reference and clock state at the start of the pulse can still be correlated with the field. The bound covers that case under the same field energy budget and a fresh memory.

**Cost.** The peak interaction energy is bounded by $`4\pi^2/(16A\Delta^2)<8.3\,10^9`$ in the normalized units. At the midpoint it is nearly this large. With pressure $-W'/(3a^2)$ the absolute pressure is below $`2\,10^{14}`$ by differentiating the envelope. These very large values are permitted by the chosen homogeneous constraint. They have no demonstrated realization as local matter and could exceed the regime of validity of a physical gravitational approximation. No dominant energy condition, locality or stability guarantee is claimed. The pulse energy is included in the square root. Its increase and decrease correspond to pressure work in this model.

## 4. Conditional trial rule

The separable case gives probability at most 0.50035, the specified quantum preparation at least 0.5019666646. Declare a positive result at observed frequency above 0.50115. The smaller distance to threshold is at least 0.0008. On 4,200,000 independent identical preparations, the one-sided Hoeffding inequality gives at most $\exp[-2(4200000)(0.0008)^2]<1/200$ error for either case. For the last comparison the integer script checks the first twenty terms of the positive exponential series. A laboratory would additionally have to bound calibration, preparation and sampling biases. The trial count is a sufficient mathematical bound under the stated conditions, not a report of trials conducted. Neither the finite proof nor this rule supplies a mechanism for making the initial coherent reference state or resetting the device between trials.

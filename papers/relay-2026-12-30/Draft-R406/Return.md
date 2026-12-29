# A nearly perfect pair predicts a delayed return

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Local theorem for review**

[Exact result](../Draft-R405/Release.md) · [Numerical audit](recover.py) · [Output](recover.txt)

Suppose a device with four memory states produces a nearly perfect singlet from two fresh, independently mixed qubits. What has become of the two inputs? The [exact shift theorem](../Draft-R405/Release.md) required a perfect output. Here is a quantitative prediction for the next two calls. It needs no specified Hamiltonian, energy bound, stationarity condition, small-time limit or known pulse angle.

## Experiment and statement

Assume exactly the same unitary $U$ on a qubit and a **four-dimensional** memory on every call. Start the memory independently in any fixed state $\rho$. Isolate every outgoing qubit. There is no further environment, intervening drift, control flag or reset within a launch. Let $p$ be the actual singlet probability on the first two outputs for inputs $I/4$. Suppose $p\ge1-\epsilon$ with $0\le\epsilon\le0.01$.

Prepare four independent Bell pairs in a fresh launch. Supply one half of each in order. This leaves the device input statistics unchanged. Compare outputs one and two with the singlet. Undo one common rotation $R$ on each of outputs three and four and compare them with the retained partners of **inputs one and two** respectively. Write $P_R$ for the probability that all three checks pass. The unused reference partners of the last two inputs can be discarded. Put
$$
 \delta=2\sqrt{1-\sqrt{1-4\epsilon}},\quad
 l=\delta\left(1+\frac{2}{1-\delta/\sqrt2}\right),\quad
 b=l\sqrt{\frac{2}{1+\sqrt{1-l^2/4}}}.
$$
There exists a single qubit unitary $R$ such that
$$
 \boxed{P_R\ \ge\ (1-\epsilon)\left[1-\frac{(\delta+2b)^2}{8}\right].}
$$
With a pure starting memory the prefactor can be omitted. In a suitable memory basis the one-call unitary is at most $b$ in unnormalized Frobenius distance from the shift $|a,u,v\rangle\mapsto |Ru,v,a\rangle$. This last statement concerns the entire eight-dimensional operation. The bounds are sufficient and are not asserted sharp.

| Certified lower bound on $p$ | Guaranteed joint return for some common rotation, rounded down |
| --- | --- |
| 0.9900 | 0.3091 |
| 0.9950 | 0.6940 |
| 0.9990 | 0.9459 |
| 0.9999 | 0.9948 |

These are population statements. The rotation cannot be read off the singlet probability. It can be estimated on separate training launches. A particular unsuccessful rotation is insufficient to reject an existence statement. For example, one can test an operator-norm net of rotations with simultaneous upper bounds. If $R$ and $S$ are within $u$, the two corrected output states on a purification are within $2u$ by telescoping, and any event probability differs by at most $2u$. Add this margin to the largest upper bound before ruling out the entire family.

## 1. Reduction to a pure preparation

The singlet probability as a function of the starting state is the expectation of a positive effect $G$ on memory. Its trace is one, since a maximally mixed memory and two maximally mixed qubits stay maximally mixed under the full unitary. Let $x$ be a top eigenvector of $\rho$, with weight $\lambda$. Then $\lambda\ge p$ by positivity and unit trace of $G$. Put $p_x=\langle x,Gx\rangle$. Bounding all remaining populations by $1-\lambda$ gives
$$
 p\le\lambda p_x+(1-\lambda)(1-p_x).
$$
As $p>1/2$, this implies $p_x>1/2$ and then $p_x\ge p$. It suffices to prove the pure result at $x$ and keep that component in the final probability. This explains the prefactor.

## 2. Approximate factorization of the first two uses

All norms below are unnormalized Frobenius norms unless marked otherwise. Let $Y$ be the two-call isometry at $x$ from the four input basis states to the two outputs and final memory. Write $\psi$ for the singlet and $A=(\langle\psi|\otimes I)Y$. The singular values $s_i$ of $A$ are at most one, with $\sum s_i^2=4p_x$. Choose the unitary polar factor $W$ of $A$ mapping two qubits into the memory. Then

```math
 \|Y-|\psi\rangle\otimes W\|^2=2\sum(1-s_i)\le\delta^2/2.
```

Indeed each $s_i\ge\sqrt{1-4\epsilon}$. Sum $(1-s_i^2)/(1+s_i)$ and rationalize. This identifies a memory frame in which the first two inputs are almost stored intact.

For $s=0,1$ let $r_0=|1\rangle,r_1=-|0\rangle$, so $\psi=2^{-1/2}\sum_s |s\rangle r_s$. Let $r$ denote the unitary with columns $r_s$. Define the map $E$ on two slots by
$$
 U|a,x\rangle=2^{-1/2}\sum_s |s\rangle E|s,a\rangle .
$$
Define the unitary $V|b',s,a\rangle=|r_s\rangle W|a,b'\rangle$. Comparing first-output coefficients in the preceding isometry inequality gives exactly

```math
 \|U(I\otimes E)-V\|=\sqrt2\,\|Y-|\psi\rangle\otimes W\|\le\delta .
```

The polar factor of $E$ minimizes distance to a unitary by the singular-value decomposition. Hence $\sqrt2\mathrm{dist}(E,\mathcal U(4))\le\delta$ by comparing $I\otimes E$ with $U^\dagger V$. Its smallest singular value is at least $1-\delta/\sqrt2>0$.

## 3. Why the same rotation works on both returns

Set $z=E^{-1}x$ and define the two-by-two matrix $Z$ by $Z_{at}=\sqrt2\sum_s \langle t|r_s\rangle z_{sa}$. Evaluate the last residual at inputs $|b'\rangle z$. Its first term is exactly $U|b',x\rangle$. Comparing each visible component $t$ and summing over $b'$ yields

```math
 \|E-W(Z\otimes I)\|\le\sqrt2\,\delta\|z\|_2
 \le \frac{\sqrt2\,\delta}{1-\delta/\sqrt2}.
```

Substitute this approximation into the same residual. The extra tensor identity multiplies its norm by $\sqrt2$. In the two-slot basis define $C|a,u,v\rangle=|u,v,a\rangle$ and $D=(I\otimes W^\dagger)U(I\otimes W)C^\dagger$. The result is

```math
 \|D(Z\otimes I_4)-r\otimes I_4\|\le l .
```

Let $`T=\mathrm{tr}_{\rm slots}(D^\dagger(r\otimes I_4))/4`$. The tensor $T\otimes I_4$ is the orthogonal projection of that unitary onto the matrix subspace $X\otimes I_4$. If $t_1,t_2$ are its two matrix singular values for $T$, then $t_i\le1$ because $T$ is an average of diagonal compressions. Pythagoras gives
$$
 4\sum_i(1-t_i^2)\le l^2,\qquad
 t_i\ge\sqrt{1-l^2/4}.
$$
For the polar unitary $T_0$ we obtain

```math
 \|D^\dagger(r\otimes I_4)-T_0\otimes I_4\|^2
 =8\sum_i(1-t_i)\le b^2 .
```

Thus $R=rT_0^\dagger$ works for the entire step in the $W$ basis. For the stated range $\delta<0.285$ and $l<1$, so all denominators are positive.

## 4. The return experiment

After two input Bell halves the actual pure state differs from the ideal stored state by at most $\delta/\sqrt8$, since $Y$ acts on half of a normalized four-dimensional maximally entangled state. In the ideal evolution the two memory slots are independently maximally mixed when their references are ignored. This is true again after a further ideal shift with a fresh Bell half. Hence the joint visible and memory input to each of the next two ideal steps has density $I_8/8$. The norm of each step difference on the purified ideal input is at most $b/\sqrt8$. Telescoping, with true unitaries on the later steps, bounds the final vector error by $(\delta+2b)/\sqrt8$. The ideal vector passes all three projections. The actual probability outside that subspace is no greater than the squared vector error. This completes the proof.

## Limits

An extra hidden slot is enough to delay the return even with a perfect pair. A device with an external reservoir, different dynamics on different calls or a hidden time signal need not have the asserted form. Measuring $p$ alone cannot establish a dimension **upper** bound. The earlier 128-trial design was for a lower bound on capacity. It cannot justify the small errors in the table without a much stronger precision analysis. No device, biological or cosmological observations enter these calculations.
